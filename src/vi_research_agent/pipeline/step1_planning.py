"""Bước 1 — Lập kế hoạch: phân rã câu hỏi nghiên cứu tiếng Việt.

Theo mục 5.2 proposal: "Ở bước tìm kiếm, tác tử thu thập các nguồn phù hợp
với yêu cầu nghiên cứu" — bước lập kế hoạch quyết định *những yêu cầu* đó là
gì trước khi bước 2 chạy.
"""
from __future__ import annotations

import logging

from pydantic import ValidationError

from ..llm.base import LLMClient, LLMMessage
from ..models.schemas import ResearchPlan, SubQuery

logger = logging.getLogger(__name__)

_PLANNING_SYSTEM_PROMPT = """\
Bạn là một tác tử lập kế hoạch nghiên cứu cho câu hỏi bằng tiếng Việt. Nhiệm
vụ: phân rã câu hỏi gốc thành các truy vấn tìm kiếm con cụ thể, và liệt kê
loại thông tin cần tìm (vd: số liệu thống kê, văn bản pháp luật, ý kiến
chuyên gia, tin tức thời sự).

Ưu tiên các truy vấn con:
  - Đủ cụ thể để tìm kiếm hiệu quả (không lặp lại nguyên văn câu hỏi gốc).
  - Bao phủ nhiều góc độ khác nhau của câu hỏi (không chỉ một khía cạnh).
  - Có ít nhất một truy vấn bằng tiếng Anh nếu câu hỏi có khả năng liên quan
    đến tài liệu quốc tế (đối phó với việc tài liệu khoa học phần lớn bằng
    tiếng Anh — xem Amano và cộng sự, 2023).

Trả lời bằng JSON theo đúng cấu trúc:
{
  "sub_queries": [{"text": "...", "rationale": "...", "priority": 1}, ...],
  "information_needs": ["...", "..."],
  "domain_hint": "kinh tế và chính sách" | "thời sự xã hội" | "pháp luật" | null
}
"""


def plan_research(query: str, llm: LLMClient, *, min_sub_queries: int = 4) -> ResearchPlan:
    payload = llm.complete_json(
        [LLMMessage(role="user", content=query)],
        system=_PLANNING_SYSTEM_PROMPT
        + f"\n\nSinh tối thiểu {min_sub_queries} truy vấn con.",
    )
    # Một phần tử sai lược đồ (thiếu "text", sai kiểu "priority") chỉ làm mất
    # truy vấn đó, không làm sập cả lần chạy đã tiêu tiền cho các bước sau.
    sub_queries: list[SubQuery] = []
    so_hong = 0
    for sq in payload.get("sub_queries", []):
        try:
            sub_queries.append(SubQuery(**sq))
        except (TypeError, ValidationError) as e:
            so_hong += 1
            logger.warning("Bỏ truy vấn con sai lược đồ (%s): %r", type(e).__name__, sq)
    if so_hong:
        logger.warning("Bước 1: bỏ %d/%d truy vấn con do sai lược đồ",
                       so_hong, so_hong + len(sub_queries))
    if not sub_queries:
        raise ValueError(
            "Bước 1 không thu được truy vấn con hợp lệ nào — prompt lập kế "
            "hoạch hoặc model đang trả sai cấu trúc; dừng sớm thay vì chạy "
            "bước 2 với kế hoạch rỗng."
        )
    return ResearchPlan(
        original_query=query,
        sub_queries=sub_queries,
        information_needs=payload.get("information_needs", []),
        domain_hint=payload.get("domain_hint"),
    )
