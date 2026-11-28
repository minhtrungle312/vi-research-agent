"""Lược đồ CSDL lâu dài (MySQL/MariaDB; chạy được cả trên SQLite để test).

Xem ``docs/LUU_TRU_DB.md`` cho lý do thiết kế. Ba điểm phải nhớ khi sửa tệp
này:

1. ``runs/*.json`` vẫn là bản gốc. Mọi bảng có ``run_id`` đều **dựng lại
   được** bằng ``scripts/import_run.py``. Vì vậy chúng dùng
   ``ON DELETE CASCADE``: nạp lại một lần chạy = xoá sạch rồi chèn lại.
2. Nhóm nhãn người gán (``label_*``, ``threshold_sweep``, ``experiment_run``)
   **không** tái tạo được và vì thế **không** cascade theo ``run``. Nạp lại
   một lần chạy không được phép đụng tới nhãn. Xoá ở nhóm này là đặt
   ``deleted_at``.
3. Kiểu cột khai theo biến thể MySQL có chủ đích: ``TEXT`` của MySQL chỉ
   chứa 64 KB và ở sql_mode mặc định nó **cắt cụt rồi chỉ cảnh báo**. Toàn
   văn một bài báo dài vượt ngưỡng đó thường xuyên, nên mọi trường văn bản
   dài phải là ``MEDIUMTEXT``.
"""
from __future__ import annotations

from datetime import datetime
from typing import Any, Optional

