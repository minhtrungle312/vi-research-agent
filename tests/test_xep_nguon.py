"""Chọn nguồn để đọc theo độ liên quan — tái hiện lần chạy thật 17/10/2026:
8 trang lạc đề đến trước, nguồn đúng chủ đề đến sau, hạn mức đọc có hạn."""
import numpy as np

from vi_research_agent.models.schemas import ResearchPlan, Source, SourceLanguage, SubQuery
from vi_research_agent.pipeline.xep_nguon import _phan_dau, chon_nguon_de_doc


class _NhungTuKhoa:
    """Nhúng giả lập có kiểm soát: chiều 0 = chủ đề CBAM/thép, chiều 1 = Microsoft."""

    def encode(self, texts):
        out = []
        for t in texts:
            t = t.lower()
            out.append([
                float(sum(w in t for w in ("cbam", "thép", "steel", "carbon"))),
                float(sum(w in t for w in ("microsoft", "windows", "teams"))),
                0.3,
            ])
        return np.asarray(out)


_PLAN = ResearchPlan(
    original_query="CBAM tác động thế nào tới xuất khẩu thép Việt Nam?",
    sub_queries=[SubQuery(id="sq1", text="CBAM thép Việt Nam EU", priority=1)],
)


def _rac(i):
    return Source(id=f"ms{i}", url=f"https://techcommunity.microsoft.com/{i}",
                  title=f"Windows tip {i}", raw_text="Microsoft Teams Windows shortcuts.",
                  language=SourceLanguage.OTHER)


def _tot(i):
    return Source(id=f"ok{i}", url=f"https://vnsteel.vn/{i}", title=f"CBAM và ngành thép {i}",
                  raw_text="Cơ chế CBAM của EU tác động tới xuất khẩu thép Việt Nam.",
                  language=SourceLanguage.VI)


def test_nguon_lac_de_den_truoc_khong_chiem_han_muc_doc():
    ung_vien = [_rac(i) for i in range(8)] + [_tot(i) for i in range(10)]
    kq = chon_nguon_de_doc(_PLAN.original_query, _PLAN, ung_vien, _NhungTuKhoa(), han_muc=8)
    assert [s.id for s in kq.doc] == [f"ok{i}" for i in range(8)], "đọc nguồn tốt, theo thứ tự đến"
    # Hai nguồn tốt còn lại đứng ĐẦU hàng chờ, trước nguồn lạc đề.
    assert [s.id for s in kq.cho[:2]] == ["ok8", "ok9"]
    assert {s.id for s in kq.cho[2:]} == {f"ms{i}" for i in range(8)}


def test_khong_vuot_han_muc_thi_doc_het_giu_nguyen_thu_tu():
    ung_vien = [_rac(0), _tot(0), _rac(1)]
    kq = chon_nguon_de_doc(_PLAN.original_query, _PLAN, ung_vien, _NhungTuKhoa(), han_muc=15)
    assert [s.id for s in kq.doc] == ["ms0", "ok0", "ms1"] and kq.cho == [] and kq.diem == {}


def test_nguong_loai_nguon_lac_de_ke_ca_khi_con_han_muc():
    ung_vien = [_rac(0), _tot(0)]
    kq = chon_nguon_de_doc(_PLAN.original_query, _PLAN, ung_vien, _NhungTuKhoa(), han_muc=15, nguong=0.5)
    assert [s.id for s in kq.doc] == ["ok0"] and [s.id for s in kq.duoi_nguong] == ["ms0"]


def test_nguon_khong_co_noi_dung_khong_ton_luot_doc():
    rong = Source(id="rong", url="https://x.vn", title="CBAM", raw_text="   ")
    kq = chon_nguon_de_doc(_PLAN.original_query, _PLAN, [rong, _tot(0)], _NhungTuKhoa(), han_muc=1)
    assert [s.id for s in kq.doc] == ["ok0"]


def test_phan_dau_bo_menu_lien_ket_markdown():
    s = Source(url="https://a", title="Tiêu đề",
               raw_text="[Skip to content](https://a#main)![Logo](https://a/l.png) [Products](https://a/p) Nội dung chính.")
    dau = _phan_dau(s)
    assert "https://" not in dau and "Nội dung chính." in dau and "Products" in dau



# --- Tích hợp với vòng nghiên cứu --------------------------------------------

import test_vong_nghien_cuu as _tv
from fakes import FakeLLMClient, FakeSearchProvider


def _nguon(n):
    return [
        Source(url=f"https://bao{i}.vn/bai", title=f"Bài {i}",
               raw_text=f"Nội dung bài {i} về CBAM và thép.", language=SourceLanguage.VI)
        for i in range(n)
    ]


def _rong(_m, _s):
    return {"items": []}


def _url_da_doc(llm):
    import re

    return [
        re.search(r"--- Nội dung tài liệu \((.*?)\) ---", c["messages"][0].content).group(1)
        for c in llm.calls
        if "--- Nội dung tài liệu" in c["messages"][0].content
    ]


