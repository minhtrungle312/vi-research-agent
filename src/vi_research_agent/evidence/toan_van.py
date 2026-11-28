"""Kho toàn văn tải lại (15/11/2026).

Vì sao có module này: ``Source.raw_text`` trong các lần chạy đã lưu chỉ là phần
văn bản mà API tìm kiếm trả về. Đo trên 180 cặp nhãn mù của ``phat_lai50``:
109/360 lượt nguồn có dưới 50 cụm 8 từ — gần như không có chữ (nhiều nhất là
``thuvienphapluat.vn``, ``laodong.vn``, ``congbao.chinhphu.vn``). Các tín hiệu
phụ thuộc dựa vào nguồn gốc (trùng nguyên văn, dẫn nguồn, cùng văn bản gốc) vì
thế không có gì để khớp.

Kho này lưu bản tải lại ở ``data/toan_van/`` theo băm URL, KHÔNG sửa tệp
``runs/*.json`` — các tệp đó là bản ghi thí nghiệm, phải giữ nguyên để tái lập.
HTML được giữ (nén gzip) vì tín hiệu "dẫn nguồn" cần các liên kết ``<a href>``
trỏ sang miền bên kia; ``raw_text`` của lần chạy không còn giữ liên kết nào.
"""
from __future__ import annotations

import gzip
import hashlib
import json
import time
from pathlib import Path
from typing import Optional

THU_MUC_MAC_DINH = Path("data/toan_van")


def _khoa(url: str) -> str:
    return hashlib.sha1(url.strip().encode("utf-8")).hexdigest()[:16]


def duong_dan(url: str, thu_muc: Optional[Path] = None) -> tuple[Path, Path]:
    """Trả (tệp meta .json, tệp html .html.gz) cho một URL."""
    d = Path(thu_muc or THU_MUC_MAC_DINH)
    k = _khoa(url)
    return d / f"{k}.json", d / f"{k}.html.gz"


def luu(
    url: str,
    *,
    text: str,
    html: str = "",
    trang_thai: str = "ok",
    thu_muc: Optional[Path] = None,
) -> Path:
    p_meta, p_html = duong_dan(url, thu_muc)
    p_meta.parent.mkdir(parents=True, exist_ok=True)
    p_meta.write_text(
        json.dumps(
            {
                "url": url,
                "trang_thai": trang_thai,
                "tai_luc": time.strftime("%Y-%m-%dT%H:%M:%S"),
                "so_ky_tu": len(text or ""),
                "so_ky_tu_html": len(html or ""),
                "text": text or "",
            },
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    if html:
        p_html.write_bytes(gzip.compress(html.encode("utf-8", "replace")))
    return p_meta


def doc(url: str, thu_muc: Optional[Path] = None) -> Optional[dict]:
    p_meta, _ = duong_dan(url, thu_muc)
    if not p_meta.exists():
        return None
    try:
        return json.loads(p_meta.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def doc_html(url: str, thu_muc: Optional[Path] = None) -> str:
    _, p_html = duong_dan(url, thu_muc)
    if not p_html.exists():
        return ""
    try:
        return gzip.decompress(p_html.read_bytes()).decode("utf-8", "replace")
    except OSError:
        return ""


def van_ban(url: str, du_phong: str = "", thu_muc: Optional[Path] = None) -> str:
    """Toàn văn tốt nhất hiện có: bản tải lại nếu DÀI HƠN bản của lần chạy.

    Không ghi đè vô điều kiện: có trang trả về bản rút gọn hoặc trang chặn bot
    ngắn hơn hẳn bản API đã lưu (đã gặp khi sửa lỗi mất chữ "â" ngày 14/11).
    """
    d = doc(url, thu_muc)
    moi = (d or {}).get("text") or ""
    return moi if len(moi) > len(du_phong or "") else (du_phong or "")
