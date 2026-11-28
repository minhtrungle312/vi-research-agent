"""Lớp lưu trữ lâu dài: MySQL/MariaDB, nạp lại được từ ``runs/*.json``.

Pipeline KHÔNG phụ thuộc gói này — nó vẫn chạy và vẫn test được khi không
có CSDL. Đường dữ liệu một chiều: tệp log → ``importer`` → CSDL.
"""
from .env import doc_env
from .importer import nap_llm_jsonl, nap_payload, nap_tep, xoa_run
from .models import ALL_TABLES, Base
from .session import (
    database_url,
    kiem_tra_may_chu,
    make_engine,
    session_scope,
    tao_bang,
)

__all__ = [
    "ALL_TABLES",
    "Base",
    "database_url",
    "kiem_tra_may_chu",
    "make_engine",
    "nap_llm_jsonl",
    "nap_payload",
    "doc_env",
    "nap_tep",
    "session_scope",
    "tao_bang",
    "xoa_run",
]
