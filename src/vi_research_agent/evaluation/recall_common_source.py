"""Đo độ nhạy (recall) của tín hiệu ``common_source`` trên nhãn thủ công.

Bộ dữ liệu ``data/eval/cap_trung_lap_tieng_viet.json`` gán nhãn
``relation_type`` cho từng URL đăng lại. Các cạnh mang nhãn ``common_source``
là tập dương để đo: hai bài cùng dẫn lại một tài liệu gốc thứ ba không nằm
trong tập bằng chứng.

Module này cung cấp **hai phép đo khác nhau về bản chất**. Đừng trộn số của
chúng vào cùng một dòng trong luận văn.

``do_recall`` — phép đo thật, cần toàn văn
    Cần toàn văn bài báo trong ``data/eval/toan_van/`` (chạy
    ``scripts/tai_toan_van.py`` để tải). Dựng ``Source.raw_text`` từ toàn văn
    rồi gọi đúng ``detect_common_source`` mà pipeline dùng, nên nó đo trọn
    đường: quote có định vị được trong bài không, cửa sổ ngữ cảnh có chứa câu
    ghi nguồn không, hai bên có giao khoá không.

``do_phu_dau_hieu`` — phủ loại dấu hiệu, chạy được ngay, KHÔNG phải recall
    Rút khoá từ trường ghi chú của người gán nhãn (``evidence``) cho từng cạnh,
    **một phía**, rồi đếm xem lược đồ khoá có sinh được khoá nào không.

    Vì sao một phía: ban đầu module này định dùng ghi chú làm ngữ cảnh cho cả
    hai bên rồi giao khoá như detector thật, coi đó là cận trên của recall.
    Phép đo đó cho 0/9 và **con số đó vô nghĩa**: ghi chú bất đối xứng. Ghi
    chú của bản sao mô tả dấu hiệu ("cùng Công văn 412/TTg-TCCV"), còn
    ``original_note`` của bài gốc là văn xuôi bình luận về bộ dữ liệu ("đây là
    cụm lớn nhất") — hầu như không bao giờ nhắc lại dấu hiệu. Giao hai bên thì
    luôn rỗng, bất kể detector tốt hay tồi. Đây là một phát hiện về bộ dữ liệu
    chứ không phải về detector: muốn đo được recall mà không cần toàn văn thì
    bộ nhãn phải ghi **đoạn văn bản chứa dấu hiệu ở CẢ HAI phía**.

    Con số ``do_phu_dau_hieu`` trả về chỉ trả lời: lược đồ khoá (vb/so/cq) có
    phủ được các LOẠI dấu hiệu mà người gán nhãn thực sự gặp hay không. Nó bị
    nhiễu bởi văn phong ghi chú và KHÔNG được báo cáo như recall của hệ thống.

Về tập âm: bộ nhãn là tập dương, không có tập âm sạch. Các cặp mang nhãn khác
(``verbatim``, ``translation``...) vẫn là cặp phụ thuộc — chỉ khác loại — nên
một cạnh ``common_source`` nối chúng KHÔNG phải dương tính giả về mặt phụ
thuộc (hai bài đăng lại đương nhiên cùng nguồn gốc). Vì vậy harness đếm riêng
chúng thành ``cap_nghi_ngo`` để người dùng phán xử tay, chứ không tự nhận là
false positive. Kết luận về độ chính xác (precision) cần một tập âm riêng —
các cặp ĐỘC LẬP thật cùng chủ đề — mà bộ nhãn hiện chưa có.
"""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable
from urllib.parse import urlparse

from ..evidence.dependency_graph import detect_common_source
from ..evidence.origin_cues import extract_origin_keys
from ..models.schemas import (
    DependencySignal,
    ExtractedEvidence,
    Source,
    SourceLanguage,
)

NHAN_COMMON_SOURCE = "common_source"


@dataclass
class KetQuaPhuDauHieu:
    """Một cạnh có nhãn và các khoá rút được TỪ MỘT PHÍA (ghi chú)."""

    cum: str
    url: str
    domain: str
    confidence: str
    ghi_chu: str
    khoa: tuple[str, ...]

    @property
    def co_khoa(self) -> bool:
        return bool(self.khoa)

    @property
    def loai_khoa(self) -> tuple[str, ...]:
        return tuple(sorted({k.split(":", 1)[0] for k in self.khoa}))


@dataclass
class BaoCaoPhuDauHieu:
    """KHÔNG phải recall. Xem docstring module, phần ``do_phu_dau_hieu``."""

    canh: list[KetQuaPhuDauHieu] = field(default_factory=list)

    @property
    def ty_le_phu(self) -> float | None:
        if not self.canh:
            return None
        return sum(1 for c in self.canh if c.co_khoa) / len(self.canh)

    def phan_bo_loai_khoa(self) -> Counter[str]:
        dem: Counter[str] = Counter()
        for c in self.canh:
            for loai in c.loai_khoa:
                dem[loai] += 1
        return dem


