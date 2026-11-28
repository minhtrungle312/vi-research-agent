"""Kiểm tra điều kiện trước LẦN CHẠY THẬT đầu tiên của pipeline.

    python scripts/preflight.py

Vì sao cần: một lần chạy đầy đủ tốn tiền API và vài chục phút. Hỏng ở bước 6
vì thiếu một khoá hoặc vì mô hình nhúng chưa tải xong thì mất cả lượt chạy.
Script này chạy trong vài giây, không tốn token, và báo TOÀN BỘ vấn đề một
lượt thay vì để bạn phát hiện từng cái một.

Phân biệt hai mức:
    [CHẶN]     — chạy pipeline sẽ hỏng. Mã thoát 1.
    [CẢNH BÁO] — chạy được nhưng kết quả thiếu hoặc lần đầu sẽ rất chậm.

Không gọi LLM, không tốn chi phí. Có chạm mạng ở phần kiểm kết nối (một
request HEAD cho mỗi dịch vụ), có thể tắt bằng ``--khong-mang``.
"""
from __future__ import annotations

import argparse
import importlib.util
import os
import socket
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "src"))

CHAN = "CHẶN"
CANH_BAO = "CẢNH BÁO"

# Gói bắt buộc: tên import ↔ tên cài. Chỉ liệt kê gói mà thiếu nó thì pipeline
# dừng, không liệt kê toàn bộ requirements.txt.
GOI_BAT_BUOC = {
    "pydantic": "pydantic",
    "yaml": "pyyaml",
    "dotenv": "python-dotenv",
    "numpy": "numpy",
    "requests": "requests",
    "bs4": "beautifulsoup4",
}
GOI_TUY_CHON = {
    "sentence_transformers": (
        "sentence-transformers",
        "bước 4 cần embedding thật; thiếu thì không gộp được bằng chứng",
    ),
    "underthesea": ("underthesea", "tách từ tiếng Việt (bước tiền xử lý)"),
    "pypdfium2": ("pypdfium2", "bóc tách toàn văn PDF của nguồn học thuật"),
    "fastapi": ("fastapi", "chỉ cần nếu chạy lớp web"),
}


class KetQua:
    def __init__(self) -> None:
        self.van_de: list[tuple[str, str]] = []

    def them(self, muc: str, thong_diep: str) -> None:
        self.van_de.append((muc, thong_diep))

    @property
    def co_chan(self) -> bool:
        return any(m == CHAN for m, _ in self.van_de)


def _kiem_goi(kq: KetQua) -> None:
    for ten_import, ten_cai in GOI_BAT_BUOC.items():
        if importlib.util.find_spec(ten_import) is None:
            kq.them(CHAN, f"thiếu gói {ten_cai} — pip install {ten_cai}")
    for ten_import, (ten_cai, ly_do) in GOI_TUY_CHON.items():
        if importlib.util.find_spec(ten_import) is None:
            kq.them(CANH_BAO, f"thiếu gói {ten_cai} ({ly_do})")


def _kiem_khoa(kq: KetQua) -> None:
    """Khoá API phải có TRƯỚC khi chạy, và phải khớp provider trong config."""
    from vi_research_agent.config import load_config

    config = load_config()
    can = {
        "search": (config.search.provider, {"tavily": "TAVILY_API_KEY"}),
        "llm.report": (config.llm.report.provider, _khoa_llm()),
        "llm.scoring": (config.llm.scoring.provider, _khoa_llm()),
        **({"llm.extraction": (config.llm.extraction.provider, _khoa_llm())} if config.llm.extraction else {}),
    }
    for ten_muc, (provider, bang_khoa) in can.items():
        khoa = bang_khoa.get(provider)
        if khoa and not os.environ.get(khoa):
            kq.them(
                CHAN,
                f"{ten_muc} dùng provider '{provider}' nhưng biến môi trường "
                f"{khoa} chưa đặt (thêm vào .env ở gốc repo)",
            )
    if getattr(config, "scholarly", None) and config.scholarly.enabled:
        if not os.environ.get("OPENALEX_API_KEY") and not config.scholarly.mailto:
            kq.them(
                CANH_BAO,
                "nguồn học thuật đang bật nhưng không có OPENALEX_API_KEY lẫn "
                "scholarly.mailto — OpenAlex sẽ hạn chế tốc độ mạnh",
            )
    return None


