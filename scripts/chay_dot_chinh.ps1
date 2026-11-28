# Chạy hai đợt chính của luận văn (11/11/2026).
#
#   powershell -ExecutionPolicy Bypass -File D:\master\Theise\agent\scripts\chay_dot_chinh.ps1 -Dot giu_rieng25
#   powershell -ExecutionPolicy Bypass -File D:\master\Theise\agent\scripts\chay_dot_chinh.ps1 -Dot phat_lai50
#
#   -ApDomain   ghi bảng phân loại domain ĐÃ DUYỆT vào config trước khi chạy
#               (data/phan_loai_domain/de_xuat_top300.csv) — chỉ dùng MỘT lần,
#               trước đợt đầu tiên, để hai đợt cùng cấu hình.
#   -BoQuaTest  không chạy pytest trước (không khuyến nghị).
#
# giu_rieng25: 25 câu giữ riêng, snapshot GHI vào data/snapshots/giu_rieng
#              (~7 giờ, Tavily ~486 truy vấn, Claude ~$6, trần $8).
#              KHÔNG đọc báo cáo của đợt này.
# phat_lai50 : 50 câu phát lại từ data/snapshots/mac_dinh
#              (~10–12 giờ, không tốn Tavily, Claude ~$12, trần $14).
#
# Bị dừng (hết hạn mức, mất mạng, tắt máy): chạy lại ĐÚNG lệnh — câu đã xong
# được bỏ qua, chạy tiếp từ câu dở.
param(
    [Parameter(Mandatory = $true)]
    [ValidateSet("giu_rieng25", "phat_lai50")]
    [string]$Dot,
    [switch]$ApDomain,
    [switch]$BoQuaTest
)

$ErrorActionPreference = "Stop"
Set-Location (Split-Path $PSScriptRoot -Parent)
if (-not $env:VIRTUAL_ENV) { . .\.venv\Scripts\Activate.ps1 }
$env:PYTHONIOENCODING = "utf-8"

# Bỏ mọi ghi đè còn sót trong phiên PowerShell (các lần thử trước) — hai đợt
# phải chạy đúng config/default.yaml.
foreach ($bien in @("VIRA_REPORT_LLM", "VIRA_REPORT_LLM_PROVIDER", "VIRA_PROMPT_BOC_TACH",
                    "VIRA_SO_KHOP_TRICH_DAN", "VIRA_NGUON_MXH", "VIRA_SNAPSHOT_CHE_DO",
                    "VIRA_SNAPSHOT_THU_MUC")) {
    Remove-Item "Env:$bien" -ErrorAction SilentlyContinue
}

if ($Dot -eq "giu_rieng25") {
    $tep = "data/eval/bo_cau_hoi_giu_rieng_25.json"; $che_do = "ghi"
    $thu_muc = "data/snapshots/giu_rieng"; $tran = 8
} else {
    $tep = "data/eval/bo_cau_hoi_50.json"; $che_do = "phat_lai"
    $thu_muc = "data/snapshots/mac_dinh"; $tran = 14
}
$env:VIRA_SNAPSHOT_THU_MUC = $thu_muc

if ($ApDomain) {
    Write-Host "== Ghi bảng phân loại domain đã duyệt ==" -ForegroundColor Cyan
    python scripts/ap_phan_loai_domain.py --ghi
    if ($LASTEXITCODE -ne 0) { Write-Host "Không ghi được bảng domain — dừng." -ForegroundColor Red; exit 1 }
}

if (-not $BoQuaTest) {
    Write-Host "`n== Chạy test ==" -ForegroundColor Cyan
    python -m pytest tests -q -p no:cacheprovider
    if ($LASTEXITCODE -ne 0) { Write-Host "Test lỗi — KHÔNG chạy đợt. Gửi tôi phần lỗi." -ForegroundColor Red; exit 1 }
}

Write-Host "`n== Kiểm cấu hình đợt $Dot (không gọi API) ==" -ForegroundColor Cyan
python scripts/chay_hang_loat.py $tep --ten $Dot --snapshot $che_do --tran-claude $tran --kiem-tra
if ($LASTEXITCODE -ne 0) {
    Write-Host "Kiểm tra báo vấn đề CHẶN ở trên — sửa rồi chạy lại." -ForegroundColor Red
    exit 1
}

$batDau = Get-Date
Write-Host "`n== Chạy đợt $Dot (snapshot: $che_do, $thu_muc; trần Claude `$$tran) — bắt đầu $batDau ==" -ForegroundColor Cyan
python scripts/chay_hang_loat.py $tep --ten $Dot --snapshot $che_do --tran-claude $tran
$ma = $LASTEXITCODE
$phut = [math]::Round(((Get-Date) - $batDau).TotalMinutes)

Remove-Item Env:VIRA_SNAPSHOT_THU_MUC -ErrorAction SilentlyContinue
if ($ma -eq 0) {
    Write-Host "`n== Đợt $Dot kết thúc sau $phut phút. Báo tôi để kiểm. ==" -ForegroundColor Green
} else {
    Write-Host "`n== Đợt $Dot DỪNG (mã $ma) sau $phut phút. Xem dòng lỗi phía trên; nếu hết hạn mức thì nạp thêm rồi chạy lại đúng lệnh. ==" -ForegroundColor Yellow
}
Write-Host "Sổ tiến độ: ket_qua/hang_loat/$Dot/tien_do.jsonl"
exit $ma
