from fakes import FakeSearchProvider

from vi_research_agent.config import WorkflowLimits
from vi_research_agent.models.schemas import ResearchPlan, Source, SourceType, SubQuery
from vi_research_agent.pipeline.step2_search_retrieval import search_and_retrieve
from vi_research_agent.pipeline.step_budget import StepBudget


def _plan(num_sub_queries: int) -> ResearchPlan:
    return ResearchPlan(
        original_query="q",
        sub_queries=[SubQuery(text=f"query-{i}", priority=i) for i in range(num_sub_queries)],
    )


def test_empty_plan_returns_nothing():
    plan = ResearchPlan(original_query="q", sub_queries=[])
    sources, issued, _nk = search_and_retrieve(
        plan, FakeSearchProvider(), WorkflowLimits(min_queries=1, max_search_rounds=1)
    )
    assert sources == []
    assert issued == 0


def test_issues_one_query_per_sub_query_when_above_min_queries():
    plan = _plan(4)
    provider = FakeSearchProvider(default=[Source(url="https://a.vn")])
    sources, issued, _nk = search_and_retrieve(
        plan, provider, WorkflowLimits(min_queries=2, max_search_rounds=6)
    )
    assert issued == 4  # đã >= min_queries nên không cần lặp thêm vòng nào
    assert len(provider.calls) == 4


def test_tops_up_queries_to_reach_min_queries_floor():
    plan = _plan(2)
    provider = FakeSearchProvider(default=[])
    _, issued, _nk = search_and_retrieve(
        plan, provider, WorkflowLimits(min_queries=5, max_search_rounds=10)
    )
    assert issued == 5  # sàn tối thiểu được tôn trọng dù kế hoạch chỉ có 2 truy vấn


def test_deduplicates_sources_by_url_across_queries():
    plan = _plan(2)
    duplicate = Source(url="https://a.vn", title="A")
    provider = FakeSearchProvider(default=[duplicate])
    sources, _, _nk = search_and_retrieve(
        plan, provider, WorkflowLimits(min_queries=2, max_search_rounds=2)
    )
    assert len(sources) == 1


def test_direct_access_domains_trigger_extra_domain_restricted_round():
    plan = _plan(2)
    provider = FakeSearchProvider(default=[])
    search_and_retrieve(
        plan,
        provider,
        WorkflowLimits(min_queries=2, max_search_rounds=2),
        direct_access_domains=["baochinhphu.vn"],
    )
    # 2 truy vấn thường + 2 truy vấn giới hạn domain = 4 lệnh gọi
    assert len(provider.calls) == 4
    restricted_calls = [c for c in provider.calls if c["include_domains"]]
    assert len(restricted_calls) == 2
    assert restricted_calls[0]["include_domains"] == ["baochinhphu.vn"]


def test_known_direct_urls_are_fetched_via_browser_fallback():
    plan = _plan(1)
    provider = FakeSearchProvider(default=[])
    browser = FakeSearchProvider(
        responses_by_query={
            "https://xaydungchinhsach.chinhphu.vn": [
                Source(url="https://xaydungchinhsach.chinhphu.vn", title="Nghị định X")
            ]
        }
    )
    sources, issued, _nk = search_and_retrieve(
        plan,
        provider,
        WorkflowLimits(min_queries=1, max_search_rounds=1),
        browser_fallback=browser,
        known_direct_urls=["https://xaydungchinhsach.chinhphu.vn"],
    )
    assert any(s.url == "https://xaydungchinhsach.chinhphu.vn" for s in sources)
    assert len(browser.calls) == 1
    assert issued == 2  # 1 truy vấn thường + 1 fetch trực tiếp


def test_known_direct_urls_ignored_without_browser_fallback_provider():
    plan = _plan(1)
    provider = FakeSearchProvider(default=[])
    # Không truyền browser_fallback => known_direct_urls bị bỏ qua an toàn,
    # không raise.
    sources, issued, _nk = search_and_retrieve(
        plan,
        provider,
        WorkflowLimits(min_queries=1, max_search_rounds=1),
        known_direct_urls=["https://example.vn"],
    )
    assert sources == []
    assert issued == 1


def test_step_budget_stops_issuing_queries_once_exhausted():
    plan = _plan(5)
    provider = FakeSearchProvider(default=[Source(url="https://a.vn")])
    budget = StepBudget(max_steps=2)
    sources, issued, _nk = search_and_retrieve(
        plan,
        provider,
        WorkflowLimits(min_queries=1, max_search_rounds=1),
        step_budget=budget,
    )
    assert issued == 2
    assert budget.used == 2
    assert len(provider.calls) == 2  # dừng sớm, không gọi hết 5 truy vấn


