"""TN4 offline — mô phỏng các điều kiện dừng trên MỘT lần chạy đủ vòng (13/11/2026).

Ý tưởng: lần chạy ở chế độ ghi snapshot (``workflow_limits.ghi_du_vong``) luôn
chạy đủ ``max_search_rounds`` vòng. Nguồn và bằng chứng được nối thêm theo
từng vòng (orchestrator: ``state.sources.extend`` / ``state.evidence.extend``)
và ``vong_log`` ghi số nguồn / bằng chứng mới mỗi vòng, nên trạng thái "sau
vòng r" dựng lại được bằng cách cắt danh sách. Mỗi điều kiện dừng chỉ quyết
định DỪNG Ở VÒNG NÀO; chỉ số bằng chứng (EEC, độ phủ) và chi phí (truy vấn
tìm kiếm, lượt bóc tách) tính trên trạng thái của vòng đó, với θ hiện hành.

Giới hạn (phải ghi trong luận văn):
* Không đo chất lượng BÁO CÁO theo từng điều kiện — bước 6 chỉ viết một lần.
* Một bản ghi cho mỗi câu hỏi: không có phương sai giữa các lần chạy lặp.
* Nhận định của vòng r lấy từ nhận định CUỐI (bước 4 gộp lại mỗi vòng), chỉ
  giữ bằng chứng đã có ở vòng r — xấp xỉ, vì ranh giới gộp có thể khác chút.
* Truy vấn vòng sau do mô hình sinh từ trạng thái vòng trước của CHÍNH lần
  chạy này — đúng với mọi điều kiện, vì chúng chỉ khác nhau ở chỗ dừng.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

DIEU_KIEN = ("co_dinh_1", "co_dinh_2", "co_dinh_3", "du_nguon", "lien_quan", "bao_hoa_eec", "eec_nhanh_nguon")


@dataclass
class TrangThaiVong:
    vong: int
    so_nguon: int
    so_bang_chung: int
    so_nhan_dinh: int
    do_phu: float
    ty_le_eec2: float
    ty_le_eec3: float
    so_nhanh_co_eec2: int
    so_nhanh: int
    so_nhanh_thieu_nguon: int
    diem_lien_quan: Optional[float]
    so_truy_van_tim: int
    so_luot_boc_tach: int


@dataclass
class KetQuaCau:
    run_id: str
    truy_van: str
    vong: list[TrangThaiVong] = field(default_factory=list)
    dung: dict = field(default_factory=dict)


def _ranh_gioi(vong_log, n_nguon, n_bc):
    tn = tb = 0
    ra = []
    for v in vong_log:
        tn += v.so_nguon_moi
        tb += v.so_bang_chung_moi
        ra.append((tn, tb))
    if ra and ra[-1] != (n_nguon, n_bc):
        raise ValueError(f"vong_log không khớp số nguồn/bằng chứng: {ra[-1]} ≠ {(n_nguon, n_bc)}")
    return ra


_URL_BOC = re.compile(r"--- Nội dung tài liệu \((.*?)\) ---")


def _luot_boc_tach_theo_vong(llm_jsonl: Optional[Path], vong_cua_url: dict[str, int]) -> dict[int, int]:
    import json

    dem: dict[int, int] = {}
    if llm_jsonl is None or not Path(llm_jsonl).exists():
        return dem
    for l in Path(llm_jsonl).read_text(encoding="utf-8").split("\n"):
        if not l.strip():
            continue
        x = json.loads(l)
        if x.get("buoc") != 3:
            continue
        m = _URL_BOC.search(json.dumps(x.get("messages") or [], ensure_ascii=False))
        v = vong_cua_url.get(m.group(1)) if m else None
        if v is not None:
            dem[v] = dem.get(v, 0) + 1
    return dem


def mo_phong_run(state, config, *, llm_jsonl: Optional[Path] = None, run_id: str = "") -> KetQuaCau:
    from ..pipeline.step4_evidence_merging import merge_evidence
    from ..pipeline.step5_evidence_evaluation import evaluate_evidence
    from ..pipeline.vong_nghien_cuu import do_phu_eec, tim_nhanh_thieu

    wl = config.workflow_limits
    k = wl.eec_muc_tieu
    rg = _ranh_gioi(state.vong_log, len(state.sources), len(state.evidence))
    vong_cua_url: dict[str, int] = {}
    dau = 0
    for r, (tn, _) in enumerate(rg, 1):
        for s in state.sources[dau:tn]:
            vong_cua_url.setdefault(s.url, r)
        dau = tn
    boc = _luot_boc_tach_theo_vong(llm_jsonl, vong_cua_url)
    kq = KetQuaCau(run_id=run_id, truy_van=state.plan.original_query if state.plan else "")
    for r, (tn, tb) in enumerate(rg, 1):
        nguon = state.sources[:tn]
        bc = state.evidence[:tb]
        co = {e.id for e in bc}
        claims = [c.model_copy(update={"evidence_ids": [i for i in c.evidence_ids if i in co]})
                  for c in state.claims]
        claims = [c for c in claims if c.evidence_ids]
        graph, _, cum = merge_evidence(claims, bc, nguon, config.evidence_merging)
        met = evaluate_evidence(claims, graph, cum, formula=config.evidence_metrics.formula,
                                edge_threshold=config.evidence_metrics.edge_threshold)
        eec = {m.claim_id: m.effective_evidence_count for m in met}
        nhanh2 = {c.sub_query_id for c in claims if eec.get(c.id, 0) >= 2}
        sq = state.plan.sub_queries if state.plan else []
        kq.vong.append(TrangThaiVong(
            vong=r, so_nguon=tn, so_bang_chung=tb, so_nhan_dinh=len(claims),
            do_phu=do_phu_eec(state.plan, claims, met, k, wl.so_nhan_dinh_trong_yeu_moi_nhanh) if sq else 0.0,
            ty_le_eec2=(sum(v >= 2 for v in eec.values()) / len(eec)) if eec else 0.0,
            ty_le_eec3=(sum(v >= 3 for v in eec.values()) / len(eec)) if eec else 0.0,
            so_nhanh_co_eec2=len(nhanh2 & {q.id for q in sq}), so_nhanh=len(sq),
            so_nhanh_thieu_nguon=len(tim_nhanh_thieu(state.plan, claims, bc, wl.min_sources_per_sub_query)) if sq else 0,
            diem_lien_quan=state.vong_log[r - 1].diem_lien_quan_vong,
            so_truy_van_tim=sum(1 for q in state.query_log if q.vong <= r and q.loai in ("tim_kiem", "tim_kiem_domain")),
            so_luot_boc_tach=sum(boc.get(i, 0) for i in range(1, r + 1)),
        ))
    kq.dung = quyet_dinh_dung(kq.vong, nguong_bao_hoa=wl.nguong_bao_hoa, nguong_lien_quan=wl.nguong_dung_lien_quan)
    return kq


def quyet_dinh_dung(vong: list[TrangThaiVong], *, nguong_bao_hoa: float, nguong_lien_quan: float, so_vong_toi_thieu: int = 2) -> dict[str, int]:
    """Vòng dừng của từng điều kiện — cùng logic với orchestrator (vòng chạy
    hết rồi mới xét; vòng cuối = trần)."""
    n = len(vong)
    ra = {f"co_dinh_{i}": min(i, n) for i in (1, 2, 3)}
    ra["du_nguon"] = next((v.vong for v in vong if v.so_nhanh_thieu_nguon == 0), n)
    ra["lien_quan"] = next((v.vong for v in vong if v.diem_lien_quan is None or v.diem_lien_quan < nguong_lien_quan), n)
    bh = n
    for i, v in enumerate(vong):
        if v.do_phu >= 0.999 or (i > 0 and v.do_phu - vong[i - 1].do_phu < nguong_bao_hoa):
            bh = v.vong
            break
    ra["bao_hoa_eec"] = bh
    # 14/11/2026: EEC chọn nhánh, dừng khi mọi nhánh đủ nguồn, xét từ vòng
    # so_vong_toi_thieu (= workflow_limits.so_vong_toi_thieu_dung).
    ra["eec_nhanh_nguon"] = next((v.vong for v in vong if v.vong >= so_vong_toi_thieu and v.so_nhanh_thieu_nguon == 0), n)
    return ra
