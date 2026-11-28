"""Bước 2: một lỗi tìm kiếm / tải PDF không làm vỡ cả lần chạy (L5, L6)."""
import pytest
from fakes import FakeSearchProvider

from vi_research_agent.config import load_config
from vi_research_agent.models.schemas import ResearchPlan, Source, SourceType, SubQuery
from vi_research_agent.pipeline.step2_search_retrieval import search_and_retrieve


class _Loi(FakeSearchProvider):
    def __init__(self, loi, tot=None):
        super().__init__(default=tot or [])
        self.loi = loi
        self.n = 0

    def search(self, query, **kw):
        self.n += 1
        if self.n == 1:
            raise self.loi
        return super().search(query, **kw)


def _plan(n=2):
    return ResearchPlan(original_query="q", sub_queries=[SubQuery(id=f"s{i}", text=f"truy vấn {i}", priority=i) for i in range(n)])


def _chay(provider, **kw):
    limits = load_config().workflow_limits.model_copy(deep=True)
    limits.min_queries = 0
    return search_and_retrieve(_plan(), provider, limits, **kw)


def test_loi_tim_kiem_khong_lam_vo():
    tot = [Source(url="https://a.vn/1", raw_text="x")]
    kq = _chay(_Loi(ConnectionError("Tavily 502 Bad Gateway"), tot))
    nk = kq.nhat_ky
    assert len(nk) == 2 and nk[0].loi and "ConnectionError" in nk[0].loi and nk[0].so_nguon_moi == 0
    assert nk[1].loi is None and [s.url for s in kq[0]] == ["https://a.vn/1"]


def test_het_han_muc_van_nem():
    with pytest.raises(Exception, match="(?i)usage limit|credit"):
        _chay(_Loi(RuntimeError("This request exceeds your plan's set usage limit. Please upgrade your plan")))


def test_thieu_pypdfium2_khi_tai_toan_van():
    hoc = Source(url="https://openalex.org/W1", raw_text="tóm tắt", source_type=SourceType.SCHOLARLY,
                 fulltext_url="https://x.org/a.pdf")

    class _Pdf:
        def search(self, url, **kw):
            raise ImportError("Cần cài pypdfium2")

    kq = _chay(FakeSearchProvider(default=[]), scholarly_provider=FakeSearchProvider(default=[hoc]),
               browser_fallback=_Pdf(), fetch_fulltext=True, max_fulltext_fetches=2)
    tv = [t for t in kq.nhat_ky if t.loai == "toan_van"]
    assert tv and "ImportError" in tv[0].loi
    assert kq[0][0].raw_text == "tóm tắt", "giữ nguyên tóm tắt khi không tải được toàn văn"


def test_moi_truy_van_deu_loi_thi_bao_loi_buoc():
    class _Chet:
        def search(self, q, **kw):
            raise ConnectionError("mất mạng")

    with pytest.raises(RuntimeError, match="đều lỗi"):
        _chay(_Chet())
