"""Độ phủ và độ chính xác của bộ phát hiện phụ thuộc — sinh Bảng 6.5 và 6.6 (19/11/2026).

    python scripts/tn2_do_phu.py
    python scripts/tn2_do_phu.py --dot phat_lai50 --ra ket_qua/tn2/do_phu.json

Câu hỏi khác với Bảng 6.4 (F1/MCC): trong các quan hệ phụ thuộc mà NGƯỜI gán xác
nhận, đồ thị phụ thuộc của chính lần chạy bắt được bao nhiêu, và mỗi tín hiệu
đúng bao nhiêu phần.

Quy ước khớp cặp — quan trọng: cạnh được khớp với cặp nhãn theo **id nguồn trong
phạm vi từng lần chạy**. Không khớp theo cặp URL trên từ điển toàn cục: hai câu
hỏi khác nhau có thể cùng dùng hai URL đó, và một cạnh của câu này sẽ bị gán
nhầm cho cặp của câu kia (lỗi đã gặp ở scripts/do_tin_hieu_provenance.py, sửa
19/11/2026; nó làm độ nhạy báo thừa 0,617 thay vì 0,610).

``edge.source_a/source_b`` là id BẰNG CHỨNG, không phải id nguồn — phải tra qua
``evidence.source_id`` trước khi so với ``sa``/``sb`` của cặp.
"""
from __future__ import annotations

import argparse
import gc
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]

PHU_THUOC = {"D2", "D3", "D4"}   # mặc định; --nguong-nhan D3 đổi thành {"D3", "D4"}
TEN_TIN_HIEU = {
    "common_source": "Cùng nguồn gốc",
    "near_duplicate_same_language": "Trùng lặp gần, cùng ngôn ngữ",
    "cross_lingual_equivalence": "Tương đương xuyên ngữ",
    "citation_or_quote": "Trích dẫn lại",
    "republish_or_syndication": "Đăng lại, phát hành lại",
}


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    tam = (p + z * z / (2 * n)) / d
    nua = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (round(tam - nua, 3), round(tam + nua, 3))