@dataclass
class KetQuaCanh:
    """Một cạnh có nhãn ``common_source`` và việc detector có bắt được không."""

    cum: str
    url: str
    domain: str
    confidence: str
    ghi_chu: str
    bat_duoc: bool
    khoa_khop: tuple[str, ...] = ()
    thieu_van_ban: bool = False
    """True nếu không có văn bản cho URL này (không tính vào recall)."""

    @property
    def loai_khoa(self) -> tuple[str, ...]:
        """Tiền tố loại khoá đã khớp: ``vb`` (văn bản), ``so``, ``cq``."""
        return tuple(sorted({k.split(":", 1)[0] for k in self.khoa_khop}))


@dataclass
class BaoCaoRecall:
    canh: list[KetQuaCanh] = field(default_factory=list)
    cap_nghi_ngo: list[tuple[str, str, str, str]] = field(default_factory=list)
    """(cụm, url_a, url_b, nhãn_thật) — cặp detector nối nhưng nhãn khác."""
    url_thieu_van_ban: list[str] = field(default_factory=list)

    @property
    def canh_do_duoc(self) -> list[KetQuaCanh]:
        return [c for c in self.canh if not c.thieu_van_ban]

    @property
    def so_bat_duoc(self) -> int:
        return sum(1 for c in self.canh_do_duoc if c.bat_duoc)

    @property
    def recall(self) -> float | None:
        do_duoc = self.canh_do_duoc
        if not do_duoc:
            return None
        return self.so_bat_duoc / len(do_duoc)

    def phan_bo_loai_khoa(self) -> Counter[str]:
        dem: Counter[str] = Counter()
        for c in self.canh_do_duoc:
            if c.bat_duoc:
                for loai in c.loai_khoa:
                    dem[loai] += 1
        return dem