def test_step_budget_never_raises_from_this_function():
    # search_and_retrieve dùng kiểu dừng hợp tác (check trước khi gọi), nên
    # không bao giờ tự làm budget vượt trần và raise từ bên trong hàm này.
    plan = _plan(10)
    provider = FakeSearchProvider(default=[])
    budget = StepBudget(max_steps=0)
    sources, issued, _nk = search_and_retrieve(
        plan, provider, WorkflowLimits(min_queries=1, max_search_rounds=1), step_budget=budget
    )
    assert issued == 0
    assert sources == []


# --- Nhánh nguồn học thuật (bổ sung 2026-09-16) ------------------------------


def _paper(url: str, *, pdf: str = "", tom_tat: str = "Tom tat ngan.") -> Source:
    return Source(
        url=url,
        title="paper",
        raw_text=tom_tat,
        source_type=SourceType.SCHOLARLY,
        fulltext_url=pdf or None,
        retrieved_via="connector:openalex",
    )


def test_phat_nguyen_van_ca_truy_van_tieng_viet_va_tieng_anh():
    """Đo trên OpenAlex (2026-09-16) cho thấy truy vấn tiếng Việt trả ít kết
    quả hơn nhiều bậc nhưng là paper tiếng Việt đúng chủ đề không xuất hiện
    trong tập tiếng Anh — nên bước 2 phải gửi CẢ HAI, không dịch rồi bỏ bản
    tiếng Việt."""
    plan = ResearchPlan(
        original_query="q",
        sub_queries=[
            SubQuery(text="tac dong CBAM den xuat khau thep Viet Nam", priority=0),
            SubQuery(text="carbon border adjustment steel exports Vietnam", priority=1),
        ],
    )
    hoc_thuat = FakeSearchProvider(default=[])
    search_and_retrieve(
        plan,
        FakeSearchProvider(),
        WorkflowLimits(min_queries=0, max_search_rounds=10),
        scholarly_provider=hoc_thuat,
        scholarly_max_results=5,
    )

    assert [c["query"] for c in hoc_thuat.calls] == [
        "tac dong CBAM den xuat khau thep Viet Nam",
        "carbon border adjustment steel exports Vietnam",
    ]
    assert all(c["max_results"] == 5 for c in hoc_thuat.calls)


def test_nguon_hoc_thuat_duoc_gop_vao_ket_qua():
    sources, _, _nk = search_and_retrieve(
        _plan(1),
        FakeSearchProvider(default=[Source(url="https://bao.vn/1", raw_text="tin")]),
        WorkflowLimits(min_queries=0, max_search_rounds=10),
        scholarly_provider=FakeSearchProvider(default=[_paper("https://doi.org/10.1/x")]),
    )
    assert [s.source_type for s in sources].count(SourceType.SCHOLARLY) == 1
    assert len(sources) == 2


def test_nang_toan_van_sua_tai_cho_khong_them_nguon_moi():
    """Thêm nguồn mới sẽ biến MỘT công bố thành HAI nguồn, và EEC sẽ đếm chúng
    thành hai quan sát độc lập về cùng nội dung — sai ở đúng đại lượng trung
    tâm của luận văn."""
    pdf_url = "https://vidu.org/oa/paper.pdf"
    toan_van = "Toan van bai bao, dai hon han tom tat, gom ca phan phuong phap."
    sources, _, _nk = search_and_retrieve(
        _plan(1),
        FakeSearchProvider(default=[]),
        WorkflowLimits(min_queries=0, max_search_rounds=10),
        browser_fallback=FakeSearchProvider(
            responses_by_query={pdf_url: [Source(url=pdf_url, raw_text=toan_van)]}
        ),
        scholarly_provider=FakeSearchProvider(
            default=[_paper("https://doi.org/10.1/x", pdf=pdf_url)]
        ),
        fetch_fulltext=True,
        max_fulltext_fetches=3,
    )

    assert len(sources) == 1
    assert sources[0].url == "https://doi.org/10.1/x"
    assert sources[0].raw_text == toan_van
    assert sources[0].retrieved_via == "connector:openalex+pdf"


