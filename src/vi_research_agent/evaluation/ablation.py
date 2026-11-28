"""Thí nghiệm cắt bỏ (ablation) cho sáu tín hiệu phụ thuộc — proposal mục 5.4.

Câu hỏi mà module này trả lời: **mỗi tín hiệu đóng góp bao nhiêu vào EEC/IR?**

Ba chế độ, cố ý chạy cả ba vì mỗi chế độ trả lời một câu khác nhau và đọc
thiếu một chế độ thì kết luận sai:

``day_du``
    Bật hết — mốc so sánh.

``bo_tung_cai`` (leave-one-out)
    Tắt lần lượt từng tín hiệu. Đo **đóng góp biên**: mất gì khi bỏ nó đi.
    Cạm bẫy: hai tín hiệu bắt cùng một cặp thì bỏ một cái đi vẫn không đổi
    kết quả, nên delta ≈ 0 **không** có nghĩa tín hiệu đó vô dụng.

``chi_mot_cai`` (only-one)
    Chỉ bật một tín hiệu. Đo **sức mạnh đứng riêng**, tách khỏi che phủ lẫn
    nhau. Đọc cùng leave-one-out mới phân biệt được "tín hiệu yếu" với
    "tín hiệu bị tín hiệu khác trùm lên".

Ngoài ra mỗi dòng đều có ``so_cap_doc_quyen``: số cặp mà **chỉ** tín hiệu đó
bắt được, không tín hiệu nào khác bắt. Đây là con số giải thích delta ≈ 0 ở
leave-one-out, và là con số nên đưa vào bảng Chương 4.

Lưu ý tổng hợp: IR có sàn ``1/n`` nên **không** lấy trung bình cộng IR giữa
các Claim có số nguồn khác nhau. Ở đây IR tổng hợp luôn là ``ΣEEC / Σn``,
nhất quán với ``evaluation/metrics.py::mean_independence_ratio``.

Module này KHÔNG gọi LLM và KHÔNG ra mạng: nó chạy lại bước 4-5 trên bằng
chứng đã có (từ ``runs/*.json`` hoặc từ dữ liệu test), nên chạy được nhiều
lần với chi phí bằng không.
"""
from __future__ import annotations

import csv
import io
from collections import defaultdict
from itertools import combinations
from typing import Iterable, Mapping, Optional, Sequence

from pydantic import BaseModel, Field

from ..config import EvidenceMergingConfig
from ..evidence.dependency_graph import build_dependency_graph, extract_clusters
from ..evidence.metrics import CLUSTER_DESIGN_EFFECT, compute_evidence_metrics
from ..models.schemas import ExtractedEvidence, Source

TEN_CAC_TIN_HIEU: tuple[str, ...] = (
    "near_duplicate_same_language",
    "republish_or_syndication",
    "citation_or_quote",
    "citation_metadata",
    "cross_lingual_equivalence",
    "common_source",
)
"""Khoá của ``EvidenceMergingConfig.enable_signals``, theo đúng thứ tự
``build_dependency_graph`` gọi chúng."""

DAY_DU = "day_du"
KHONG_TIN_HIEU = "khong_tin_hieu"


class KetQuaCauHinh(BaseModel):
    """Một dòng kết quả ablation = một cấu hình bật/tắt tín hiệu."""

    ten_cau_hinh: str
    tin_hieu_bat: list[str]
    so_claim: int
    tong_nguon: int
    """Σn — tổng số bằng chứng trên mọi Claim (mẫu số của IR tổng hợp)."""
    tong_eec: float
    ir_tong_hop: float
    """ΣEEC / Σn. Không phải trung bình cộng IR từng Claim — xem docstring."""
    so_canh: int
    so_cap_phu_thuoc: int
    """Số CẶP có ít nhất một cạnh. Khác ``so_canh`` khi nhiều tín hiệu cùng
    bắt một cặp — chênh lệch giữa hai số này chính là mức chồng lấn."""
    so_canh_theo_tin_hieu: dict[str, int] = Field(default_factory=dict)
    so_cap_doc_quyen: int = 0
    """Số cặp mà chỉ riêng tín hiệu bị cắt bỏ/được bật bắt được. Chỉ có ý
    nghĩa ở chế độ ``bo_tung_cai`` và ``chi_mot_cai``."""
    so_cum: int = 0
    delta_eec: float = 0.0
    """So với cấu hình ``day_du``. Dương = cấu hình này cho EEC CAO hơn, tức
    là bỏ tín hiệu đi làm hệ thống coi nguồn độc lập hơn thực tế."""
    delta_ir: float = 0.0


