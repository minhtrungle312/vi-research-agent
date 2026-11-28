"""Đo ba tín hiệu nguồn gốc trên nhãn đã có (15/11/2026).

    python scripts/do_tin_hieu_provenance.py
    python scripts/do_tin_hieu_provenance.py --nguong-quet 0.05 0.08 0.12 0.2 0.3

Thiết kế đo (quan trọng, đừng đổi khi chạy lại):

* **Hiệu chỉnh trên tập dev** (220 cặp, nhãn có hỗ trợ gợi ý mô hình) — chọn
  ngưỡng ``containment`` theo Youden J.
* **Đánh giá trên tập test** (180 cặp, nhãn gán mù) với ngưỡng đã khoá. Không
  chọn ngưỡng trên test, vì chính 180 cặp này là tập đã dùng để chẩn đoán.
* **Đối chứng âm tự dựng**: ghép ngẫu nhiên hai nguồn của hai CÂU HỎI khác
  nhau — độc lập theo cấu trúc. Dùng để ước lượng tỷ lệ báo nhầm ở quy mô lớn,
  bù cho việc tập test chỉ có 26 cặp độc lập (KTC của độ đặc hiệu rất rộng).
  Đây là cặp âm DỄ, không thay được cặp âm khó.

Điểm quyết định (xem docs/KE_HOACH_SUA_DOI_VA_DU_BAO.md): nếu trên test không
đạt khoảng độ nhạy ≥ 0,80 và độ đặc hiệu ≥ 0,70 thì KHÔNG tổ chức đợt gán 300
cặp, vì power để MCC loại trừ 0 vẫn dưới 15%.
"""
from __future__ import annotations

import argparse
import json
import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "src"))

from vi_research_agent.evidence import toan_van as TV  # noqa: E402
from vi_research_agent.evidence.tin_hieu_provenance import (  # noqa: E402
    ban_do_ten_bao,
    cung_van_ban_goc,
    dan_nguon,
    trung_nguyen_van,
)

KHO = GOC / "data/toan_van"
PHU_THUOC = {"D2", "D3", "D4"}   # mặc định; --nguong-nhan D3 đổi thành {"D3", "D4"} (Bảng 6.8)


# --- dữ liệu ---------------------------------------------------------------


def doc_phieu(tep: Path) -> list[dict]:
    from openpyxl import load_workbook

    wb = load_workbook(tep, read_only=True, data_only=True)
    rows = list(wb["TN2_cap_nguon"].iter_rows(values_only=True))
    hd = [str(x or "") for x in rows[0]]
    i = {k: hd.index(k) for k in ("cap_id", "Câu hỏi", "Tập (dev/test)", "Loại cặp", "URL A", "URL B",
                                  "Tiêu đề A", "Tiêu đề B", "NHÃN NGƯỜI 1 (D0–D4)")}
    ra = []
    for r in rows[1:]:
        if not r[i["cap_id"]]:
            continue
        ra.append(dict(cap_id=str(r[i["cap_id"]]), cau=str(r[i["Câu hỏi"]]).split()[0],
                       tap=str(r[i["Tập (dev/test)"]]), loai=str(r[i["Loại cặp"]]),
                       url_a=str(r[i["URL A"]]), url_b=str(r[i["URL B"]]),
                       td_a=str(r[i["Tiêu đề A"]] or ""), td_b=str(r[i["Tiêu đề B"]] or ""),
                       nhan_dev=str(r[i["NHÃN NGƯỜI 1 (D0–D4)"]] or "").strip().upper()))
    return ra


def nap_van_ban(cap: list[dict], ten_dot: str) -> tuple[dict, dict, dict]:
    """-> (text theo (câu, url), tiêu đề theo url, cạnh hiện có theo cap_id)."""
    td = GOC / f"ket_qua/hang_loat/{ten_dot}/tien_do.jsonl"
    run_cua = {}
    for dong in td.read_text(encoding="utf-8").splitlines():
        if dong.strip():
            r = json.loads(dong)
            if r.get("trang_thai") == "xong":
                run_cua[r["id"]] = r["run_id"]
    can = defaultdict(set)
    for c in cap:
        can[c["cau"]] |= {c["url_a"], c["url_b"]}
    # 19/11/2026: khoá theo (CÂU HỎI, cặp URL). Trước đây khoá chỉ theo cặp URL
    # trên từ điển toàn cục, nên một cạnh tìm thấy ở lần chạy của câu A bị gán
    # nhầm cho cặp của câu B khi hai câu dùng chung đúng hai URL đó (dư 1 cặp
    # trên tập test: 32f98df38ad1, nhóm cùng chủ đề).
    url_cap = {(c["cau"], frozenset((c["url_a"], c["url_b"]))): c["cap_id"] for c in cap}
    text, tieu_de, canh = {}, {}, defaultdict(set)
    for cau, urls in can.items():
        rid = run_cua.get(cau)
        if not rid:
            continue
        state = json.loads((GOC / f"runs/{rid}.json").read_text(encoding="utf-8"))["state"]
        url_theo_nguon = {s["id"]: s["url"] for s in state.get("sources") or []}
        for s in state.get("sources") or []:
            if s["url"] in urls:
                text[(cau, s["url"])] = s.get("raw_text") or ""
            tieu_de.setdefault(s["url"], s.get("title") or "")
        url_bang_chung = {e["id"]: url_theo_nguon.get(e["source_id"], "") for e in state.get("evidence") or []}
        for e in state.get("dependency_edges") or []:
            k = (cau, frozenset((url_bang_chung.get(e["source_a"], ""), url_bang_chung.get(e["source_b"], ""))))
            if k in url_cap:
                canh[url_cap[k]].add(e["signal"])
        del state
    return text, tieu_de, canh


