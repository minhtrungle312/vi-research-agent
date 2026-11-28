"""Nhận diện lỗi HẾT HẠN MỨC / HẾT TIỀN của mọi provider (Claude, Qwen, Gemini, Tavily).

Vì sao cần (đợt ghi50, 08/11/2026): Gemini gói miễn phí giới hạn 20 request/ngày.
Bước phát hiện bất đồng là bước phụ nên lỗi của nó bị bắt lại để lần chạy không
vỡ — đúng ý, nhưng hệ quả là đợt chạy hàng loạt cứ thế chạy tiếp và 18/35 câu
mất phần bất đồng mà không ai hay. Quy tắc mới:

* lỗi hết hạn mức ở bước CHÍNH (lập kế hoạch, viết lại truy vấn, bóc tách, viết
  báo cáo, tìm kiếm) → ném ra, lần chạy dừng (phần đã làm lưu ở runs/do_dang/);
* lỗi hết hạn mức ở bước PHỤ (phát hiện bất đồng) → lần chạy vẫn hoàn tất để
  không bỏ phí phần đã trả tiền, nhưng ghi ``PipelineState.het_han_muc``;
* script chạy hàng loạt thấy một trong hai trường hợp trên → DỪNG CẢ ĐỢT.

Lỗi rate-limit THEO PHÚT không thuộc loại này: ``with_retry`` đã chờ đúng thời
gian server yêu cầu (≤ 2 phút) rồi thử lại; chỉ khi vẫn hỏng sau đó (hoặc server
đòi chờ quá lâu — dấu hiệu hạn mức theo ngày) thì lỗi mới tới được đây.
"""
from __future__ import annotations

from typing import Union

# So khớp KHÔNG phân biệt hoa thường. Mỗi mẫu ghi nguồn gốc để biết vì sao có nó.
MAU_HET_HAN_MUC: tuple[str, ...] = (
    # Gemini: "You exceeded your current quota" / "Quota exceeded for metric …
    # requests per day" / status RESOURCE_EXHAUSTED (gặp thật 08/11/2026).
    "exceeded your current quota",
    "quota exceeded",
    "resource_exhausted",
    # Anthropic: "Your credit balance is too low to access the Anthropic API".
    "credit balance is too low",
    "credit_balance",
    # OpenAI-compatible: insufficient_quota, credit_balance_exhausted.
    "insufficient_quota",
    "balance_exhausted",
    # DashScope / Qwen (Model Studio, Token Plan): nợ cước, chưa mua, hết hạn mức.
    "arrearage",
    "unpurchased",
    "allocationquota",
    "free allocated quota",
    "quota has been exhausted",
    # Tavily: hết credit của gói.
    "usagelimitexceeded",
    "usage limit",
    "exceeds your plan",
)


class HetHanMucError(RuntimeError):
    """Bọc lỗi hết hạn mức để nơi gọi phía trên nhận ra không cần đoán chuỗi."""

    def __init__(self, noi_xay_ra: str, goc: BaseException):
        self.noi_xay_ra = noi_xay_ra
        self.goc = goc
        super().__init__(f"Hết hạn mức ở {noi_xay_ra}: {type(goc).__name__}: {str(goc)[:400]}")


def la_loi_het_han_muc(loi: Union[BaseException, str, None]) -> bool:
    if loi is None:
        return False
    if isinstance(loi, HetHanMucError):
        return True
    chu = (loi if isinstance(loi, str) else f"{type(loi).__name__}: {loi}").lower()
    return any(m in chu for m in MAU_HET_HAN_MUC)