from sqlalchemy import (
    Boolean,
    DateTime,
    Float,
    ForeignKey,
    ForeignKeyConstraint,
    Index,
    Integer,
    LargeBinary,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.dialects import mysql
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.types import JSON

# --- kiểu dùng chung -------------------------------------------------------
# Văn bản dài: MEDIUMTEXT (16 MB) trên MySQL, TEXT ở nơi khác.
LongText = Text().with_variant(mysql.MEDIUMTEXT(), "mysql")
# Thời gian: DATETIME(6) UTC. Không dùng TIMESTAMP của MySQL — nó tự quy đổi
# múi giờ theo phiên kết nối, nghĩa là cùng một hàng đọc ở hai máy ra hai giờ.
Ts = DateTime().with_variant(mysql.DATETIME(fsp=6), "mysql")
# Khoá: uuid4 hex = 32 ký tự; run_id dạng "20260920T101500Z-ab12cd34" = 25.
ID = String(64)
URL = String(2048)
HASH = String(64)

MYSQL_OPTS: dict[str, Any] = {
    "mysql_engine": "InnoDB",
    "mysql_charset": "utf8mb4",
    "mysql_collate": "utf8mb4_unicode_ci",
}


class Base(DeclarativeBase):
    """Base ORM. ``ENGINE=InnoDB`` + utf8mb4 áp cho mọi bảng trên MySQL."""

    __table_args__ = MYSQL_OPTS


def _args(*extra: Any) -> tuple[Any, ...]:
    """Ghép index/constraint riêng của bảng với tuỳ chọn MySQL chung."""
    return (*extra, MYSQL_OPTS)


# ===========================================================================
# Nhóm A — lần chạy và chi phí
# ===========================================================================


class Config(Base):
    """Ảnh chụp cấu hình, khử trùng theo hash.

    Tách khỏi ``run`` vì hàng chục lần chạy dùng chung một cấu hình, và
    ``WHERE config_hash = ?`` là cách gom nhóm thí nghiệm rẻ nhất.
    """

    __tablename__ = "config"
    config_hash: Mapped[str] = mapped_column(HASH, primary_key=True)
    json_data: Mapped[dict] = mapped_column("json", JSON, nullable=False)
    first_seen_at: Mapped[Optional[datetime]] = mapped_column(Ts)


class Run(Base):
    __tablename__ = "run"
    run_id: Mapped[str] = mapped_column(ID, primary_key=True)
    query: Mapped[str] = mapped_column(LongText, default="")
    saved_at: Mapped[Optional[datetime]] = mapped_column(Ts)
    imported_at: Mapped[Optional[datetime]] = mapped_column(Ts)
    status: Mapped[str] = mapped_column(String(32), default="unknown")
    error: Mapped[Optional[str]] = mapped_column(LongText)
    config_hash: Mapped[Optional[str]] = mapped_column(
        HASH, ForeignKey("config.config_hash", ondelete="RESTRICT")
    )
    synthesis_mode: Mapped[Optional[str]] = mapped_column(String(32))
    schema_version: Mapped[Optional[int]] = mapped_column(Integer)
    code_version: Mapped[Optional[str]] = mapped_column(String(64))
    steps_taken: Mapped[int] = mapped_column(Integer, default=0)
    queries_issued: Mapped[int] = mapped_column(Integer, default=0)
    so_vong: Mapped[int] = mapped_column(Integer, default=1)
    so_nguon: Mapped[int] = mapped_column(Integer, default=0)
    so_nhan_dinh: Mapped[int] = mapped_column(Integer, default=0)
    so_bang_chung: Mapped[int] = mapped_column(Integer, default=0)
    so_canh_phu_thuoc: Mapped[int] = mapped_column(Integer, default=0)
    # NULL = chưa đo được (thiếu mô hình nhúng, hoặc không có nhận định nào).
    # Theo quy ước của repo: thiếu điều kiện thì trả None, không trả 0.
    eec_trung_vi: Mapped[Optional[float]] = mapped_column(Float)
    ir_trung_binh: Mapped[Optional[float]] = mapped_column(Float)
    json_path: Mapped[Optional[str]] = mapped_column(String(1024))
    __table_args__ = _args(Index("ix_run_saved_at", "saved_at"))


class RunModel(Base):
    """Phiên bản model theo vai trò.

    Chuẩn hoá thay vì 4 cột trên ``run`` để lọc được "mọi lần chạy dùng model
    chấm X" mà không phải sửa lược đồ khi thêm vai trò mới.
    """

    __tablename__ = "run_model"
    run_id: Mapped[str] = mapped_column(
        ID, ForeignKey("run.run_id", ondelete="CASCADE"), primary_key=True
    )
    vai_tro: Mapped[str] = mapped_column(String(32), primary_key=True)
    provider: Mapped[str] = mapped_column(String(64), default="")
    model: Mapped[str] = mapped_column(String(255), default="")


class StepEvent(Base):
    """Sự kiện tiến độ từng bước — hiện chỉ nằm trong RAM và mất khi restart."""

    __tablename__ = "step_event"
    id: Mapped[str] = mapped_column(ID, primary_key=True)
    run_id: Mapped[str] = mapped_column(
        ID, ForeignKey("run.run_id", ondelete="CASCADE"), index=True
    )
    step_no: Mapped[Optional[int]] = mapped_column(Integer)
    ten: Mapped[str] = mapped_column(String(128), default="")
    trang_thai: Mapped[str] = mapped_column(String(32), default="")
    started_at: Mapped[Optional[datetime]] = mapped_column(Ts)
    finished_at: Mapped[Optional[datetime]] = mapped_column(Ts)
    stats: Mapped[Optional[dict]] = mapped_column(JSON)


class QueryLog(Base):
    """Một dòng cho mỗi lần phát truy vấn (``TruyVanDaPhat``)."""

    __tablename__ = "query_log"
    id: Mapped[str] = mapped_column(ID, primary_key=True)
    run_id: Mapped[str] = mapped_column(
        ID, ForeignKey("run.run_id", ondelete="CASCADE"), index=True
    )
    thu_tu: Mapped[int] = mapped_column(Integer, default=0)
    loai: Mapped[str] = mapped_column(String(32), default="")
    noi_dung: Mapped[str] = mapped_column(LongText, default="")
    so_nguon_moi: Mapped[int] = mapped_column(Integer, default=0)
    # Vòng nghiên cứu phát ra truy vấn này. Không có cột này thì không tách
    # được nguồn thu ở vòng 1 khỏi nguồn thu nhờ vòng tìm tiếp — tức không
    # trả lời được "vòng động có đáng tiền hay không".
    vong: Mapped[int] = mapped_column(Integer, default=1)


class ResearchRound(Base):
    """Một dòng cho mỗi vòng nghiên cứu (``ThongKeVong``).

    Đây là bảng trả lời câu hỏi Chương 4 "vòng động có tăng độ bao phủ hay
    chỉ tăng chi phí": muốn so được thì phải có số nhánh còn thiếu khi bắt
    đầu vòng, truy vấn đã phát, nguồn/bằng chứng thu thêm, và lý do dừng —
    không chỉ tổng cuối cùng.
    """

    __tablename__ = "research_round"
    run_id: Mapped[str] = mapped_column(
        ID, ForeignKey("run.run_id", ondelete="CASCADE"), primary_key=True
    )
    vong: Mapped[int] = mapped_column(Integer, primary_key=True)
    so_nhanh_thieu: Mapped[int] = mapped_column(Integer, default=0)
    truy_van_moi: Mapped[Optional[list]] = mapped_column(JSON)
    truy_van_do_llm: Mapped[bool] = mapped_column(Boolean, default=False)
    so_nguon_moi: Mapped[int] = mapped_column(Integer, default=0)
    so_bang_chung_moi: Mapped[int] = mapped_column(Integer, default=0)
    so_nhan_dinh_duoi_k: Mapped[Optional[int]] = mapped_column(Integer)
    ly_do_dung: Mapped[Optional[str]] = mapped_column(String(64))


class ExtractionStats(Base):
    """Phễu lọc bước bóc tách (``ThongKeBocTach``)."""

    __tablename__ = "extraction_stats"
    run_id: Mapped[str] = mapped_column(
        ID, ForeignKey("run.run_id", ondelete="CASCADE"), primary_key=True
    )
    so_nguon_dua_vao: Mapped[int] = mapped_column(Integer, default=0)
    so_nguon_json_hong: Mapped[int] = mapped_column(Integer, default=0)
    so_muc_thieu_truong: Mapped[int] = mapped_column(Integer, default=0)
    so_muc_id_sai: Mapped[int] = mapped_column(Integer, default=0)
    so_trich_dan_khong_nguyen_van: Mapped[int] = mapped_column(Integer, default=0)
    so_muc_giu_lai: Mapped[int] = mapped_column(Integer, default=0)


class LlmCall(Base):
    """Prompt và phản hồi thô của từng lượt gọi mô hình.

    Hiện KHÔNG lưu ở đâu cả. Không có bảng này thì không trả lời được "câu
    sai này sinh ra từ ngữ cảnh nào", và không chứng minh được ràng buộc
    "mỗi mục chỉ thấy bằng chứng của nhánh mình" — thứ chỉ nhìn thấy trong
    chính prompt đã gửi.
    """

    __tablename__ = "llm_call"
    id: Mapped[str] = mapped_column(ID, primary_key=True)
    run_id: Mapped[str] = mapped_column(
        ID, ForeignKey("run.run_id", ondelete="CASCADE")
    )
    buoc: Mapped[Optional[int]] = mapped_column(Integer)
    vai_tro: Mapped[str] = mapped_column(String(32), default="")
    provider: Mapped[str] = mapped_column(String(64), default="")
    model: Mapped[str] = mapped_column(String(255), default="")
    temperature: Mapped[Optional[float]] = mapped_column(Float)
    sub_query_id: Mapped[Optional[str]] = mapped_column(ID)
    system_prompt: Mapped[Optional[str]] = mapped_column(LongText)
    messages: Mapped[Optional[list]] = mapped_column(JSON)
    response_raw: Mapped[Optional[str]] = mapped_column(LongText)
    parsed_ok: Mapped[Optional[bool]] = mapped_column(Boolean)
    token_in: Mapped[Optional[int]] = mapped_column(Integer)
    token_out: Mapped[Optional[int]] = mapped_column(Integer)
    latency_ms: Mapped[Optional[int]] = mapped_column(Integer)
    error: Mapped[Optional[str]] = mapped_column(LongText)
    at: Mapped[Optional[datetime]] = mapped_column(Ts)
    __table_args__ = _args(Index("ix_llm_call_run_buoc", "run_id", "buoc"))


# ===========================================================================
# Nhóm B — bằng chứng (nơi EEC/IR sống)
# ===========================================================================


class SubQueryRow(Base):
    __tablename__ = "sub_query"
    # Khoá chính GỘP run_id: pipeline sinh id cục bộ theo từng lần chạy
    # ("c1", "e1", "s1"...), nên id một cột sẽ đâm nhau ngay ở lần chạy
    # thứ hai. Giữ nguyên id gốc thay vì thêm tiền tố lúc nạp: số trong
    # DB phải tra ngược được sang runs/<run_id>.json mà không cần giải mã.
    run_id: Mapped[str] = mapped_column(
        ID, ForeignKey("run.run_id", ondelete="CASCADE"), primary_key=True
    )
    id: Mapped[str] = mapped_column(ID, primary_key=True)
    text: Mapped[str] = mapped_column(LongText, default="")
    rationale: Mapped[str] = mapped_column(LongText, default="")
    priority: Mapped[int] = mapped_column(Integer, default=1)


class SourceRow(Base):
    """Nguồn đã thu thập, kèm toàn văn.

    ``raw_text`` giữ trong DB vì trang web đổi hoặc chết — đây là thứ duy
    nhất không lấy lại được. ``url_hash`` là cột cho phép hỏi "nguồn này
    xuất hiện ở bao nhiêu lần chạy"; không index thẳng ``url`` vì MySQL giới
    hạn độ dài khoá.
    """

    __tablename__ = "source"
    # Khoá chính GỘP run_id: pipeline sinh id cục bộ theo từng lần chạy
    # ("c1", "e1", "s1"...), nên id một cột sẽ đâm nhau ngay ở lần chạy
    # thứ hai. Giữ nguyên id gốc thay vì thêm tiền tố lúc nạp: số trong
    # DB phải tra ngược được sang runs/<run_id>.json mà không cần giải mã.
    run_id: Mapped[str] = mapped_column(
        ID, ForeignKey("run.run_id", ondelete="CASCADE"), primary_key=True
    )
    id: Mapped[str] = mapped_column(ID, primary_key=True)
    url: Mapped[str] = mapped_column(URL, default="")
    url_hash: Mapped[str] = mapped_column(HASH, default="", index=True)
    domain: Mapped[Optional[str]] = mapped_column(String(255), index=True)
    title: Mapped[str] = mapped_column(Text, default="")
    language: Mapped[str] = mapped_column(String(16), default="other")
    source_type: Mapped[str] = mapped_column(String(32), default="web")
    venue: Mapped[str] = mapped_column(String(512), default="")
    doi: Mapped[Optional[str]] = mapped_column(String(255))
    fulltext_url: Mapped[Optional[str]] = mapped_column(URL)
    retrieved_at: Mapped[Optional[datetime]] = mapped_column(Ts)
    retrieved_via: Mapped[str] = mapped_column(String(64), default="")
    published_at: Mapped[Optional[datetime]] = mapped_column(Ts)
    external_ids: Mapped[Optional[list]] = mapped_column(JSON)
    referenced_ids: Mapped[Optional[list]] = mapped_column(JSON)
    raw_text: Mapped[Optional[str]] = mapped_column(LongText)
    raw_text_sha256: Mapped[Optional[str]] = mapped_column(HASH)
    raw_text_len: Mapped[int] = mapped_column(Integer, default=0)


class ClaimRow(Base):
    __tablename__ = "claim"
    # Khoá chính GỘP run_id: pipeline sinh id cục bộ theo từng lần chạy
    # ("c1", "e1", "s1"...), nên id một cột sẽ đâm nhau ngay ở lần chạy
    # thứ hai. Giữ nguyên id gốc thay vì thêm tiền tố lúc nạp: số trong
    # DB phải tra ngược được sang runs/<run_id>.json mà không cần giải mã.
    run_id: Mapped[str] = mapped_column(
        ID, ForeignKey("run.run_id", ondelete="CASCADE"), primary_key=True
    )
    id: Mapped[str] = mapped_column(ID, primary_key=True)
    sub_query_id: Mapped[Optional[str]] = mapped_column(ID)
    text: Mapped[str] = mapped_column(LongText, default="")


class EvidenceRow(Base):
    """Trích dẫn nguyên văn nối một nhận định với một nguồn.

    ``embedding`` lưu nhị phân float32 (4 KB cho vector 1024 chiều) chứ
    không JSON (~20 KB). Cột này tái tạo được từ ``quote``; để NULL nếu muốn
    DB gọn.
    """

    __tablename__ = "evidence"
    # Khoá chính GỘP run_id: pipeline sinh id cục bộ theo từng lần chạy
    # ("c1", "e1", "s1"...), nên id một cột sẽ đâm nhau ngay ở lần chạy
    # thứ hai. Giữ nguyên id gốc thay vì thêm tiền tố lúc nạp: số trong
    # DB phải tra ngược được sang runs/<run_id>.json mà không cần giải mã.
    run_id: Mapped[str] = mapped_column(
        ID, ForeignKey("run.run_id", ondelete="CASCADE"), primary_key=True
    )
    id: Mapped[str] = mapped_column(ID, primary_key=True)
    claim_id: Mapped[str] = mapped_column(ID, default="")
    source_id: Mapped[str] = mapped_column(ID, default="", index=True)
    quote: Mapped[str] = mapped_column(LongText, default="")
    segmented_tokens: Mapped[Optional[list]] = mapped_column(JSON)
    embedding: Mapped[Optional[bytes]] = mapped_column(LargeBinary)
    embedding_dim: Mapped[Optional[int]] = mapped_column(Integer)
    __table_args__ = _args(Index("ix_evidence_run_claim", "run_id", "claim_id"))


class DependencyEdgeRow(Base):
    """Cạnh phụ thuộc giữa hai nguồn — đầu vào trực tiếp của EEC/IR."""

    __tablename__ = "dependency_edge"
    id: Mapped[str] = mapped_column(ID, primary_key=True)
    run_id: Mapped[str] = mapped_column(
        ID, ForeignKey("run.run_id", ondelete="CASCADE")
    )
    source_a: Mapped[str] = mapped_column(ID, default="")
    source_b: Mapped[str] = mapped_column(ID, default="")
    signal: Mapped[str] = mapped_column(String(64), default="")
    weight: Mapped[float] = mapped_column(Float, default=0.0)
    detail: Mapped[str] = mapped_column(LongText, default="")
    __table_args__ = _args(Index("ix_dep_run_signal", "run_id", "signal"))


class EvidenceMetricRow(Base):
    __tablename__ = "evidence_metric"
    run_id: Mapped[str] = mapped_column(
        ID, ForeignKey("run.run_id", ondelete="CASCADE"), primary_key=True
    )
    claim_id: Mapped[str] = mapped_column(ID, primary_key=True)
    raw_source_count: Mapped[int] = mapped_column(Integer, default=0)
    effective_evidence_count: Mapped[float] = mapped_column(Float, default=0.0)
    independence_ratio: Mapped[float] = mapped_column(Float, default=0.0)
    formula: Mapped[str] = mapped_column(String(64), default="design_effect")
    # Thêm 26/09/2026. NULL ở run tính trước ngày đó — không phải 0.
    so_nguon_goc: Mapped[Optional[int]] = mapped_column(Integer)
    eir_chuan_hoa: Mapped[Optional[float]] = mapped_column(Float)
    don_nguon_goc: Mapped[Optional[bool]] = mapped_column(Boolean)


class EvidenceClusterRow(Base):
    """Phân rã cụm — câu trả lời cho "vì sao 4 nguồn chỉ tính thành 1,8"."""

    __tablename__ = "evidence_cluster"
    # Khoá chính GỘP run_id: pipeline sinh id cục bộ theo từng lần chạy
    # ("c1", "e1", "s1"...), nên id một cột sẽ đâm nhau ngay ở lần chạy
    # thứ hai. Giữ nguyên id gốc thay vì thêm tiền tố lúc nạp: số trong
    # DB phải tra ngược được sang runs/<run_id>.json mà không cần giải mã.
    run_id: Mapped[str] = mapped_column(
        ID, ForeignKey("run.run_id", ondelete="CASCADE"), primary_key=True
    )
    id: Mapped[str] = mapped_column(ID, primary_key=True)
    claim_id: Mapped[str] = mapped_column(ID, default="")
    representative_evidence_id: Mapped[Optional[str]] = mapped_column(ID)
    average_pairwise_weight: Mapped[float] = mapped_column(Float, default=0.0)


class EvidenceClusterMember(Base):
    __tablename__ = "evidence_cluster_member"
    __table_args__ = (
        ForeignKeyConstraint(
            ["run_id", "cluster_id"],
            ["evidence_cluster.run_id", "evidence_cluster.id"],
            ondelete="CASCADE",
        ),
    )
    run_id: Mapped[str] = mapped_column(ID, primary_key=True)
    cluster_id: Mapped[str] = mapped_column(ID, primary_key=True)
    evidence_id: Mapped[str] = mapped_column(ID, primary_key=True)


class SourceProfileRow(Base):
    __tablename__ = "source_profile"
    run_id: Mapped[str] = mapped_column(
        ID, ForeignKey("run.run_id", ondelete="CASCADE"), primary_key=True
    )
    source_id: Mapped[str] = mapped_column(ID, primary_key=True)
    url: Mapped[str] = mapped_column(URL, default="")
    ten_hien_thi: Mapped[str] = mapped_column(String(512), default="")
    phan_loai: Mapped[str] = mapped_column(String(64), default="chua_phan_loai")
    nhan_phan_loai: Mapped[str] = mapped_column(String(128), default="")
    loai_nguon: Mapped[str] = mapped_column(String(32), default="web")
    ngay_cong_bo: Mapped[Optional[str]] = mapped_column(String(32))
    lay_qua: Mapped[str] = mapped_column(String(64), default="")
    co_toan_van: Mapped[bool] = mapped_column(Boolean, default=False)
    doi: Mapped[Optional[str]] = mapped_column(String(255))
    trung_voi_source_ids: Mapped[Optional[list]] = mapped_column(JSON)


class ConflictRow(Base):
    __tablename__ = "conflict"
    # Khoá chính GỘP run_id: pipeline sinh id cục bộ theo từng lần chạy
    # ("c1", "e1", "s1"...), nên id một cột sẽ đâm nhau ngay ở lần chạy
    # thứ hai. Giữ nguyên id gốc thay vì thêm tiền tố lúc nạp: số trong
    # DB phải tra ngược được sang runs/<run_id>.json mà không cần giải mã.
    run_id: Mapped[str] = mapped_column(
        ID, ForeignKey("run.run_id", ondelete="CASCADE"), primary_key=True
    )
    id: Mapped[str] = mapped_column(ID, primary_key=True)
    sub_query_id: Mapped[Optional[str]] = mapped_column(ID)
    evidence_id_a: Mapped[str] = mapped_column(ID, default="")
    evidence_id_b: Mapped[str] = mapped_column(ID, default="")
    source_url_a: Mapped[str] = mapped_column(URL, default="")
    source_url_b: Mapped[str] = mapped_column(URL, default="")
    loai: Mapped[str] = mapped_column(String(64), default="")
    mo_ta: Mapped[str] = mapped_column(LongText, default="")
    phat_hien_boi: Mapped[str] = mapped_column(String(64), default="")


class ConflictClaim(Base):
    __tablename__ = "conflict_claim"
    __table_args__ = (
        ForeignKeyConstraint(
            ["run_id", "conflict_id"],
            ["conflict.run_id", "conflict.id"],
            ondelete="CASCADE",
        ),
    )
    run_id: Mapped[str] = mapped_column(ID, primary_key=True)
    conflict_id: Mapped[str] = mapped_column(ID, primary_key=True)
    claim_id: Mapped[str] = mapped_column(ID, primary_key=True)


# ===========================================================================
# Nhóm C — báo cáo và kiểm cơ học
# ===========================================================================


class ReportRow(Base):
    __tablename__ = "report"
    run_id: Mapped[str] = mapped_column(
        ID, ForeignKey("run.run_id", ondelete="CASCADE"), primary_key=True
    )
    query: Mapped[str] = mapped_column(LongText, default="")
    summary_vi: Mapped[str] = mapped_column(LongText, default="")
    summary_en: Mapped[str] = mapped_column(LongText, default="")
    generated_at: Mapped[Optional[datetime]] = mapped_column(Ts)
    glossary_terms_used: Mapped[Optional[list]] = mapped_column(JSON)


class StatementRow(Base):
    """Câu có trích dẫn trong báo cáo.

    ``CitedStatement`` không mang id, nên id ở đây do bộ nạp sinh xác định
    theo ``run_id`` + thứ tự. Nhờ vậy nạp lại cùng một lần chạy cho ra đúng
    id cũ, và nhãn người gán trỏ tới câu vẫn còn nghĩa.
    """

    __tablename__ = "statement"
    id: Mapped[str] = mapped_column(ID, primary_key=True)
    run_id: Mapped[str] = mapped_column(
        ID, ForeignKey("run.run_id", ondelete="CASCADE"), index=True
    )
    thu_tu: Mapped[int] = mapped_column(Integer, default=0)
    sub_query_id: Mapped[Optional[str]] = mapped_column(ID)
    claim_id: Mapped[Optional[str]] = mapped_column(ID)
    text_vi: Mapped[str] = mapped_column(LongText, default="")
    text_en: Mapped[str] = mapped_column(LongText, default="")


class StatementEvidence(Base):
    """Câu nào dựa trên bằng chứng nào — truy vấn hay dùng nhất, nên tách bảng."""

    __tablename__ = "statement_evidence"
    statement_id: Mapped[str] = mapped_column(
        ID, ForeignKey("statement.id", ondelete="CASCADE"), primary_key=True
    )
    evidence_id: Mapped[str] = mapped_column(ID, primary_key=True, index=True)
    thu_tu: Mapped[int] = mapped_column(Integer, default=0)


class UnansweredSubQuery(Base):
    __tablename__ = "unanswered_sub_query"
    run_id: Mapped[str] = mapped_column(
        ID, ForeignKey("run.run_id", ondelete="CASCADE"), primary_key=True
    )
    sub_query_id: Mapped[str] = mapped_column(ID, primary_key=True)
    text: Mapped[str] = mapped_column(LongText, default="")


class Verification(Base):
    """Một lần chạy bộ kiểm cơ học.

    Khoá chính gồm cả ``verified_at`` có chủ đích: nhịp cuối của kịch bản
    demo là sửa lệch một con số rồi chạy lại bộ kiểm. Lần kiểm "bẩn" đó phải
    nằm cạnh lần kiểm sạch để so được, không được ghi đè lên nó.
    """

    __tablename__ = "verification"
    run_id: Mapped[str] = mapped_column(
        ID, ForeignKey("run.run_id", ondelete="CASCADE"), primary_key=True
    )
    verified_at: Mapped[datetime] = mapped_column(Ts, primary_key=True)
    nhan: Mapped[str] = mapped_column(String(64), default="")
    so_cau: Mapped[int] = mapped_column(Integer, default=0)
    so_cau_khong_trich_dan: Mapped[int] = mapped_column(Integer, default=0)
    so_id_khong_ton_tai: Mapped[int] = mapped_column(Integer, default=0)
    so_cau_co_so_lieu_lech: Mapped[int] = mapped_column(Integer, default=0)
    so_so_lieu_kiem: Mapped[int] = mapped_column(Integer, default=0)
    verifier_version: Mapped[Optional[str]] = mapped_column(String(64))


class VerificationIssue(Base):
    __tablename__ = "verification_issue"
    id: Mapped[str] = mapped_column(ID, primary_key=True)
    run_id: Mapped[str] = mapped_column(
        ID, ForeignKey("run.run_id", ondelete="CASCADE")
    )
    verified_at: Mapped[Optional[datetime]] = mapped_column(Ts)
    loai: Mapped[str] = mapped_column(String(64), default="")
    sub_query_id: Mapped[str] = mapped_column(ID, default="")
    trich_cau: Mapped[str] = mapped_column(LongText, default="")
    chi_tiet: Mapped[str] = mapped_column(LongText, default="")
    __table_args__ = _args(Index("ix_issue_run_loai", "run_id", "loai"))


# ===========================================================================
# Nhóm D — thí nghiệm và nhãn người gán (KHÔNG cascade theo run)
# ===========================================================================


class Experiment(Base):
    __tablename__ = "experiment"
    id: Mapped[str] = mapped_column(ID, primary_key=True)
    ten: Mapped[str] = mapped_column(String(255))
    mo_ta: Mapped[str] = mapped_column(LongText, default="")
    bien_doi_gi: Mapped[str] = mapped_column(String(255), default="")
    created_at: Mapped[Optional[datetime]] = mapped_column(Ts)


class ExperimentRun(Base):
    __tablename__ = "experiment_run"
    experiment_id: Mapped[str] = mapped_column(
        ID, ForeignKey("experiment.id", ondelete="CASCADE"), primary_key=True
    )
    # Không đặt khoá ngoại tới run: nạp lại một lần chạy không được phép làm
    # mất việc lần chạy đó thuộc thí nghiệm nào.
    run_id: Mapped[str] = mapped_column(ID, primary_key=True)
    nhanh: Mapped[str] = mapped_column(String(64), default="")
    ghi_chu: Mapped[str] = mapped_column(LongText, default="")


class Annotator(Base):
    """Người gán nhãn. Chỉ lưu định danh viết tắt, không lưu thông tin cá nhân."""

    __tablename__ = "annotator"
    id: Mapped[str] = mapped_column(ID, primary_key=True)
    ten_viet_tat: Mapped[str] = mapped_column(String(32), unique=True)
    vai_tro: Mapped[str] = mapped_column(String(64), default="")


class LabelSourcePair(Base):
    """Nhãn người gán cho một cặp nguồn — căn cứ chấm tầng phát hiện phụ thuộc.

    Đây là dữ liệu gốc CHỈ có trong DB: không tái tạo được từ ``runs/*.json``.
    Vì thế không có khoá ngoại cascade, và xoá là đặt ``deleted_at``.
    """

    __tablename__ = "label_source_pair"
    id: Mapped[str] = mapped_column(ID, primary_key=True)
    run_id: Mapped[Optional[str]] = mapped_column(ID)
    url_a: Mapped[str] = mapped_column(URL, default="")
    url_b: Mapped[str] = mapped_column(URL, default="")
    url_hash_a: Mapped[str] = mapped_column(HASH, default="", index=True)
    url_hash_b: Mapped[str] = mapped_column(HASH, default="", index=True)
    nhan: Mapped[str] = mapped_column(String(32), default="")
    annotator_id: Mapped[Optional[str]] = mapped_column(ID)
    ly_do: Mapped[str] = mapped_column(LongText, default="")
    labeled_at: Mapped[Optional[datetime]] = mapped_column(Ts)
    deleted_at: Mapped[Optional[datetime]] = mapped_column(Ts)
    __table_args__ = _args(
        UniqueConstraint(
            "url_hash_a", "url_hash_b", "annotator_id", name="uq_label_pair"
        )
    )


class LabelStatementSupport(Base):
    """Nhãn *applicability*: câu có thực sự được trích dẫn ủng hộ hay không.

    Bộ kiểm cơ học KHÔNG đo được điều này — nó chỉ kiểm id tồn tại, có trích
    dẫn, và con số khớp. Phán xử ngữ nghĩa phải do người chấm trên mẫu.
    """

    __tablename__ = "label_statement_support"
    id: Mapped[str] = mapped_column(ID, primary_key=True)
    run_id: Mapped[str] = mapped_column(ID, default="", index=True)
    statement_id: Mapped[str] = mapped_column(ID, default="")
    nhan: Mapped[str] = mapped_column(String(32), default="")
    annotator_id: Mapped[Optional[str]] = mapped_column(ID)
    ly_do: Mapped[str] = mapped_column(LongText, default="")
    labeled_at: Mapped[Optional[datetime]] = mapped_column(Ts)
    deleted_at: Mapped[Optional[datetime]] = mapped_column(Ts)


class ThresholdSweep(Base):
    """Kết quả quét ngưỡng. ``precision``/``recall`` NULL = chưa đo được."""

    __tablename__ = "threshold_sweep"
    id: Mapped[str] = mapped_column(ID, primary_key=True)
    tham_so: Mapped[str] = mapped_column(String(64), default="")
    gia_tri: Mapped[Optional[float]] = mapped_column(Float)
    run_id: Mapped[Optional[str]] = mapped_column(ID)
    label_set: Mapped[Optional[str]] = mapped_column(String(64))
    precision: Mapped[Optional[float]] = mapped_column(Float)
    recall: Mapped[Optional[float]] = mapped_column(Float)
    n_mau: Mapped[Optional[int]] = mapped_column(Integer)
    at: Mapped[Optional[datetime]] = mapped_column(Ts)


# ===========================================================================
# Nhóm E — bộ nhớ đệm tải trang (tuỳ chọn)
# ===========================================================================


class FetchCache(Base):
    """Bản tải về theo URL, để chạy lại thí nghiệm không tốn tiền API.

    ``fetched_at`` bắt buộc và phải có quy tắc hết hạn: dùng bản cache cũ mà
    không nói ra là làm sai kết quả thực nghiệm.
    """

    __tablename__ = "fetch_cache"
    url_hash: Mapped[str] = mapped_column(HASH, primary_key=True)
    url: Mapped[str] = mapped_column(URL, default="")
    fetched_at: Mapped[Optional[datetime]] = mapped_column(Ts)
    http_status: Mapped[Optional[int]] = mapped_column(Integer)
    content_sha256: Mapped[Optional[str]] = mapped_column(HASH)
    language: Mapped[Optional[str]] = mapped_column(String(16))
    raw_text: Mapped[Optional[str]] = mapped_column(LongText)


ALL_TABLES = tuple(t.name for t in Base.metadata.sorted_tables)
