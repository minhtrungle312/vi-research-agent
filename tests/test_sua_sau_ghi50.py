"""Các sửa sau đánh giá ghi50 (10/11/2026): ngày đăng, phân xử bất đồng có
ngày + loại cap_nhat, lọc làm tròn, gộp trùng, cờ nhẹ số từ tiêu đề nguồn,
tách "7,8", giấu chữ nhận định có số lạ."""
import datetime as dt

from fakes import FakeLLMClient

from vi_research_agent.evidence import conflict as C
from vi_research_agent.models.schemas import (
    BilingualReport, CitedStatement, Claim, EvidenceConflict, ExtractedEvidence, KetQuaKiemTra, Source,
)
from vi_research_agent.report import verify as V
from vi_research_agent.report.sections import _ngu_canh_mot_muc, nhan_dinh_co_so_la
from vi_research_agent.models.schemas import SubQuery
from vi_research_agent.search.ngay_dang import doan_ngay_dang, gan_ngay_dang


# --- ngày đăng ---------------------------------------------------------------

def test_ngay_tu_url_va_tien_to_doan_trich():
    assert doan_ngay_dang("https://www.quanlynhanuoc.vn/2026/05/22/bai", "") == (dt.date(2026, 5, 22), "url")
    assert doan_ngay_dang("https://tuoitre.vn/abc-20261022153045.htm", "")[1] == "url"
    assert doan_ngay_dang("https://x.vn/a", "Nov 17, 2025 — Theo đó, Nghị quyết…") == (dt.date(2025, 11, 17), "doan_trich")
    assert doan_ngay_dang("https://x.vn/a", "Ngày đăng: 03/04/2026 Nội dung")[0] == dt.date(2026, 4, 3)


def test_khong_doan_ngay_su_kien_hay_banner():
    assert doan_ngay_dang("https://x.vn/a", "Ngày 04/5/2025, Quốc hội ban hành Nghị quyết") == (None, None)
    assert doan_ngay_dang("https://vneconomy.vn/a.htm", "Thứ Bảy, 31/10/2026 [Facebook]") == (None, None)


def test_gan_ngay_khong_ghi_de_va_khong_nhan_ngay_tuong_lai():
    a = Source(url="https://x.vn/a", raw_text="Nov 17, 2025 — x", published_at=dt.datetime(2020, 1, 1))
    b = Source(url="https://x.vn/b", raw_text="Dec 30, 2099 — x")
    c = Source(url="https://x.vn/c", raw_text="Nov 17, 2025 — x")
    assert gan_ngay_dang([a, b, c]) == 1
    assert a.published_at.year == 2020 and a.published_at_nguon == "api"
    assert b.published_at is None and c.published_at_nguon == "doan_trich"


# --- bất đồng ------------------------------------------------------------------

def _hai(qa, qb, ngay_b=None):
    sa = Source(id="sa", url="https://a.vn", published_at=dt.datetime(2026, 4, 10))
    sb = Source(id="sb", url="https://b.vn", published_at=ngay_b)
    ea = ExtractedEvidence(id="ea", claim_id="c1", source_id="sa", quote=qa)
    eb = ExtractedEvidence(id="eb", claim_id="c2", source_id="sb", quote=qb)
    return [Claim(id="c1", text="x", sub_query_id="q"), Claim(id="c2", text="y", sub_query_id="q")], [ea, eb], [sa, sb]


def test_prompt_co_ngay_gui_ngay_va_nhan_cap_nhat():
    claims, ev, srcs = _hai("ADB dự báo 7,2% năm 2026", "ADB hạ dự báo xuống 6,4%", dt.datetime(2026, 9, 1))
    llm = FakeLLMClient(json_responses=[{"ket_qua": [{"pair_id": "p0", "mau_thuan": True, "loai": "cap_nhat", "moi_hon": "B", "mo_ta": "m"}]}])
    out = C.phan_xu_cap([(ev[0], ev[1])], claims, srcs, llm, prompt="co_ngay")
    noi_dung = llm.calls[0]["messages"][0].content
    assert "đăng 2026-04-10" in noi_dung and "đăng 2026-09-01" in noi_dung
    assert "cap_nhat" in llm.calls[0]["system"]
    assert out[0].loai == "cap_nhat" and out[0].ben_moi_hon == "b"


def test_prompt_goc_khong_doi():
    claims, ev, srcs = _hai("a 1%", "b 2%")
    llm = FakeLLMClient(json_responses=[{"ket_qua": []}])
    C.phan_xu_cap([(ev[0], ev[1])], claims, srcs, llm)
    assert "đăng" not in llm.calls[0]["messages"][0].content and llm.calls[0]["system"] == C._PROMPT_PHAN_XU


def test_lam_tron():
    assert C._chi_lech_lam_tron("GDP tăng 8,18% nửa đầu năm", "GDP tăng 8,2% nửa đầu năm")
    assert not C._chi_lech_lam_tron("GDP tăng 8,18%", "GDP tăng 7,5%")
    assert not C._chi_lech_lam_tron("không có số", "8,2%")


