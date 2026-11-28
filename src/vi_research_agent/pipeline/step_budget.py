"""Trần trên tổng số bước tốn chi phí trong một lần chạy (Bảng 1: 'Luồng
công việc động nhưng có kiểm soát' — "chặn vòng lặp làm tăng chi phí").

``StepBudget`` đếm mọi thao tác gọi API tốn tiền/thời gian — mỗi truy vấn
tìm kiếm phát ra (bước 2) và mỗi tài liệu đưa qua LLM để bóc tách (bước 3) —
chứ không chỉ đếm 6 "bước" vĩ mô của pipeline (số đó luôn cố định = 6, không
có ý nghĩa làm trần chặn chi phí).
"""
from __future__ import annotations


class WorkflowLimitExceeded(RuntimeError):
    """Raise khi một thao tác sẽ làm vượt trần ``StepBudget.max_steps``.

    Đây là tín hiệu ĐIỀU KHIỂN LUỒNG bình thường (không phải lỗi hệ thống) —
    nơi gọi (``pipeline/orchestrator.py``) bắt exception này để dừng thu thập
    thêm và đi tiếp với dữ liệu đã có, thay vì để pipeline crash.
    """


class StepBudget:
    def __init__(self, max_steps: int) -> None:
        self.max_steps = max_steps
        self.used = 0

    def consume(self, n: int = 1) -> None:
        """Ghi nhận đã dùng thêm ``n`` bước; raise nếu vượt trần.

        Kiểm tra SAU khi cộng dồn (không phải trước khi thực hiện thao tác)
        vì nơi gọi luôn đã thực hiện xong thao tác (đã tốn chi phí) trước khi
        có thể biết kết quả — mục đích của budget là NGĂN THAO TÁC TIẾP THEO,
        không phải hoàn tác thao tác vừa tốn tiền.
        """
        self.used += n
        if self.used > self.max_steps:
            raise WorkflowLimitExceeded(
                f"Vượt quá trần số bước cho phép ({self.max_steps}); "
                f"đã dùng {self.used}."
            )

    @property
    def remaining(self) -> int:
        return max(0, self.max_steps - self.used)

    @property
    def exhausted(self) -> bool:
        return self.used >= self.max_steps
