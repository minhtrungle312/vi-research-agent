"""Sự kiện tiến độ phát ra trong lúc pipeline chạy — phục vụ UI và log thực nghiệm.

Vì sao cần: ``DeepResearchAgent.run()`` đi hết 6 bước rồi mới trả về, và với
API thật thì việc đó mất vài phút. Không có kênh tiến độ thì phía gọi (ô chat
trên UI, hoặc script chạy hàng loạt) chỉ thấy một khoảng lặng dài và không
phân biệt được "đang chờ LLM bước 6" với "đã treo ở bước 2".

Mỗi bước phát HAI sự kiện — ``started`` rồi ``done`` — chứ không chỉ ``done``:
thông tin hữu ích nhất khi một lần chạy bị treo chính là *bước nào đã bắt đầu
mà chưa kết thúc*. Nếu chỉ phát khi xong thì đúng lúc cần biết nhất lại không
có gì để đọc.

Đặt tách khỏi ``models/schemas.py`` có chủ đích: đây là sự kiện thoáng qua của
một lần chạy, không phải phần trạng thái được ghi vào ``runs/*.json``.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Literal, Optional

TrangThaiBuoc = Literal["started", "done", "failed"]


@dataclass(frozen=True)
class StepProgress:
    """Một sự kiện tiến độ của một bước trong pipeline."""

    step: int
    """Số bước 1-6, khớp với mục 5.2-5.3 của proposal."""

    code: str
    """Mã ổn định để phía client so khớp (``planning``, ``search``...).

    Tách khỏi ``label`` vì nhãn tiếng Việt có thể sửa cho dễ đọc bất cứ lúc
    nào, còn mã thì UI dùng để chọn icon/màu nên phải giữ nguyên.
    """

    label: str
    """Nhãn tiếng Việt hiển thị cho người dùng."""

    state: TrangThaiBuoc

    stats: dict[str, int] = field(default_factory=dict)
    """Số đo sau khi bước xong (``so_nguon``, ``so_bang_chung``...).

    Rỗng ở sự kiện ``started`` — lúc đó chưa có gì để đếm.
    """

    error: Optional[str] = None
    """Chỉ có ở ``state="failed"``: loại lỗi + thông điệp, đã cắt ngắn."""

    def to_dict(self) -> dict:
        """Dạng JSON để đẩy qua SSE."""
        payload = {
            "step": self.step,
            "code": self.code,
            "label": self.label,
            "state": self.state,
            "stats": dict(self.stats),
        }
        if self.error is not None:
            payload["error"] = self.error
        return payload


ProgressCallback = Callable[[StepProgress], None]
"""Hàm nhận sự kiện tiến độ. Lỗi phát sinh trong hàm này bị bỏ qua có chủ đích
— xem ``DeepResearchAgent._emit``."""