def van_ban_tot_nhat(text: dict, cau: str, url: str) -> str:
    return TV.van_ban(url, text.get((cau, url), ""), thu_muc=KHO)


# --- đo --------------------------------------------------------------------


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return round(c - h, 3), round(c + h, 3)


def mcc(tp: int, fp: int, fn: int, tn: int) -> float:
    d = math.sqrt((tp + fp) * (tp + fn) * (tn + fp) * (tn + fn))
    return 0.0 if d == 0 else (tp * tn - fp * fn) / d


def do_mot_bo(ds: list[dict], ham) -> dict:
    tp = sum(1 for x in ds if ham(x) and x["pt"])
    fp = sum(1 for x in ds if ham(x) and not x["pt"])
    fn = sum(1 for x in ds if not ham(x) and x["pt"])
    tn = sum(1 for x in ds if not ham(x) and not x["pt"])
    se = tp / (tp + fn) if tp + fn else float("nan")
    sp = tn / (tn + fp) if tn + fp else float("nan")
    return dict(tp=tp, fp=fp, fn=fn, tn=tn, nhay=round(se, 3), nhay_ktc=wilson(tp, tp + fn),
                dac_hieu=round(sp, 3), dac_hieu_ktc=wilson(tn, tn + fp),
                J=round(se + sp - 1, 3), mcc=round(mcc(tp, fp, fn, tn), 3))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dot", default="phat_lai50")
    ap.add_argument("--phieu", default="data/nhan/gan_nhan_phat_lai50.xlsx")
    ap.add_argument("--nhan-chot", default="data/nhan/nhan_chot.json")
    ap.add_argument("--nguong-quet", type=float, nargs="*", default=[0.03, 0.05, 0.08, 0.12, 0.2, 0.3])
    ap.add_argument("--so-doi-chung", type=int, default=400)
    ap.add_argument("--nguong-nhan", default="D2", choices=["D2", "D3"],
                    help="mức thấp nhất được tính là phụ thuộc (D3 = phân tích độ nhạy của Bảng 6.8)")
    ap.add_argument("--ra", default="ket_qua/tn2/tin_hieu_provenance.json")
    args = ap.parse_args()
    globals()["PHU_THUOC"] = {"D2", "D3", "D4"} if args.nguong_nhan == "D2" else {"D3", "D4"}

    cap = doc_phieu(GOC / args.phieu)
    chot = json.loads((GOC / args.nhan_chot).read_text(encoding="utf-8"))["tn2_test"]
    text, tieu_de, canh = nap_van_ban(cap, args.dot)
    ten_bao = ban_do_ten_bao(tieu_de)

    ds = []
    for c in cap:
        nhan = chot.get(c["cap_id"]) if c["tap"] == "test" else c["nhan_dev"]
        if not nhan:
            continue
        ta = van_ban_tot_nhat(text, c["cau"], c["url_a"]) + " " + c["td_a"]
        tb = van_ban_tot_nhat(text, c["cau"], c["url_b"]) + " " + c["td_b"]
        ha, hb = TV.doc_html(c["url_a"], KHO), TV.doc_html(c["url_b"], KHO)
        d1, _ = dan_nguon(ta, c["url_b"], html_a=ha, ten_bao_b=ten_bao.get(c["url_b"].split("/")[2] if "//" in c["url_b"] else ""))
        d2, _ = dan_nguon(tb, c["url_a"], html_a=hb, ten_bao_b=ten_bao.get(c["url_a"].split("/")[2] if "//" in c["url_a"] else ""))
        vb, _ = cung_van_ban_goc(ta, tb)
        _, ct = trung_nguyen_van(ta, tb)
        ds.append(dict(cap_id=c["cap_id"], tap=c["tap"], nhan=nhan, pt=nhan in PHU_THUOC,
                       loai=c["loai"], co_canh=bool(canh.get(c["cap_id"])),
                       containment=ct.get("containment"), dan=bool(d1 or d2), vb=bool(vb)))
    dev = [x for x in ds if x["tap"] == "dev"]
    test = [x for x in ds if x["tap"] == "test"]
    print(f"dev {len(dev)} cặp ({sum(x['pt'] for x in dev)} phụ thuộc) · test {len(test)} cặp "
          f"({sum(x['pt'] for x in test)} phụ thuộc)")
    print("thiếu văn bản (containment None):", sum(1 for x in ds if x["containment"] is None))

    # 1) hiệu chỉnh ngưỡng trùng nguyên văn trên dev
    quet = []
    for ng in args.nguong_quet:
        f = lambda x, ng=ng: (x["containment"] or 0) >= ng
        quet.append((ng, do_mot_bo(dev, f)))
    for ng, kq in quet:
        print(f"  dev · trùng nguyên văn ≥ {ng:<5} J={kq['J']:+.3f} nhạy={kq['nhay']} đặc hiệu={kq['dac_hieu']}")
    ng_chon = max(quet, key=lambda x: (x[1]["J"] if x[1]["J"] == x[1]["J"] else -9))[0]
    print(f"→ ngưỡng chọn trên dev: {ng_chon}")

    bo = {
        "hiện tại (cosine/cụm)": lambda x: x["co_canh"],
        "trùng nguyên văn": lambda x: (x["containment"] or 0) >= ng_chon,
        "dẫn nguồn": lambda x: x["dan"],
        "cùng văn bản gốc": lambda x: x["vb"],
        "ba tín hiệu nguồn gốc": lambda x: ((x["containment"] or 0) >= ng_chon) or x["dan"] or x["vb"],
        "hiện tại + ba tín hiệu": lambda x: x["co_canh"] or ((x["containment"] or 0) >= ng_chon) or x["dan"] or x["vb"],
    }
    kq_test = {}
    print("\nTEST (180 cặp gán mù, ngưỡng khoá từ dev):")
    for ten, f in bo.items():
        k = do_mot_bo(test, f)
        kq_test[ten] = k
        print(f"  {ten:26s} nhạy {k['nhay']:.3f} {k['nhay_ktc']} | đặc hiệu {k['dac_hieu']:.3f} {k['dac_hieu_ktc']}"
              f" | J {k['J']:+.3f} | MCC {k['mcc']:+.3f}")

    # 2) đối chứng âm dựng tự động
    rng = random.Random(20261115)
    theo_cau = defaultdict(set)
    for c in cap:
        theo_cau[c["cau"]] |= {c["url_a"], c["url_b"]}
    caus = [c for c in theo_cau if len(theo_cau[c]) >= 2]
    am = []
    for _ in range(args.so_doi_chung):
        c1, c2 = rng.sample(caus, 2)
        u1, u2 = rng.choice(sorted(theo_cau[c1])), rng.choice(sorted(theo_cau[c2]))
        t1 = van_ban_tot_nhat(text, c1, u1) + " " + tieu_de.get(u1, "")
        t2 = van_ban_tot_nhat(text, c2, u2) + " " + tieu_de.get(u2, "")
        _, ct = trung_nguyen_van(t1, t2)
        d1, _ = dan_nguon(t1, u2, html_a=TV.doc_html(u1, KHO))
        d2, _ = dan_nguon(t2, u1, html_a=TV.doc_html(u2, KHO))
        vb, _ = cung_van_ban_goc(t1, t2)
        am.append(dict(pt=False, co_canh=False, containment=ct.get("containment"), dan=bool(d1 or d2), vb=bool(vb)))
    bao_nham = {ten: sum(1 for x in am if f(x)) for ten, f in bo.items()}
    print(f"\nĐối chứng âm dựng tự động ({len(am)} cặp khác câu hỏi) — số cặp bị gắn cờ:")
    for ten, n in bao_nham.items():
        print(f"  {ten:26s} {n:3d}/{len(am)} ({n/len(am):.1%})")

    ra = GOC / args.ra
    ra.parent.mkdir(parents=True, exist_ok=True)
    ra.write_text(json.dumps(dict(nguong_trung_nguyen_van=ng_chon, dev_quet=[(n, k) for n, k in quet],
                                  test=kq_test, doi_chung_am=bao_nham, so_doi_chung=len(am),
                                  phan_bo_nhan_test=dict(Counter(x["nhan"] for x in test)),
                                  chi_tiet=ds), ensure_ascii=False, indent=1), encoding="utf-8")
    print("\nGhi:", ra.relative_to(GOC).as_posix())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
