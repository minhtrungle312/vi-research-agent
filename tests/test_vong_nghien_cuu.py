"""Vòng nghiên cứu (Bảng 1 — luồng công việc động).

Các ca ở đây cố ý KHÔNG pin "có chạy vòng hai hay không" theo dữ liệu giả
lập, mà pin những chỗ vỡ trong im lặng:

* nhánh vòng sau giữ nguyên ``sub_query_id`` — sai chỗ này thì độ bao phủ
  không bao giờ đóng và vòng chạy tới hết trần, vẫn "thành công";
* nguồn cũ không bị thu lại — sai chỗ này thì EEC phồng lên vì cùng một URL
  vào đồ thị hai lần dưới hai ``Source.id``;
* nhận định trùng ý giữa hai vòng gộp thành một — sai chỗ này thì EEC/IR tính
  trên hai nhận định rời nhau;
* phễu bước 3 cộng dồn qua các vòng — gán đè thì tỷ lệ bịa trích dẫn báo cáo
  ở Chương 4 thấp hơn thực tế;
* vòng dừng khi hết nguồn mới — thiếu điều kiện này thì một nhánh không bao
  giờ tìm được nguồn sẽ tốn tiền ở mọi vòng.
"""
from __future__ import annotations

import pytest
from fakes import FakeEmbeddingModel, FakeLLMClient, FakeSearchProvider

from vi_research_agent.config import load_config
from vi_research_agent.models.schemas import (
    Claim,
    ExtractedEvidence,
    ResearchPlan,
    Source,
    SourceLanguage,
    SubQuery,
    ThongKeBocTach,
    cong_don_thong_ke,
)
from vi_research_agent.pipeline.orchestrator import DeepResearchAgent
from vi_research_agent.pipeline.vong_nghien_cuu import (
    dem_nguon_theo_nhanh,
    sinh_truy_van_tiep,
    tim_nhanh_thieu,
)
from vi_research_agent.terminology.glossary import Glossary

_QUOTE_A = "Xuất khẩu thép sang EU giảm 8,18% trong quý đầu."
_QUOTE_B = "Sản lượng thép cán nóng tăng 3,2% cùng kỳ."


def _plan() -> ResearchPlan:
    return ResearchPlan(
        original_query="CBAM tác động thế nào tới thép Việt Nam?",
        domain_hint="kinh tế",
        sub_queries=[
            SubQuery(id="sq1", text="tác động CBAM tới xuất khẩu thép", priority=1),
            SubQuery(id="sq2", text="sản lượng thép trong nước", priority=2),
        ],
    )


def test_dem_nguon_khong_dem_bang_chung():
    """Ba trích dẫn rút từ cùng một bài vẫn là MỘT nguồn.

    Đếm bằng chứng sẽ làm nhánh "đủ" chỉ vì mô hình bóc được nhiều câu từ
    đúng một bài — tức đo ngược lại điều EEC/IR muốn đo.
    """
    plan = _plan()
    claims = [Claim(id="c1", text="Xuất khẩu giảm", sub_query_id="sq1")]
    evidence = [
        ExtractedEvidence(id=f"e{i}", source_id="s1", claim_id="c1", quote=_QUOTE_A)
        for i in range(3)
    ]

    assert dem_nguon_theo_nhanh(plan, claims, evidence) == {"sq1": 1, "sq2": 0}
    thieu = tim_nhanh_thieu(plan, claims, evidence, min_sources=2)
    assert [g.sub_query_id for g in thieu] == ["sq1", "sq2"]


