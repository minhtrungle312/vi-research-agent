"""Cho mô hình gán nhãn D0–D4 cho các cặp nguồn đã có nhãn người (19/11/2026).

    python scripts/tn2_gan_mo_hinh.py --kiem-tra      # chỉ in mẫu prompt, không gọi mô hình
    python scripts/tn2_gan_mo_hinh.py                 # gán 59 cặp hai người cùng gán
    python scripts/tn2_gan_mo_hinh.py --tat-ca        # gán cả 180 cặp test

Dùng để trả lời: ranh giới D1/D2 là do người gán thiếu thông tin, hay là do
thang nhãn? Mô hình nhận **đúng lượng thông tin của phiếu** (nhận định chung,
tiêu đề và trích dẫn hai bên) — cố ý không cho thêm toàn văn, để so sánh công
bằng với người gán.

Kết quả đã dùng trong luận văn (mục 6.3.3) nằm ở
``ket_qua/tn2/nhan_mo_hinh_59cap.json``: 51/59 cặp D2, 7 D1, 1 D0, không cặp nào
D3 hay D4. Lượt đó chạy bằng một mô hình suy luận ngoài repo; script này gọi mô
hình chấm điểm cấu hình trong ``config/default.yaml`` (``llm.scoring``), nên con
số có thể khác — phần kết luận chỉ dựa vào **hình dạng** của phân bố (suy biến
về D2), không dựa vào từng cặp.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "src"))

PROMPT = """Bạn gán nhãn mức PHỤ THUỘC giữa hai nguồn (A, B) cùng được dùng làm bằng chứng cho một nhận định.
Câu hỏi: B có phải xác nhận ĐỘC LẬP với A không?
Chọn mức CAO NHẤT đúng:
D4 = đăng lại hoặc dịch nguyên văn (cùng câu chữ; hai trang của cùng một bài).
D3 = dẫn lại, trích lại CÓ ghi nguồn bên kia.
D2 = cùng NGUỒN SƠ CẤP: cùng văn bản pháp quy, cùng báo cáo, cùng thông cáo, cùng người phát ngôn — dù hai bài khác nhau.
D1 = cùng sự kiện gốc nhưng tường thuật độc lập, không dựa trên một tài liệu cụ thể.
D0 = độc lập hoàn toàn.
Chỉ trả về đúng một trong năm chuỗi: D0, D1, D2, D3, D4. Không giải thích."""


def mo_ta_cap(d: dict) -> str:
    return (
        f"Nhận định chung: {(d.get('nhan_dinh_chung') or '')[:300]}\n"
        f"A ({d['mien_a']}, {d['ngon_ngu_a']}): {d['tieu_de_a'][:120]}\n  trích: {d['trich_a'][:500]}\n"
        f"B ({d['mien_b']}, {d['ngon_ngu_b']}): {d['tieu_de_b'][:120]}\n  trích: {d['trich_b'][:500]}"
    )


def nhan_tu_phieu(path: Path) -> dict:
    from openpyxl import load_workbook

    wb = load_workbook(path, read_only=True, data_only=True)
    rows = list(wb["TN2_cap_nguon"].iter_rows(values_only=True))
    hd = [str(x or "") for x in rows[0]]
    im = hd.index("cap_id")
    inh = next(i for i, x in enumerate(hd) if x.startswith("NHÃN"))
    return {str(r[im]): str(r[inh] or "").strip().upper() for r in rows[1:] if r[im]}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dac-trung", default="data/nhan/tn2_phat_lai50.dac_trung.json")
    ap.add_argument("--nhan-chot", default="data/nhan/nhan_chot.json")
    ap.add_argument("--phieu-1", default="data/nhan/gan_nhan_mu_nguoi1_ban2.xlsx")
    ap.add_argument("--phieu-2", default="data/nhan/gan_nhan_mu_nguoi2.xlsx")
    ap.add_argument("--tat-ca", action="store_true", help="gán cả 180 cặp test thay vì 59 cặp hai người cùng gán")
    ap.add_argument("--kiem-tra", action="store_true", help="in một prompt mẫu rồi dừng")
    ap.add_argument("--ra", default="ket_qua/tn2/nhan_mo_hinh.json")
    # Gemini "thinking" tiêu token trước khi sinh chữ: với trần 16 token, lượt chạy
    # 21/11/2026 chỉ lấy được nhãn cho 21/59 cặp (38 lượt trả rỗng). Để trần rộng.
    ap.add_argument("--max-tokens", type=int, default=256)
    ap.add_argument("--lam-lai", action="store_true", help="bỏ qua nhãn đã lưu, gán lại từ đầu")
    args = ap.parse_args()

    DT = json.loads((GOC / args.dac_trung).read_text(encoding="utf-8"))
    chot = json.loads((GOC / args.nhan_chot).read_text(encoding="utf-8"))["tn2_test"]
    ids = [c for c in chot if c in DT]
    if not args.tat_ca:
        n1 = nhan_tu_phieu(GOC / args.phieu_1)
        n2 = nhan_tu_phieu(GOC / args.phieu_2)
        # Người 2 gán một phần ở lượt mù ĐẦU (CSV), phần còn lại ở phiếu bản 2.
        import csv as _csv

        cu = GOC / "data/nhan/nguoi2_tn2_mu_dot1.csv"
        if cu.exists():
            with cu.open(encoding="utf-8-sig") as f:
                for r in _csv.DictReader(f):
                    k = [x for x in r if "cap" in x.lower()]
                    v = [x for x in r if "nhan" in x.lower() or x.upper().startswith("NHÃN")]
                    if k and v and str(r[k[0]]).strip() and str(r[v[0]] or "").strip():
                        n2.setdefault(str(r[k[0]]).strip(), str(r[v[0]]).strip().upper())
        ids = [c for c in ids if n1.get(c) and n2.get(c)]
    print(f"{len(ids)} cặp sẽ gán")

    if args.kiem_tra:
        print("\n--- hệ thống ---\n" + PROMPT)
        print("\n--- prompt mẫu ---\n" + mo_ta_cap(DT[ids[0]]))
        return 0

    from vi_research_agent.config import load_config
    from vi_research_agent.llm.base import LLMMessage
    from vi_research_agent.llm.factory import get_scoring_llm

    load_config()
    llm = get_scoring_llm()
    ra = GOC / args.ra
    ra_nhan: dict[str, str] = {}
    if ra.exists() and not args.lam_lai:
        ra_nhan = json.loads(ra.read_text(encoding="utf-8"))
        print(f"  đã có {len(ra_nhan)} nhãn trong {ra.name}, chỉ gán phần còn thiếu")
    con = [c for c in ids if c not in ra_nhan]
    hong = 0
    for i, c in enumerate(con, 1):
        tra = llm.complete([LLMMessage(role="user", content=mo_ta_cap(DT[c]))], system=PROMPT,
                           max_tokens=args.max_tokens)
        m = re.search(r"\bD[0-4]\b", tra or "")
        if m:
            ra_nhan[c] = m.group(0)
        else:
            hong += 1
        if i % 10 == 0 or i == len(con):
            print(f"  {i}/{len(con)}" + (f" (hỏng {hong})" if hong else ""), flush=True)
        ra.parent.mkdir(parents=True, exist_ok=True)
        ra.write_text(json.dumps(ra_nhan, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"gán được {len(ra_nhan)}/{len(ids)} cặp" + (f" · {hong} lượt không trả nhãn" if hong else ""))
    if len(ra_nhan) < 0.9 * len(ids):
        print("  ⚠ thiếu nhiều nhãn — chạy lại đúng lệnh này để lấp phần còn thiếu, "
              "hoặc tăng --max-tokens.")

    print("phân bố:", dict(Counter(ra_nhan.values())))

    # So với người gán, ngay trong cùng lượt chạy — số dùng cho mục 6.3.3.
    if not args.tat_ca:
        def kappa(a, b):
            n = len(a)
            po = sum(x == y for x, y in zip(a, b)) / n
            ka, kb = Counter(a), Counter(b)
            pe = sum(ka[k] * kb[k] for k in set(ka) | set(kb)) / (n * n)
            return (po - pe) / (1 - pe) if pe < 1 else 0.0

        chung = [c for c in ra_nhan if n1.get(c) and n2.get(c)]
        print(f"  so trên {len(chung)} cặp có đủ ba nhãn")
        for ten, f in (("5 mức", lambda v: v),
                       ("D2+", lambda v: v in {"D2", "D3", "D4"}),
                       ("D3+", lambda v: v in {"D3", "D4"})):
            a = [f(ra_nhan[c]) for c in chung]
            print(f"  κ {ten:6s} mô hình–người 1 {kappa(a, [f(n1[c]) for c in chung]):+.3f}"
                  f" · mô hình–người 2 {kappa(a, [f(n2[c]) for c in chung]):+.3f}")
        print("  LƯU Ý: nếu mô hình không dùng tới D3/D4 thì κ ở ngưỡng D3+ bằng 0 theo định "
              "nghĩa của bộ đoán hằng, không phải bằng chứng về độ khó của ranh giới.")
    print("Ghi:", ra.relative_to(GOC).as_posix())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
