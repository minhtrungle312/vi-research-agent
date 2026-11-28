"""Test bộ fetch trực tiếp, tập trung vào nhánh PDF.

Nhánh PDF không kiểm được bằng lần chạy thật trong môi trường phát triển
(allowlist mạng của sandbox chặn domain nhà xuất bản), nên seam "byte trả về
từ HTTP -> Source.raw_text" được pin ở đây bằng PDF thật làm dữ liệu vào và
``requests.get`` giả — cách này còn chắc hơn kiểm thủ công một lần vì nó chạy
lại ở mọi lần CI.
"""

from __future__ import annotations

import pytest
import requests

from test_pdf_text import _pdf_toi_gian
from vi_research_agent.search.browser_provider import BrowserFallbackSearchProvider
from vi_research_agent.search.cong_truy_cap import CongTruyCap


def _provider(**kw):
    # Cổng mở, không chờ: các ca ở đây kiểm phần PARSE; robots.txt và giãn
    # nhịp có test riêng ở tests/test_cong_truy_cap.py.
    return BrowserFallbackSearchProvider(
        cong=CongTruyCap(ton_trong_robots=False, gian_cach_giay=0.0), **kw
    )

URL = "https://vidu.org/oa/paper.pdf"


class _Resp:
    def __init__(self, content: bytes, content_type: str, text: str = "") -> None:
        self.content = content
        self.headers = {"content-type": content_type}
        self.text = text

    def raise_for_status(self) -> None:
        return None


@pytest.fixture()
def gia_lap_get(monkeypatch):
    def _dat(resp: _Resp) -> None:
        monkeypatch.setattr(requests, "get", lambda *a, **k: resp)

    return _dat


def test_boc_tach_duoc_pdf_thay_vi_parse_thanh_rong(gia_lap_get) -> None:
    """Trước khi có nhánh này, PDF bị đưa qua BeautifulSoup và cho raw_text
    rỗng: nguồn lọt qua bước 2 rồi bị bộ lọc grounding bước 3 loại, nên một
    paper đúng chủ đề biến mất không để lại dấu vết."""
    pdf = _pdf_toi_gian(["Xuat khau thep sang EU giam 12% nam 2024."])
    gia_lap_get(_Resp(pdf, "application/pdf", text="<rac do decode nhi phan>"))

    sources = _provider().search(URL)

    assert len(sources) == 1
    assert "Xuat khau thep sang EU giam 12% nam 2024." in sources[0].raw_text
    assert sources[0].retrieved_via == "browser_fallback:pdf"
    assert sources[0].url == URL


def test_nhan_ra_pdf_du_content_type_khai_bao_sai(gia_lap_get) -> None:
    """Quyết định theo chữ ký đầu tệp, không theo header: nhiều cổng thông tin
    trong nước trả text/html cho file PDF."""
    gia_lap_get(_Resp(_pdf_toi_gian(["Noi dung that la pdf."]), "text/html", text="<html></html>"))

    sources = _provider().search(URL)

    assert sources[0].retrieved_via == "browser_fallback:pdf"
    assert "Noi dung that la pdf." in sources[0].raw_text


def test_pdf_khong_co_lop_text_van_tra_ve_nguon(gia_lap_get) -> None:
    """PDF scan ảnh cho văn bản rỗng. Vẫn trả về Source (không raise, không
    bỏ qua) để ``so_nguon_thieu_toan_van`` đếm được đúng ca này."""
    gia_lap_get(_Resp(b"%PDF-1.4\nhong", "application/pdf"))

    sources = _provider().search(URL)

    assert len(sources) == 1
    assert sources[0].raw_text == ""


def test_van_parse_html_nhu_cu(gia_lap_get) -> None:
    html = "<html><head><title>Tin thep</title></head><body><p>Xuat khau giam.</p></body></html>"
    gia_lap_get(_Resp(html.encode("utf-8"), "text/html", text=html))

    sources = _provider().search("https://bao.vn/tin")

    assert sources[0].title == "Tin thep"
    assert sources[0].raw_text == "Xuat khau giam."
    assert sources[0].retrieved_via == "browser_fallback"



def test_robots_cam_thi_khong_goi_http_trang(monkeypatch):
    """Cổng chặn TRƯỚC khi tải: URL bị robots.txt cấm không được chạm tới."""
    import requests

    goi = []
    monkeypatch.setattr(requests, "get", lambda *a, **k: goi.append(a[0]))
    cong = CongTruyCap(
        tai_robots=lambda u: (200, "User-agent: *\nDisallow: /\n"), ngu=lambda s: None
    )
    assert BrowserFallbackSearchProvider(cong=cong).search("https://bao.vn/tin") == []
    assert goi == []
    assert cong.bi_chan and cong.bi_chan[0][0] == "https://bao.vn/tin"
