"""Factory chọn LLMClient theo cấu hình — nơi duy nhất biết về mọi provider.

Phần còn lại của pipeline chỉ phụ thuộc vào ``llm.base.LLMClient``, không bao
giờ import trực tiếp một provider cụ thể.
"""
from __future__ import annotations

from ..config import LLMModelConfig, load_config
from .base import LLMClient


def _build(cfg: LLMModelConfig) -> LLMClient:
    if cfg.provider == "anthropic":
        from .anthropic_client import AnthropicLLMClient

        return AnthropicLLMClient(
            model=cfg.model,
            temperature=cfg.temperature,
            max_tokens=cfg.max_tokens,
            thinking=cfg.thinking,
            effort=cfg.effort,
        )
    if cfg.provider == "openai":
        from .openai_client import OpenAILLMClient

        return OpenAILLMClient(model=cfg.model, temperature=cfg.temperature)
    if cfg.provider == "local":
        from .local_client import LocalLLMClient

        if not cfg.endpoint:
            raise ValueError("llm.*.endpoint bắt buộc khi provider = 'local'")
        return LocalLLMClient(
            model=cfg.model, endpoint=cfg.endpoint, temperature=cfg.temperature
        )
    if cfg.provider == "gemini":
        from .gemini_client import GeminiLLMClient

        return GeminiLLMClient(
            model=cfg.model, temperature=cfg.temperature, endpoint=cfg.endpoint
        )
    if cfg.provider == "qwen":
        from .qwen_client import QwenLLMClient

        return QwenLLMClient(
            model=cfg.model,
            temperature=cfg.temperature,
            endpoint=cfg.endpoint,
            max_tokens=cfg.max_tokens,
            thinking=cfg.thinking,
        )
    raise ValueError(f"LLM provider không hỗ trợ: {cfg.provider!r}")


def get_report_llm() -> LLMClient:
    """Model dùng cho lập kế hoạch, suy luận, viết báo cáo."""
    return _build(load_config().llm.report)


def get_scoring_llm() -> LLMClient:
    """Model chấm điểm — cố ý tách khỏi model sinh báo cáo (mục 5.5: hạn chế thiên vị)."""
    return _build(load_config().llm.scoring)


def get_local_reader_llm() -> LLMClient:
    """Model nhỏ chạy cục bộ cho tác vụ đọc/tóm tắt đơn giản."""
    return _build(load_config().llm.local_reader)


def get_extraction_llm() -> "LLMClient | None":
    """Client riêng cho bước 3, hoặc None khi bước 3 dùng chung mô hình viết."""
    cfg = load_config().llm.extraction
    return _build(cfg) if cfg is not None else None
