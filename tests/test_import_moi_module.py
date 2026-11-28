"""Mọi module trong gói phải import được (11/11/2026: tavily_provider.py có
dòng import nằm trên ``from __future__`` → SyntaxError chỉ lộ ra khi chạy thật,
vì test dùng provider giả và không bao giờ import provider thật)."""
import importlib
import pkgutil
import sys
import types

import pytest

import vi_research_agent

# SDK bên ngoài có thể chưa cài trong môi trường test: chỉ cần mã của MÌNH
# biên dịch và chạy tới được dòng import SDK.
_SDK = {"tavily", "anthropic", "openai", "google", "google.genai", "dashscope",
        "sentence_transformers", "torch", "underthesea", "pypdfium2", "playwright"}

MODULES = sorted(m.name for m in pkgutil.walk_packages(vi_research_agent.__path__, "vi_research_agent."))


@pytest.mark.parametrize("ten", MODULES)
def test_import(ten, monkeypatch):
    try:
        importlib.import_module(ten)
    except ImportError as exc:
        goc = (exc.name or "").split(".")[0]
        if goc in {s.split(".")[0] for s in _SDK} or "pip install" in str(exc) or "Cần cài" in str(exc):
            pytest.skip(f"thiếu SDK ngoài: {exc}")
        raise


def test_tavily_provider_doc_ngay(monkeypatch):
    goc = types.ModuleType("tavily")

    class _Client:
        def __init__(self, api_key=None):
            pass

        def search(self, **kw):
            return {"results": [
                {"url": "https://a.vn/1", "title": "Tin", "raw_content": "Nội dung tiếng Việt về thuế.", "published_date": "2026-10-03"},
                {"url": "https://b.com/2", "title": "News", "content": "English content", "published_date": None},
            ]}

    goc.TavilyClient = _Client
    monkeypatch.setitem(sys.modules, "tavily", goc)
    monkeypatch.setenv("TAVILY_API_KEY", "x")
    from vi_research_agent.search import tavily_provider
    importlib.reload(tavily_provider)
    ra = tavily_provider.TavilySearchProvider().search("thuế", max_results=2)
    assert [s.url for s in ra] == ["https://a.vn/1", "https://b.com/2"]
    assert ra[0].published_at is not None and str(ra[0].published_at).startswith("2026-10-03")
    assert ra[1].published_at is None
