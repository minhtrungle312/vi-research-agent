"""Lớp báo cáo: nhận ``EvidenceBundle`` từ lớp lõi, soạn và kiểm.

Quy tắc của lớp này: chỉ SẮP XẾP và DIỄN ĐẠT những gì đã có trong bundle.
Không đi tìm thêm, không suy ra dữ kiện mới.
"""
from .bundle import EvidenceBundle, PHIEN_BAN_BUNDLE, doc, ghi, tu_run_log, tu_state

__all__ = [
    "EvidenceBundle",
    "PHIEN_BAN_BUNDLE",
    "doc",
    "ghi",
    "tu_run_log",
    "tu_state",
]