def nap(dot: str, dac_trung: Path, nhan_chot: Path) -> tuple[dict, dict, dict]:
    """-> (nhãn chốt theo cap_id, đặc trưng cặp, tín hiệu đã kích hoạt theo cap_id)."""
    DT = json.loads(dac_trung.read_text(encoding="utf-8"))
    nhan = {
        k: (v[0] if isinstance(v, (list, tuple)) else v)
        for k, v in json.loads(nhan_chot.read_text(encoding="utf-8"))["tn2_test"].items()
    }
    run_cua = {}
    for dong in (GOC / f"ket_qua/hang_loat/{dot}/tien_do.jsonl").read_text(encoding="utf-8").splitlines():
        if dong.strip():
            r = json.loads(dong)
            if r.get("trang_thai") == "xong":
                run_cua[r["run_id"]] = r["id"]
    tin_hieu: dict[str, set] = defaultdict(set)
    for rid in sorted({DT[c]["run_id"] for c in nhan if c in DT}):
        if rid not in run_cua:
            continue
        state = json.loads((GOC / f"runs/{rid}.json").read_text(encoding="utf-8"))["state"]
        nguon_cua_bc = {e["id"]: e["source_id"] for e in state.get("evidence") or []}
        cap = {
            frozenset((DT[c]["sa"], DT[c]["sb"])): c
            for c in nhan
            if c in DT and DT[c]["run_id"] == rid
        }
        for e in state.get("dependency_edges") or []:
            k = frozenset((nguon_cua_bc.get(e["source_a"], ""), nguon_cua_bc.get(e["source_b"], "")))
            if k in cap:
                tin_hieu[cap[k]].add(e["signal"])
        del state
        gc.collect()
    return nhan, DT, tin_hieu


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dot", default="phat_lai50")
    ap.add_argument("--dac-trung", default="data/nhan/tn2_phat_lai50.dac_trung.json")
    ap.add_argument("--nhan-chot", default="data/nhan/nhan_chot.json")
    ap.add_argument("--nguong-nhan", default="D2", choices=["D2", "D3"],
                    help="mức thấp nhất được tính là phụ thuộc")
    ap.add_argument("--ra", default="ket_qua/tn2/do_phu.json")
    args = ap.parse_args()
    globals()["PHU_THUOC"] = {"D2", "D3", "D4"} if args.nguong_nhan == "D2" else {"D3", "D4"}

    nhan, DT, tin_hieu = nap(args.dot, GOC / args.dac_trung, GOC / args.nhan_chot)
    co = set(tin_hieu)
    dep = [c for c in nhan if nhan[c] in PHU_THUOC]
    tp = sum(1 for c in co if nhan[c] in PHU_THUOC)

    print(f"{len(nhan)} cặp test · {len(dep)} phụ thuộc ({len(dep)/len(nhan):.1%} tỷ lệ nền)")
    print(f"Độ phủ    {tp}/{len(dep)} = {tp/len(dep):.3f} {wilson(tp, len(dep))}")
    print(f"Chính xác {tp}/{len(co)} = {tp/len(co):.3f} {wilson(tp, len(co))}")

    theo_muc = {}
    for lv in ("D2", "D3", "D4"):
        ids = [c for c in nhan if nhan[c] == lv]
        theo_muc[lv] = (sum(1 for c in ids if c in co), len(ids))
        print(f"  mức {lv}: {theo_muc[lv][0]}/{len(ids)} = {theo_muc[lv][0]/len(ids):.3f}")

    theo_nhom = {}
    for nm in sorted({DT[c]["nhom"] for c in nhan if c in DT}):
        ids = [c for c in dep if c in DT and DT[c]["nhom"] == nm]
        theo_nhom[nm] = (sum(1 for c in ids if c in co), len(ids))
        if ids:
            print(f"  nhóm {nm}: {theo_nhom[nm][0]}/{len(ids)} = {theo_nhom[nm][0]/len(ids):.3f}")

    theo_ngon_ngu = {}
    for ten, f in (("cùng ngôn ngữ", lambda d: d["ngon_ngu_a"] == d["ngon_ngu_b"]),
                   ("xuyên ngữ", lambda d: d["ngon_ngu_a"] != d["ngon_ngu_b"])):
        ids = [c for c in dep if c in DT and f(DT[c])]
        theo_ngon_ngu[ten] = (sum(1 for c in ids if c in co), len(ids))
        print(f"  {ten}: {theo_ngon_ngu[ten][0]}/{len(ids)} = {theo_ngon_ngu[ten][0]/len(ids):.3f}")

    print("\nĐộ chính xác theo tín hiệu (Bảng 6.6):")
    theo_tin_hieu = {}
    for s in sorted({x for v in tin_hieu.values() for x in v}):
        ids = [c for c in co if s in tin_hieu[c]]
        k = sum(1 for c in ids if nhan[c] in PHU_THUOC)
        theo_tin_hieu[s] = (k, len(ids))
        print(f"  {TEN_TIN_HIEU.get(s, s):30s} {k}/{len(ids)} = {k/len(ids):.3f}")

    ra = GOC / args.ra
    ra.parent.mkdir(parents=True, exist_ok=True)
    ra.write_text(json.dumps(dict(
        dot=args.dot, so_cap=len(nhan), so_phu_thuoc=len(dep), bat=len(co), dung=tp,
        do_phu=tp / len(dep), do_phu_ktc=wilson(tp, len(dep)),
        chinh_xac=tp / len(co), chinh_xac_ktc=wilson(tp, len(co)),
        theo_muc=theo_muc, theo_nhom=theo_nhom, theo_ngon_ngu=theo_ngon_ngu,
        theo_tin_hieu=theo_tin_hieu,
    ), ensure_ascii=False, indent=1), encoding="utf-8")
    print("\nGhi:", ra.relative_to(GOC).as_posix())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