def _kiem_ghim_model(kq: KetQua) -> None:
    """Mục 5.5 đề cương: "phiên bản model được cố định trong suốt quá trình
    thử nghiệm". Chỗ giữ chỗ chưa điền là lỗi ngấm ngầm tốn tiền nhất trong
    repo: nó chỉ vỡ ở bước 7 (chấm điểm), tức là SAU khi đã trả phí cho toàn
    bộ tìm kiếm, bóc tách và viết báo cáo của lượt chạy đó.
    """
    from vi_research_agent.config import load_config

    config = load_config()
    for ten_muc, mc in (
        ("llm.report", config.llm.report),
        ("llm.scoring", config.llm.scoring),
        *([("llm.extraction", config.llm.extraction)] if config.llm.extraction else []),
        ("llm.local_reader", config.llm.local_reader),
    ):
        ten_model = (mc.model or "").strip()
        if not ten_model:
            kq.them(CHAN, f"{ten_muc}.model để trống trong config/default.yaml")
        elif "REPLACE_ME" in ten_model.upper() or ten_model.upper().startswith("TODO"):
            kq.them(
                CHAN,
                f"{ten_muc}.model vẫn là chỗ giữ chỗ ('{ten_model}') — điền id "
                "phiên bản chính xác vào config/default.yaml (mục 5.5: phiên "
                "bản model phải cố định suốt thử nghiệm)",
            )
    return None


def _khoa_llm() -> dict[str, str]:
    return {
        "openai": "OPENAI_API_KEY",
        "anthropic": "ANTHROPIC_API_KEY",
        "gemini": "GEMINI_API_KEY",
        "google": "GEMINI_API_KEY",
        "qwen": "DASHSCOPE_API_KEY",
    }


def _kiem_mo_hinh_nhung(kq: KetQua) -> None:
    """BGE-M3 nặng ~2.2 GB. Lần chạy đầu sẽ tải nó GIỮA pipeline nếu chưa có
    cache — đó là lúc tệ nhất để phát hiện mạng chậm."""
    from vi_research_agent.config import load_config

    ten = load_config().embedding.model
    cache = Path(
        os.environ.get("HF_HOME")
        or os.environ.get("HUGGINGFACE_HUB_CACHE")
        or (Path.home() / ".cache/huggingface")
    )
    thu_muc = "models--" + ten.replace("/", "--")
    co = list(cache.rglob(thu_muc))
    if not co:
        kq.them(
            CANH_BAO,
            f"mô hình nhúng {ten} chưa có trong cache ({cache}) — lần chạy đầu "
            "sẽ tải ~2.2 GB giữa chừng; tải trước bằng: python -c "
            f"\"from sentence_transformers import SentenceTransformer as S; S('{ten}')\"",
        )


def _kiem_mang(kq: KetQua) -> None:
    from vi_research_agent.config import load_config

    config = load_config()
    host_can = {"api.openalex.org": CANH_BAO, "huggingface.co": CANH_BAO}
    if config.search.provider == "tavily":
        host_can["api.tavily.com"] = CHAN
    for host, muc in host_can.items():
        try:
            socket.gethostbyname(host)
        except OSError as e:
            kq.them(muc, f"không phân giải được {host} ({e.strerror or e})")


def _kiem_duong_dan(kq: KetQua) -> None:
    if not (GOC / "config/default.yaml").exists():
        kq.them(CHAN, "thiếu config/default.yaml")
    runs = GOC / "runs"
    try:
        runs.mkdir(exist_ok=True)
        thu = runs / ".preflight_tmp"
        thu.write_text("x", encoding="utf-8")
        thu.unlink()
    except OSError as e:
        kq.them(CHAN, f"không ghi được vào {runs} ({e})")
    if not (GOC / "data/eval/bo_cau_hoi_3_linh_vuc.json").exists():
        kq.them(CANH_BAO, "thiếu bộ câu hỏi đánh giá data/eval/")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--khong-mang", action="store_true")
    args = parser.parse_args()

    kq = KetQua()
    _kiem_goi(kq)
    try:
        _kiem_khoa(kq)
        _kiem_ghim_model(kq)
        _kiem_mo_hinh_nhung(kq)
        if not args.khong_mang:
            _kiem_mang(kq)
    except Exception as e:  # cấu hình hỏng thì chính nó là vấn đề chặn
        kq.them(CHAN, f"không nạp được cấu hình: {type(e).__name__}: {e}")
    _kiem_duong_dan(kq)

    if not kq.van_de:
        print("Không phát hiện vấn đề. Chạy được pipeline.")
        return 0
    for muc, thong_diep in sorted(kq.van_de, key=lambda x: x[0] != CHAN):
        print(f"[{muc}] {thong_diep}")
    print()
    if kq.co_chan:
        print("Có vấn đề CHẶN — sửa trước khi chạy pipeline thật.")
        return 1
    print("Chỉ có cảnh báo — chạy được, nhưng đọc kỹ phần trên.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