def test_khong_ghi_de_tom_tat_bang_pdf_rong_hoac_ngan_hon():
    """PDF scan ảnh, trang chặn bot và PDF chỉ có trang bìa đều trả văn bản
    ngắn/rỗng; ghi đè bằng thứ đó là đánh mất tóm tắt đang dùng được."""
    pdf_url = "https://vidu.org/oa/scan.pdf"
    tom_tat = "Tom tat day du, nhieu thong tin, dung lam bang chung duoc."
    sources, _, _nk = search_and_retrieve(
        _plan(1),
        FakeSearchProvider(default=[]),
        WorkflowLimits(min_queries=0, max_search_rounds=10),
        browser_fallback=FakeSearchProvider(
            responses_by_query={pdf_url: [Source(url=pdf_url, raw_text="")]}
        ),
        scholarly_provider=FakeSearchProvider(
            default=[_paper("https://doi.org/10.1/x", pdf=pdf_url, tom_tat=tom_tat)]
        ),
        fetch_fulltext=True,
        max_fulltext_fetches=3,
    )
    assert sources[0].raw_text == tom_tat
    assert sources[0].retrieved_via == "connector:openalex"


def test_ton_trong_tran_so_luot_tai_pdf():
    """Mỗi lượt tải PDF là request nặng; trần này là thứ chặn một lần chạy tải
    hàng chục PDF."""
    papers = [_paper(f"https://doi.org/10.1/{i}", pdf=f"https://vidu.org/{i}.pdf") for i in range(5)]
    fetcher = FakeSearchProvider(default=[])
    search_and_retrieve(
        _plan(1),
        FakeSearchProvider(default=[]),
        WorkflowLimits(min_queries=0, max_search_rounds=10),
        browser_fallback=fetcher,
        scholarly_provider=FakeSearchProvider(default=papers),
        fetch_fulltext=True,
        max_fulltext_fetches=2,
    )
    assert len(fetcher.calls) == 2


def test_tat_nhanh_hoc_thuat_thi_khong_goi_gi():
    """``scholarly_provider=None`` phải nghĩa là tắt hẳn — đây là thứ giữ cho
    test chạy không cần mạng."""
    sources, _, _nk = search_and_retrieve(
        _plan(2),
        FakeSearchProvider(default=[Source(url="https://bao.vn/1", raw_text="tin")]),
        WorkflowLimits(min_queries=0, max_search_rounds=10),
        scholarly_provider=None,
        fetch_fulltext=True,
        max_fulltext_fetches=3,
    )
    assert all(s.source_type is SourceType.WEB for s in sources)


def test_known_urls_chan_nguon_cu_o_vong_sau():
    """Vòng tìm thứ hai KHÔNG được trả lại nguồn vòng một đã có.

    Đây là lỗi làm phồng EEC: cùng một URL quay lại dưới ``Source.id`` mới thì
    đồ thị phụ thuộc đếm nó thành hai quan sát độc lập.
    """
    plan = _plan(2)
    provider = FakeSearchProvider(default=[Source(url="https://a.vn", title="A")])
    vong1 = search_and_retrieve(
        plan, provider, WorkflowLimits(min_queries=2, max_search_rounds=2)
    )
    assert len(vong1.sources) == 1

    vong2 = search_and_retrieve(
        plan,
        provider,
        WorkflowLimits(min_queries=2, max_search_rounds=2),
        known_urls={s.url for s in vong1.sources},
    )
    assert vong2.sources == []
    # vẫn tốn ngân sách: truy vấn có phát ra, chỉ là không thu được gì mới
    assert vong2.queries_issued == 2


def test_nhat_ky_ghi_tung_lan_phat_va_so_nguon_moi():
    plan = _plan(2)
    provider = FakeSearchProvider(default=[Source(url="https://a.vn", title="A")])
    ket_qua = search_and_retrieve(
        plan, provider, WorkflowLimits(min_queries=2, max_search_rounds=2)
    )
    assert ket_qua.queries_issued == len(ket_qua.nhat_ky)
    assert [e.loai for e in ket_qua.nhat_ky] == ["tim_kiem", "tim_kiem"]
    assert [e.noi_dung for e in ket_qua.nhat_ky] == ["query-0", "query-1"]
    # truy vấn đầu mang về nguồn mới, truy vấn sau trả đúng URL đó nên không
    assert [e.so_nguon_moi for e in ket_qua.nhat_ky] == [1, 0]


def test_nhat_ky_phan_biet_tim_kiem_thuong_va_gioi_han_domain():
    plan = _plan(1)
    provider = FakeSearchProvider(default=[])
    ket_qua = search_and_retrieve(
        plan,
        provider,
        WorkflowLimits(min_queries=1, max_search_rounds=1),
        direct_access_domains=["baochinhphu.vn"],
    )
    assert [e.loai for e in ket_qua.nhat_ky] == ["tim_kiem", "tim_kiem_domain"]
