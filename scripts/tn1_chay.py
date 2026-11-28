"""TN1 — bóc tách cùng một nguồn với 3 phiên bản văn bản (lỗi / khôi phục / tải lại).

    python scripts/tn1_chay.py --kiem-tra              # kiểm key + ước chi phí, KHÔNG gọi API
    python scripts/tn1_chay.py --gioi-han 10           # chạy thử 10 nguồn (30 lượt)
    python scripts/tn1_chay.py                         # cả 284 nguồn (852 lượt)

Mỗi nguồn: 3 lượt mô hình bóc tách (mô hình bước 3 của tác tử). Không tốn Tavily
hay Claude. Lưu NGAY sau từng lượt vào ket_qua/tn1/<ten>/tien_do.jsonl; chạy lại
đúng lệnh thì bỏ qua lượt đã xong. Hết hạn mức → dừng.
Chấm: python scripts/tn1_danh_gia.py --ten <ten>
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))


def da_xong(p: Path) -> set[tuple[str, str]]:
    if not p.exists():
        return set()
    ra = set()
    for l in p.read_text(encoding="utf-8").split("\n"):
        if l.strip():
            d = json.loads(l)
            ra.add((d["id"], d["dieu_kien"]))
    return ra


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mau", default="data/eval/tn1_mau_tai_lai.json.gz")
    ap.add_argument("--ten", default="tn1_tai_lai")
    ap.add_argument("--gioi-han", type=int, default=None, help="số nguồn đầu mẫu")
    ap.add_argument("--kiem-tra", action="store_true")
    ap.add_argument("--dung-sau-loi-lien-tiep", type=int, default=5)
    ap.add_argument("--dieu-kien", nargs="+", default=None,
                    help="mặc định loi khoi_phuc tai_lai; thêm 'khoi_phuc+loc' để đo lọc phần thừa")
    a = ap.parse_args(argv)
    os.chdir(ROOT)

    from so_sanh_mo_hinh import GIA
    from vi_research_agent.config import load_config
    from vi_research_agent.danh_gia.tn1 import DIEU_KIEN, chay_mot, doc_mau
    from vi_research_agent.llm.factory import get_extraction_llm, get_report_llm
    from vi_research_agent.llm.han_muc import la_loi_het_han_muc
    from vi_research_agent.llm.nhat_ky import NhatKyLLM, boi_canh

    cfg = load_config()
    mh = cfg.llm.buoc3
    if not (ROOT / a.mau).exists():
        print(f"Không thấy tệp mẫu {a.mau}.")
        return 1
    items = doc_mau(ROOT / a.mau)["items"][: a.gioi_han]
    thu = ROOT / "ket_qua" / "tn1" / a.ten
    so = thu / "tien_do.jsonl"
    xong = da_xong(so)
    dks = tuple(a.dieu_kien or DIEU_KIEN)
    viec = [(it, d) for it in items for d in dks if (it["id"], d) not in xong]
    gia = GIA.get(mh.model)
    # 14/11/2026 thực đo: ~4.100 token vào + ~1.160 ra mỗi lượt (ước 1.900 cũ thấp gấp đôi)
    uoc = len(viec) * ((4100 * gia[0] + 1160 * gia[1]) / 1e6) if gia else None
    print(f"TN1 '{a.ten}': {len(items)} nguồn × {len(dks)} điều kiện {list(dks)}; còn {len(viec)} lượt")
    print(f"  Mô hình bóc tách: {mh.provider}/{mh.model}, prompt {mh.prompt_boc_tach}, so khớp {mh.so_khop_trich_dan}"
          + (f" — ước ~${uoc:.2f} (4.100 token vào + 1.160 ra mỗi lượt)" if uoc is not None else ""))
    cu = thu / "cau_hinh.json"
    c_moi = dict(provider=mh.provider, model=mh.model, prompt=mh.prompt_boc_tach, so_khop=mh.so_khop_trich_dan)
    if cu.exists() and xong:
        c0 = json.loads(cu.read_text(encoding="utf-8"))
        if c0.get("mo_hinh") != c_moi:
            print(f"  CHẶN: đợt '{a.ten}' đã chạy với {c0.get('mo_hinh')} — đổi --ten để không trộn hai cấu hình.")
            return 1
    if a.kiem_tra:
        try:
            llm = get_extraction_llm() or get_report_llm()
            print("  Dựng client mô hình: OK", type(llm).__name__)
        except Exception as exc:  # pragma: no cover
            print("  CHẶN: không dựng được client mô hình:", exc)
            return 1
        return 0
    if not viec:
        print("Không còn lượt nào cần chạy. Chấm: python scripts/tn1_danh_gia.py --ten", a.ten)
        return 0

    from vi_research_agent.preprocessing.embeddings import get_default_embedding_model

    thu.mkdir(parents=True, exist_ok=True)
    cu.write_text(json.dumps(dict(mau=a.mau, mo_hinh=c_moi, bat_dau=datetime.now(timezone.utc).isoformat()),
                             ensure_ascii=False, indent=1), encoding="utf-8")
    llm = (get_extraction_llm() or get_report_llm()).gan_nhat_ky(
        NhatKyLLM(thu / "llm.jsonl"), vai_tro="tn1_boc_tach", run_id=a.ten, provider=mh.provider)
    emb = get_default_embedding_model()
    loi_lien_tiep = 0
    for k, (it, d) in enumerate(viec, 1):
        t0 = time.time()
        try:
            with boi_canh(cau_hoi=it["cau_hoi"], buoc=3, ghi_chu=f"tn1:{d}"):
                rec = chay_mot(it, d, llm, emb, cfg)
            rec["giay"] = round(time.time() - t0, 1)
            with so.open("a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            print(f"[{k}/{len(viec)}] {it['id']} {d}: {rec['so_bang_chung']} bằng chứng, loại {rec['so_trich_dan_loai']}, "
                  f"còn chữ lỗi {rec['so_trich_dan_con_loi']} — {rec['giay']:.0f}s")
            loi_lien_tiep = 0
        except KeyboardInterrupt:
            print("\nDừng tay. Chạy lại đúng lệnh để tiếp tục.")
            return 130
        except Exception as exc:
            if la_loi_het_han_muc(exc):
                print(f"\nDỪNG: hết hạn mức ({type(exc).__name__}: {str(exc)[:200]}). Nạp thêm rồi chạy lại đúng lệnh.")
                return 2
            loi_lien_tiep += 1
            print(f"[{k}/{len(viec)}] {it['id']} {d} LỖI: {type(exc).__name__}: {str(exc)[:200]}")
            if loi_lien_tiep >= a.dung_sau_loi_lien_tiep:
                traceback.print_exc()
                print(f"\nDỪNG: {loi_lien_tiep} lỗi liên tiếp.")
                return 1
    print(f"\nXong. Chấm: python scripts/tn1_danh_gia.py --ten {a.ten}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