def nhom_theo_claim(
    evidence: Iterable[ExtractedEvidence],
) -> dict[str, list[ExtractedEvidence]]:
    """Gom bằng chứng theo ``claim_id``.

    Đồ thị phụ thuộc phải dựng RIÊNG cho từng Claim: hai bằng chứng của hai
    Claim khác nhau có thể trùng văn bản mà vẫn không nói gì về tính độc lập
    của Claim nào cả.
    """
    nhom: dict[str, list[ExtractedEvidence]] = defaultdict(list)
    for e in evidence:
        nhom[e.claim_id].append(e)
    return dict(nhom)


def _config_voi_tin_hieu(
    config: EvidenceMergingConfig, bat: Sequence[str]
) -> EvidenceMergingConfig:
    """Bản sao config chỉ bật đúng các tín hiệu trong ``bat``.

    Ghi tường minh cả khoá tắt (``False``) chứ không xoá khoá, vì
    ``build_dependency_graph`` mặc định ``True`` cho khoá vắng mặt.
    """
    moi = config.model_copy(deep=True)
    moi.enable_signals = {ten: (ten in bat) for ten in TEN_CAC_TIN_HIEU}
    return moi


def _cap(a: str, b: str) -> tuple[str, str]:
    return (a, b) if a <= b else (b, a)


def _chay_mot_cau_hinh(
    ten: str,
    bat: Sequence[str],
    nhom: Mapping[str, list[ExtractedEvidence]],
    sources: Sequence[Source],
    config: EvidenceMergingConfig,
    formula: str,
    edge_threshold: float = 0.5,
) -> tuple[KetQuaCauHinh, dict[str, set[tuple[str, str]]]]:
    cfg = _config_voi_tin_hieu(config, bat)
    tong_eec = 0.0
    tong_nguon = 0
    so_canh = 0
    so_cum = 0
    canh_theo_tin_hieu: dict[str, int] = {t: 0 for t in bat}
    cap_theo_tin_hieu: dict[str, set[tuple[str, str]]] = defaultdict(set)
    moi_cap: set[tuple[str, str]] = set()

    for claim_id, ev in sorted(nhom.items()):
        graph, canh = build_dependency_graph(list(ev), list(sources), cfg)
        m = compute_evidence_metrics(
            claim_id, [e.id for e in ev], graph, formula=formula,
            edge_threshold=edge_threshold,
        )
        tong_eec += m.effective_evidence_count
        tong_nguon += m.raw_source_count
        so_cum += len(extract_clusters(graph, claim_id))
        so_canh += len(canh)
        for c in canh:
            canh_theo_tin_hieu[c.signal.value] = (
                canh_theo_tin_hieu.get(c.signal.value, 0) + 1
            )
            cap = _cap(c.source_a, c.source_b)
            cap_theo_tin_hieu[c.signal.value].add(cap)
            moi_cap.add(cap)

    return (
        KetQuaCauHinh(
            ten_cau_hinh=ten,
            tin_hieu_bat=list(bat),
            so_claim=len(nhom),
            tong_nguon=tong_nguon,
            tong_eec=tong_eec,
            ir_tong_hop=(tong_eec / tong_nguon) if tong_nguon else 0.0,
            so_canh=so_canh,
            so_cap_phu_thuoc=len(moi_cap),
            so_canh_theo_tin_hieu=canh_theo_tin_hieu,
            so_cum=so_cum,
        ),
        dict(cap_theo_tin_hieu),
    )