def test_han_muc_doc_doc_lap_voi_max_steps(monkeypatch):
    """Lần chạy thật 17/10: tìm kiếm tiêu 17/25 bước, bóc tách còn 8. Nay
    max_steps nhỏ cỡ nào thì bước 3 vẫn đọc đủ hạn mức đọc riêng."""
    _tv._vo_hieu_tach_tu(monkeypatch)
    llm = FakeLLMClient(json_responses=[_tv._ke_hoach_mot_nhanh, _rong, _rong, _rong, _tv._bao_cao])
    agent = _tv._agent(llm, FakeSearchProvider(default=_nguon(6)), max_rounds=1)
    agent.config.workflow_limits.max_steps = 2
    agent.config.workflow_limits.max_nguon_doc_moi_vong = 3

    state = agent.run("CBAM?")

    assert len(state.sources) == 6
    assert len(_url_da_doc(llm)) == 3
    assert state.vong_log[-1].ly_do_dung == "het_tran_vong"


def test_nguon_chua_doc_duoc_doc_o_vong_sau(monkeypatch):
    """Nguồn vượt hạn mức ở vòng 1 không bị bỏ: vòng 2 đọc chúng, kể cả khi
    tìm kiếm vòng 2 không thu được nguồn mới — và không nguồn nào đọc hai lần."""
    _tv._vo_hieu_tach_tu(monkeypatch)
    llm = FakeLLMClient(json_responses=[
        _tv._ke_hoach_mot_nhanh, _rong, _rong, _rong,
        _tv._viet_lai("truy vấn vòng hai"), _rong, _rong, _rong, _tv._bao_cao,
    ])
    agent = _tv._agent(llm, FakeSearchProvider(default=_nguon(6)), max_rounds=2)
    agent.config.workflow_limits.max_nguon_doc_moi_vong = 3

    state = agent.run("CBAM?")

    da_doc = _url_da_doc(llm)
    assert len(da_doc) == 6 == len(set(da_doc)), da_doc
    assert state.so_vong == 2



def test_per_section_khong_dung_ngan_sach_tim_kiem_da_can(monkeypatch):
    """Lần chạy 17/10/2026 dừng vòng vì het_ngan_sach_buoc. Bước soạn theo mục
    từng dùng chung ngân sách đó: consume() ở mục đầu sẽ ném
    WorkflowLimitExceeded và mất cả báo cáo."""
    _tv._vo_hieu_tach_tu(monkeypatch)
    quote = _tv._QUOTE_A
    nguon = Source(url="https://a.vn/1", raw_text=f"Theo hải quan, {quote}", language=SourceLanguage.VI)

    def _muc(_m, _s):
        import re

        ids = re.findall(r"\[(e[\w-]*|[0-9a-f]{12})\]", _m[0].content) or re.findall(r"id=([\w-]+)", _m[0].content)
        return {"cau": [{"text_vi": "Xuất khẩu giảm.", "text_en": "Exports fell.", "evidence_ids": ids[:1]}]}

    llm = FakeLLMClient(json_responses=[
        _tv._ke_hoach_mot_nhanh, _tv._boc_tach(quote, "Xuất khẩu thép sang EU giảm."),
        _muc, {"summary_vi": "Tóm tắt.", "summary_en": "Summary."},
    ])
    agent = _tv._agent(llm, FakeSearchProvider(default=[nguon]), max_rounds=1)
    agent.config.report.synthesis_mode = "per_section"
    agent.config.workflow_limits.max_steps = 1   # tìm kiếm tiêu hết ngay

    state = agent.run("CBAM?")

    assert state.report is not None
    assert len(state.report.statements) == 1, "mục phải được soạn dù ngân sách tìm kiếm đã cạn"
    assert state.report.summary_vi == "Tóm tắt."



def test_nguon_mat_chu_a_duoc_tai_lai_truoc_khi_boc_tach(monkeypatch):
    """Trích dẫn nguyên văn phải lấy từ bản tải lại đúng chính tả, không từ
    bản API tìm kiếm trả về bị mất â/Â (lần chạy 17/10/2026)."""
    _tv._vo_hieu_tach_tu(monkeypatch)
    cau = "Liên minh châu Âu áp dụng CBAM từ tháng 10/2023 đối với thép nhập khẩu."
    dung = cau + " " + " ".join(
        f"Đoạn {i}: người dân và doanh nghiệp vùng {i} cần nắm rõ quy định số {i} của châu Âu." for i in range(40)
    ) + " ấn tượng ầm ĩ ẩn số ẫm ậm ừ"
    loi = dung.replace("â", "").replace("Â", "")
    nguon = Source(url="https://vnce.vn/cbam", raw_text=loi, language=SourceLanguage.VI)

    class _Browser:
        def __init__(self):
            self.calls = []

        def search(self, url, max_results=1, **kw):
            self.calls.append(url)
            return [Source(url=url, raw_text=dung)]

    llm = FakeLLMClient(json_responses=[_tv._ke_hoach_mot_nhanh, _tv._boc_tach(cau, "EU áp dụng CBAM."), _tv._bao_cao])
    agent = _tv._agent(llm, FakeSearchProvider(default=[nguon]), max_rounds=1)
    agent.browser_fallback_provider = _Browser()

    state = agent.run("CBAM?")

    assert agent.browser_fallback_provider.calls == ["https://vnce.vn/cbam"]
    assert [e.quote for e in state.evidence] == [cau]
    assert "châu Âu" in state.sources[0].raw_text and len(state.sources) == 1