def test_truy_van_vong_sau_giu_nguyen_id_nhanh():
    """Cấp id mới cho nhánh vòng sau là lỗi im lặng tệ nhất của vòng lặp:
    bằng chứng thu được gắn vào nhánh không có trong kế hoạch, nên nhánh cũ
    vĩnh viễn thiếu nguồn và vòng chạy tới hết trần mà vẫn báo thành công."""
    plan = _plan()
    khoang_trong = tim_nhanh_thieu(plan, [], [], min_sources=2)
    llm = FakeLLMClient(
        json_responses=[
            {
                "truy_van": [
                    {"id": "sq1", "truy_van": "số liệu hải quan thép EU 2026"},
                    {"id": "sq2", "truy_van": "báo cáo VSA sản lượng thép"},
                ]
            }
        ]
    )

    truy_van, dung_llm = sinh_truy_van_tiep(llm, plan, khoang_trong, [])

    assert dung_llm is True
    assert [sq.id for sq in truy_van] == ["sq1", "sq2"]
    assert [sq.text for sq in truy_van] == [
        "số liệu hải quan thép EU 2026",
        "báo cáo VSA sản lượng thép",
    ]
    # Ưu tiên của nhánh gốc phải theo sang, nếu không thứ tự tìm ở vòng sau
    # đảo lộn so với kế hoạch.
    assert [sq.priority for sq in truy_van] == [1, 2]


@pytest.mark.parametrize(
    "phan_hoi",
    [
        {},
        {"truy_van": "không phải danh sách"},
        {"truy_van": [{"id": "sq-khong-ton-tai", "truy_van": "x"}]},
        {"truy_van": [{"id": "sq1", "truy_van": ""}]},
        ValueError("JSON hỏng"),
    ],
)
def test_mo_hinh_tra_rac_thi_dung_duong_du_phong(phan_hoi):
    """Vòng tìm tiếp là phần cải thiện; làm vỡ cả lần chạy vì nó thì đắt hơn
    là mất nó. Nhánh nào mô hình bỏ qua vẫn phải được tìm tiếp."""
    plan = _plan()
    khoang_trong = tim_nhanh_thieu(plan, [], [], min_sources=2)

    truy_van, dung_llm = sinh_truy_van_tiep(
        FakeLLMClient(json_responses=[phan_hoi]), plan, khoang_trong, []
    )

    assert dung_llm is False
    assert {sq.id for sq in truy_van} == {"sq1", "sq2"}
    assert all(sq.text and sq.text not in ("", plan.sub_queries[0].text) for sq in truy_van)


def test_khong_lap_lai_truy_van_da_dung():
    plan = _plan()
    khoang_trong = tim_nhanh_thieu(plan, [], [], min_sources=2)
    da_dung = ["tác động CBAM tới xuất khẩu thép kinh tế"]

    truy_van, _ = sinh_truy_van_tiep(
        FakeLLMClient(json_responses=[{}]), plan, khoang_trong, da_dung
    )

    assert all(sq.text not in da_dung for sq in truy_van)


def test_phe_boc_tach_cong_don_khong_ghi_de():
    cu = ThongKeBocTach(so_nguon_dua_vao=2, so_trich_dan_khong_nguyen_van=1)
    moi = ThongKeBocTach(so_nguon_dua_vao=1, so_trich_dan_khong_nguyen_van=3)

    gop = cong_don_thong_ke(cu, moi)

    assert gop.so_nguon_dua_vao == 3
    assert gop.so_trich_dan_khong_nguyen_van == 4
    assert cong_don_thong_ke(None, moi).so_nguon_dua_vao == 1


# ---------------------------------------------------------------------------
# Mức tích hợp: vòng lặp thật trong orchestrator
# ---------------------------------------------------------------------------


def _agent(
    llm, search_provider, *, max_rounds=3, min_sources=2, tieu_chi="so_nguon", k=3.0, **kwargs
):
    # Mặc định "so_nguon" cho các ca viết trước 26/09: chúng pin hành vi của
    # khung vòng lặp (giữ id nhánh, không thu lại nguồn, gộp nhận định), độc
    # lập với tiêu chí dừng. Tiêu chí EEC có ca riêng ở cuối tệp.
    load_config.cache_clear()
    cfg = load_config().model_copy(deep=True)
    cfg.workflow_limits.max_search_rounds = max_rounds
    cfg.workflow_limits.min_sources_per_sub_query = min_sources
    cfg.workflow_limits.tieu_chi_dung = tieu_chi
    cfg.workflow_limits.eec_muc_tieu = k
    cfg.report.synthesis_mode = "single_call"
    return DeepResearchAgent(
        config=cfg,
        report_llm=llm,
        scoring_llm=FakeLLMClient([{"ket_qua": []}]),
        search_provider=search_provider,
        browser_fallback_provider=None,
        scholarly_provider=None,
        embedding_model=FakeEmbeddingModel(),
        glossary=Glossary(),
        **kwargs,
    )


