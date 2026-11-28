"""Tạo database + bảng, rồi kiểm tra cấu hình máy chủ.

    python scripts/init_db.py              # tạo DB nếu chưa có, tạo bảng
    python scripts/init_db.py --chi-kiem   # chỉ đọc và cảnh báo, không ghi

Đọc ``VRA_DATABASE_URL`` từ môi trường hoặc ``.env``. Lệnh ``CREATE DATABASE``
chạy trên kết nối KHÔNG kèm tên database, vì database chưa tồn tại.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from sqlalchemy import create_engine, text  # noqa: E402
from sqlalchemy.engine import make_url  # noqa: E402

from vi_research_agent.db import (  # noqa: E402
    ALL_TABLES,
    database_url,
    doc_env,
    kiem_tra_may_chu,
    make_engine,
    tao_bang,
)


def tao_database(url_str: str) -> str:
    """``CREATE DATABASE ... utf8mb4`` nếu chưa có. Trả về tên DB."""
    url = make_url(url_str)
    ten = url.database
    if not ten:
        raise SystemExit("VRA_DATABASE_URL thiếu tên database ở cuối đường dẫn.")
    if not url.drivername.startswith("mysql"):
        return ten  # SQLite: tệp tự sinh
    server = create_engine(url.set(database=""), future=True)
    with server.connect() as conn:
        conn.execute(
            text(
                f"CREATE DATABASE IF NOT EXISTS `{ten}` "
                "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
            )
        )
        conn.commit()
    server.dispose()
    return ten


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--chi-kiem", action="store_true")
    parser.add_argument("--env", default=str(ROOT / ".env"))
    args = parser.parse_args()

    for c in doc_env(Path(args.env)):
        print(f"CẢNH BÁO: {c}")
    url_str = database_url()
    url = make_url(url_str)
    print(f"Máy chủ: {url.drivername} {url.host or ''}:{url.port or ''} db={url.database}")

    if not args.chi_kiem:
        ten = tao_database(url_str)
        # Chỉ MySQL mới có utf8mb4; in dòng đó cho SQLite là nói sai sự thật
        # về thứ vừa xảy ra.
        if url.drivername.startswith("mysql"):
            print(f"Database `{ten}`: sẵn sàng (utf8mb4 / utf8mb4_unicode_ci).")
        else:
            print(f"Database `{ten}`: sẵn sàng ({url.drivername}).")

    engine = make_engine(url_str)
    info = kiem_tra_may_chu(engine)
    for k in ("version", "sql_mode", "max_allowed_packet", "charset", "collation"):
        if k in info:
            print(f"  {k}: {info[k]}")

    if not args.chi_kiem:
        tao_bang(engine)
        print(f"Đã tạo/đối chiếu {len(ALL_TABLES)} bảng.")

    canh_bao = info.get("canh_bao") or []
    for c in canh_bao:
        print(f"CẢNH BÁO: {c}")
    # Trả mã lỗi khi có cảnh báo: cảnh báo ở đây là loại làm mất dữ liệu
    # trong im lặng, không phải loại đọc cho vui.
    return 1 if canh_bao else 0


if __name__ == "__main__":
    raise SystemExit(main())
