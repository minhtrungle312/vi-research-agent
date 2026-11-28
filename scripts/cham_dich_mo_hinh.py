"""Mô hình chấm (llm.scoring) chấm 65 đoạn dịch Việt → Anh của mẫu đối chiếu.

    python scripts/cham_dich_mo_hinh.py --kiem-tra    # dựng client, KHÔNG gọi API
    python scripts/cham_dich_mo_hinh.py               # 65 lượt (~$0,05 Gemini)

Lưu NGAY sau từng lượt vào ket_qua/cham_dich/mo_hinh.jsonl; chạy lại đúng lệnh thì bỏ
qua mục đã chấm. Hết hạn mức → dừng. Đối chiếu: python scripts/cham_dich_doi_chieu.py
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mau", default="data/nhan/cham_dich_mau.json")
    ap.add_argument("--kiem-tra", action="store_true")
    ap.add_argument("--dung-sau-loi-lien-tiep", type=int, default=5)
    a = ap.parse_args(argv)
    os.chdir(ROOT)
    from vi_research_agent.config import load_config
    from vi_research_agent.danh_gia.cham_dich import cham_mot
    from vi_research_agent.llm.factory import get_scoring_llm
    from vi_research_agent.llm.han_muc import la_loi_het_han_muc
    from vi_research_agent.llm.nhat_ky import NhatKyLLM, boi_canh

    cfg = load_config(); sc = cfg.llm.scoring
    items = json.loads((ROOT / a.mau).read_text(encoding="utf-8"))["items"]
    thu = ROOT / "ket_qua" / "cham_dich"; so = thu / "mo_hinh.jsonl"
    xong = {json.loads(l)["ma"] for l in so.read_text(encoding="utf-8").split("\n") if l.strip()} if so.exists() else set()
    viec = [it for it in items if it["ma"] not in xong]
    print(f"Chấm dịch: {len(items)} mục, còn {len(viec)}; mô hình chấm {sc.provider}/{sc.model}")
    if a.kiem_tra:
        try:
            print("  Dựng client: OK", type(get_scoring_llm()).__name__)
        except Exception as exc:  # pragma: no cover
            print("  CHẶN:", exc); return 1
        return 0
    if not viec:
        print("Đã chấm đủ. Đối chiếu: python scripts/cham_dich_doi_chieu.py"); return 0
    thu.mkdir(parents=True, exist_ok=True)
    llm = get_scoring_llm().gan_nhat_ky(NhatKyLLM(thu / "llm.jsonl"), vai_tro="cham_dich", run_id="cham_dich", provider=sc.provider)
    loi = 0
    for k, it in enumerate(viec, 1):
        try:
            with boi_canh(cau_hoi=it["cau_hoi"], buoc=0, ghi_chu="cham_dich"):
                d = cham_mot(it, llm)
            d["model"] = sc.model
            with so.open("a", encoding="utf-8") as f:
                f.write(json.dumps(d, ensure_ascii=False) + "\n")
            print(f"[{k}/{len(viec)}] {it['ma']}: đúng nghĩa {d['dung_nghia']}, tự nhiên {d['tu_nhien']}, {d['loi']}")
            loi = 0
        except KeyboardInterrupt:
            print("\nDừng tay. Chạy lại đúng lệnh để tiếp tục."); return 130
        except Exception as exc:
            if la_loi_het_han_muc(exc):
                print(f"\nDỪNG: hết hạn mức ({type(exc).__name__}). Nạp thêm rồi chạy lại đúng lệnh."); return 2
            loi += 1
            print(f"[{k}/{len(viec)}] {it['ma']} LỖI: {type(exc).__name__}: {str(exc)[:200]}")
            if loi >= a.dung_sau_loi_lien_tiep:
                traceback.print_exc(); print(f"\nDỪNG: {loi} lỗi liên tiếp."); return 1
    print("\nXong. Đối chiếu: python scripts/cham_dich_doi_chieu.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
