"""Chọn nguồn nào được ĐỌC (bóc tách bằng mô hình) trong một vòng nghiên cứu.

Vì sao cần (lần chạy thật đầu tiên, 17/10/2026): bước 2 thu 71 nguồn, 52 nguồn
có tiêu đề đúng chủ đề, nhưng bước 3 đọc nguồn theo THỨ TỰ ĐẾN và hết ngân
sách sau 8 nguồn — đúng 8 trang Microsoft mà công cụ tìm kiếm trả về đầu tiên
cho truy vấn tiếng Việt. Báo cáo ra rỗng dù trong tay có đủ nguồn tốt.

Cách chọn: điểm liên quan của một nguồn = cosine lớn nhất giữa phần đầu nguồn
(tiêu đề + đoạn mở đầu) và {câu hỏi gốc, các truy vấn con}. Dùng chính mô hình
nhúng của pipeline (BGE-M3, đa ngôn ngữ) nên không tốn lượt gọi API nào.

Hai quyết định có chủ đích:

* **Chỉ xếp hạng khi phải chọn.** Số ứng viên không vượt hạn mức đọc thì đọc
  hết, giữ nguyên thứ tự — xếp hạng lúc đó không đổi kết quả mà chỉ đổi thứ tự.
* **Nguồn được chọn vẫn đọc theo thứ tự đến.** Điểm liên quan quyết định ĐỌC
  NGUỒN NÀO, không quyết định đọc trước sau: thứ tự đọc ảnh hưởng tới việc
  nhận định nào được gộp vào nhận định nào, và giữ thứ tự đến thì cùng một tập
  nguồn luôn cho cùng một kết quả.

Nguồn không được chọn KHÔNG bị bỏ: nơi gọi giữ chúng làm ứng viên cho vòng sau.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Optional

import numpy as np

from ..models.schemas import ResearchPlan, Source

# Đủ dài để gồm tiêu đề + đoạn mở đầu, đủ ngắn để không pha loãng điểm bằng
# phần thân bài nhắc chủ đề khác.
_SO_KY_TU_DAU = 800

_ANH = re.compile(r"!\[[^\]]*\]\([^)]*\)")
_LIEN_KET = re.compile(r"\[([^\]]*)\]\([^)]*\)")
_URL = re.compile(r"https?://\S+")


def _phan_dau(source: Source) -> str:
    """Tiêu đề + đoạn đầu, bỏ ảnh/đường dẫn markdown: trang web tải về thường
    mở đầu bằng menu điều hướng toàn liên kết, nhúng nguyên thì điểm đo độ giống
    của menu chứ không phải của bài."""
    than = _ANH.sub(" ", source.raw_text or "")
    than = _LIEN_KET.sub(r"\1", than)
    than = _URL.sub(" ", than)
    than = re.sub(r"\s+", " ", than).strip()
    return f"{source.title or ''}. {than}"[:_SO_KY_TU_DAU]


@dataclass
class KetQuaChonNguon:
    doc: list[Source] = field(default_factory=list)
    """Nguồn được đọc ở vòng này, theo thứ tự đến."""
    cho: list[Source] = field(default_factory=list)
    """Nguồn chưa đọc vì hết hạn mức — ứng viên cho vòng sau, xếp theo điểm."""
    duoi_nguong: list[Source] = field(default_factory=list)
    """Nguồn bị loại vì điểm dưới ngưỡng (chỉ khi có đặt ngưỡng)."""
    diem: dict[str, float] = field(default_factory=dict)
    """source.id → điểm liên quan; rỗng khi không cần xếp hạng."""


def diem_lien_quan(
    query: str, plan: ResearchPlan, sources: list[Source], embedding_model
) -> dict[str, float]:
    if not sources:
        return {}
    neo = [query] + [sq.text for sq in plan.sub_queries]
    v_neo = np.asarray(embedding_model.encode(neo), dtype=float)
    v_nguon = np.asarray(embedding_model.encode([_phan_dau(s) for s in sources]), dtype=float)
    # Chuẩn hoá lại cho chắc: mô hình thật đã chuẩn hoá L2, mô hình giả lập
    # trong test thì không bắt buộc.
    v_neo /= np.linalg.norm(v_neo, axis=1, keepdims=True) + 1e-12
    v_nguon /= np.linalg.norm(v_nguon, axis=1, keepdims=True) + 1e-12
    diem = (v_nguon @ v_neo.T).max(axis=1)
    return {s.id: float(d) for s, d in zip(sources, diem)}


def chon_nguon_de_doc(
    query: str,
    plan: ResearchPlan,
    ung_vien: list[Source],
    embedding_model,
    *,
    han_muc: int,
    nguong: Optional[float] = None,
) -> KetQuaChonNguon:
    """Chọn tối đa ``han_muc`` nguồn liên quan nhất trong ``ung_vien``.

    ``nguong``: nguồn có điểm dưới mức này bị loại hẳn kể cả khi còn hạn mức.
    Mặc định tắt vì chưa hiệu chuẩn — điểm cosine của BGE-M3 giữa câu hỏi và
    trang lạc đề phụ thuộc ngôn ngữ và độ dài, phải chọn trên dữ liệu thật.
    """
    co_chu = [s for s in ung_vien if (s.raw_text or "").strip()]
    can_diem = nguong is not None or len(co_chu) > han_muc
    if not can_diem:
        return KetQuaChonNguon(doc=co_chu)

    diem = diem_lien_quan(query, plan, co_chu, embedding_model)
    duoi = [s for s in co_chu if nguong is not None and diem[s.id] < nguong]
    con = [s for s in co_chu if not (nguong is not None and diem[s.id] < nguong)]
    thu_tu = {s.id: i for i, s in enumerate(con)}
    xep = sorted(con, key=lambda s: (-diem[s.id], thu_tu[s.id]))
    chon = {s.id for s in xep[:han_muc]}
    return KetQuaChonNguon(
        doc=[s for s in con if s.id in chon],
        cho=[s for s in xep if s.id not in chon],
        duoi_nguong=duoi,
        diem=diem,
    )
