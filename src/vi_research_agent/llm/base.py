"""Interface LLM chung — mọi provider (Anthropic/OpenAI/local) cài đặt lớp này.

Tách interface khỏi cài đặt cụ thể để (a) đổi provider chỉ qua cấu hình, và
(b) tách model sinh báo cáo khỏi model chấm điểm như proposal yêu cầu (mục 5.5).
"""
from __future__ import annotations

import abc
import time
from contextvars import ContextVar
from typing import Any, Callable, Optional

from pydantic import BaseModel

from ._json_utils import extract_json


class LLMMessage(BaseModel):
    role: str  # "system" | "user" | "assistant"
    content: str


class PhanHoiRong(ValueError):
    """Mô hình trả về 0 ký tự chữ.

    Kế thừa ``ValueError`` có chủ đích: bước 3 và lớp báo cáo theo mục coi ``ValueError`` là
    "nguồn này JSON hỏng — bỏ qua và đếm", đúng cách xử lý cho một nguồn đơn
    lẻ. Ở bước 6 thì lỗi nổi lên với thông điệp này thay vì ``JSONDecodeError``.
    """


class PhanHoiBiCat(ValueError):
    """Mô hình viết tới trần ``max_tokens`` và bị cắt giữa chừng.

    Gặp thật 17/10/2026: báo cáo một lượt cho 127 nhận định viết được 119
    rồi đứt ở trần 32000 token; nơi gọi chỉ thấy ``JSONDecodeError`` ở ký tự 0.
    Không tự thử lại với trần cao hơn: phần đã sinh đắt (vd 32k token ra), và
    nội dung quá dài thường là vấn đề thiết kế lượt gọi, không phải trần.
    """


