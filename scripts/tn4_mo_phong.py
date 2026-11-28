"""TN4 offline: so các điều kiện dừng trên lần chạy đủ vòng (danh_gia/tn4_mo_phong.py).

    python scripts/tn4_mo_phong.py --ten phat_lai50               # mọi câu
    python scripts/tn4_mo_phong.py --ten phat_lai50 --tap tn2_test  # chỉ câu test

Chạy lại SAU khi chốt θ/ngưỡng (TN2): chỉ số EEC tính với config hiện hành.
Câu nào chưa đủ vòng (lần phát lại đã dừng sớm) bị liệt kê riêng và không vào
bảng — chạy bù bằng VIRA_GHI_DU_VONG_KHI_PHAT_LAI=true.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "src"))


def main(argv=None) -> int:
    import pandas as pd

    from vi_research_agent.config import load_config
    from vi_research_agent.danh_gia.tn4_mo_phong import DIEU_KIEN, mo_phong_run
    from vi_research_agent.models.schemas import PipelineState

    ap = argparse.ArgumentParser()
    ap.add_argument("--ten", default="phat_lai50")
    ap.add_argument("--tap", default=None, help="tn2_dev | tn2_test | giu_rieng (theo data/eval/chia_tap.json)")
    ap.add_argument("--ra", default=None)
    a = ap.parse_args(argv)
    cfg = load_config()
    tien_do = GOC / "ket_qua/hang_loat" / a.ten / "tien_do.jsonl"
    xong = {}
    for l in tien_do.read_text(encoding="utf-8").splitlines():
        if l.strip():
            r = json.loads(l)
            if r["trang_thai"] == "xong":
                xong[r["id"]] = r["run_id"]
    if a.tap:
        chon = set(json.loads((GOC / "data/eval/chia_tap.json").read_text(encoding="utf-8"))[a.tap])
        xong = {q: v for q, v in xong.items() if q in chon}
    dong, thieu = [], []
    for q, rid in sorted(xong.items()):
        st = PipelineState.model_validate(json.loads((GOC / f"runs/{rid}.json").read_text(encoding="utf-8"))["state"])
        kq = mo_phong_run(st, cfg, llm_jsonl=GOC / f"runs/{rid}.llm.jsonl", run_id=rid)
        if len(kq.vong) < cfg.workflow_limits.max_search_rounds:
            thieu.append(q)
            continue
        for dk, rv in kq.dung.items():
            v = kq.vong[rv - 1]
            dong.append(dict(cau=q, dieu_kien=dk, vong_dung=rv, do_phu=v.do_phu, ty_le_eec2=v.ty_le_eec2,
                             nhanh_eec2=v.so_nhanh_co_eec2 / max(1, v.so_nhanh), truy_van=v.so_truy_van_tim,
                             boc_tach=v.so_luot_boc_tach, nhan_dinh=v.so_nhan_dinh))
    D = pd.DataFrame(dong)
    ra = Path(a.ra) if a.ra else GOC / "ket_qua/tn4" / f"{a.ten}{'_' + a.tap if a.tap else ''}.csv"
    ra.parent.mkdir(parents=True, exist_ok=True)
    D.to_csv(ra, index=False, encoding="utf-8-sig")
    if D.empty:
        print("Không có câu đủ vòng.", thieu)
        return 1
    T = D.groupby("dieu_kien")[["vong_dung", "do_phu", "ty_le_eec2", "nhanh_eec2", "truy_van", "boc_tach", "nhan_dinh"]].mean()
    print(f"{D.cau.nunique()} câu đủ vòng · chưa đủ vòng (không tính): {thieu}")
    print(T.reindex([d for d in DIEU_KIEN if d in T.index]).round(3).to_string())
    print(f"Đã ghi {ra}")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
