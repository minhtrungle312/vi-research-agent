"""Tải toàn văn các bài báo trong bộ nhãn, để đo recall của tín hiệu common_source.

Phải chạy trên MÁY CỦA BẠN: môi trường agent bị chặn allowlist, không gọi ra
được 28 domain báo Việt Nam mà phép đo cần.

    python scripts/tai_toan_van.py            # chỉ 7 cụm có nhãn common_source
    python scripts/tai_toan_van.py --tat-ca   # cả 16 cụm (72 URL)

Kết quả: mỗi URL một tệp ``data/eval/toan_van/<sha1>.json`` gồm
``{url, text, title, http_status, fetched_at, loi}``. Chạy lại thì bỏ qua
URL đã tải thành công, nên cứ chạy tiếp sau khi mở tay vài link bị chặn.

Sau khi tải xong:

    python scripts/do_recall_common_source.py

Lưu ý như ``kiem_tra_link.py``: User-Agent tự khai, không giả dạng trình
duyệt. Báo nào trả 403 thì tệp kết quả ghi ``loi`` và KHÔNG có ``text`` —
harness sẽ đếm URL đó là "thiếu văn bản" thay vì tính thành recall trượt.
Muốn đưa những bài đó vào phép đo thì mở tay, lưu nội dung rồi dùng
``--nhap-tay <tệp>`` (mỗi dòng: ``<url><TAB><đường dẫn tệp .txt/.html>``).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import time
from datetime import datetime, timezone
from pathlib import Path

import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
EVAL = ROOT / "data" / "eval"
DICH = EVAL / "toan_van"
TIMEOUT = 25
NGHI_GIUA_HAI_LAN_GOI = 1.5
"""Giây. Tải tuần tự, có nghỉ — 72 URL không cần song song, và làm chậm lại
là phép lịch sự tối thiểu với báo điện tử."""
USER_AGENT = "vi-research-agent/0.1 (luan van thac si; tai toan van de danh gia)"


def ten_tep(url: str) -> Path:
    return DICH / f"{hashlib.sha1(url.encode('utf-8')).hexdigest()[:16]}.json"


def bo_chu_tu_html(html: str) -> tuple[str, str]:
    """(tiêu đề, văn bản) — gom các thẻ <p>, cùng cách browser_provider dùng."""
    soup = BeautifulSoup(html, "html.parser")
    for the in soup(["script", "style", "nav", "header", "footer", "aside"]):
        the.decompose()
    tieu_de = soup.title.string.strip() if soup.title and soup.title.string else ""
    doan = [p.get_text(" ", strip=True) for p in soup.find_all("p")]
    return tieu_de, "\n".join(d for d in doan if d)


def thu_thap_url(tat_ca: bool) -> list[str]:
    cap = json.loads((EVAL / "cap_trung_lap_tieng_viet.json").read_text(encoding="utf-8"))
    ra: list[str] = []
    for cum in cap["examples"]:
        co_cs = any(b["relation_type"] == "common_source" for b in cum["duplicates"])
        if not (tat_ca or co_cs):
            continue
        ra.append(cum["original_url"])
        ra.extend(b["url"] for b in cum["duplicates"])
    return list(dict.fromkeys(ra))


def ghi(url: str, *, text: str = "", title: str = "", status: str = "", loi: str = "") -> None:
    ten_tep(url).write_text(
        json.dumps(
            {
                "url": url,
                "text": text,
                "title": title,
                "http_status": status,
                "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "loi": loi,
            },
            ensure_ascii=False,
            indent=1,
        ),
        encoding="utf-8",
    )


def da_co_text(url: str) -> bool:
    tep = ten_tep(url)
    if not tep.exists():
        return False
    try:
        return bool((json.loads(tep.read_text(encoding="utf-8")).get("text") or "").strip())
    except (json.JSONDecodeError, UnicodeDecodeError):
        return False


def tai_mot(url: str) -> str:
    """Trả về mô tả ngắn kết quả để in ra màn hình."""
    try:
        resp = requests.get(
            url, timeout=TIMEOUT, allow_redirects=True, headers={"User-Agent": USER_AGENT}
        )
    except requests.exceptions.RequestException as exc:
        ghi(url, status="ERR", loi=f"{type(exc).__name__}: {exc}"[:300])
        return "ERR"
    if resp.status_code != 200:
        ghi(url, status=str(resp.status_code), loi="khong phai 200")
        return str(resp.status_code)
    resp.encoding = resp.encoding or resp.apparent_encoding
    tieu_de, text = bo_chu_tu_html(resp.text)
    ghi(url, text=text, title=tieu_de, status="200")
    return f"200 ({len(text)} ký tự)"


def nhap_tay(duong_dan: Path) -> int:
    """Nạp các bài đã lưu tay: mỗi dòng ``url<TAB>đường dẫn``."""
    dem = 0
    for dong in duong_dan.read_text(encoding="utf-8").splitlines():
        if not dong.strip() or dong.lstrip().startswith("#"):
            continue
        url, _, tep = dong.partition("\t")
        noi_dung = Path(tep.strip()).read_text(encoding="utf-8", errors="replace")
        if "<" in noi_dung[:512] and ">" in noi_dung[:512]:
            tieu_de, text = bo_chu_tu_html(noi_dung)
        else:
            tieu_de, text = "", noi_dung
        ghi(url.strip(), text=text, title=tieu_de, status="nhap_tay")
        dem += 1
    return dem


def main() -> None:
    dt = argparse.ArgumentParser(description=__doc__)
    dt.add_argument("--tat-ca", action="store_true", help="tải cả 16 cụm, không chỉ 7 cụm có nhãn")
    dt.add_argument("--nhap-tay", type=Path, help="tệp url<TAB>đường dẫn cho bài đã lưu tay")
    doi_so = dt.parse_args()

    DICH.mkdir(parents=True, exist_ok=True)
    if doi_so.nhap_tay:
        print(f"Đã nạp tay {nhap_tay(doi_so.nhap_tay)} bài")
        return

    url = thu_thap_url(doi_so.tat_ca)
    con_lai = [u for u in url if not da_co_text(u)]
    print(f"{len(url)} URL, {len(url) - len(con_lai)} đã có toàn văn, tải {len(con_lai)}")

    for chi_so, u in enumerate(con_lai, 1):
        print(f"[{chi_so}/{len(con_lai)}] {u[:90]} -> {tai_mot(u)}", flush=True)
        time.sleep(NGHI_GIUA_HAI_LAN_GOI)

    co = sum(1 for u in url if da_co_text(u))
    print(f"\nCó toàn văn: {co}/{len(url)}. Thư mục: {DICH}")
    if co < len(url):
        print("Các URL còn thiếu (mở tay rồi dùng --nhap-tay):")
        for u in url:
            if not da_co_text(u):
                print("  ", u)


if __name__ == "__main__":
    main()
