from vi_research_agent import cli
from vi_research_agent.config import load_config
from vi_research_agent.models.schemas import (
    BilingualReport,
    CitedStatement,
    EvidenceMetrics,
    PipelineState,
)


def test_parse_args_joins_multi_word_query():
    args = cli._parse_args(["Tác động của", "chính sách thuế"])
    assert args.query == ["Tác động của", "chính sách thuế"]
    assert args.no_save_run is False


def test_parse_args_no_save_run_flag():
    args = cli._parse_args(["--no-save-run", "câu hỏi"])
    assert args.no_save_run is True


class _StubAgent:
    """Thay ``DeepResearchAgent`` thật để test ``main()`` không gọi API/network."""

    def __init__(self):
        self.config = load_config()
        self.received_query = None

    def run(self, query: str) -> PipelineState:
        self.received_query = query
        state = PipelineState()
        metrics = [
            EvidenceMetrics(
                claim_id="c1", raw_source_count=2, effective_evidence_count=1.5, independence_ratio=0.75
            )
        ]
        state.report = BilingualReport(
            query=query,
            statements=[
                CitedStatement(
                    claim_id="c1",
                    text_vi="Nhận định thử.",
                    text_en="Test statement.",
                    source_urls=["https://vnexpress.net/bai"],
                )
            ],
            summary_vi="tóm tắt",
            summary_en="summary",
            # Bước 6 thật luôn điền cả hai chỗ này (xem step6_report_synthesis)
            # — stub phải giống, không thì test không bắt được lỗi thật.
            evidence_metrics=metrics,
        )
        state.metrics = metrics
        return state


def test_main_runs_pipeline_and_prints_report(monkeypatch, tmp_path, capsys):
    load_config.cache_clear()
    stub = _StubAgent()
    monkeypatch.setattr(cli, "DeepResearchAgent", lambda: stub)

    exit_code = cli.main(["--runs-dir", str(tmp_path), "câu hỏi thử nghiệm"])

    assert exit_code == 0
    assert stub.received_query == "câu hỏi thử nghiệm"
    captured = capsys.readouterr()
    assert "tóm tắt" in captured.out
    assert "EEC=1.50" in captured.out
    assert list(tmp_path.glob("*.json"))  # đã lưu log lần chạy


def test_main_xuat_ghi_markdown_va_csv_chi_so(monkeypatch, tmp_path, capsys):
    load_config.cache_clear()
    monkeypatch.setattr(cli, "DeepResearchAgent", lambda: _StubAgent())

    # Thư mục con chưa tồn tại: -o phải tự tạo, không bắt người dùng mkdir.
    dich = tmp_path / "ket_qua" / "bao_cao.md"
    cli.main(["--no-save-run", "--runs-dir", str(tmp_path), "-o", str(dich), "câu hỏi"])

    md = dich.read_text(encoding="utf-8")
    assert md.startswith("# câu hỏi")
    assert "tóm tắt" in md

    csv_path = tmp_path / "ket_qua" / "bao_cao.md.chi_so.csv"
    assert "c1" in csv_path.read_text(encoding="utf-8")

    out = capsys.readouterr().out
    assert str(dich) in out
    assert '"statements"' not in out, "đã ghi ra tệp thì không dump JSON ra stdout nữa"


def test_main_khong_co_co_xuat_van_in_json_ra_stdout(monkeypatch, tmp_path, capsys):
    """Hành vi cũ: không chỉ định tệp nào thì JSON vẫn ra stdout (có thể đang
    được pipe sang chỗ khác)."""
    load_config.cache_clear()
    monkeypatch.setattr(cli, "DeepResearchAgent", lambda: _StubAgent())

    cli.main(["--no-save-run", "--runs-dir", str(tmp_path), "câu hỏi"])

    assert '"statements"' in capsys.readouterr().out


def test_main_xuat_json_ghi_ra_tep(monkeypatch, tmp_path, capsys):
    load_config.cache_clear()
    monkeypatch.setattr(cli, "DeepResearchAgent", lambda: _StubAgent())

    dich = tmp_path / "bao_cao.json"
    cli.main(
        ["--no-save-run", "--runs-dir", str(tmp_path), "--xuat-json", str(dich), "câu hỏi"]
    )

    assert '"statements"' in dich.read_text(encoding="utf-8")
    assert '"statements"' not in capsys.readouterr().out


def test_main_no_save_run_skips_writing_log_file(monkeypatch, tmp_path, capsys):
    load_config.cache_clear()
    stub = _StubAgent()
    monkeypatch.setattr(cli, "DeepResearchAgent", lambda: stub)

    cli.main(["--no-save-run", "--runs-dir", str(tmp_path), "câu hỏi"])

    assert list(tmp_path.glob("*.json")) == []



def test_cli_vo_giua_chung_van_luu_phan_da_lam(tmp_path, monkeypatch):
    """Lần chạy 17/10/2026 vỡ ở bước 6 và mất trắng 30 lượt đọc đã trả tiền."""
    import pytest as _pytest

    from vi_research_agent import cli as _cli
    from vi_research_agent.config import load_config as _lc
    from vi_research_agent.models.schemas import PipelineState, Source

    class _AgentVo:
        def __init__(self):
            self.config = _lc()
            self.trang_thai_dang_chay = None

        def run(self, query):
            st = PipelineState()
            st.sources.append(Source(url="https://a.vn/1", raw_text="x"))
            self.trang_thai_dang_chay = st
            raise ValueError("bước 6 hỏng")

    monkeypatch.setattr(_cli, "DeepResearchAgent", _AgentVo)
    with _pytest.raises(ValueError, match="bước 6 hỏng"):
        _cli.main(["câu hỏi", "--runs-dir", str(tmp_path)])
    luu = list((tmp_path / "do_dang").glob("*.json"))
    assert len(luu) == 1 and list(tmp_path.glob("*.json")) == []
    import json

    st = json.loads(luu[0].read_text(encoding="utf-8"))["state"]
    assert st["loi"] == "ValueError: bước 6 hỏng" and len(st["sources"]) == 1