def _ke_hoach_mot_nhanh(_m, _s):
    return {
        "sub_queries": [{"text": "tác động CBAM tới xuất khẩu thép", "priority": 1}],
        "information_needs": ["số liệu xuất khẩu"],
        "domain_hint": "kinh tế",
    }


def _boc_tach(quote: str, claim: str, *, gan_nhanh: bool = True):
    """Bóc tách giả lập. ``gan_nhanh=False`` mô phỏng mô hình trả
    ``sub_query_id=null`` — trường hợp làm độ bao phủ không đo được."""

    def _fn(_m, _s):
        import re

        ids = re.findall(r"- id=([\w-]+):", _m[0].content)
        return {
            "items": [
                {
                    "sub_query_id": (ids[0] if (gan_nhanh and ids) else None),
                    "claim": claim,
                    "quote": quote,
                }
            ]
        }

    return _fn


def _viet_lai(cau: str):
    """Trả truy vấn mới cho nhánh còn thiếu ĐẦU TIÊN trong prompt.

    Đọc id từ prompt chứ không hardcode: id nhánh do pipeline sinh lúc chạy
    (uuid rút gọn), test không biết trước — và nếu hardcode thì ca này vẫn
    xanh khi mã đánh mất id nhánh, đúng lỗi nó phải bắt.
    """

    def _fn(_m, _s):
        import json as _json

        # Prompt = hướng dẫn + "\n\n" + JSON yêu cầu. Bắt {...} bằng regex sẽ
        # dính ví dụ JSON nằm trong phần hướng dẫn, nên cắt theo dấu phân cách.
        yeu_cau = _json.loads(_m[0].content.split("\n\n", 1)[1])
        nhanh = (yeu_cau.get("nhanh_con_thieu") or [{}])[0].get("id")
        return {"truy_van": [{"id": nhanh, "truy_van": cau}]}

    return _fn


def _bao_cao(_m, _s):
    import re

    return {
        "statements": [
            {"claim_id": cid, "text_vi": "Xuất khẩu giảm.", "text_en": "Exports fell."}
            for cid in re.findall(r"\[claim_id=([\w-]+)\]", _m[0].content)
        ],
        "summary_vi": "Tóm tắt.",
        "summary_en": "Summary.",
    }


