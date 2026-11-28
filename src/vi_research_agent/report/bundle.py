"""Hợp đồng giữa LỚP LÕI (tìm kiếm - bóc tách - chấm bằng chứng) và LỚP BÁO
CÁO (soạn, kiểm, xuất bản).

Vì sao cần một kiểu riêng thay vì truyền thẳng ``PipelineState``:

* ``PipelineState`` là bộ tích luỹ của orchestrator — nó chứa cả báo cáo đã
  soạn. Nếu lớp báo cáo nhận nguyên nó thì ranh giới hai lớp chỉ tồn tại trên
  slide, và không có gì ngăn một hàm soạn thảo đọc ngược vào báo cáo trước.
* Bundle tuần tự hoá được và KHÔNG chứa báo cáo. Chạy lõi một lần, ghi
  bundle, rồi thử bao nhiêu biến thể soạn thảo cũng được mà không tốn thêm
  một lượt tìm kiếm nào — và mọi biến thể đem so sánh đều đứng trên đúng một
  tập bằng chứng. Đây là điều kiện để phần thực nghiệm so được các cấu hình
  báo cáo với nhau.
* Nó ép ra một danh sách tường minh những gì lớp báo cáo được phép biết. Mục
  phương pháp chỉ nói được "đã tìm như thế nào" nếu nhật ký truy vấn nằm
  trong hợp đồng này; ngược lại, thứ gì không có ở đây thì lớp ngoài không
  được bịa ra.

``phien_ban`` để bundle cũ đọc lại được sau khi lược đồ đổi: các lần chạy đã
lưu trong ``runs/`` là dữ liệu thực nghiệm, không phải file tạm.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional

from pydantic import BaseModel, Field

from ..config import AppConfig
from ..models.schemas import (
    Claim,
    DependencyEdge,
    EvidenceConflict,
    EvidenceMetrics,
    ExtractedEvidence,
    PipelineState,
    ResearchPlan,
    Source,
    SourceTrustProfile,
    ThongKeBocTach,
    TruyVanDaPhat,
)

PHIEN_BAN_BUNDLE = 1


class NganSachDaDung(BaseModel):
    """Chi phí THẬT của lần chạy — khác với giới hạn trong cấu hình."""

    so_buoc: int = 0
    so_truy_van: int = 0


class EvidenceBundle(BaseModel):
    """Toàn bộ những gì lớp báo cáo được phép nhìn thấy."""

    phien_ban: int = PHIEN_BAN_BUNDLE
    run_id: Optional[str] = None
    tao_luc: Optional[str] = None
    truy_van_goc: str = ""

    plan: Optional[ResearchPlan] = None
    sources: list[Source] = Field(default_factory=list)
    claims: list[Claim] = Field(default_factory=list)
    evidence: list[ExtractedEvidence] = Field(default_factory=list)
    dependency_edges: list[DependencyEdge] = Field(default_factory=list)
    metrics: list[EvidenceMetrics] = Field(default_factory=list)
    source_profiles: list[SourceTrustProfile] = Field(default_factory=list)
    conflicts: list[EvidenceConflict] = Field(default_factory=list)

    query_log: list[TruyVanDaPhat] = Field(default_factory=list)
    extraction_stats: Optional[ThongKeBocTach] = None
    ngan_sach: NganSachDaDung = Field(default_factory=NganSachDaDung)

    model_versions: dict[str, str] = Field(default_factory=dict)
    nguong: dict[str, float] = Field(default_factory=dict)
    """Các ngưỡng đã DÙNG khi chạy (EEC cảnh báo, tương đồng gộp nhận định).
    Báo cáo phải in được chúng: một con số EEC không kèm ngưỡng thì người đọc
    không biết 'thấp' nghĩa là gì."""

    # --- tra cứu, dùng khắp lớp báo cáo ---

    def nguon_theo_id(self) -> dict[str, Source]:
        return {s.id: s for s in self.sources}

    def bang_chung_theo_id(self) -> dict[str, ExtractedEvidence]:
        return {e.id: e for e in self.evidence}

    def bang_chung_theo_nhan_dinh(self) -> dict[str, list[ExtractedEvidence]]:
        theo: dict[str, list[ExtractedEvidence]] = {}
        for e in self.evidence:
            theo.setdefault(e.claim_id, []).append(e)
        return theo

    def chi_so_theo_nhan_dinh(self) -> dict[str, EvidenceMetrics]:
        return {m.claim_id: m for m in self.metrics}

    def ho_so_theo_url(self) -> dict[str, SourceTrustProfile]:
        return {h.url: h for h in self.source_profiles}


def _nguong(config: AppConfig) -> dict[str, float]:
    return {
        "eec_canh_bao": float(config.report.eec_warning_threshold),
        "gop_nhan_dinh": float(config.claim_deduplication.similarity_threshold),
    }


def _model_versions(config: AppConfig) -> dict[str, str]:
    return {
        "report_llm": f"{config.llm.report.provider}:{config.llm.report.model}",
        "scoring_llm": f"{config.llm.scoring.provider}:{config.llm.scoring.model}",
        "embedding_model": config.embedding.model,
    }


def tu_state(
    state: PipelineState,
    config: AppConfig,
    *,
    truy_van_goc: str = "",
    run_id: Optional[str] = None,
) -> EvidenceBundle:
    """Đóng gói trạng thái pipeline thành bundle.

    Báo cáo trong ``state`` bị BỎ có chủ đích — xem docstring đầu module.
    """
    plan = state.plan
    return EvidenceBundle(
        run_id=run_id,
        tao_luc=datetime.now(timezone.utc).isoformat(),
        truy_van_goc=truy_van_goc or (plan.original_query if plan else ""),
        plan=plan,
        sources=state.sources,
        claims=state.claims,
        evidence=state.evidence,
        dependency_edges=state.dependency_edges,
        metrics=state.metrics,
        source_profiles=state.source_profiles,
        conflicts=state.conflicts,
        query_log=state.query_log,
        extraction_stats=state.extraction_stats,
        ngan_sach=NganSachDaDung(
            so_buoc=state.steps_taken, so_truy_van=state.queries_issued
        ),
        model_versions=_model_versions(config),
        nguong=_nguong(config),
    )


def tu_run_log(payload: dict[str, Any]) -> EvidenceBundle:
    """Dựng bundle từ một file trong ``runs/``.

    Cho phép soạn lại báo cáo từ các lần chạy ĐÃ CÓ — kể cả những lần chạy
    trước khi có lớp báo cáo — mà không gọi lại tìm kiếm. Các trường mới
    (nhật ký truy vấn, phễu bóc tách) sẽ rỗng với log cũ; lớp báo cáo phải
    chịu được điều đó thay vì sập.
    """
    state = PipelineState.model_validate(payload.get("state") or {})
    cfg_snapshot = payload.get("config_snapshot") or {}
    bundle = EvidenceBundle(
        run_id=payload.get("run_id"),
        tao_luc=payload.get("saved_at"),
        truy_van_goc=state.plan.original_query if state.plan else "",
        plan=state.plan,
        sources=state.sources,
        claims=state.claims,
        evidence=state.evidence,
        dependency_edges=state.dependency_edges,
        metrics=state.metrics,
        source_profiles=state.source_profiles,
        conflicts=state.conflicts,
        query_log=state.query_log,
        extraction_stats=state.extraction_stats,
        ngan_sach=NganSachDaDung(
            so_buoc=state.steps_taken, so_truy_van=state.queries_issued
        ),
        model_versions=payload.get("model_versions") or {},
    )
    bao_cao_cfg = cfg_snapshot.get("report") or {}
    if "eec_warning_threshold" in bao_cao_cfg:
        bundle.nguong["eec_canh_bao"] = float(bao_cao_cfg["eec_warning_threshold"])
    gop_cfg = cfg_snapshot.get("claim_deduplication") or {}
    if "similarity_threshold" in gop_cfg:
        bundle.nguong["gop_nhan_dinh"] = float(gop_cfg["similarity_threshold"])
    return bundle


def ghi(bundle: EvidenceBundle, path: Path) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(bundle.model_dump(mode="json"), f, ensure_ascii=False, indent=2)
    return path


def doc(path: Path) -> EvidenceBundle:
    with open(path, "r", encoding="utf-8") as f:
        du_lieu = json.load(f)
    if du_lieu.get("phien_ban", 1) > PHIEN_BAN_BUNDLE:
        raise ValueError(
            f"Bundle phiên bản {du_lieu.get('phien_ban')} mới hơn mã hiện tại "
            f"({PHIEN_BAN_BUNDLE}) — cập nhật mã trước khi đọc."
        )
    return EvidenceBundle.model_validate(du_lieu)