def nap_toan_van(thu_muc: Path) -> dict[str, str]:
    """Nạp toàn văn đã tải: mỗi tệp JSON là ``{"url": ..., "text": ...}``.

    Bỏ qua tệp không có ``text`` (tải lỗi) để harness báo "thiếu văn bản"
    thay vì âm thầm đo trên chuỗi rỗng và kết luận recall thấp.
    """
    van_ban: dict[str, str] = {}
    if not thu_muc.exists():
        return van_ban
    for tep in sorted(thu_muc.glob("*.json")):
        try:
            ban_ghi = json.loads(tep.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        url, text = ban_ghi.get("url"), (ban_ghi.get("text") or "").strip()
        if url and text:
            van_ban[url] = text
    return van_ban


def _tao_bang_chung(
    cum: dict,
    *,
    toan_van: dict[str, str],
    do_dai_quote: int,
) -> tuple[list[ExtractedEvidence], dict[str, Source], dict[str, str], set[str]]:
    """Dựng Source/ExtractedEvidence cho một cụm từ toàn văn đã tải.

    Trả về (bằng chứng, source theo id, url theo id bằng chứng, url thiếu văn bản).

    Bộ nhãn không ghi quote cụ thể cho từng URL, nên quote lấy ``do_dai_quote``
    ký tự đầu bài — xấp xỉ "bằng chứng nằm ở đầu bài". Đây là hạn chế đã biết
    và nó làm phép đo THẬN TRỌNG (recall đo được ≤ recall thật): nếu câu ghi
    nguồn nằm ở cuối bài, cửa sổ ngữ cảnh quanh đầu bài sẽ không chứa nó.
    """
    muc = [cum["original_url"]] + [du["url"] for du in cum["duplicates"]]

    bang_chung: list[ExtractedEvidence] = []
    sources: dict[str, Source] = {}
    url_theo_id: dict[str, str] = {}
    thieu: set[str] = set()

    for chi_so, url in enumerate(muc):
        sid, eid = f"{cum['id']}-s{chi_so}", f"{cum['id']}-e{chi_so}"
        noi_dung = toan_van.get(url, "")
        if not noi_dung:
            thieu.add(url)
            continue
        quote = noi_dung[:do_dai_quote]

        sources[sid] = Source(
            id=sid,
            url=url,
            raw_text=noi_dung,
            language=SourceLanguage.EN
            if urlparse(url).netloc.lower().startswith(("en.", "english."))
            else SourceLanguage.VI,
        )
        bang_chung.append(
            ExtractedEvidence(id=eid, source_id=sid, claim_id=cum["id"], quote=quote)
        )
        url_theo_id[eid] = url

    return bang_chung, sources, url_theo_id, thieu


def do_phu_dau_hieu(vi_du: Iterable[dict]) -> BaoCaoPhuDauHieu:
    """Rút khoá MỘT PHÍA từ ghi chú người gán nhãn. KHÔNG phải recall.

    Xem docstring module để biết vì sao phép đo hai phía trên ghi chú là vô
    nghĩa và phép đo này chỉ nói về độ phủ loại dấu hiệu.
    """
    bao_cao = BaoCaoPhuDauHieu()
    for cum in vi_du:
        for du in cum["duplicates"]:
            if du["relation_type"] != NHAN_COMMON_SOURCE:
                continue
            ghi_chu = du.get("evidence", "") or ""
            bao_cao.canh.append(
                KetQuaPhuDauHieu(
                    cum=cum["id"],
                    url=du["url"],
                    domain=urlparse(du["url"]).netloc.removeprefix("www."),
                    confidence=du.get("confidence", ""),
                    ghi_chu=ghi_chu,
                    khoa=tuple(sorted(extract_origin_keys(ghi_chu))),
                )
            )
    return bao_cao


def do_recall(
    vi_du: Iterable[dict],
    *,
    toan_van: dict[str, str],
    weight: float,
    context_window: int,
    do_dai_quote: int = 200,
) -> BaoCaoRecall:
    """Chạy ``detect_common_source`` trên toàn văn rồi đối chiếu với nhãn."""
    bao_cao = BaoCaoRecall()

    for cum in vi_du:
        nhan_theo_url = {
            du["url"]: du for du in cum["duplicates"]
        }
        co_nhan_cs = any(
            du["relation_type"] == NHAN_COMMON_SOURCE for du in cum["duplicates"]
        )
        if not co_nhan_cs:
            continue

        bang_chung, sources, url_theo_id, thieu = _tao_bang_chung(
            cum, toan_van=toan_van, do_dai_quote=do_dai_quote
        )
        bao_cao.url_thieu_van_ban.extend(sorted(thieu))

        canh = detect_common_source(
            bang_chung, sources, weight=weight, context_window=context_window
        )
        assert all(c.signal is DependencySignal.COMMON_SOURCE for c in canh)

        # Cạnh nối tới bài gốc (e0) là cạnh tương ứng với nhãn; bộ nhãn mô tả
        # quan hệ "URL này với bài gốc", không mô tả quan hệ giữa các bản sao.
        khoa_toi_goc: dict[str, tuple[str, ...]] = {}
        goc_id = f"{cum['id']}-e0"
        for c in canh:
            cap = {c.source_a, c.source_b}
            khoa = tuple(
                sorted(
                    k.strip()
                    for k in c.detail.removeprefix("khoá gốc: ").split(",")
                    if k.strip()
                )
            )
            if goc_id in cap:
                (khac,) = cap - {goc_id}
                khoa_toi_goc[khac] = khoa
            else:
                a, b = sorted(cap)
                nhan_a = nhan_theo_url.get(url_theo_id.get(a, ""), {})
                nhan_b = nhan_theo_url.get(url_theo_id.get(b, ""), {})
                if NHAN_COMMON_SOURCE not in {
                    nhan_a.get("relation_type"),
                    nhan_b.get("relation_type"),
                }:
                    bao_cao.cap_nghi_ngo.append(
                        (
                            cum["id"],
                            url_theo_id.get(a, a),
                            url_theo_id.get(b, b),
                            f'{nhan_a.get("relation_type")}/{nhan_b.get("relation_type")}',
                        )
                    )

        for du in cum["duplicates"]:
            if du["relation_type"] != NHAN_COMMON_SOURCE:
                continue
            eid = next((i for i, u in url_theo_id.items() if u == du["url"]), None)
            if eid is None:
                bao_cao.canh.append(
                    KetQuaCanh(
                        cum=cum["id"],
                        url=du["url"],
                        domain=urlparse(du["url"]).netloc.removeprefix("www."),
                        confidence=du.get("confidence", ""),
                        ghi_chu=du.get("evidence", ""),
                        bat_duoc=False,
                        thieu_van_ban=True,
                    )
                )
                continue
            khoa = khoa_toi_goc.get(eid, ())
            bao_cao.canh.append(
                KetQuaCanh(
                    cum=cum["id"],
                    url=du["url"],
                    domain=urlparse(du["url"]).netloc.removeprefix("www."),
                    confidence=du.get("confidence", ""),
                    ghi_chu=du.get("evidence", ""),
                    bat_duoc=bool(khoa),
                    khoa_khop=khoa,
                )
            )

    return bao_cao