def chay_ablation(
    nhom: Mapping[str, list[ExtractedEvidence]],
    sources: Sequence[Source],
    config: Optional[EvidenceMergingConfig] = None,
    *,
    formula: str = CLUSTER_DESIGN_EFFECT,
    tin_hieu: Sequence[str] = TEN_CAC_TIN_HIEU,
    edge_threshold: float = 0.5,
) -> list[KetQuaCauHinh]:
    """Chạy đủ ba chế độ và trả về bảng kết quả.

    Thứ tự dòng: ``day_du`` → ``bo:<tín hiệu>`` (mỗi tín hiệu một dòng) →
    ``chi:<tín hiệu>`` → ``khong_tin_hieu``. Dòng cuối là mốc "không gộp gì
    cả", ở đó EEC = n và IR = 1 theo định nghĩa — nó cho biết toàn bộ hệ
    thống tín hiệu kéo EEC xuống bao nhiêu.
    """
    config = config or EvidenceMergingConfig()
    tin_hieu = list(tin_hieu)

    day_du, cap_day_du = _chay_mot_cau_hinh(
        DAY_DU, tin_hieu, nhom, sources, config, formula, edge_threshold
    )
    ket_qua = [day_du]

    # Cặp chỉ một tín hiệu duy nhất bắt được, tính trên cấu hình đầy đủ.
    doc_quyen: dict[str, int] = {}
    for t in tin_hieu:
        cua_no = cap_day_du.get(t, set())
        cua_nguoi_khac: set[tuple[str, str]] = set()
        for khac, caps in cap_day_du.items():
            if khac != t:
                cua_nguoi_khac |= caps
        doc_quyen[t] = len(cua_no - cua_nguoi_khac)

    for t in tin_hieu:
        con_lai = [x for x in tin_hieu if x != t]
        dong, _ = _chay_mot_cau_hinh(
            f"bo:{t}", con_lai, nhom, sources, config, formula, edge_threshold
        )
        dong.so_cap_doc_quyen = doc_quyen[t]
        ket_qua.append(dong)

    for t in tin_hieu:
        dong, _ = _chay_mot_cau_hinh(
            f"chi:{t}", [t], nhom, sources, config, formula, edge_threshold
        )
        dong.so_cap_doc_quyen = doc_quyen[t]
        ket_qua.append(dong)

    khong, _ = _chay_mot_cau_hinh(
        KHONG_TIN_HIEU, [], nhom, sources, config, formula, edge_threshold
    )
    ket_qua.append(khong)

    for dong in ket_qua:
        dong.delta_eec = dong.tong_eec - day_du.tong_eec
        dong.delta_ir = dong.ir_tong_hop - day_du.ir_tong_hop
    return ket_qua


COT_CSV = (
    "ten_cau_hinh",
    "so_claim",
    "tong_nguon",
    "tong_eec",
    "ir_tong_hop",
    "so_canh",
    "so_cap_phu_thuoc",
    "so_cap_doc_quyen",
    "so_cum",
    "delta_eec",
    "delta_ir",
)


def bang_csv(ket_qua: Sequence[KetQuaCauHinh]) -> str:
    """Bảng CSV để dán thẳng vào Chương 4 (BOM UTF-8 cho Excel tiếng Việt)."""
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(COT_CSV)
    for d in ket_qua:
        writer.writerow(
            [
                d.ten_cau_hinh,
                d.so_claim,
                d.tong_nguon,
                f"{d.tong_eec:.4f}",
                f"{d.ir_tong_hop:.4f}",
                d.so_canh,
                d.so_cap_phu_thuoc,
                d.so_cap_doc_quyen,
                d.so_cum,
                f"{d.delta_eec:+.4f}",
                f"{d.delta_ir:+.4f}",
            ]
        )
    return "\ufeff" + buf.getvalue()


def cap_chong_lan(
    nhom: Mapping[str, list[ExtractedEvidence]],
    sources: Sequence[Source],
    config: Optional[EvidenceMergingConfig] = None,
) -> dict[tuple[str, str], int]:
    """Đếm số cặp tín hiệu cùng bắt một cặp bằng chứng.

    Dùng để giải thích vì sao leave-one-out của một tín hiệu cho delta nhỏ:
    nếu ``(near_duplicate_same_language, republish_or_syndication)`` chồng
    lên nhau ở hầu hết các cặp thì bỏ một trong hai gần như không đổi gì.
    """
    config = config or EvidenceMergingConfig()
    cfg = _config_voi_tin_hieu(config, TEN_CAC_TIN_HIEU)
    cap_theo_tin_hieu: dict[str, set[tuple[str, str]]] = defaultdict(set)
    for ev in nhom.values():
        _, canh = build_dependency_graph(list(ev), list(sources), cfg)
        for c in canh:
            cap_theo_tin_hieu[c.signal.value].add(_cap(c.source_a, c.source_b))
    return {
        (a, b): len(cap_theo_tin_hieu[a] & cap_theo_tin_hieu[b])
        for a, b in combinations(sorted(cap_theo_tin_hieu), 2)
    }
