# ĐỢT CHỐT: phát lại 25 câu GIỮ RIÊNG với cấu hình đã khoá (15/11/2026).
#
#   powershell -ExecutionPolicy Bypass -File D:\master\Theise\agent\scripts\chay_giu_rieng_chot.ps1
#
# Phát lại từ data/snapshots/giu_rieng (không tốn Tavily), cấu hình config/default.yaml
# hiện tại: θ khoá 0,5; lọc phần thừa + khôi phục chữ â; bảng thuật ngữ v2; câu
# bất đồng trích cả hai bên; TẮT lượt kiểm phạm vi; gộp mục bất đồng.
# Đợt mới tên giu_rieng25_chot — KHÔNG ghi đè giu_rieng25.
# Ước tính: ~7 giờ, Claude ~$6 (trần $10), Qwen ~3 triệu token, Gemini ~75 lượt.
# Bị dừng: chạy lại ĐÚNG lệnh — câu đã xong được bỏ qua.
param([switch]$BoQuaTest)

$ErrorActionPreference = "Stop"
Set-Location (Split-Path $PSScriptRoot -Parent)
if (-not $env:VIRTUAL_ENV) { . .\.venv\Scripts\Activate.ps1 }
$env:PYTHONIOENCODING = "utf-8"

foreach ($bien in @("VIRA_REPORT_LLM", "VIRA_REPORT_LLM_PROVIDER", "VIRA_PROMPT_BOC_TACH",
                    "VIRA_SO_KHOP_TRICH_DAN", "VIRA_NGUON_MXH", "VIRA_SNAPSHOT_CHE_DO",
                    "VIRA_SNAPSHOT_THU_MUC", "VIRA_TIEU_CHI_DUNG")) {
    Remove-Item "Env:$bien" -ErrorAction SilentlyContinue
}
$env:VIRA_SNAPSHOT_THU_MUC = "data/snapshots/giu_rieng"
Remove-Item Env:VIRA_GHI_DU_VONG_KHI_PHAT_LAI -ErrorAction SilentlyContinue

$ten = "giu_rieng25_chot"
$tep = "data/eval/bo_cau_hoi_giu_rieng_25.json"
$tran = 10

function DonDep {
    Remove-Item Env:VIRA_SNAPSHOT_THU_MUC -ErrorAction SilentlyContinue
    Remove-Item Env:VIRA_GHI_DU_VONG_KHI_PHAT_LAI -ErrorAction SilentlyContinue
}

if (-not $BoQuaTest) {
    Write-Host "`n== Chạy test ==" -ForegroundColor Cyan
    python -m pytest tests -q -p no:cacheprovider
    if ($LASTEXITCODE -ne 0) { DonDep; Write-Host "Test lỗi — KHÔNG chạy. Gửi tôi phần lỗi." -ForegroundColor Red; exit 1 }
}

Write-Host "`n== Kiểm cấu hình (không gọi API) ==" -ForegroundColor Cyan
python scripts/chay_hang_loat.py $tep --ten $ten --snapshot phat_lai --tran-claude $tran --kiem-tra
if ($LASTEXITCODE -ne 0) { DonDep; Write-Host "Kiểm tra báo vấn đề CHẶN ở trên — dừng." -ForegroundColor Red; exit 1 }

$batDau = Get-Date
Write-Host "`n== Đợt chốt 25 câu giữ riêng — bắt đầu $batDau ==" -ForegroundColor Cyan
python scripts/chay_hang_loat.py $tep --ten $ten --snapshot phat_lai --tran-claude $tran
$ma = $LASTEXITCODE
$phut = [math]::Round(((Get-Date) - $batDau).TotalMinutes)
DonDep
if ($ma -eq 0) {
    Write-Host "`n== Xong sau $phut phút. Báo tôi để tổng hợp. ==" -ForegroundColor Green
} else {
    Write-Host "`n== DỪNG (mã $ma) sau $phut phút. Xem lỗi phía trên; hết hạn mức thì nạp rồi chạy lại đúng lệnh. ==" -ForegroundColor Yellow
}
Write-Host "Sổ tiến độ: ket_qua/hang_loat/$ten/tien_do.jsonl"
exit $ma
