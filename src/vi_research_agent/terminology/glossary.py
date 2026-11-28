"""Quản lý thuật ngữ Việt-Anh cho báo cáo song ngữ.

Mục 4.3/6 proposal xem đây là "cơ chế hỗ trợ cho chất lượng đầu ra, không
phải một bài toán nghiên cứu độc lập": mục tiêu chỉ là giữ thuật ngữ nhất
quán giữa hai phiên bản báo cáo, không xây/huấn luyện mô hình dịch riêng
(mục 8.3 — để dành cho hướng phát triển sau đề án).

Cách dùng: nạp bảng thuật ngữ, chèn vào system prompt của bước 6 (tổng hợp
báo cáo) để LLM dùng nhất quán, và tra cứu ngược khi kiểm tra chất lượng.
"""
from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path
from typing import Optional


TEP_LINH_VUC = "thuat_ngu_linh_vuc.json"
"""Bảng thuật ngữ theo lĩnh vực, đặt cạnh bảng lõi (xem tệp đó, khoá ``meta``)."""

TOI_DA_THUAT_NGU_LINH_VUC = 60
"""Trần số thuật ngữ lĩnh vực chèn vào MỘT prompt — giữ chi phí token có hạn."""


class Glossary(dict):
    """dict con: {thuật_ngữ_tiếng_việt: thuật_ngữ_tiếng_anh} — bảng LÕI.

    Bảng lõi (thuật ngữ phương pháp, vài chục mục) luôn được chèn vào prompt.
    Bảng lĩnh vực (``linh_vuc``, ~1.000 mục từ 07/11/2026) KHÔNG nằm trong
    dict: chèn cả nghìn dòng vào mọi lượt gọi mô hình là tốn token vô ích. Thay
    vào đó ``as_prompt_block(ngu_canh)`` chỉ chèn những thuật ngữ lĩnh vực có
    xuất hiện trong chính ngữ cảnh của lượt gọi đó.
    """

    def __init__(self, *args, linh_vuc: Optional[list[dict]] = None, khop: str = "cu", **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.linh_vuc: list[dict] = list(linh_vuc or [])
        # "cu": mọi mục khớp độc lập (trước 14/11/2026). "v2": bỏ mục nằm trọn
        # trong một mục dài hơn cũng khớp ("trường quốc tế" trong "thị trường
        # quốc tế", "đổi mới" trong "đổi mới sáng tạo"); "Điều/Điểm/Khoản" chỉ
        # khớp khi là tham chiếu điều khoản ("Điều 5", "điểm a", "khoản 2").
        if khop not in ("cu", "v2"):
            raise ValueError(f"khop = {khop!r} (có: cu, v2)")
        self.khop = khop
        self._mau: Optional[list[tuple[re.Pattern, dict]]] = None

    def _mau_linh_vuc(self) -> list[tuple[re.Pattern, dict]]:
        if self._mau is None:
            dung = [m for m in self.linh_vuc if m.get("dung_trong_prompt") and m.get("vi") and m.get("en")]
            # Cụm dài trước: "trường trung học phổ thông" thắng "trung học".
            dung.sort(key=lambda m: -len(m["vi"]))
            self._mau = [((_mau_dieu_khoan(m["vi"]) if self.khop == "v2" else None) or _mau_tu(m["vi"]), m) for m in dung]
        return self._mau

    def thuat_ngu_linh_vuc_trong(self, van_ban: str, toi_da: int = TOI_DA_THUAT_NGU_LINH_VUC) -> list[dict]:
        """Thuật ngữ lĩnh vực (được phép vào prompt) xuất hiện trong văn bản."""
        if not van_ban or not self.linh_vuc:
            return []
        t = unicodedata.normalize("NFC", van_ban)
        ra = []
        if self.khop == "v2":
            # mẫu đã xếp cụm dài trước: một lần khớp chỉ được tính nếu không nằm
            # trọn trong vùng của cụm dài hơn đã nhận.
            da_phu: list[tuple[int, int]] = []
            for mau, m in self._mau_linh_vuc():
                vung = [(x.start(), x.end()) for x in mau.finditer(t)]
                tu_do = [v for v in vung if not any(a <= v[0] and v[1] <= b for a, b in da_phu)]
                if tu_do:
                    ra.append(m)
                    da_phu += tu_do
                    if len(ra) >= toi_da:
                        break
            return ra
        for mau, m in self._mau_linh_vuc():
            if mau.search(t):
                ra.append(m)
                if len(ra) >= toi_da:
                    break
        return ra

    def as_prompt_block(self, ngu_canh: Optional[str] = None) -> str:
        """Định dạng bảng thuật ngữ để chèn vào prompt của LLM.

        ``ngu_canh``: văn bản mà lượt gọi này sẽ đọc (bằng chứng của mục). Có
        thì thêm các thuật ngữ lĩnh vực xuất hiện trong đó; không có thì chỉ
        bảng lõi — giữ nguyên hành vi trước 07/11/2026.
        """
        dong = [f"- {vi} = {en}" for vi, en in sorted(self.items())]
        if ngu_canh:
            lv = sorted(self.thuat_ngu_linh_vuc_trong(ngu_canh), key=lambda m: m["vi"])
            dong += [f"- {m['vi']} = {m['en']}" for m in lv if m["vi"] not in self]
        if not dong:
            return ""
        return "Bảng thuật ngữ cần dùng nhất quán (Việt = Anh):\n" + "\n".join(dong)

    def terms_present_in(self, text: str) -> list[str]:
        """Danh sách thuật ngữ (tiếng Việt) xuất hiện trong văn bản — dùng để
        điền ``BilingualReport.glossary_terms_used``. Gồm cả thuật ngữ lĩnh vực:
        đây là danh mục chốt trước thực nghiệm để đo tỷ lệ nhất quán (§5.7)."""
        lowered = text.lower()
        ra = [term for term in self if term.lower() in lowered]
        ra += [m["vi"] for m in self.thuat_ngu_linh_vuc_trong(text, toi_da=10**6) if m["vi"] not in self]
        return ra


_DIEU_KHOAN = {"điều": r"\s+\d", "khoản": r"\s+\d", "điểm": r"\s+[a-zđ](?![^\W\d_])"}


def _mau_dieu_khoan(vi: str) -> Optional[re.Pattern]:
    """Khớp v2 cho Điều/Khoản/Điểm: chỉ khi theo sau là số hiệu."""
    duoi = _DIEU_KHOAN.get(unicodedata.normalize("NFC", vi.strip()).lower())
    if duoi is None:
        return None
    return re.compile(r"(?<![^\W\d_])" + re.escape(unicodedata.normalize("NFC", vi.strip())) + r"(?=" + duoi + r")", re.IGNORECASE)


def _mau_tu(vi: str) -> re.Pattern:
    """Khớp nguyên cụm, không khớp giữa chừng một âm tiết, không phân biệt hoa thường."""
    tu = re.escape(unicodedata.normalize("NFC", vi.strip())).replace(r"\ ", r"\s+")
    return re.compile(r"(?<![^\W\d_])" + tu + r"(?![^\W\d_])", re.IGNORECASE)


def load_glossary(path: str | Path, linh_vuc_path: str | Path | None = "auto", khop: str = "cu") -> Glossary:
    """Nạp bảng lõi; ``linh_vuc_path='auto'`` nạp thêm ``thuat_ngu_linh_vuc.json``
    nằm cùng thư mục (nếu có). ``None`` = chỉ bảng lõi."""
    p = Path(path)
    lv: list[dict] = []
    lp = (p.parent / TEP_LINH_VUC) if linh_vuc_path == "auto" else (Path(linh_vuc_path) if linh_vuc_path else None)
    if lp is not None and lp.exists():
        with open(lp, "r", encoding="utf-8") as f:
            lv = json.load(f).get("muc", [])
    if not p.exists():
        return Glossary(linh_vuc=lv, khop=khop)
    with open(p, "r", encoding="utf-8") as f:
        data = json.load(f)
    return Glossary(data, linh_vuc=lv, khop=khop)


def thuat_ngu_da_dung(report, glossary: Optional["Glossary"]) -> list[str]:
    """Thuật ngữ (tiếng Việt) xuất hiện trong phần tiếng Việt của báo cáo:
    tóm tắt + mọi câu. Dùng chung cho cả hai chế độ soạn báo cáo."""
    if not glossary or report is None:
        return []
    van = "\n".join([report.summary_vi or ""] + [s.text_vi or "" for s in report.statements])
    return list(dict.fromkeys(glossary.terms_present_in(van)))