def test_loc_lam_tron_va_gop_trung(monkeypatch):
    claims, ev, srcs = _hai("GDP tăng 8,18%", "GDP tăng 8,2%")
    def _gia(cap, *a, **k):
        return [EvidenceConflict(claim_ids=["c1", "c2"], evidence_id_a="ea", evidence_id_b="eb", loai="so_lieu"),
                EvidenceConflict(claim_ids=["c1", "c2"], evidence_id_a="ea", evidence_id_b="eb", loai="thoi_diem"),
                EvidenceConflict(claim_ids=["c2", "c1"], evidence_id_a="eb", evidence_id_b="ea", loai="thoi_diem")]
    monkeypatch.setattr(C, "phan_xu_cap", _gia)
    monkeypatch.setattr(C, "tim_cap_ung_vien", lambda *a, **k: [(ev[0], ev[1])])
    tk = {}
    out = C.phat_hien_bat_dong(claims, ev, [], srcs, llm=None, loc_lam_tron=True, gop_trung=True, thong_ke=tk)
    assert [c.loai for c in out] == ["thoi_diem"]
    assert tk["so_bo_vi_lam_tron"] == 1 and tk["so_gop_trung"] == 1


def test_markdown_tach_muc_thong_tin_cap_nhat():
    from vi_research_agent.export.markdown import _khoi_bat_dong

    r = BilingualReport(query="q", conflicts=[
        EvidenceConflict(evidence_id_a="ea", evidence_id_b="eb", loai="so_lieu", mo_ta="lệch"),
        EvidenceConflict(evidence_id_a="ea", evidence_id_b="eb", loai="cap_nhat", mo_ta="IMF nâng dự báo", ben_moi_hon="b"),
    ])
    md = "\n".join(_khoi_bat_dong(r, {"ea": "A", "eb": "B"}, {}))
    assert "## Các điểm nguồn không thống nhất" in md and "## Thông tin đã thay đổi theo thời gian" in md
    assert "(mới hơn): B" in md and "(cũ hơn): A" in md
    assert md.index("IMF") > md.index("## Thông tin đã thay đổi")


# --- kiểm số -------------------------------------------------------------------

def _kiem(cau, quote, title, *, td=True):
    ev = {"e1": ExtractedEvidence(id="e1", claim_id="c", source_id="s1", quote=quote)}
    k = KetQuaKiemTra()
    V._kiem_mot_cau(CitedStatement(text_vi=cau, text_en="", evidence_ids=["e1"]), "", ev, k, set(), {"s1": title} if td else None)
    return k


def test_so_tu_tieu_de_la_co_nhe():
    k = _kiem("Theo Nghị quyết 172/2024/QH15, tuyến đi qua 20 tỉnh.", "tuyến đi qua địa phận 20 tỉnh", "Nghị quyết 172/2024/QH15 về đường sắt")
    assert k.so_cau_co_so_lieu_lech == 0 and k.so_cau_co_so_tu_tieu_de == 1
    k0 = _kiem("Theo Nghị quyết 172/2024/QH15, tuyến đi qua 20 tỉnh.", "tuyến đi qua địa phận 20 tỉnh", "x", td=False)
    assert k0.so_cau_co_so_lieu_lech == 1, "tắt tuỳ chọn = hành vi cũ"
    k2 = _kiem("Tuyến đi qua 21 tỉnh.", "tuyến đi qua địa phận 20 tỉnh", "Nghị quyết 172/2024/QH15")
    assert k2.so_cau_co_so_lieu_lech == 1, "số không có ở đâu vẫn là cờ nặng"


def test_phay_mot_chu_so_tach_duoc():
    assert _kiem("Bài đạt điểm 7, 8 rất ít.", "Số bài đạt điểm 7,8 là rất ít.", "", td=False).so_cau_co_so_lieu_lech == 0
    assert _kiem("GDP tăng 18%.", "GDP tăng 8,18%.", "", td=False).so_cau_co_so_lieu_lech == 1


# --- giấu chữ nhận định có số lạ -------------------------------------------------

def test_nhan_dinh_co_so_la():
    assert nhan_dinh_co_so_la("Mục tiêu đến năm 2030 có 2 triệu doanh nghiệp", ["Phấn đấu có 2 triệu doanh nghiệp"], [""])
    assert not nhan_dinh_co_so_la("Mục tiêu 2 triệu doanh nghiệp năm 2030", ["Phấn đấu có 2 triệu doanh nghiệp"], ["đến năm 2030?"])
    assert not nhan_dinh_co_so_la("Không có số", ["x"], [])


def test_ngu_canh_an_chu_nhan_dinh():
    c = Claim(id="c", text="Đến năm 2030 có 2 triệu doanh nghiệp", sub_query_id="q")
    e = ExtractedEvidence(id="e", claim_id="c", source_id="s", quote="Phấn đấu có 2 triệu doanh nghiệp")
    sq = SubQuery(id="q", text="mục tiêu")
    dem = {}
    nc, _ = _ngu_canh_mot_muc(sq, [c], {"c": [e]}, {"s": Source(id="s", url="u", title="t")}, an_so_la=True, dem=dem)
    assert "2030" not in nc and "Phấn đấu có 2 triệu" in nc and dem["so_nhan_dinh_an_chu"] == 1
    nc0, _ = _ngu_canh_mot_muc(sq, [c], {"c": [e]}, {"s": Source(id="s", url="u", title="t")})
    assert "2030" in nc0
