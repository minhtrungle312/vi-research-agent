"""Pin các lỗi phát hiện trên lần chạy thật 17/10/2026 (run ff1e0805)."""
from vi_research_agent.export.markdown import to_markdown
from vi_research_agent.models.schemas import BilingualReport, Source, SourceLanguage, SubQueryGap
from vi_research_agent.report import verify as V
from vi_research_agent.search.sua_mat_ky_tu import mat_chu_a_mu, tai_lai_nguon_mat_ky_tu


def _lech(cau, *quotes):
    kho = V._kho_so_cua_trich_dan(quotes)
    return [t for t, d in V._cac_so(cau) if not (d & kho)]


# --- Kiểm số: 5/7 cờ của lần chạy là báo động giả ---------------------------

def test_co2_va_co_chi_so_duoi_khong_bao_gia():
    assert _lech("lượng khí thải CO2 phát sinh", "lượng khí thải CO₂ phát sinh") == []
    assert _lech("dưới 20 USD mỗi tấn CO2", "less than USD20 per metric ton of carbon dioxide") == []


def test_ten_thang_tieng_anh_khop_so_thang():
    assert _lech("kể từ tháng 10/2023", "Effective since October 2023") == []
    assert _lech("Từ tháng 1/2026", "In January 2026, the EU will") == []
    assert _lech("đến hết 31/12/2025", "1 October 2023 to 31 December 2025") == []


def test_may_la_dong_tu_khong_thanh_thang_5():
    assert _lech("giảm 5%", "prices may fall") == ["5"]


def test_nam_do_mo_hinh_tu_them_van_bi_bat():
    """2/7 cờ là lỗi THẬT: trích dẫn không có năm."""
    q = "xuất khẩu sang EU chiếm gần 23% tổng lượng thép, tăng 86,2% so với năm 2022"
    assert _lech("Trong năm 2023, xuất khẩu sang EU chiếm gần 23%", q) == ["2023"]


# --- Mất chữ â/Â ở văn bản do API tìm kiếm trả về ---------------------------

# Văn bản KHÔNG lặp: kiểm "cùng bài" cần đủ cụm 6 từ phân biệt.
_DUNG = " ".join(
    f"Đoạn {i}: Liên minh châu Âu áp dụng cơ chế số {i}, người dân vùng {i} cần nắm thông tin mục {i}."
    for i in range(60)
) + " Xuất khẩu tăng mạnh, ấn tượng, ầm ĩ, ẩn số, ẫm, ậm ừ."
_LOI = _DUNG.replace("â", "").replace("Â", "")


def test_nhan_dien_mat_chu_a_mu():
    assert mat_chu_a_mu(_LOI) and not mat_chu_a_mu(_DUNG)
    assert not mat_chu_a_mu("English text without Vietnamese letters. " * 100)
    assert not mat_chu_a_mu(_LOI[:500]), "văn bản ngắn: không đủ căn cứ"


class _Fetcher:
    def __init__(self, text):
        self.text, self.calls = text, []

    def search(self, url, max_results=1, **kw):
        self.calls.append(url)
        return [Source(url=url, raw_text=self.text)] if self.text is not None else []


def test_tai_lai_sua_tai_cho_giu_id():
    s = Source(id="s1", url="https://vnce.vn/a", raw_text=_LOI, language=SourceLanguage.VI, retrieved_via="search_api")
    kq = tai_lai_nguon_mat_ky_tu([s], _Fetcher(_DUNG), toi_da=5)
    assert kq.da_sua == ["https://vnce.vn/a"] and s.id == "s1"
    assert "châu Âu" in s.raw_text and s.retrieved_via == "search_api+tai_lai_mat_ky_tu"


def test_ban_tai_lai_ngan_hoac_van_loi_thi_giu_ban_cu():
    for moi in ("Trang chặn bot", _LOI, None):
        s = Source(url="https://x.vn", raw_text=_LOI)
        kq = tai_lai_nguon_mat_ky_tu([s], _Fetcher(moi), toi_da=5)
        assert kq.da_sua == [] and kq.phat_hien == ["https://x.vn"] and s.raw_text == _LOI


def test_tran_dem_luot_tai_ke_ca_khi_that_bai():
    nguon = [Source(url=f"https://x.vn/{i}", raw_text=_LOI) for i in range(4)]
    for moi in (_DUNG, "Trang chặn bot"):
        f = _Fetcher(moi)
        kq = tai_lai_nguon_mat_ky_tu(nguon if moi != _DUNG else [Source(url=s.url, raw_text=_LOI) for s in nguon], f, toi_da=2)
        assert len(f.calls) == 2 and len(kq.phat_hien) == 4


def test_ban_tai_lai_ngan_hon_nhieu_nhung_cung_bai_van_nhan():
    """Lần chạy 17/10/2026: bản API có menu/sidebar dài gấp 3–6 lần thân bài."""
    menu = " ".join(f"Chuyên mục {i} Tin nổi bật {i} Đăng nhập Quảng cáo {i}" for i in range(400))
    s = Source(url="https://moit.gov.vn/a", raw_text=menu + " " + _LOI + " " + menu)
    kq = tai_lai_nguon_mat_ky_tu([s], _Fetcher(_DUNG), toi_da=5)
    assert kq.da_sua == ["https://moit.gov.vn/a"] and s.raw_text == _DUNG


def test_tai_ve_bai_khac_thi_giu_ban_cu():
    khac = " ".join(f"Câu {i}: giá vàng hôm nay tăng ở thị trường số {i} theo nhận định của chuyên gia {i}." for i in range(60))
    s = Source(url="https://x.vn/a", raw_text=_LOI)
    assert tai_lai_nguon_mat_ky_tu([s], _Fetcher(khac), toi_da=5).da_sua == []


# --- "Chưa trả lời được" không được nói sai lý do ---------------------------

def test_markdown_tach_loi_soan_khoi_khong_co_bang_chung():
    r = BilingualReport(
        query="q", statements=[], summary_vi="s", summary_en="s", evidence_metrics=[],
        unanswered_sub_queries=[
            SubQueryGap(sub_query_id="a", text="Nhánh trống"),
            SubQueryGap(sub_query_id="b", text="Nhánh lỗi", ly_do="loi_soan", so_nhan_dinh=22),
        ],
    )
    md = to_markdown(r)
    phan = md[md.index("## Chưa trả lời được"):]
    assert "không thu được bằng chứng" in phan.split("Nhánh lỗi")[0]
    assert "Nhánh lỗi — 22 nhận định; mô hình trả về định dạng hỏng" in phan
    assert "CÓ bằng chứng" in phan
