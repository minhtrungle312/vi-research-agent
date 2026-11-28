from vi_research_agent.config import load_config
from vi_research_agent.models.schemas import BilingualReport, PipelineState, ResearchPlan
from vi_research_agent.pipeline.run_logger import load_run, make_run_id, save_run


def _sample_state() -> PipelineState:
    state = PipelineState()
    state.plan = ResearchPlan(original_query="câu hỏi mẫu")
    state.report = BilingualReport(query="câu hỏi mẫu", summary_vi="tóm tắt", summary_en="summary")
    state.steps_taken = 6
    return state


def test_make_run_id_is_unique_and_url_safe():
    ids = {make_run_id() for _ in range(5)}
    assert len(ids) == 5
    for run_id in ids:
        assert "/" not in run_id and " " not in run_id


def test_save_run_writes_json_with_model_versions_and_state(tmp_path):
    load_config.cache_clear()
    config = load_config()
    state = _sample_state()

    path = save_run(state, config, tmp_path)

    assert path.exists()
    payload = load_run(path)
    assert payload["model_versions"]["report_llm"] == f"{config.llm.report.provider}:{config.llm.report.model}"
    assert payload["state"]["plan"]["original_query"] == "câu hỏi mẫu"
    assert payload["state"]["report"]["summary_vi"] == "tóm tắt"
    assert payload["config_snapshot"]["workflow_limits"]["max_steps"] == config.workflow_limits.max_steps


def test_save_run_creates_output_dir_if_missing(tmp_path):
    load_config.cache_clear()
    config = load_config()
    nested_dir = tmp_path / "runs" / "nested"
    assert not nested_dir.exists()

    path = save_run(_sample_state(), config, nested_dir)

    assert nested_dir.exists()
    assert path.parent == nested_dir


def test_save_run_respects_explicit_run_id(tmp_path):
    load_config.cache_clear()
    config = load_config()
    path = save_run(_sample_state(), config, tmp_path, run_id="fixed-id")
    assert path.name == "fixed-id.json"



def test_luu_do_dang_vao_thu_muc_con_va_ghi_loi(tmp_path):
    """Lần chạy vỡ: phần đã làm phải lưu được, nhưng KHÔNG vào runs/*.json
    (import_run.py và API quét đúng mẫu đó, không đệ quy)."""
    from vi_research_agent.config import load_config
    from vi_research_agent.models.schemas import PipelineState
    from vi_research_agent.pipeline.run_logger import save_run_do_dang

    p = save_run_do_dang(PipelineState(), load_config(), tmp_path, run_id="r1",
                         exc=ValueError("mô hình trả 0 ký tự"))
    assert p.parent.name == "do_dang" and p.name == "r1.json"
    assert list(tmp_path.glob("*.json")) == []
    import json

    assert json.loads(p.read_text(encoding="utf-8"))["state"]["loi"] == "ValueError: mô hình trả 0 ký tự"
