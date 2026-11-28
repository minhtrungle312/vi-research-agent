import pytest

from vi_research_agent.evaluation.datasets import (
    fact_check_example_to_pipeline_objects,
    load_mtet,
    load_phomt_full,
    load_phomt_sample,
    load_vifactcheck_full,
    load_vifactcheck_sample,
)


def test_load_vifactcheck_sample_reads_bundled_data():
    items = load_vifactcheck_sample()
    assert len(items) == 40
    first = items[0]
    assert first.claim
    assert first.label in (0, 1, 2)
    assert first.label_name in {"Supported", "Refuted", "NEI"}


def test_load_phomt_sample_reads_bundled_data():
    pairs = load_phomt_sample()
    assert len(pairs) == 40
    for pair in pairs:
        assert pair.en.strip()
        assert pair.vi.strip()


def test_fact_check_example_wires_pipeline_ids_correctly():
    example = load_vifactcheck_sample()[0]
    source, claim, evidence = fact_check_example_to_pipeline_objects(example)

    assert evidence.source_id == source.id
    assert evidence.claim_id == claim.id
    assert claim.evidence_ids == [evidence.id]
    assert claim.text == example.claim
    assert evidence.quote == example.evidence
    assert source.url == example.url


@pytest.mark.parametrize(
    "loader",
    [load_vifactcheck_full, load_phomt_full, load_mtet],
)
def test_full_dataset_loaders_raise_helpful_error_without_datasets_library(loader):
    # Trong môi trường test không cài `datasets` (thư viện nặng, chỉ cần khi
    # chạy thực nghiệm chính thức) — xác nhận lỗi rõ ràng, không traceback
    # mù mờ.
    try:
        import datasets  # noqa: F401

        pytest.skip("`datasets` đã được cài trong môi trường này — bỏ qua test lỗi thiếu thư viện")
    except ImportError:
        pass

    with pytest.raises(ImportError, match="pip install datasets"):
        loader()