class LLMClient(abc.ABC):
    """Interface tối giản: đủ cho lập kế hoạch, tổng hợp, chấm điểm.

    Cố tình không lộ chi tiết riêng của từng SDK (Anthropic dùng `system` tách
    riêng, OpenAI gộp vào messages, v.v.) — cài đặt cụ thể tự xử lý khác biệt
    này bên trong ``complete``.

    ``complete_json`` được cài đặt **một lần ở đây** thay vì lặp lại trong
    từng provider: cả ba provider đều làm đúng một việc — thêm chỉ dẫn "chỉ
    trả JSON" vào system prompt, gọi ``complete``, rồi parse khoan dung. Đặt
    ở lớp cha còn để nhật ký ghi được ``parsed_ok``: chuỗi thô chỉ tồn tại
    bên trong ``complete``, nên bọc từ bên ngoài sẽ mất đúng thứ cần nhất —
    phản hồi thô của những lượt JSON hỏng.
    """

    _CHI_DAN_JSON = (
        "\n\nTrả lời DUY NHẤT bằng một khối JSON hợp lệ, không thêm lời dẫn."
    )

    def __init__(self, model: str, temperature: float = 0.2) -> None:
        self.model = model
        self.temperature = temperature
        self._nhat_ky: Any = None
        self._vai_tro = ""
        self._provider = ""
        self._run_id = ""

    # --- nhật ký (tuỳ chọn; không gắn thì mọi thứ dưới đây là no-op) ---

    def gan_nhat_ky(
        self,
        nhat_ky: Any,
        *,
        vai_tro: str,
        run_id: str = "",
        provider: str = "",
    ) -> "LLMClient":
        """Bật ghi nhật ký từng lượt gọi. Trả về chính client để nối chuỗi.

        Là lựa chọn của **nơi gọi** (``cli.py``, API job), không phải hành vi
        ngầm định — cùng nguyên tắc với ``run_logger.save_run``: pipeline
        thuần logic, ghi đĩa do nơi gọi quyết định.
        """
        self._nhat_ky = nhat_ky
        self._vai_tro = vai_tro
        self._run_id = run_id
        self._provider = provider
        return self

    def _ghi_luot_goi(
        self,
        goi: "Callable[[], tuple[str, dict[str, Any]]]",
        *,
        messages: list[LLMMessage],
        system: Optional[str],
        max_tokens: int,
    ) -> str:
        """Chạy lượt gọi thật và ghi lại. Cài đặt provider bọc API call vào ``goi``.

        ``goi`` trả về ``(text, usage)``. Lỗi được ghi rồi ném tiếp — lượt gọi
        hỏng là dữ liệu, không phải thứ để nuốt.
        """
        from .nhat_ky import boi_canh_hien_tai  # nội bộ, tránh vòng import

        if self._nhat_ky is None:
            return goi()[0]

        bat_dau = time.perf_counter()
        ban_ghi: dict[str, Any] = {
            "id": self._nhat_ky.id_moi(self._run_id or "run"),
            "vai_tro": self._vai_tro,
            "provider": self._provider,
            "model": self.model,
            "temperature": self.temperature,
            "system_prompt": system,
            "messages": [m.model_dump() for m in messages],
            "max_tokens": max_tokens,
            **boi_canh_hien_tai(),
        }
        try:
            text, usage = goi()
        except Exception as exc:
            ban_ghi["error"] = f"{type(exc).__name__}: {exc}"[:2000]
            ban_ghi["latency_ms"] = int((time.perf_counter() - bat_dau) * 1000)
            self._nhat_ky.ghi(ban_ghi)
            raise
        ban_ghi["latency_ms"] = int((time.perf_counter() - bat_dau) * 1000)
        ban_ghi["response_raw"] = text
        ban_ghi.update(usage)

        cho = _CHO_JSON.get()
        if cho is None:
            self._nhat_ky.ghi(ban_ghi)
        else:
            # Đang trong complete_json: hoãn ghi để điền parsed_ok. JSONL là
            # append-only nên không sửa được dòng đã ghi.
            #
            # Một complete_json có thể gồm NHIỀU lượt gọi (client thử lại khi
            # phản hồi rỗng). Chỉ lượt cuối được parse; lượt trước phải ghi
            # ngay, không thì bị ghi đè — và lượt rỗng bị mất chính là bằng
            # chứng cần nhất khi soi lỗi.
            truoc = cho.get("ban_ghi")
            if truoc is not None:
                truoc["parsed_ok"] = False
                cho["nhat_ky"].ghi(truoc)
            cho["ban_ghi"] = ban_ghi
            cho["nhat_ky"] = self._nhat_ky
        return text

    @abc.abstractmethod
    def complete(
        self,
        messages: list[LLMMessage],
        *,
        system: Optional[str] = None,
        max_tokens: int = 4096,
    ) -> str:
        """Trả về văn bản hoàn chỉnh từ model."""
        raise NotImplementedError

    def complete_json(
        self,
        messages: list[LLMMessage],
        *,
        system: Optional[str] = None,
        max_tokens: Optional[int] = None,
    ) -> dict[str, Any]:
        """Trả về JSON đã parse — dùng cho các bước cần output có cấu trúc
        (kế hoạch, đánh giá bằng chứng, chấm điểm).

        ``max_tokens=None`` nghĩa là dùng mặc định của provider (mỗi provider
        một giá trị khác nhau), không phải "không giới hạn".
        """
        kwargs: dict[str, Any] = {} if max_tokens is None else {"max_tokens": max_tokens}
        cho: dict[str, Any] = {}
        token = _CHO_JSON.set(cho)
        try:
            try:
                text = self.complete(
                    messages, system=(system or "") + self._CHI_DAN_JSON, **kwargs
                )
            except Exception:
                # Client tự ném sau khi đã có lượt gọi thành công nhưng vô dụng
                # (vd PhanHoiRong): lượt đó vẫn phải xuống nhật ký.
                _ket_thuc_json(cho, False)
                raise
            try:
                data = extract_json(text)
            except Exception:
                _ket_thuc_json(cho, False)
                raise
            _ket_thuc_json(cho, True)
            return data
        finally:
            _CHO_JSON.reset(token)


_CHO_JSON: ContextVar[Optional[dict[str, Any]]] = ContextVar("cho_json", default=None)


def _ket_thuc_json(cho: dict[str, Any], parsed_ok: bool) -> None:
    ban_ghi = cho.get("ban_ghi")
    if ban_ghi is None:
        return
    ban_ghi["parsed_ok"] = parsed_ok
    cho["nhat_ky"].ghi(ban_ghi)
    cho.clear()
