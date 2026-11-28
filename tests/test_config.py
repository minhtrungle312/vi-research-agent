from vi_research_agent.config import load_config


def test_default_config_loads_and_validates():
    load_config.cache_clear()
    cfg = load_config()
    assert cfg.llm.report.provider == "anthropic"
    assert cfg.search.provider == "tavily"
    assert cfg.workflow_limits.min_queries >= 1
    assert cfg.workflow_limits.max_steps >= cfg.workflow_limits.min_queries
    assert set(cfg.report.languages) == {"vi", "en"}


def test_env_override_changes_provider(monkeypatch):
    load_config.cache_clear()
    monkeypatch.setenv("VIRA_SEARCH_PROVIDER", "custom_provider")
    cfg = load_config()
    assert cfg.search.provider == "custom_provider"
    load_config.cache_clear()


def test_search_config_has_direct_access_fields_defaulting_empty():
    load_config.cache_clear()
    cfg = load_config()
    assert cfg.search.direct_access_domains == []
    assert cfg.search.known_direct_urls == []


def test_claim_deduplication_config_has_default_threshold():
    load_config.cache_clear()
    cfg = load_config()
    assert 0.0 < cfg.claim_deduplication.similarity_threshold <= 1.0
