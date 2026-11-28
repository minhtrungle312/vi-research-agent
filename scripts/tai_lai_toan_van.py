"""Tải lại TOÀN VĂN + HTML cho các nguồn có văn bản mỏng (15/11/2026).

    python scripts/tai_lai_toan_van.py --dot phat_lai50 --kiem-tra
    python scripts/tai_lai_toan_van.py --dot phat_lai50
    python scripts/tai_lai_toan_van.py --dot phat_lai50 --toi-thieu 2000 --gioi-han 50

Vì sao: ``Source.raw_text`` của lần chạy chỉ là phần API tìm kiếm trả về, và
109/360 lượt nguồn trong 180 cặp nhãn mù gần như không có chữ. Ba tín hiệu
nguồn gốc (``evidence/tin_hieu_provenance.py``) cần toàn văn, còn tín hiệu
"dẫn nguồn" cần cả HTML để đọc các liên kết ``<a href>``.

Kết quả ghi vào ``data/toan_van/`` (băm URL), KHÔNG sửa ``runs/*.json``.
Chạy lại lệnh này thì các URL đã có trong kho được bỏ qua, trừ khi ``--lam-lai``.
Tôn trọng robots.txt và giãn cách giữa các lượt bằng ``CongTruyCap`` — cùng cổng
truy cập mà tác tử dùng.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "src"))

from vi_research_agent.evidence import toan_van as TV  # noqa: E402
from vi_research_agent.search.cong_truy_cap import USER_AGENT, CongTruyCap  # noqa: E402

KHO = GOC / "data/toan_van"


def nguon_cua_dot(ten_dot: str) -> list[dict]:
    """Mọi nguồn (url, độ dài raw_text hiện có) của một đợt chạy hàng loạt."""
    td = GOC / f"ket_qua/hang_loat/{ten_dot}/tien_do.jsonl"
    if not td.exists():
        raise SystemExit(f"Không thấy sổ tiến độ: {td}")
    ra: dict[str, dict] = {}
    for dong in td.read_text(encoding="utf-8").splitlines():
        if not dong.strip():
            continue
        r = json.loads(dong)
        if r.get("trang_thai") != "xong":
            continue
        p = GOC / f"runs/{r['run_id']}.json"
        if not p.exists():
            continue
        state = json.loads(p.read_text(encoding="utf-8"))["state"]
        for s in state.get("sources") or []:
            u = s.get("url") or ""
            n = len(s.get("raw_text") or "")
            if u and (u not in ra or n > ra[u]["so_ky_tu"]):
                ra[u] = {"url": u, "so_ky_tu": n, "tieu_de": s.get("title") or ""}
        del state
    return sorted(ra.values(), key=lambda x: x["so_ky_tu"])


def url_trong_phieu_nhan(tep: Path) -> set[str]:
    """URL của các cặp trong phiếu gán nhãn TN2 (cả dev lẫn test)."""
    from openpyxl import load_workbook

    wb = load_workbook(tep, read_only=True, data_only=True)
    rows = list(wb["TN2_cap_nguon"].iter_rows(values_only=True))
    hd = [str(x or "") for x in rows[0]]
    ia, ib = hd.index("URL A"), hd.index("URL B")
    return {str(r[i]) for r in rows[1:] for i in (ia, ib) if r[i]}


def tai_mot(url: str, cong: CongTruyCap, timeout: float) -> tuple[str, str, str]:
    """-> (text, html, trạng thái)."""
    import requests
    from bs4 import BeautifulSoup

    from vi_research_agent.preprocessing.pdf_text import extract_pdf_text, is_pdf_bytes

    if not cong.cho_phep(url):
        return "", "", "robots_chan"
    cong.cho_luot(url)
    try:
        resp = requests.get(url, timeout=timeout, headers={"User-Agent": USER_AGENT})
        resp.raise_for_status()
    except Exception as exc:  # requests.RequestException và lỗi mạng khác
        return "", "", f"loi:{type(exc).__name__}"
    if is_pdf_bytes(resp.content):
        return extract_pdf_text(resp.content), "", "pdf"
    html = resp.text
    soup = BeautifulSoup(html, "html.parser")
    # Lấy cả <p> và <li>: văn bản pháp quy trên thuvienphapluat/congbao nằm
    # trong danh sách, nếu chỉ lấy <p> thì ra rỗng — đúng nhóm domain đang thiếu chữ.
    text = " ".join(e.get_text(" ", strip=True) for e in soup.find_all(["p", "li"]))
    return text, html, "ok"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dot", default="phat_lai50", help="tên đợt trong ket_qua/hang_loat/")
    ap.add_argument("--toi-thieu", type=int, default=3000,
                    help="chỉ tải lại nguồn có raw_text ngắn hơn ngần này ký tự (mặc định 3000)")
    ap.add_argument("--gioi-han", type=int, default=0, help="tối đa bao nhiêu URL (0 = không giới hạn)")
    ap.add_argument("--timeout", type=float, default=30.0)
    ap.add_argument("--lam-lai", action="store_true", help="tải lại cả URL đã có trong kho")
    ap.add_argument("--chi-nhan", action="store_true",
                    help="chỉ các URL có trong phiếu gán nhãn TN2 (mặc định nên bật: ~300 URL thay vì ~3.700)")
    ap.add_argument("--phieu", default="data/nhan/gan_nhan_phat_lai50.xlsx")
    ap.add_argument("--kiem-tra", action="store_true", help="chỉ liệt kê, không tải")
    args = ap.parse_args()

    ds = [s for s in nguon_cua_dot(args.dot) if s["so_ky_tu"] < args.toi_thieu]
    if args.chi_nhan:
        giu = url_trong_phieu_nhan(GOC / args.phieu)
        ds = [s for s in ds if s["url"] in giu]
    if not args.lam_lai:
        ds = [s for s in ds if TV.doc(s["url"], KHO) is None]
    if args.gioi_han:
        ds = ds[: args.gioi_han]
    mien = Counter(s["url"].split("/")[2] if "//" in s["url"] else "?" for s in ds)
    print(f"Đợt {args.dot}: {len(ds)} URL cần tải (raw_text < {args.toi_thieu} ký tự)")
    for m, n in mien.most_common(12):
        print(f"  {n:4d}  {m}")
    if args.kiem_tra:
        return 0

    cong = CongTruyCap()
    dem = Counter()
    for i, s in enumerate(ds, 1):
        text, html, tt = tai_mot(s["url"], cong, args.timeout)
        TV.luu(s["url"], text=text, html=html, trang_thai=tt, thu_muc=KHO)
        dem[tt] += 1
        if i % 10 == 0 or i == len(ds):
            print(f"  {i}/{len(ds)} | {dict(dem)}", flush=True)
    print("Xong:", dict(dem))
    print("Kho:", KHO.as_posix())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
