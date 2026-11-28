from fakes import FakeEmbeddingModel

from vi_research_agent.evaluation.calibration import calibrate_cross_lingual_threshold
from vi_research_agent.evaluation.datasets import CrossLingualPair


def test_calibration_with_perfectly_separable_pairs():
    # 3 cặp: mỗi cặp (en_i, vi_i) được gán CÙNG vector (mô phỏng "dịch đúng
    # của nhau" -> tương đồng = 1.0 tuyệt đối); các cặp khác nhau có vector
    # trực giao (mô phỏng "không liên quan" khi ghép lệch chỉ số -> tương
    # đồng = 0.0). Đây là trường hợp lý tưởng để kiểm tra logic sweep đúng.
    pairs = [
        CrossLingualPair(en="Inflation rose 5% this quarter.", vi="Lạm phát tăng 5% quý này."),
        CrossLingualPair(en="The stock market fell sharply.", vi="Thị trường chứng khoán giảm mạnh."),
        CrossLingualPair(en="New tax policy takes effect.", vi="Chính sách thuế mới có hiệu lực."),
    ]
    vector_for_text = {
        "Inflation rose 5% this quarter.": [1.0, 0.0, 0.0],
        "Lạm phát tăng 5% quý này.": [1.0, 0.0, 0.0],
        "The stock market fell sharply.": [0.0, 1.0, 0.0],
        "Thị trường chứng khoán giảm mạnh.": [0.0, 1.0, 0.0],
        "New tax policy takes effect.": [0.0, 0.0, 1.0],
        "Chính sách thuế mới có hiệu lực.": [0.0, 0.0, 1.0],
    }
    embedding_model = FakeEmbeddingModel(vector_for_text=vector_for_text)

    report = calibrate_cross_lingual_threshold(pairs, embedding_model)

    assert report.num_pairs == 3
    assert report.positive_similarities == [1.0, 1.0, 1.0]
    assert report.negative_similarities == [0.0, 0.0, 0.0]
    assert report.positive_mean == 1.0
    assert report.negative_mean == 0.0
    # Với phân tách hoàn hảo, mọi ngưỡng trong (0, 1] đều cho J=1 — sweep bắt
    # đầu từ 0.50 nên ngưỡng đề xuất phải nằm trong khoảng quét hợp lệ.
    assert 0.50 <= report.suggested_threshold <= 0.99


def test_calibration_raises_on_empty_pairs():
    import pytest

    with pytest.raises(ValueError):
        calibrate_cross_lingual_threshold([], FakeEmbeddingModel())


def test_calibration_single_pair_has_no_negative_samples():
    pairs = [CrossLingualPair(en="Hello world.", vi="Xin chào thế giới.")]
    report = calibrate_cross_lingual_threshold(pairs, FakeEmbeddingModel())
    assert report.num_pairs == 1
    assert len(report.positive_similarities) == 1
    assert report.negative_similarities == []
    assert report.negative_mean == 0.0
