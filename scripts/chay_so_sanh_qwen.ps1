# So sánh mô hình viết báo cáo: PHÁT LẠI cùng một câu hỏi (cùng 113 nguồn đã
# đóng băng) lần lượt với từng hồ sơ Qwen, rồi in bảng so với lần chạy Claude.
#
# Cách chạy (từ bất kỳ đâu):
#   powershell -ExecutionPolicy Bypass -File D:\master\Theise\agent\scripts\chay_so_sanh_qwen.ps1
#   ... -HoSo qwen_flash                  # chỉ chạy một hồ sơ
#   ... -HoSo qwen_plus,claude:chat       # "claude:chat" = Claude với prompt MỚI
#   ... -HoSo claude/qwen_max             # Claude VIẾT, qwen_max BÓC TÁCH (bước 3)
#                                         # (prompt chat + so khớp nới lỏng), để so công bằng
#
# Chi phí ước tính: qwen_flash ~$0,05, qwen_plus ~$0,12–0,15 (phần lớn nằm trong
# 1 triệu token miễn phí mỗi mô hình). Không tốn credit Tavily. Mỗi lần ~10–15 phút.
param(
    [string[]]$HoSo = @("qwen_flash", "qwen_plus"),
    [string]$Cau = "CBAM tác động thế nào tới xuất khẩu thép Việt Nam?",
    [string]$Claude = "20261107T141845Z-3304f27d"
)

Set-Location (Split-Path $PSScriptRoot -Parent)
if (-not $env:VIRTUAL_ENV) { . .\.venv\Scripts\Activate.ps1 }
Remove-Item Env:VIRA_REPORT_LLM_PROVIDER -ErrorAction SilentlyContinue
$env:VIRA_SNAPSHOT_CHE_DO = "phat_lai"
$env:PYTHONIOENCODING = "utf-8"
New-Item -ItemType Directory -Force ket_qua | Out-Null

# `powershell -File` truyền "a,b" thành MỘT chuỗi, không phải mảng → tự tách.
$HoSo = @($HoSo | ForEach-Object { $_ -split "," } | ForEach-Object { $_.Trim() } | Where-Object { $_ })
$ids = @($Claude)
foreach ($h in $HoSo) {
    $phan = $h.Split(":")
    $vaiTro = $phan[0].Split("/")
    $env:VIRA_REPORT_LLM = $vaiTro[0]
    if ($vaiTro.Count -gt 1) { $env:VIRA_EXTRACTION_LLM = $vaiTro[1] } else { Remove-Item Env:VIRA_EXTRACTION_LLM -ErrorAction SilentlyContinue }
    if ($phan.Count -gt 1) {
        $env:VIRA_PROMPT_BOC_TACH = $phan[1]
        $env:VIRA_SO_KHOP_TRICH_DAN = "noi_long"
    } else {
        Remove-Item Env:VIRA_PROMPT_BOC_TACH -ErrorAction SilentlyContinue
        Remove-Item Env:VIRA_SO_KHOP_TRICH_DAN -ErrorAction SilentlyContinue
    }
    $tenTep = $h.Replace(":", "_").Replace("/", "+")
    Write-Host "`n==================== $h ====================" -ForegroundColor Cyan
    python scripts/preflight.py
    $truoc = @(Get-ChildItem runs\*.json, runs\do_dang\*.json -ErrorAction SilentlyContinue | ForEach-Object { $_.BaseName })
    python -m vi_research_agent.cli $Cau -o "ket_qua/bao_cao_$tenTep.md"
    if ($LASTEXITCODE -ne 0) { Write-Host "${h}: pipeline trả mã lỗi $LASTEXITCODE (vẫn so sánh phần đã chạy)." -ForegroundColor Yellow }
    $moi = Get-ChildItem runs\*.json, runs\do_dang\*.json -ErrorAction SilentlyContinue |
        Where-Object { $truoc -notcontains $_.BaseName } | Sort-Object LastWriteTime | Select-Object -Last 1
    if ($moi) {
        $ids += $moi.BaseName
        python scripts/kiem_phat_lai.py $moi.BaseName
    } else {
        Write-Host "${h}: không thấy run mới." -ForegroundColor Yellow
    }
}

Remove-Item Env:VIRA_REPORT_LLM -ErrorAction SilentlyContinue
Remove-Item Env:VIRA_PROMPT_BOC_TACH -ErrorAction SilentlyContinue
Remove-Item Env:VIRA_SO_KHOP_TRICH_DAN -ErrorAction SilentlyContinue
Remove-Item Env:VIRA_EXTRACTION_LLM -ErrorAction SilentlyContinue
Remove-Item Env:VIRA_SNAPSHOT_CHE_DO -ErrorAction SilentlyContinue

Write-Host "`n==================== SO SÁNH ====================" -ForegroundColor Cyan
python scripts/so_sanh_mo_hinh.py @ids
Write-Host "`nGửi trợ lý toàn bộ output này (hoặc tệp ket_qua/so_sanh_mo_hinh.md)." -ForegroundColor Green
