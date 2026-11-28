"""Tạo engine và kiểm tra cấu hình máy chủ trước khi nạp.

Chuỗi kết nối đọc từ biến môi trường ``VRA_DATABASE_URL`` — **không** từ
YAML và không bao giờ nằm trong mã. Ví dụ đặt trong ``.env``::

    VRA_DATABASE_URL=mysql+pymysql://user:pass@127.0.0.1:3306/vi_research_agent?charset=utf8mb4

``kiem_tra_may_chu`` chạy trước mỗi lần nạp vì ba biến máy chủ dưới đây có
thể làm hỏng dữ liệu trong im lặng, và phát hiện sau khi đã nạp vài chục
lần chạy thì phải nạp lại từ đầu.
"""
from __future__ import annotations

import os
from contextlib import contextmanager
from typing import Iterator, Optional

from sqlalchemy import create_engine, event, text
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from .models import Base

BIEN_MOI_TRUONG = "VRA_DATABASE_URL"


def database_url(url: Optional[str] = None) -> str:
    url = url or os.environ.get(BIEN_MOI_TRUONG, "").strip()
    if not url:
        raise RuntimeError(
            f"Chưa đặt {BIEN_MOI_TRUONG}. Thêm vào .env một dòng dạng:\n"
            "  VRA_DATABASE_URL=mysql+pymysql://user:pass@127.0.0.1:3306/"
            "vi_research_agent?charset=utf8mb4"
        )
    return url


def make_engine(url: Optional[str] = None, *, echo: bool = False) -> Engine:
    url = database_url(url)
    kwargs: dict = {"echo": echo, "future": True}
    if url.startswith("mysql"):
        # pool_pre_ping: MySQL đóng kết nối nhàn rỗi sau wait_timeout (mặc
        # định 8 giờ); không có nó thì lần nạp sau một đêm sẽ lỗi "server has
        # gone away".
        kwargs["pool_pre_ping"] = True
        kwargs["pool_recycle"] = 3600
    engine = create_engine(url, **kwargs)
    if engine.dialect.name == "sqlite":
        # SQLite mặc định TẮT khoá ngoại, nên ON DELETE CASCADE im lặng
        # không chạy — test sẽ xanh giả trong khi MySQL thật thì khác.
        @event.listens_for(engine, "connect")
        def _bat_khoa_ngoai(dbapi_conn, _record):  # pragma: no cover - trivial
            dbapi_conn.execute("PRAGMA foreign_keys=ON")

    return engine


SessionLocal = sessionmaker(class_=Session, expire_on_commit=False, future=True)


@contextmanager
def session_scope(engine: Engine) -> Iterator[Session]:
    session = SessionLocal(bind=engine)
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


def tao_bang(engine: Engine) -> None:
    """``CREATE TABLE IF NOT EXISTS`` cho toàn bộ lược đồ."""
    Base.metadata.create_all(engine)


def kiem_tra_may_chu(engine: Engine) -> dict[str, object]:
    """Đọc các biến máy chủ và trả về cảnh báo.

    Trả về dict có khoá ``canh_bao`` (danh sách chuỗi). Danh sách rỗng nghĩa
    là nạp được an toàn. Trên SQLite trả về dict rỗng — không có biến nào
    trong số này.
    """
    if engine.dialect.name != "mysql":
        return {"dialect": engine.dialect.name, "canh_bao": []}

    canh_bao: list[str] = []
    with engine.connect() as conn:
        version = conn.execute(text("SELECT VERSION()")).scalar_one()
        sql_mode = str(conn.execute(text("SELECT @@sql_mode")).scalar_one())
        packet = int(
            conn.execute(text("SELECT @@max_allowed_packet")).scalar_one()
        )
        charset = str(conn.execute(text("SELECT @@character_set_database")).scalar_one())
        collation = str(conn.execute(text("SELECT @@collation_database")).scalar_one())

    if "STRICT_ALL_TABLES" not in sql_mode and "STRICT_TRANS_TABLES" not in sql_mode:
        canh_bao.append(
            "sql_mode không có STRICT_*: MySQL sẽ CẮT CỤT văn bản quá dài và "
            "chỉ ghi cảnh báo — dữ liệu mất mà không ai biết. "
            "Chạy: SET GLOBAL sql_mode='STRICT_ALL_TABLES';"
        )
    if not charset.startswith("utf8mb4"):
        canh_bao.append(
            f"charset của DB là {charset}, không phải utf8mb4: tiếng Việt có "
            "dấu sẽ hỏng. Tạo lại DB với CHARACTER SET utf8mb4."
        )
    if "utf8mb4" not in collation:
        canh_bao.append(f"collation là {collation}, nên dùng utf8mb4_unicode_ci.")
    if packet < 32 * 1024 * 1024:
        canh_bao.append(
            f"max_allowed_packet = {packet / 1024 / 1024:.0f} MB. Toàn văn dài "
            "có thể vượt ngưỡng và làm INSERT vỡ giữa chừng; đặt >= 64M."
        )
    return {
        "dialect": "mysql",
        "version": version,
        "sql_mode": sql_mode,
        "max_allowed_packet": packet,
        "charset": charset,
        "collation": collation,
        "canh_bao": canh_bao,
    }