def test_vong_hai_khong_thu_lai_nguon_cu_va_gop_nhan_dinh(monkeypatch):
    """Hai điều cùng lúc: URL cũ không vào lần thứ hai, và nhận định trùng ý
    giữa hai vòng chỉ còn một ``Claim``.

    Nguồn cũ vào hai lần dưới hai ``Source.id`` làm đồ thị phụ thuộc coi
    chúng độc lập và EEC phồng lên — đúng thứ luận văn này đo.
    """
    monkeypatch.setattr(
        "vi_research_agent.pipeline.step3_extraction.segment_words",
        lambda text, segmenter: text.split(),
    )
    cu = Source(
        url="https://a.vn/bai-1",
        raw_text=f"Theo hải quan, {_QUOTE_A} Doanh nghiệp điều chỉnh.",
        language=SourceLanguage.VI,
    )
    moi = Source(
        url="https://b.vn/bai-2",
        raw_text=f"Báo cáo ngành ghi nhận {_QUOTE_A} trong quý.",
        language=SourceLanguage.VI,
    )
    # Vòng 1 trả nguồn cũ; truy vấn viết lại ở vòng 2 trả nguồn cũ LẪN nguồn mới.
    search = FakeSearchProvider(
        responses_by_query={"số liệu hải quan thép EU": [cu, moi]}, default=[cu]
    )
    llm = FakeLLMClient(
        json_responses=[
            _ke_hoach_mot_nhanh,
            _boc_tach(_QUOTE_A, "Xuất khẩu thép sang EU giảm."),
            _viet_lai("số liệu hải quan thép EU"),
            _boc_tach(_QUOTE_A, "Xuất khẩu thép sang EU giảm."),
            _bao_cao,
        ]
    )

    state = _agent(llm, search).run("CBAM tác động thế nào tới thép Việt Nam?")

    assert [s.url for s in state.sources] == ["https://a.vn/bai-1", "https://b.vn/bai-2"]
    assert len(state.claims) == 1, "nhận định trùng ý giữa hai vòng phải gộp"
    assert len(state.evidence) == 2
    assert state.so_vong == 2
    assert [v.vong for v in state.vong_log] == [1, 2]
    # Cờ đi cùng truy_van_moi của CHÍNH vòng đó: vòng 1 dùng truy vấn của kế
    # hoạch, vòng 2 dùng truy vấn mô hình viết lại (trước 07/11 lệch một vòng).
    assert [v.truy_van_do_llm for v in state.vong_log] == [False, True]
    assert state.vong_log[1].truy_van_moi == ["số liệu hải quan thép EU"]
    assert state.vong_log[-1].ly_do_dung == "moi_nhanh_du_nguon"
    # Nhật ký truy vấn phải nói vòng nào phát ra truy vấn nào, nếu không thì
    # không tách được nguồn thu nhờ vòng tìm tiếp khỏi nguồn thu ở vòng 1.
    assert {t.vong for t in state.query_log} == {1, 2}


def test_dung_khi_vong_truoc_khong_thu_duoc_nguon_moi(monkeypatch):
    """Nhánh không bao giờ tìm được nguồn: thiếu điều kiện dừng này thì mỗi
    vòng vẫn phát truy vấn và vẫn tốn tiền tới hết trần."""
    monkeypatch.setattr(
        "vi_research_agent.pipeline.step3_extraction.segment_words",
        lambda text, segmenter: text.split(),
    )
    cu = Source(
        url="https://a.vn/bai-1",
        raw_text=f"Theo hải quan, {_QUOTE_A}",
        language=SourceLanguage.VI,
    )
    llm = FakeLLMClient(
        json_responses=[
            _ke_hoach_mot_nhanh,
            _boc_tach(_QUOTE_A, "Xuất khẩu thép sang EU giảm."),
            _viet_lai("truy vấn khác hẳn"),
            _boc_tach(_QUOTE_A, "Xuất khẩu thép sang EU giảm."),
            _bao_cao,
        ]
    )
    # Mọi truy vấn đều trả đúng nguồn cũ → vòng 2 không thu được gì mới.
    state = _agent(llm, FakeSearchProvider(default=[cu]), max_rounds=5).run("Câu hỏi")

    assert state.so_vong == 2
    assert state.vong_log[-1].ly_do_dung == "vong_truoc_khong_thu_duoc_nguon_moi"
    assert state.vong_log[-1].so_nguon_moi == 0


def test_mot_vong_thi_khong_goi_mo_hinh_viet_lai_truy_van(monkeypatch):
    """``max_search_rounds: 1`` là chế độ đối chứng (luồng tĩnh) cho Chương 4:
    nó phải không tốn thêm lượt gọi mô hình nào."""
    monkeypatch.setattr(
        "vi_research_agent.pipeline.step3_extraction.segment_words",
        lambda text, segmenter: text.split(),
    )
    cu = Source(url="https://a.vn/1", raw_text=f"Theo hải quan, {_QUOTE_A}", language=SourceLanguage.VI)
    llm = FakeLLMClient(
        json_responses=[
            _ke_hoach_mot_nhanh,
            _boc_tach(_QUOTE_A, "Xuất khẩu thép sang EU giảm."),
            _bao_cao,
        ]
    )

    state = _agent(llm, FakeSearchProvider(default=[cu]), max_rounds=1).run("Câu hỏi")

    assert state.so_vong == 1
    assert state.vong_log[-1].ly_do_dung == "het_tran_vong"
    assert len(llm.calls) == 3, "chỉ kế hoạch + bóc tách + báo cáo"


