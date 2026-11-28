"""TN3 — chạy thu bằng chứng cho nhận định ViFactCheck (gọi Tavily + mô hình bóc tách).

    python scripts/tn3_chay.py --kiem-tra                 # kiểm key/mô hình, ước chi phí, KHÔNG gọi API
    python scripts/tn3_chay.py --gioi-han 20              # chạy thử 20 nhận định đầu (10 S + 10 R)
    python scripts/tn3_chay.py --gioi-han 300             # đợt chính
    python scripts/tn3_chay.py --gioi-han 300 --mo-hinh qwen_plus   # đổi mô hình lập trường

Mỗi nhận định: 1 lượt Tavily (chặn 9 báo gốc của ViFactCheck) + 1 lượt mô hình.
Lưu NGAY sau từng nhận định vào ket_qua/tn3/<ten>/ban_ghi/<id>.json; chạy lại
đúng lệnh thì bỏ qua nhận định đã xong. Hết hạn mức ở bất kỳ dịch vụ nào → dừng.
Chấm điểm offline: python scripts/tn3_danh_gia.py --ten <ten>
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


def ghi_dong(p: Path, d: dict) -> None:
    with p.open("a", encoding="utf-8") as f:
        f.write(json.dumps(d, ensure_ascii=False) + "\n")


def da_xong(p: Path) -> set[str]:
    if not p.exists():
        return set()
    return {json.loads(l)["id"] for l in p.read_text(encoding="utf-8").split("\n") if l.strip() and json.loads(l).get("trang_thai") == "xong"}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mau", default="data/eval/tn3_mau_vifactcheck.json")
    ap.add_argument("--ten", default="tn3_chinh")
    ap.add_argument("--gioi-han", type=int, default=20, help="số nhận định đầu mẫu (xen kẽ S/R nên luôn cân bằng)")
    ap.add_argument("--mo-hinh", default=None, help="hồ sơ mô hình lập trường (vd qwen_max, qwen_plus, claude); mặc định = mô hình bóc tách của tác tử")
    ap.add_argument("--so-ket-qua", type=int, default=10, help="xin 10 để bù chỗ của bài gốc/bản chép bị bỏ")
    ap.add_argument("--che-do-chan", choices=["bai_goc", "mien"], default="bai_goc",
                    help="bai_goc: bỏ đúng bài gốc + bản chép (mặc định); mien: chặn cả 9 báo gốc")
    ap.add_argument("--kiem-tra", action="store_true")
    ap.add_argument("--dung-sau-loi-lien-tiep", type=int, default=5)
    a = ap.parse_args(argv)
    os.chdir(ROOT)
    if a.mo_hinh:
        os.environ["VIRA_EXTRACTION_LLM"] = a.mo_hinh

    from so_sanh_mo_hinh import GIA
    from vi_research_agent.config import load_config
    from vi_research_agent.danh_gia.tn3 import MIEN_DU_LIEU, PHIEN_BAN_PROMPT, doc_mau, mien_chan, xu_ly_nhan_dinh
    from vi_research_agent.llm.factory import get_extraction_llm, get_report_llm
    from vi_research_agent.llm.han_muc import la_loi_het_han_muc
    from vi_research_agent.llm.nhat_ky import NhatKyLLM, boi_canh

    cfg = load_config()
    mo_hinh_cfg = cfg.llm.extraction or cfg.llm.report
    if not (ROOT / a.mau).exists():
        print(f"Không thấy tệp mẫu {a.mau}.")
        if "tin_gia" in a.mau:
            print("  Tạo bằng: python scripts/tn3_tao_mau_tin_gia.py  (sau khi điền cột DUYỆT trong data/eval/tn3_duyet_tin_gia.xlsx)")
        return 1
    mau = doc_mau(a.mau)
    items = mau["items"][: a.gioi_han]
    chan = mien_chan(mau) if a.che_do_chan == "mien" else sorted(MIEN_DU_LIEU)
    thu = ROOT / "ket_qua" / "tn3" / a.ten
    so = thu / "tien_do.jsonl"
    xong = da_xong(so)
    con = [it for it in items if it["id"] not in xong]
    gia = GIA.get(mo_hinh_cfg.model)
    uoc = len(con) * ((5000 * gia[0] + 600 * gia[1]) / 1e6) if gia else None
    print(f"TN3 '{a.ten}': {len(items)} nhận định ({sum(i['nhan'] == 'Supported' for i in items)} S / "
          f"{sum(i['nhan'] == 'Refuted' for i in items)} R), đã xong {len(items) - len(con)}, còn {len(con)}")
    print(f"  Mô hình lập trường: {mo_hinh_cfg.provider}/{mo_hinh_cfg.model}"
          + (f" — ước ~${uoc:.2f} (5k token vào + 600 ra mỗi nhận định)" if uoc is not None else " — chưa có giá trong bảng GIA"))
    print(f"  Tavily: ~{len(con)} lượt tìm (1 lượt/nhận định, {a.so_ket_qua} kết quả). Chế độ chặn: {a.che_do_chan}; "
          f"chặn ở API {len(chan)} miền: {', '.join(chan)}" + (" + bỏ bài gốc và bản chép bài gốc" if a.che_do_chan == "bai_goc" else ""))
    cu = thu / "cau_hinh.json"
    if cu.exists() and xong:
        c0 = json.loads(cu.read_text(encoding="utf-8"))
        khac = {k: (c0.get(k), v) for k, v in dict(che_do_chan=a.che_do_chan, phien_ban_prompt=PHIEN_BAN_PROMPT, so_ket_qua=a.so_ket_qua,
                                                   mo_hinh=dict(provider=mo_hinh_cfg.provider, model=mo_hinh_cfg.model)).items() if c0.get(k) != v}
        if khac:
            print(f"  CHẶN: đợt '{a.ten}' đã chạy với cấu hình khác {khac} — đổi --ten để không trộn hai cấu hình.")
            return 1
    thieu = [k for k in ("TAVILY_API_KEY",) if not os.environ.get(k)]
    if thieu:
        print("  CHẶN: thiếu biến môi trường", thieu)
    if a.kiem_tra:
        try:
            llm = get_extraction_llm() or get_report_llm()
            print("  Dựng client mô hình: OK", type(llm).__name__)
        except Exception as exc:  # pragma: no cover - chỉ để báo
            print("  CHẶN: không dựng được client mô hình:", exc)
            return 1
        return 1 if thieu else 0
    if thieu:
        return 1
    if not con:
        print("Không còn nhận định nào cần chạy.")
        return 0

    from vi_research_agent.preprocessing.embeddings import get_default_embedding_model
    from vi_research_agent.preprocessing.vietnamese_text import segment_words
    from vi_research_agent.search.tavily_provider import TavilySearchProvider

    (thu / "ban_ghi").mkdir(parents=True, exist_ok=True)
    (thu / "cau_hinh.json").write_text(json.dumps(dict(
        mau=a.mau, gioi_han=a.gioi_han, so_ket_qua=a.so_ket_qua, mien_chan=chan, che_do_chan=a.che_do_chan,
        phien_ban_prompt=PHIEN_BAN_PROMPT,
        mo_hinh=dict(provider=mo_hinh_cfg.provider, model=mo_hinh_cfg.model),
        embedding=cfg.embedding.model, bat_dau=datetime.now(timezone.utc).isoformat(),
    ), ensure_ascii=False, indent=1), encoding="utf-8")
    llm = (get_extraction_llm() or get_report_llm()).gan_nhat_ky(
        NhatKyLLM(thu / "llm.jsonl"), vai_tro="tn3_lap_truong", run_id=a.ten, provider=mo_hinh_cfg.provider)
    search = TavilySearchProvider()
    emb = get_default_embedding_model()
    seg = lambda t: segment_words(t, cfg.preprocessing.word_segmenter)

    loi_lien_tiep = 0
    for k, it in enumerate(con, 1):
        t0 = time.time()
        try:
            with boi_canh(cau_hoi=it["id"]):
                rec = xu_ly_nhan_dinh(it, search=search, llm=llm, embedding_model=emb, chan=chan,
                                      mien_mxh=cfg.search.mien_mang_xa_hoi, so_ket_qua=a.so_ket_qua, segment=seg,
                                      che_do_chan=a.che_do_chan)
            rec["thoi_diem"] = datetime.now(timezone.utc).isoformat()
            (thu / "ban_ghi" / f"{it['id']}.json").write_text(json.dumps(rec, ensure_ascii=False), encoding="utf-8")
            n_u = sum(1 for x in rec["lap_truong"] if x["lap_truong"] == "ung_ho")
            n_b = sum(1 for x in rec["lap_truong"] if x["lap_truong"] == "bac_bo")
            ghi_dong(so, dict(id=it["id"], trang_thai="xong", giay=round(time.time() - t0, 1), so_nguon=len(rec["sources"]), ung_ho=n_u, bac_bo=n_b))
            print(f"[{k}/{len(con)}] {it['id']} ({it['nhan']}): {len(rec['sources'])} nguồn, ủng hộ {n_u}, bác bỏ {n_b} — {time.time() - t0:.0f}s")
            loi_lien_tiep = 0
        except KeyboardInterrupt:
            print("\nDừng tay. Chạy lại đúng lệnh để tiếp tục.")
            return 130
        except Exception as exc:
            if la_loi_het_han_muc(exc):
                print(f"\nDỪNG: hết hạn mức ({type(exc).__name__}: {str(exc)[:200]}). Nạp thêm rồi chạy lại đúng lệnh.")
                return 2
            loi_lien_tiep += 1
            ghi_dong(so, dict(id=it["id"], trang_thai="loi", loi=f"{type(exc).__name__}: {str(exc)[:300]}"))
            print(f"[{k}/{len(con)}] {it['id']} LỖI: {type(exc).__name__}: {str(exc)[:200]}")
            if loi_lien_tiep >= a.dung_sau_loi_lien_tiep:
                traceback.print_exc()
                print(f"\nDỪNG: {loi_lien_tiep} lỗi liên tiếp — xem lỗi phía trên.")
                return 1
    print(f"\nXong. Chấm: python scripts/tn3_danh_gia.py --ten {a.ten}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
