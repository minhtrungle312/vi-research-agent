"""Loader cho các bộ dữ liệu công khai dùng làm đầu vào/tham chiếu cho bộ
đánh giá (mục 4.3 proposal): ViFactCheck (nhận định kiểm chứng), PhoMT/MTet
(cặp câu song ngữ Việt-Anh để kiểm chứng phát hiện tương đương xuyên ngôn
ngữ).

Mẫu nhỏ đã tải sẵn ở ``data/eval/*.json`` (xem ``data/eval/NOTICE.md`` về
nguồn gốc/giấy phép) — dùng offline, không cần mạng, phù hợp cho phát
triển/test. Để chạy thực nghiệm chính thức cho luận văn trên TOÀN BỘ dữ
liệu, dùng các hàm ``load_*_full``/``load_mtet`` bên dưới (cần cài thêm
`datasets`: ``pip install datasets``).
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

from pydantic import BaseModel

from ..models.schemas import Claim, ExtractedEvidence, Source, SourceLanguage

_DATA_EVAL_DIR = Path(__file__).resolve().parents[3] / "data" / "eval"


class FactCheckExample(BaseModel):
    """Một dòng của ViFactCheck.

    Ánh xạ ``label``: 0 = Supported, 1 = Refuted, 2 = NEI — theo dataset card
    trên Hugging Face (xem ``data/eval/NOTICE.md``, nên đối chiếu lại với bài
    báo gốc trước khi dùng để chấm điểm chính thức).
    """

    id: Optional[int] = None
    claim: str
    context: str = ""
    evidence: str = ""
    topic: str = ""
    source_author: str = ""
    url: str = ""
    label: Optional[int] = None
    label_name: str = ""


class CrossLingualPair(BaseModel):
    """Một cặp câu song song Việt-Anh (PhoMT/MTet) — dùng làm ví dụ DƯƠNG
    TÍNH (positive) để hiệu chỉnh ngưỡng tương đồng xuyên ngôn ngữ, xem
    ``evaluation/calibration.py``."""

    en: str
    vi: str


def _require_datasets_library():
    try:
        from datasets import load_dataset
    except ImportError as exc:  # pragma: no cover - hướng dẫn cài đặt
        raise ImportError(
            "Cần cài `datasets` để tải bộ dữ liệu đầy đủ: pip install datasets"
        ) from exc
    return load_dataset


def load_vifactcheck_sample(path: Optional[Path] = None) -> list[FactCheckExample]:
    """Nạp mẫu 40 dòng đã tải sẵn (split ``dev``) — offline, không cần mạng."""
    path = path or (_DATA_EVAL_DIR / "vifactcheck_sample.json")
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)
    return [FactCheckExample.model_validate(item) for item in raw["items"]]


def load_phomt_sample(path: Optional[Path] = None) -> list[CrossLingualPair]:
    """Nạp mẫu 40 dòng đã tải sẵn (split ``test``) — offline, không cần mạng."""
    path = path or (_DATA_EVAL_DIR / "phomt_sample.json")
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)
    return [CrossLingualPair.model_validate(item) for item in raw["items"]]


def load_vifactcheck_full(split: str = "train"):
    """Tải TOÀN BỘ ViFactCheck (7.232 dòng) qua thư viện `datasets`. Giấy
    phép MIT. ``split``: 'train' | 'test' | 'dev'."""
    load_dataset = _require_datasets_library()
    return load_dataset("tranthaihoa/vifactcheck", split=split)


def load_phomt_full(split: str = "train"):
    """Tải TOÀN BỘ PhoMT (~3 triệu câu, ~530MB) qua `datasets`. Giấy phép
    CC-BY-NC-ND-4.0 — chỉ dùng cho mục đích phi thương mại/nghiên cứu.
    ``split``: 'train' | 'validation' | 'test'."""
    load_dataset = _require_datasets_library()
    return load_dataset("ura-hcmut/PhoMT", split=split)


def load_mtet(split: str = "train"):
    """Tải MTet gốc (~4.2 triệu cặp câu) qua `datasets`.

    LƯU Ý QUAN TRỌNG: dataset ``albertvillanova/mtet`` có loading script
    (chạy mã Python tuỳ ý khi tải) nên `datasets` yêu cầu
    ``trust_remote_code=True``. Chỉ gọi hàm này khi bạn chấp nhận rủi ro đó
    (đây là dataset công khai lâu năm của VietAI, nhưng vẫn là mã ngoài).

    Đã kiểm tra 2 mirror khác trên Hugging Face — ``phongmt184172/mtet`` bị
    lỗi encoding tiếng Việt (mojibake), ``hungeni/mtet_dataset`` đóng gói lại
    dạng chỉ thị hội thoại thay vì cặp câu thuần — không đáng tin cậy bằng
    bản gốc, xem chi tiết ở ``data/eval/NOTICE.md``. Vì vậy hàm này KHÔNG có
    tuỳ chọn tải từ 2 mirror đó.

    Giấy phép: CC-BY-NC-SA-4.0 (yêu cầu chia sẻ tương tự nếu phát hành lại).
    """
    load_dataset = _require_datasets_library()
    return load_dataset("albertvillanova/mtet", split=split, trust_remote_code=True)


def fact_check_example_to_pipeline_objects(
    example: FactCheckExample,
) -> tuple[Source, Claim, ExtractedEvidence]:
    """Chuyển 1 dòng ViFactCheck thành (Source, Claim, ExtractedEvidence) để
    đưa thẳng vào ``evidence/``/``evaluation/`` mà không cần chạy qua bước
    1-3 của pipeline — dùng khi ViFactCheck đóng vai trò "nguồn nhận định
    đầu vào cho bộ đánh giá" (mục 4.3 proposal: "có thể tái sử dụng làm
    nguồn nhận định đầu vào cho bộ đánh giá đề xuất").
    """
    source = Source(
        url=example.url,
        title=example.topic,
        raw_text=example.context,
        language=SourceLanguage.VI,
    )
    claim = Claim(text=example.claim)
    evidence = ExtractedEvidence(
        source_id=source.id, claim_id=claim.id, quote=example.evidence
    )
    claim.evidence_ids.append(evidence.id)
    return source, claim, evidence
