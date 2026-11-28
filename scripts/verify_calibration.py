"""Script kiểm chứng thủ công (không phải unit test): tải BGE-M3 thật và
chạy hiệu chỉnh ngưỡng tương đồng xuyên ngôn ngữ trên mẫu PhoMT thật.

Chạy: python scripts/verify_calibration.py  (từ thư mục agent/)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from vi_research_agent.evaluation.calibration import calibrate_cross_lingual_threshold
from vi_research_agent.evaluation.datasets import load_phomt_sample
from vi_research_agent.preprocessing.embeddings import EmbeddingModel

print("Đang nạp mẫu PhoMT (40 cặp câu Việt-Anh thật)...")
pairs = load_phomt_sample()
print(f"-> {len(pairs)} cặp câu.")

print("Đang tải mô hình BGE-M3 (lần đầu sẽ tải ~2.2GB, các lần sau dùng cache)...")
embedding_model = EmbeddingModel(model_name="BAAI/bge-m3", device="cpu")

print("Đang tính embedding và hiệu chỉnh ngưỡng...")
report = calibrate_cross_lingual_threshold(pairs, embedding_model)

print("\n===== KẾT QUẢ HIỆU CHỈNH (BGE-M3 thật, dữ liệu PhoMT thật) =====")
print(f"Số cặp: {report.num_pairs}")
print(f"Độ tương đồng TRUNG BÌNH cặp dương (bản dịch thật của nhau): {report.positive_mean:.4f}")
print(f"Độ tương đồng TRUNG BÌNH cặp âm (ghép ngẫu nhiên, không liên quan): {report.negative_mean:.4f}")
print(f"Ngưỡng đề xuất (Youden's J): {report.suggested_threshold:.4f}")
print(f"Ngưỡng mặc định hiện tại trong config/default.yaml: 0.85")
print(f"\nMin/Max cặp dương: {min(report.positive_similarities):.4f} / {max(report.positive_similarities):.4f}")
print(f"Min/Max cặp âm: {min(report.negative_similarities):.4f} / {max(report.negative_similarities):.4f}")

# Đếm bao nhiêu cặp DƯƠNG sẽ bị bỏ sót (false negative) ở ngưỡng mặc định 0.85
missed_at_default = sum(1 for s in report.positive_similarities if s < 0.85)
false_positive_at_default = sum(1 for s in report.negative_similarities if s >= 0.85)
print(f"\nỞ ngưỡng 0.85 (mặc định hiện tại):")
print(f"  - Cặp dương bị BỎ SÓT (similarity < 0.85): {missed_at_default}/{report.num_pairs}")
print(f"  - Cặp âm bị NHẬN NHẦM (similarity >= 0.85): {false_positive_at_default}/{len(report.negative_similarities)}")
