# Chạy lại một câu hỏi ở chế độ PHÁT LẠI snapshot (không gọi Tavily/OpenAlex),
# dùng Claude viết báo cáo, rồi kiểm truy vấn nào trúng/trượt snapshot.
#
# Cách chạy (từ bất kỳ đâu):
#   powershell -ExecutionPolicy Bypass -File D:\master\Theise\agent\scripts\chay_phat_lai.ps1
#   powershell -ExecutionPolicy Bypass -File ...\chay_phat_lai.ps1 -Cau "Câu hỏi khác"
#
# Chi phí: không tốn credit tìm kiếm; vẫn tốn token Claude (~$1/lần) và một
# lượt Gemini chấm điểm (miễn phí).
param(
    [string]$Cau = "CBAM tác động thế nào tới xuất khẩu thép Việt Nam?",
    [string]$Ra = "ket_qua/bao_cao_phat_lai.md"
)

Set-Location (Split-Path $PSScriptRoot -Parent)
if (-not $env:VIRTUAL_ENV) { . .\.venv\Scripts\Activate.ps1 }

# Dùng Claude: bỏ mọi ghi đè hồ sơ mô hình còn sót trong phiên PowerShell.
Remove-Item Env:VIRA_REPORT_LLM -ErrorAction SilentlyContinue
Remove-Item Env:VIRA_REPORT_LLM_PROVIDER -ErrorAction SilentlyContinue
$env:VIRA_SNAPSHOT_CHE_DO = "phat_lai"
$env:PYTHONIOENCODING = "utf-8"

Write-Host "== Kiểm tra trước khi chạy ==" -ForegroundColor Cyan
python scripts/preflight.py
Write-Host "(Ở chế độ phat_lai, cảnh báo thiếu TAVILY_API_KEY/mạng tìm kiếm có thể bỏ qua.)"

Write-Host "`n== Chạy pipeline (phat_lai) ==" -ForegroundColor Cyan
python -m vi_research_agent.cli $Cau -o $Ra
$ma = $LASTEXITCODE

Write-Host "`n== Kiểm trúng/trượt snapshot ==" -ForegroundColor Cyan
python scripts/kiem_phat_lai.py

Remove-Item Env:VIRA_SNAPSHOT_CHE_DO -ErrorAction SilentlyContinue
if ($ma -ne 0) { Write-Host "Pipeline trả mã lỗi $ma — gửi toàn bộ output cho trợ lý." -ForegroundColor Yellow }