def test_khong_gan_duoc_nhanh_thi_dung_voi_ly_do_khong_do_duoc(monkeypatch):
    """Mô hình trả ``sub_query_id=null`` cho mọi mục: độ bao phủ KHÔNG ĐO
    ĐƯỢC, không phải bằng 0.

    Chạy tiếp ở trạng thái này thì mọi vòng đều thấy "mọi nhánh thiếu nguồn"
    và tốn tiền tới hết trần — lỗi này im lặng vì lần chạy vẫn ra báo cáo.
    """
    monkeypatch.setattr(
        "vi_research_agent.pipeline.step3_extraction.segment_words",
        lambda text, segmenter: text.split(),
    )
    nguon = Source(
        url="https://a.vn/1",
        raw_text=f"Theo hải quan, {_QUOTE_A}",
        language=SourceLanguage.VI,
    )
    llm = FakeLLMClient(
        json_responses=[
            _ke_hoach_mot_nhanh,
            _boc_tach(_QUOTE_A, "Xuất khẩu giảm.", gan_nhanh=False),
            _bao_cao,
        ]
    )

    state = _agent(llm, FakeSearchProvider(default=[nguon]), max_rounds=5).run("Câu hỏi")

    assert state.so_vong == 1
    assert state.vong_log[-1].ly_do_dung == "khong_do_duoc_bao_phu"
    assert state.evidence, "có bằng chứng, chỉ là không gắn được vào nhánh nào"


def test_lap_san_truy_van_khong_sinh_ban_trung(monkeypatch):
    """Kế hoạch một nhánh + sàn 4 truy vấn: phải ra 4 truy vấn KHÁC nhau.

    Bản trước nối cùng một hậu tố cho cùng một nhánh nên sinh ba truy vấn y
    hệt nhau — ba lệnh gọi API trả về đúng cùng kết quả, tốn tiền thật.
    """
    monkeypatch.setattr(
        "vi_research_agent.pipeline.step3_extraction.segment_words",
        lambda text, segmenter: text.split(),
    )
    nguon = Source(url="https://a.vn/1", raw_text=f"Theo hải quan, {_QUOTE_A}", language=SourceLanguage.VI)
    search = FakeSearchProvider(default=[nguon])
    llm = FakeLLMClient(
        json_responses=[_ke_hoach_mot_nhanh, _boc_tach(_QUOTE_A, "Xuất khẩu giảm."), _bao_cao]
    )

    _agent(llm, search, max_rounds=1).run("Câu hỏi")

    truy_van = [c["query"] for c in search.calls]
    assert len(truy_van) == 4 == len(set(truy_van))



# --- Tiêu chí dừng theo EEC (đề cương §5.6) ---------------------------------

# Bên thứ ba thật sự: KHÔNG phải Hải quan, vì hai bản đăng lại ghi "Theo hải
# quan" — thông cáo Hải quan là nguồn chúng dẫn lại, không độc lập với chúng.
_QUOTE_GOC = "Hiệp hội Thép Việt Nam ghi nhận kim ngạch thép sang châu Âu giảm mạnh trong quý một."


def _hai_ban_dang_lai():
    """Hai trang, hai miền, cùng một bài — đúng kịch bản tin đăng lại."""
    than_bai = f"Theo hải quan, {_QUOTE_A} Doanh nghiệp đang điều chỉnh thị trường."
    return (
        Source(url="https://a.vn/bai-1", raw_text=than_bai, language=SourceLanguage.VI),
        Source(url="https://b.vn/dang-lai", raw_text=than_bai, language=SourceLanguage.VI),
    )


def _vo_hieu_tach_tu(monkeypatch):
    monkeypatch.setattr(
        "vi_research_agent.pipeline.step3_extraction.segment_words",
        lambda text, segmenter: text.split(),
    )


