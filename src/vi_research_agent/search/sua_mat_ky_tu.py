"""Phát hiện và tải lại nguồn tiếng Việt bị MẤT chữ â/Â.

Gặp thật 17/10/2026: 28/46 nguồn tiếng Việt lấy qua API tìm kiếm có
``raw_content`` mất sạch ký tự ``â``/``Â`` (U+00E2/U+00C2) — "Liên minh chu u
(EU)", "dù sản xuất ở đu" — trong khi mọi chữ có dấu khác (ấ, ê, ô, ă, đ…) còn
nguyên. Mã của agent chuyển ``raw_content`` nguyên vẹn và snapshot ghi lúc
nhận về đã lỗi sẵn, nên lỗi nằm phía trên luồng (nhiều khả năng ở bước trích
văn bản của dịch vụ tìm kiếm).

Ký tự bị XOÁ chứ không bị thay, nên không sửa tại chỗ được ("chu u" có thể là
"châu Âu" hay "chu u"): cách duy nhất là tải lại trang bằng bộ tải trực tiếp.
Hệ quả nếu không tải lại: trích dẫn nguyên văn in trong báo cáo mang lỗi chính
tả, và cặp trùng lặp giữa một bản lỗi với một bản đúng có độ giống thấp hơn
thực tế.

Dấu hiệu nhận biết: văn bản tiếng Việt đủ dài, có nhiều chữ thuộc họ â có dấu
thanh (ấ ầ ẩ ẫ ậ) nhưng KHÔNG có một chữ â/Â nào. Tiếng Việt tự nhiên gần
như không thể như vậy: "dân", "nhân", "cân", "tâm", "châu" đều cần â.
"""
from __future__ import annotations

import logging
import re
from dataclasses import dataclass, field
from typing import Optional

from ..models.schemas import Source
from .base import SearchProvider

logger = logging.getLogger(__name__)

_HO_A_MU_CO_DAU = "ấầẩẫậẤẦẨẪẬ"
DO_DAI_TOI_THIEU = 1500
SO_CHU_HO_A_MU_TOI_THIEU = 5


def mat_chu_a_mu(text: Optional[str]) -> bool:
    """Văn bản có dấu hiệu bị xoá chữ â/Â."""
    if not text or len(text) < DO_DAI_TOI_THIEU:
        return False
    if "â" in text or "Â" in text:
        return False
    return sum(text.count(c) for c in _HO_A_MU_CO_DAU) >= SO_CHU_HO_A_MU_TOI_THIEU


DO_PHU_TOI_THIEU = 0.6
SO_CUM_TOI_THIEU = 50


def _cum_6_tu(text: str) -> set[tuple[str, ...]]:
    w = re.findall(r"\w+", text.lower())
    return {tuple(w[i : i + 6]) for i in range(len(w) - 5)}


def cung_bai(cu: str, moi: str) -> bool:
    """Bản tải lại ``moi`` có phải cùng bài với bản lỗi ``cu`` không.

    KHÔNG so độ dài. Bản đầu tiên của hàm này đòi bản mới ≥ một nửa bản cũ và
    loại oan 7/11 lượt tải lại ĐÚNG chính tả ở lần chạy 17/10/2026: văn bản API
    tìm kiếm trả về gồm cả menu, sidebar, tin liên quan nên dài gấp 3–6 lần
    phần thân bài mà bộ tải trực tiếp lấy được (moit.gov.vn: 22.057 so với
    6.926 ký tự).

    Thay vào đó đo ĐỘ PHỦ: bỏ â/Â khỏi bản mới (để hai bản cùng "lỗi" như
    nhau), rồi tính tỷ lệ cụm 6 từ liên tiếp của bản mới có mặt trong bản cũ.
    Đo trên 11 cặp thật: cùng bài 0,84–1,00; khác bài trung bình 0,03. Cặp
    khác URL cao nhất (0,93) là hai báo đăng lại cùng một bài — đúng là cùng bài.
    """
    m = _cum_6_tu(moi.replace("â", "").replace("Â", ""))
    if len(m) < SO_CUM_TOI_THIEU:
        return False
    return len(m & _cum_6_tu(cu)) / len(m) >= DO_PHU_TOI_THIEU


@dataclass
class KetQuaTaiLai:
    phat_hien: list[str] = field(default_factory=list)
    """URL nguồn có dấu hiệu mất chữ â."""
    da_sua: list[str] = field(default_factory=list)
    """URL đã thay bằng bản tải trực tiếp không lỗi."""


def tai_lai_nguon_mat_ky_tu(
    sources: list[Source],
    fetcher: Optional[SearchProvider],
    *,
    toi_da: int,
) -> KetQuaTaiLai:
    """Tải lại TẠI CHỖ các nguồn bị mất chữ â (sửa ``raw_text``, giữ ``id``).

    Sửa tại chỗ, không thêm nguồn mới: thêm mới thì một trang thành hai nguồn
    và EEC đếm chúng thành hai quan sát độc lập — cùng lý do với việc nâng
    toàn văn PDF ở bước 2.

    Chỉ thay khi bản tải lại (a) không còn dấu hiệu lỗi và (b) là CÙNG MỘT BÀI
    với bản cũ (``cung_bai``). Không tải được (robots.txt chặn, lỗi mạng) hoặc
    tải về trang khác (chặn bot, trang đăng nhập) thì giữ nguyên bản cũ.
    """
    kq = KetQuaTaiLai()
    so_luot = 0
    for s in sources:
        if not mat_chu_a_mu(s.raw_text):
            continue
        kq.phat_hien.append(s.url)
        # Trần đếm LƯỢT TẢI, không đếm lượt thành công: đếm thành công thì khi
        # các trang đều chặn bot, vòng này tải hết mọi nguồn — không giới hạn
        # thời gian.
        if fetcher is None or so_luot >= toi_da or not s.url:
            continue
        so_luot += 1
        try:
            moi = fetcher.search(s.url)
        except Exception as exc:  # noqa: BLE001 — một trang hỏng không được dừng lần chạy
            logger.warning("Tải lại %s thất bại: %s", s.url, exc)
            continue
        van_ban = (moi[0].raw_text or "").strip() if moi else ""
        if not van_ban or mat_chu_a_mu(van_ban) or not cung_bai(s.raw_text, van_ban):
            continue
        s.raw_text = van_ban
        s.retrieved_via = f"{s.retrieved_via}+tai_lai_mat_ky_tu"
        kq.da_sua.append(s.url)
    if kq.phat_hien:
        logger.warning(
            "%d nguồn mất chữ â/Â, đã tải lại được %d.", len(kq.phat_hien), len(kq.da_sua)
        )
    return kq
