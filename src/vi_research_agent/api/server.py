"""Chạy API: ``python -m vi_research_agent.api.server``.

Tách khỏi ``app.py`` để ``create_app()`` import được trong test mà không kéo
theo uvicorn, và để ``--reload`` của uvicorn có một đường import ổn định.
"""
from __future__ import annotations

import argparse


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="API cho giao diện web của tác tử.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument(
        "--reload", action="store_true", help="Tự nạp lại khi sửa mã (chỉ dùng khi phát triển)."
    )
    args = parser.parse_args(argv)

    import uvicorn

    # Truyền chuỗi import thay vì đối tượng app: --reload của uvicorn cần
    # import lại trong tiến trình con.
    uvicorn.run(
        "vi_research_agent.api.server:app_factory",
        factory=True,
        host=args.host,
        port=args.port,
        reload=args.reload,
    )


def app_factory():
    from ..config import load_config
    from .app import create_app
    from .trang_thai import DongBoDB

    # load_config() trước: nó nạp .env, nơi thường đặt VRA_DATABASE_URL.
    cfg = load_config()
    # Có VRA_DATABASE_URL thì sao trạng thái từng lần chạy sang bảng run +
    # step_event; không có thì chỉ lưu tệp runs/dang_chay/. CSDL lỗi không làm
    # hỏng lần chạy (api/trang_thai.py::DongBoDB).
    return create_app(config=cfg, dong_bo_db=DongBoDB.tu_env())


if __name__ == "__main__":
    main()
