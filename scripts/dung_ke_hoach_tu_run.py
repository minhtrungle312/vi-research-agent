"""Dựng snapshot quỹ đạo truy vấn (kế hoạch + truy vấn từng vòng) từ một lần
chạy ``ghi`` CŨ — lần ghi trước 07/11/2026 chưa lưu phần này nên phát lại trượt.

Kế hoạch lấy từ ``state.plan``. Truy vấn vòng ≥ 2 lấy từ ``vong_log``; ``id``
nhánh của chúng lấy từ phản hồi mô hình viết lại trong ``runs/<id>.llm.jsonl``
(hoặc, với truy vấn dự phòng không qua mô hình, từ nhánh có câu trùng phần đầu).

Cách dùng (từ gốc repo):
    python scripts/dung_ke_hoach_tu_run.py 20261017T133546Z-b5f50f26
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "src"))

from vi_research_agent.llm._json_utils import extract_json  # noqa: E402
from vi_research_agent.models.schemas import ResearchPlan, SubQuery  # noqa: E402
from vi_research_agent.search.snapshot_ke_hoach import SoKeHoach  # noqa: E402


def _id_tu_nhat_ky(llm_log: Path) -> dict[str, str]:
    """Câu truy vấn viết lại → id nhánh, đọc từ các lượt gọi mô hình viết lại."""
    ra: dict[str, str] = {}
    if not llm_log.exists():
        return ra
    for dong in llm_log.read_text(encoding="utf-8").split("\n"):
        if not dong.strip():
            continue
        rec = json.loads(dong)
        raw = rec.get("response_raw") or ""
        if '"truy_van"' not in raw:
            continue
        try:
            p = extract_json(raw)
        except Exception:  # noqa: BLE001 — phản hồi hỏng thì bỏ qua
            continue
        for q in (p or {}).get("truy_van") or []:
            if q.get("id") and q.get("truy_van"):
                ra[q["truy_van"].strip()] = q["id"]
    return ra


def dung(run_id: str, thu_muc_snapshot: str | None = None) -> tuple[Path, list[str]]:
    run = json.loads((GOC / "runs" / f"{run_id}.json").read_text(encoding="utf-8"))
    state = run["state"]
    cfg_snap = (run.get("config_snapshot") or {}).get("snapshot") or {}
    if cfg_snap.get("che_do") != "ghi":
        raise SystemExit(f"{run_id} không chạy ở chế độ ghi (che_do={cfg_snap.get('che_do')}).")
    thu_muc = Path(thu_muc_snapshot or cfg_snap.get("thu_muc") or "data/snapshots/mac_dinh")
    if not thu_muc.is_absolute():
        thu_muc = GOC / thu_muc
    plan = ResearchPlan.model_validate(state["plan"])
    cau_hoi = plan.original_query
    so = SoKeHoach(thu_muc, "ghi")
    so.luu_ke_hoach(cau_hoi, plan)

    id_theo_cau = _id_tu_nhat_ky(GOC / "runs" / f"{run_id}.llm.jsonl")
    uu_tien = {q.id: q.priority for q in plan.sub_queries}
    canh_bao: list[str] = []
    for v in state.get("vong_log") or []:
        if v.get("vong", 1) < 2 or not v.get("truy_van_moi"):
            continue
        ds: list[SubQuery] = []
        for cau in v["truy_van_moi"]:
            qid = id_theo_cau.get(cau.strip()) or next(
                (q.id for q in plan.sub_queries if cau.startswith(q.text)), None
            )
            if qid is None:
                canh_bao.append(f"vòng {v['vong']}: không tìm được id nhánh cho '{cau}' — bỏ qua")
                continue
            ds.append(SubQuery(id=qid, text=cau, priority=uu_tien.get(qid, 1)))
        if ds:
            so.luu_truy_van_vong(cau_hoi, v["vong"], ds)
    return so._tep(cau_hoi), canh_bao


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2:
        print(__doc__)
        raise SystemExit(1)
    tep, cb = dung(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    d = json.loads(tep.read_text(encoding="utf-8"))
    print(f"Đã ghi {tep.relative_to(GOC).as_posix()}: {len(d['plan']['sub_queries'])} truy vấn con, "
          f"vòng đã lưu: {sorted(d['vong'])}")
    for c in cb:
        print("CẢNH BÁO:", c)
