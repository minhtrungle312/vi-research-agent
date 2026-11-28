"""Kiểm một lần chạy có phát lại TRÚNG snapshot hay không.

Lần chạy qua CLI không lưu số liệu từng bước, nên ``so_truy_van_thieu_snapshot``
không có trong ``runs/<id>.json``. Script này dựng lại con số đó: so từng truy
vấn trong ``query_log`` của lần chạy với các truy vấn đã ghi trong thư mục
snapshot (mỗi tệp snapshot lưu nguyên văn ``query``).

Cách dùng (từ gốc repo):
    python scripts/kiem_phat_lai.py                 # lần chạy mới nhất
    python scripts/kiem_phat_lai.py <run_id>
    python scripts/kiem_phat_lai.py <run_id> --snapshot data/snapshots/mac_dinh
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
# loại trong query_log → thư mục con của snapshot
THU_MUC_THEO_LOAI = {"tim_kiem": "tavily", "hoc_thuat": "openalex"}


def _truy_van_trong_snapshot(thu_muc: Path) -> dict[str, set[str]]:
    ra: dict[str, set[str]] = defaultdict(set)
    for tep in thu_muc.glob("*/*.json"):
        try:
            q = json.loads(tep.read_text(encoding="utf-8")).get("query")
        except (OSError, json.JSONDecodeError):
            continue
        if q:
            ra[tep.parent.name].add(q)
    return ra


def kiem(run_path: Path, thu_muc_snapshot: Path) -> dict:
    run = json.loads(run_path.read_text(encoding="utf-8"))
    state = run.get("state") or {}
    snap = _truy_van_trong_snapshot(thu_muc_snapshot)
    theo_loai: dict[str, Counter] = defaultdict(Counter)
    truot: list[tuple[str, str]] = []
    for muc in state.get("query_log") or []:
        loai = muc.get("loai")
        thu_muc = THU_MUC_THEO_LOAI.get(loai)
        if thu_muc is None:  # tải toàn văn: không đi qua snapshot tìm kiếm
            continue
        if muc.get("noi_dung") in snap.get(thu_muc, set()):
            theo_loai[loai]["trung"] += 1
        else:
            theo_loai[loai]["truot"] += 1
            truot.append((loai, muc.get("noi_dung") or ""))
    cfg = run.get("config_snapshot") or {}
    return {
        "run_id": run.get("run_id"),
        "report_llm": (run.get("model_versions") or {}).get("report_llm"),
        "che_do_snapshot": (cfg.get("snapshot") or {}).get("che_do"),
        "so_vong": state.get("so_vong"),
        "so_nguon": len(state.get("sources") or []),
        "so_cau_bao_cao": len(((state.get("report") or {}).get("statements")) or []),
        "theo_loai": {k: dict(v) for k, v in theo_loai.items()},
        "truot": truot,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("run_id", nargs="?")
    ap.add_argument("--snapshot", default=str(GOC / "data/snapshots/mac_dinh"))
    a = ap.parse_args(argv)
    runs = GOC / "runs"
    if a.run_id:
        p = runs / f"{a.run_id}.json"
        if not p.exists():
            p = runs / "do_dang" / f"{a.run_id}.json"
    else:
        ung_vien = list(runs.glob("*.json")) + list((runs / "do_dang").glob("*.json"))
        p = max(ung_vien, key=lambda x: x.stat().st_mtime) if ung_vien else None
    if not p or not p.exists():
        print("Không tìm thấy lần chạy nào trong runs/.")
        return 1
    kq = kiem(p, Path(a.snapshot))
    print(f"Lần chạy : {kq['run_id']}  ({p.relative_to(GOC).as_posix()})")
    print(f"Mô hình  : {kq['report_llm']}  | snapshot: {kq['che_do_snapshot']}")
    print(f"Kết quả  : {kq['so_vong']} vòng, {kq['so_nguon']} nguồn, {kq['so_cau_bao_cao']} câu trong báo cáo")
    tong_truot = 0
    for loai, d in kq["theo_loai"].items():
        tong = d.get("trung", 0) + d.get("truot", 0)
        tong_truot += d.get("truot", 0)
        print(f"  {loai:<10} trúng {d.get('trung', 0)}/{tong}, trượt {d.get('truot', 0)}")
    if kq["truot"]:
        print("Truy vấn TRƯỢT snapshot (phát lại trả rỗng cho các truy vấn này):")
        for loai, q in kq["truot"][:15]:
            print(f"  - [{loai}] {q}")
    if kq["che_do_snapshot"] == "phat_lai":
        print("=> PHÁT LẠI KHỚP HOÀN TOÀN." if tong_truot == 0 else
              f"=> PHÁT LẠI KHÔNG KHỚP: {tong_truot} truy vấn không có trong snapshot.")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