def test_dem_nguon_bi_lua_boi_ban_dang_lai(monkeypatch):
    """Đối chứng: tiêu chí đếm nguồn thấy 2 nguồn phân biệt và DỪNG, dù hai
    nguồn chỉ là một bài đăng lại. Ca này tồn tại để ghi lại vì sao tiêu chí
    EEC là mặc định."""
    _vo_hieu_tach_tu(monkeypatch)
    a, b = _hai_ban_dang_lai()
    llm = FakeLLMClient(json_responses=[
        _ke_hoach_mot_nhanh,
        _boc_tach(_QUOTE_A, "Xuất khẩu thép sang EU giảm."),
        _boc_tach(_QUOTE_A, "Xuất khẩu thép sang EU giảm."),
        _bao_cao,
    ])
    state = _agent(llm, FakeSearchProvider(default=[a, b]), tieu_chi="so_nguon").run("CBAM?")
    assert state.so_vong == 1
    assert state.vong_log[-1].ly_do_dung == "moi_nhanh_du_nguon"


def test_eec_tim_tiep_khi_chi_co_ban_dang_lai_roi_dung_khi_dat_k(monkeypatch):
    """Tiêu chí EEC: hai bản đăng lại cho EEC ≈ 1 < k nên phải tìm tiếp; vòng
    hai thu một nguồn độc lập → EEC đạt k → dừng với lý do đúng."""
    _vo_hieu_tach_tu(monkeypatch)
    a, b = _hai_ban_dang_lai()
    goc = Source(
        url="https://vsa.org.vn/ban-tin/1",
        raw_text=f"Bản tin hiệp hội: {_QUOTE_GOC} Số liệu sơ bộ.",
        language=SourceLanguage.VI,
    )
    search = FakeSearchProvider(
        responses_by_query={"báo cáo Hiệp hội Thép Việt Nam xuất khẩu EU": [goc]}, default=[a, b]
    )
    llm = FakeLLMClient(json_responses=[
        _ke_hoach_mot_nhanh,
        _boc_tach(_QUOTE_A, "Xuất khẩu thép sang EU giảm."),
        _boc_tach(_QUOTE_A, "Xuất khẩu thép sang EU giảm."),
        _viet_lai("báo cáo Hiệp hội Thép Việt Nam xuất khẩu EU"),
        _boc_tach(_QUOTE_GOC, "Xuất khẩu thép sang EU giảm."),
        _bao_cao,
    ])

    state = _agent(llm, search, tieu_chi="eec", k=2.0).run("CBAM?")

    assert state.so_vong == 2
    assert state.vong_log[0].so_nhan_dinh_duoi_k == 1
    assert state.vong_log[-1].ly_do_dung == "moi_nhan_dinh_dat_eec"
    assert len(state.claims) == 1
    m = {x.claim_id: x for x in state.metrics}[state.claims[0].id]
    assert m.raw_source_count == 3
    assert m.effective_evidence_count >= 2.0 - 1e-9


def test_prompt_vong_sau_neu_mien_da_co_va_eec_yeu(monkeypatch):
    """Truy vấn vòng sau phải được hướng tới nguồn ĐỘC LẬP: mô hình cần thấy
    miền đã có (để né) và nhận định nào còn yếu. Thiếu hai thứ này thì vòng
    hai rất dễ chỉ lấy thêm một bản đăng lại nữa."""
    import json as _json

    _vo_hieu_tach_tu(monkeypatch)
    a, b = _hai_ban_dang_lai()
    llm = FakeLLMClient(json_responses=[
        _ke_hoach_mot_nhanh,
        _boc_tach(_QUOTE_A, "Xuất khẩu thép sang EU giảm."),
        _boc_tach(_QUOTE_A, "Xuất khẩu thép sang EU giảm."),
        _viet_lai("truy vấn không trả gì"),
        _bao_cao,
    ])
    _agent(llm, FakeSearchProvider(default=[a, b]), tieu_chi="eec", k=2.0).run("CBAM?")

    goi = [c for c in llm.calls if "nhanh_con_thieu" in c["messages"][0].content]
    assert goi, "phải có lượt viết lại truy vấn"
    noi_dung = goi[0]["messages"][0].content
    yeu_cau = _json.loads(noi_dung.split("\n\n", 1)[1])
    nhanh = yeu_cau["nhanh_con_thieu"][0]
    assert nhanh["mien_da_co"] == ["a.vn", "b.vn"]
    assert nhanh["nhan_dinh_can_nguon_doc_lap"][0]["eec"] < 2.0
    assert "SƠ CẤP" in noi_dung



