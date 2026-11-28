# Chạy bù ĐỦ 3 VÒNG cho 8 câu phat_lai50 đã dừng sớm ở vòng 2 (13/11/2026).
#
#   powershell -ExecutionPolicy Bypass -File D:\master\Theise\agent\scripts\chay_bu_du_vong.ps1
#
# Vì sao: TN4 mô phỏng offline cần lần chạy đủ vòng. 8 câu này dừng ở vòng 2
# theo tiêu chí bão hoà EEC — đúng những câu tiêu chí có tác dụng; bỏ chúng ra
# là thiên lệch chọn mẫu (5/8 câu thuộc tập test).
#
# Cách chạy: phát lại từ data/snapshots/mac_dinh, cùng config/default.yaml,
# chỉ bật VIRA_GHI_DU_VONG_KHI_PHAT_LAI=true (tiêu chí dừng chỉ được GHI, không
# cắt vòng). Đợt mới tên phat_lai50_du_vong — KHÔNG ghi đè phat_lai50.
# Không tốn Tavily (truy vấn vòng 2–3 của phat_lai50 khớp snapshot 100%).
# Ước tính: ~2 giờ, Claude ~$2 (trần $4), Qwen ~8% hạn mức, Gemini ~56 lượt.
#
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
$env:VIRA_SNAPSHOT_THU_MUC = "data/snapshots/mac_dinh"
$env:VIRA_GHI_DU_VONG_KHI_PHAT_LAI = "true"

$ten = "phat_lai50_du_vong"
$tep = "data/eval/bo_cau_hoi_50.json"
$cau = @("CS-05", "CS-07", "CS-08", "GD-04", "GD-09", "PL-02", "XH-02", "XH-06")
$tran = 4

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
python scripts/chay_hang_loat.py $tep --ten $ten --snapshot phat_lai --tran-claude $tran --chi-id @cau --kiem-tra
if ($LASTEXITCODE -ne 0) { DonDep; Write-Host "Kiểm tra báo vấn đề CHẶN ở trên — dừng." -ForegroundColor Red; exit 1 }

$batDau = Get-Date
Write-Host "`n== Chạy bù $($cau.Count) câu, đủ 3 vòng — bắt đầu $batDau ==" -ForegroundColor Cyan
python scripts/chay_hang_loat.py $tep --ten $ten --snapshot phat_lai --tran-claude $tran --chi-id @cau
$ma = $LASTEXITCODE
$phut = [math]::Round(((Get-Date) - $batDau).TotalMinutes)
DonDep
if ($ma -eq 0) {
    Write-Host "`n== Xong sau $phut phút. Báo tôi để kiểm và chạy lại TN4. ==" -ForegroundColor Green
} else {
    Write-Host "`n== DỪNG (mã $ma) sau $phut phút. Xem lỗi phía trên; hết hạn mức thì nạp rồi chạy lại đúng lệnh. ==" -ForegroundColor Yellow
}
Write-Host "Sổ tiến độ: ket_qua/hang_loat/$ten/tien_do.jsonl"
exit $ma
