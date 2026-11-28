"""Đo precision/recall của từng tín hiệu phụ thuộc trên bộ nhãn thủ công.

Bổ sung cho ``recall_common_source.py`` (chỉ đo một tín hiệu, và chỉ đo
recall): module này đo **cả sáu tín hiệu** trên **cả tập dương lẫn tập âm**
của ``data/eval/cap_trung_lap_tieng_viet.json``.

Ba nguyên tắc, mỗi cái đến từ một cách hỏng đã gặp:

1. **Thiếu điều kiện thì báo "chưa đo được", không trả 0.**
   Hai tín hiệu dựa trên embedding không chạy được nếu không nạp BGE-M3.
   Trả 0 cho chúng thì bảng trông như "tín hiệu vô dụng" trong khi thực ra
   là "chưa đo". Mỗi dòng kết quả có cờ ``do_duoc`` và ``ly_do_khong_do``.

2. **Cặp thiếu văn bản bị loại khỏi MẪU SỐ, và được đếm riêng.**
   Recall tính trên các cặp thực sự đo được; số cặp bị bỏ qua luôn nằm
   trong báo cáo. Gộp chúng vào mẫu số sẽ kéo recall xuống vì lý do thu
   thập dữ liệu chứ không phải vì detector kém.

3. **Không có tập âm thì không có precision.**
   ``precision`` trả về ``None`` khi bộ nhãn chưa có ``cap_doc_lap``, chứ
   không phải 1.0. Tập âm là các cặp bài ĐỘC LẬP thật cùng chủ đề — xem
   ``scripts/tao_mau_tap_am.py`` để sinh mẫu điền.

Nguồn văn bản cho mỗi phía của một cặp, theo thứ tự ưu tiên:
    ``toan_van`` (tải bằng ``scripts/tai_toan_van.py``) → ``doan_dau_hieu``
    trong nhãn → không có gì (cặp bị loại, đếm vào ``bo_qua_thieu_van_ban``).
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Callable, Iterable, Optional, Sequence
from urllib.parse import urlparse

from pydantic import BaseModel, Field

from ..config import EvidenceMergingConfig
from ..evidence.dependency_graph import (
    detect_citation_metadata,
    detect_citation_or_quote,
    detect_common_source,
    detect_cross_lingual_equivalence,
    detect_near_duplicate_same_language,
    detect_republish_or_syndication,
)
from ..models.schemas import ExtractedEvidence, Source, SourceLanguage

TIN_HIEU_CAN_EMBEDDING = (
    "near_duplicate_same_language",
    "cross_lingual_equivalence",
)


class CapCoNhan(BaseModel):
    """Một cặp bài đã gán nhãn, đã có văn bản cho cả hai phía."""

    cum_id: str
    url_a: str
    url_b: str
    van_ban_a: str
    van_ban_b: str
    ngon_ngu_a: SourceLanguage = SourceLanguage.VI
    ngon_ngu_b: SourceLanguage = SourceLanguage.VI
    phu_thuoc: bool
    """True = tập dương (hai bài KHÔNG độc lập về bằng chứng)."""
    relation_type: str = ""


class KetQuaTinHieu(BaseModel):
    tin_hieu: str
    do_duoc: bool = True
    ly_do_khong_do: str = ""
    duong_bat_duoc: int = 0
    duong_bo_sot: int = 0
    am_bat_nham: int = 0
    am_dung: int = 0

    @property
    def recall(self) -> Optional[float]:
        mau = self.duong_bat_duoc + self.duong_bo_sot
        if not self.do_duoc or mau == 0:
            return None
        return self.duong_bat_duoc / mau

    @property
    def precision(self) -> Optional[float]:
        """``None`` khi chưa có tập âm — KHÔNG phải 1.0.

        Không có cặp độc lập thật trong bộ nhãn thì mọi cạnh detector sinh
        ra đều rơi vào tập dương, nên precision đo được luôn bằng 1 bất kể
        detector tồi đến đâu. Con số đó nói về bộ dữ liệu, không nói về
        detector.
        """
        if not self.do_duoc:
            return None
        if self.am_bat_nham + self.am_dung == 0:
            return None
        mau = self.duong_bat_duoc + self.am_bat_nham
        if mau == 0:
            return None
        return self.duong_bat_duoc / mau


class BaoCaoDoTinHieu(BaseModel):
    so_cap_duong: int
    so_cap_am: int
    bo_qua_thieu_van_ban: int
    """Cặp có nhãn nhưng không có văn bản ở ít nhất một phía."""
    ket_qua: list[KetQuaTinHieu] = Field(default_factory=list)

    @property
    def co_tap_am(self) -> bool:
        return self.so_cap_am > 0


def _domain(url: str) -> str:
    return urlparse(url).netloc.lower()


def _dung_nguon_va_bang_chung(
    cap: CapCoNhan, ma_hoa: Optional[Callable[[str], list[float]]]
) -> tuple[list[ExtractedEvidence], dict[str, Source]]:
    sa = Source(
        url=cap.url_a,
        language=cap.ngon_ngu_a,
        domain=_domain(cap.url_a),
        raw_text=cap.van_ban_a,
    )
    sb = Source(
        url=cap.url_b,
        language=cap.ngon_ngu_b,
        domain=_domain(cap.url_b),
        raw_text=cap.van_ban_b,
    )
    ea = ExtractedEvidence(
        source_id=sa.id,
        claim_id=cap.cum_id,
        quote=cap.van_ban_a,
        embedding=ma_hoa(cap.van_ban_a) if ma_hoa else None,
    )
    eb = ExtractedEvidence(
        source_id=sb.id,
        claim_id=cap.cum_id,
        quote=cap.van_ban_b,
        embedding=ma_hoa(cap.van_ban_b) if ma_hoa else None,
    )
    return [ea, eb], {sa.id: sa, sb.id: sb}


def _chay_tin_hieu(
    ten: str,
    evidence: list[ExtractedEvidence],
    sources: dict[str, Source],
    config: EvidenceMergingConfig,
) -> bool:
    if ten == "near_duplicate_same_language":
        canh = detect_near_duplicate_same_language(
            evidence, sources, config.same_language_similarity_threshold
        )
    elif ten == "republish_or_syndication":
        canh = detect_republish_or_syndication(evidence, sources)
    elif ten == "citation_or_quote":
        canh = detect_citation_or_quote(evidence, sources)
    elif ten == "citation_metadata":
        canh = detect_citation_metadata(evidence, sources)
    elif ten == "cross_lingual_equivalence":
        canh = detect_cross_lingual_equivalence(
            evidence, sources, config.cross_lingual_similarity_threshold
        )
    elif ten == "common_source":
        canh = detect_common_source(
            evidence,
            sources,
            weight=config.common_source_weight,
            context_window=config.common_source_context_window,
        )
    else:
        raise ValueError(f"tín hiệu không rõ: {ten!r}")
    return bool(canh)


def do_tin_hieu(
    cap_co_nhan: Sequence[CapCoNhan],
    *,
    config: Optional[EvidenceMergingConfig] = None,
    ma_hoa: Optional[Callable[[str], list[float]]] = None,
    bo_qua_thieu_van_ban: int = 0,
    tin_hieu: Sequence[str] = (
        "near_duplicate_same_language",
        "republish_or_syndication",
        "citation_or_quote",
        "citation_metadata",
        "cross_lingual_equivalence",
        "common_source",
    ),
) -> BaoCaoDoTinHieu:
    """Chạy từng tín hiệu trên từng cặp và đếm bắt đúng/bắt nhầm/bỏ sót.

    ``ma_hoa`` là hàm sinh embedding cho một đoạn văn bản (ví dụ
    ``EmbeddingModel().encode``). Không truyền thì hai tín hiệu dựa trên
    embedding được đánh dấu ``do_duoc=False`` thay vì tính ra số 0.
    """
    config = config or EvidenceMergingConfig()
    ket_qua = {
        t: KetQuaTinHieu(
            tin_hieu=t,
            do_duoc=not (t in TIN_HIEU_CAN_EMBEDDING and ma_hoa is None),
            ly_do_khong_do=(
                "chưa nạp mô hình nhúng (truyền tham số ma_hoa để đo)"
                if t in TIN_HIEU_CAN_EMBEDDING and ma_hoa is None
                else ""
            ),
        )
        for t in tin_hieu
    }

    so_duong = so_am = 0
    for cap in cap_co_nhan:
        so_duong += int(cap.phu_thuoc)
        so_am += int(not cap.phu_thuoc)
        evidence, sources = _dung_nguon_va_bang_chung(cap, ma_hoa)
        for t in tin_hieu:
            dong = ket_qua[t]
            if not dong.do_duoc:
                continue
            bat = _chay_tin_hieu(t, evidence, sources, config)
            if cap.phu_thuoc:
                if bat:
                    dong.duong_bat_duoc += 1
                else:
                    dong.duong_bo_sot += 1
            else:
                if bat:
                    dong.am_bat_nham += 1
                else:
                    dong.am_dung += 1

    return BaoCaoDoTinHieu(
        so_cap_duong=so_duong,
        so_cap_am=so_am,
        bo_qua_thieu_van_ban=bo_qua_thieu_van_ban,
        ket_qua=list(ket_qua.values()),
    )


def nap_cap_co_nhan(
    duong_dan_nhan: Path,
    thu_muc_toan_van: Optional[Path] = None,
) -> tuple[list[CapCoNhan], int]:
    """Đọc bộ nhãn thành danh sách cặp đo được.

    Trả về ``(danh sách cặp, số cặp bị bỏ vì thiếu văn bản)``. Văn bản lấy
    từ ``thu_muc_toan_van`` nếu có, nếu không thì từ trường ``doan_dau_hieu``
    của nhãn (xem ``data/eval/ghi_chu_phuong_phap.md``). Cặp thiếu văn bản ở
    một phía bị loại — và được ĐẾM, không im lặng.
    """
    du_lieu = json.loads(Path(duong_dan_nhan).read_text(encoding="utf-8"))
    toan_van: dict[str, str] = {}
    if thu_muc_toan_van is not None:
        from .recall_common_source import nap_toan_van

        toan_van = nap_toan_van(Path(thu_muc_toan_van))

    def _van_ban(url: str, doan: Optional[str]) -> Optional[str]:
        return toan_van.get(url) or (doan or None)

    cap: list[CapCoNhan] = []
    thieu = 0

    for cum in du_lieu.get("examples", []):
        goc_url = cum["original_url"]
        goc_text = _van_ban(goc_url, cum.get("doan_dau_hieu_goc"))
        for ban_sao in cum.get("duplicates", []):
            text_b = _van_ban(ban_sao["url"], ban_sao.get("doan_dau_hieu"))
            if not goc_text or not text_b:
                thieu += 1
                continue
            cap.append(
                CapCoNhan(
                    cum_id=cum["id"],
                    url_a=goc_url,
                    url_b=ban_sao["url"],
                    van_ban_a=goc_text,
                    van_ban_b=text_b,
                    ngon_ngu_a=SourceLanguage(cum.get("ngon_ngu_goc", "vi")),
                    ngon_ngu_b=SourceLanguage(ban_sao.get("ngon_ngu", "vi")),
                    phu_thuoc=True,
                    relation_type=ban_sao.get("relation_type", ""),
                )
            )

    for am in du_lieu.get("cap_doc_lap", []):
        ta = _van_ban(am["url_a"], am.get("doan_a"))
        tb = _van_ban(am["url_b"], am.get("doan_b"))
        if not ta or not tb:
            thieu += 1
            continue
        cap.append(
            CapCoNhan(
                cum_id=am.get("id", "AM"),
                url_a=am["url_a"],
                url_b=am["url_b"],
                van_ban_a=ta,
                van_ban_b=tb,
                ngon_ngu_a=SourceLanguage(am.get("ngon_ngu_a", "vi")),
                ngon_ngu_b=SourceLanguage(am.get("ngon_ngu_b", "vi")),
                phu_thuoc=False,
                relation_type="doc_lap",
            )
        )

    return cap, thieu


def bang_ket_qua(bao_cao: BaoCaoDoTinHieu) -> list[str]:
    """Bảng chữ để in ra màn hình (không phải CSV)."""
    dong = [
        f"{'tín hiệu':<32}{'recall':>9}{'precision':>11}{'TP':>5}{'FN':>5}{'FP':>5}",
        "-" * 67,
    ]
    for r in bao_cao.ket_qua:
        if not r.do_duoc:
            dong.append(f"{r.tin_hieu:<32}{'chưa đo được — ' + r.ly_do_khong_do:>9}")
            continue
        rc = "—" if r.recall is None else f"{r.recall:.3f}"
        pr = "—" if r.precision is None else f"{r.precision:.3f}"
        dong.append(
            f"{r.tin_hieu:<32}{rc:>9}{pr:>11}"
            f"{r.duong_bat_duoc:>5}{r.duong_bo_sot:>5}{r.am_bat_nham:>5}"
        )
    if not bao_cao.co_tap_am:
        dong.append(
            "\nprecision = — vì bộ nhãn chưa có tập âm (cap_doc_lap). "
            "Chạy scripts/tao_mau_tap_am.py để sinh mẫu điền."
        )
    if bao_cao.bo_qua_thieu_van_ban:
        dong.append(
            f"Bỏ qua {bao_cao.bo_qua_thieu_van_ban} cặp vì thiếu văn bản ở "
            "ít nhất một phía (không tính vào mẫu số)."
        )
    return dong