def test_co_dinh_chay_du_so_vong_va_viet_lai_moi_nhanh(monkeypatch):
    """Baseline TN4 'số vòng cố định': nhánh đã đủ nguồn vẫn tìm tiếp tới trần,
    và prompt viết lại không mang thông tin EEC."""
    _vo_hieu_tach_tu(monkeypatch)
    a = Source(url="https://a.vn/1", raw_text=f"Theo hải quan, {_QUOTE_A}", language=SourceLanguage.VI)
    b = Source(url="https://b.vn/2", raw_text=f"Báo cáo ghi nhận {_QUOTE_A}", language=SourceLanguage.VI)
    c = Source(url="https://c.vn/3", raw_text=f"Bộ Công Thương: {_QUOTE_A}", language=SourceLanguage.VI)
    search = FakeSearchProvider(responses_by_query={"truy vấn vòng hai": [c]}, default=[a, b])
    llm = FakeLLMClient(json_responses=[
        _ke_hoach_mot_nhanh,
        _boc_tach(_QUOTE_A, "Xuất khẩu thép giảm."),  # nguồn a
        _boc_tach(_QUOTE_A, "Xuất khẩu thép giảm."),  # nguồn b
        _viet_lai("truy vấn vòng hai"),
        _boc_tach(_QUOTE_A, "Xuất khẩu thép giảm."),
        _bao_cao,
    ])
    state = _agent(llm, search, max_rounds=2, tieu_chi="co_dinh").run("CBAM?")
    assert state.so_vong == 2
    assert state.vong_log[-1].ly_do_dung == "het_tran_vong"
    viet_lai = [c_ for c_ in llm.calls if "nhanh_con_thieu" in c_["messages"][0].content]
    assert len(viet_lai) == 1 and "eec" not in viet_lai[0]["messages"][0].content.lower()
    assert all(v.diem_lien_quan_vong is not None for v in state.vong_log)


def test_lien_quan_dung_khi_nguon_moi_duoi_nguong(monkeypatch):
    _vo_hieu_tach_tu(monkeypatch)
    a = Source(url="https://a.vn/1", raw_text=f"Theo hải quan, {_QUOTE_A}", language=SourceLanguage.VI)
    llm = FakeLLMClient(json_responses=[_ke_hoach_mot_nhanh, _boc_tach(_QUOTE_A, "x"), _bao_cao])
    agent = _agent(llm, FakeSearchProvider(default=[a]), max_rounds=3, tieu_chi="lien_quan")
    agent.config.workflow_limits.nguong_dung_lien_quan = 1.0  # không gì đạt
    state = agent.run("CBAM?")
    assert state.so_vong == 1
    assert state.vong_log[-1].ly_do_dung == "lien_quan_duoi_nguong"
    assert len(llm.calls) == 3, "dừng thì không gọi mô hình viết lại truy vấn"



def test_viet_lai_truy_van_het_han_muc_thi_dung_khong_du_phong_im_lang():
    """Hết hạn mức khi viết lại truy vấn: KHÔNG chuyển sang truy vấn dự phòng
    (mọi lượt gọi sau cũng hỏng) mà dừng ngay."""
    import pytest

    from vi_research_agent.llm.han_muc import HetHanMucError
    from vi_research_agent.models.schemas import SubQueryGap
    from vi_research_agent.pipeline.vong_nghien_cuu import sinh_truy_van_tiep

    class _Het:
        def complete_json(self, *a, **k):
            raise RuntimeError("Your credit balance is too low to access the Anthropic API")

    plan = ResearchPlan(original_query="q", sub_queries=[SubQuery(id="a", text="a")])
    with pytest.raises(HetHanMucError):
        sinh_truy_van_tiep(_Het(), plan, [SubQueryGap(sub_query_id="a", text="a")], [])
