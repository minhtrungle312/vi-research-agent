# Đợi đợt đang chạy kết thúc (hoặc đợi N phút) rồi tự chạy đợt tiếp theo.
#
#   powershell -ExecutionPolicy Bypass -File D:\master\Theise\agent\scripts\cho_roi_chay.ps1
#       → đợi đến khi KHÔNG còn tiến trình chay_hang_loat.py nào, rồi chạy phat_lai50
#   ... cho_roi_chay.ps1 -SauPhut 40          → đợi đúng 40 phút rồi mới bắt đầu kiểm
#   ... cho_roi_chay.ps1 -Dot giu_rieng25     → đợt khác
#
# Mở trong một cửa sổ PowerShell MỚI, để nguyên cửa sổ đang chạy đợt 25 câu.
# Cố ý đợi đợt kia xong chứ không chạy song song: hai đợt cùng nạp BGE-M3 sẽ
# chiếm gấp đôi RAM, và chung trần chi phí khiến khó đối chiếu.
param(
    [ValidateSet("giu_rieng25", "phat_lai50")]
    [string]$Dot = "phat_lai50",
    [int]$SauPhut = 0,
    [int]$KiemMoiGiay = 120
)

Set-Location (Split-Path $PSScriptRoot -Parent)

# Không cho máy ngủ trong lúc đợi và chạy (chỉ áp cho phiên này; tự hết khi tắt cửa sổ).
Add-Type -Namespace Win32 -Name Power -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint esFlags);'
[void][Win32.Power]::SetThreadExecutionState([uint32]"0x80000001")   # ES_CONTINUOUS | ES_SYSTEM_REQUIRED

if ($SauPhut -gt 0) {
    Write-Host "Đợi $SauPhut phút (đến $((Get-Date).AddMinutes($SauPhut).ToString('HH:mm')))..." -ForegroundColor Cyan
    Start-Sleep -Seconds ($SauPhut * 60)
}

# Hai cách nhận biết đợt trước đã xong:
# (1) không còn tiến trình python nào chạy chay_hang_loat.py;
# (2) dự phòng khi máy không cho đọc danh sách tiến trình: sổ tiến độ của đợt
#     giu_rieng25 đã đủ 25 câu "xong", hoặc sổ không đổi trong 40 phút (đợt đã
#     dừng vì lỗi/hết hạn mức — khi đó vẫn chạy tiếp đợt sau, lỗi của đợt
#     trước xem trong cửa sổ kia).
function SoTienTrinh {
    try {
        return @(Get-CimInstance Win32_Process -Filter "Name like 'python%'" -ErrorAction Stop |
                 Where-Object { $_.CommandLine -match "chay_hang_loat\.py" }).Count
    } catch { return -1 }
}
function DotTruocDaXong {
    $so = "ket_qua/hang_loat/giu_rieng25/tien_do.jsonl"
    if (-not (Test-Path $so)) { return $true }
    $xong = @(Get-Content $so -Encoding UTF8 | Where-Object { $_ -match '"trang_thai": "xong"' } |
              ForEach-Object { ($_ | ConvertFrom-Json).id } | Sort-Object -Unique).Count
    $phutIm = ((Get-Date) - (Get-Item $so).LastWriteTime).TotalMinutes
    return ($xong -ge 25) -or ($phutIm -ge 40)
}

while ($true) {
    $n = SoTienTrinh
    if ($n -eq 0) { break }
    if ($n -lt 0 -and $Dot -eq "phat_lai50" -and (DotTruocDaXong)) { break }
    $lyDo = if ($n -gt 0) { "còn $n tiến trình chay_hang_loat.py đang chạy" } else { "đợt giu_rieng25 chưa đủ 25 câu" }
    Write-Host "$(Get-Date -Format 'HH:mm') — $lyDo, đợi tiếp..."
    Start-Sleep -Seconds $KiemMoiGiay
}

Write-Host "`n$(Get-Date -Format 'HH:mm') — không còn đợt nào chạy. Bắt đầu $Dot." -ForegroundColor Green
& powershell -ExecutionPolicy Bypass -File "$PSScriptRoot\chay_dot_chinh.ps1" -Dot $Dot
$ma = $LASTEXITCODE
[void][Win32.Power]::SetThreadExecutionState([uint32]"0x80000000")   # trả lại chế độ ngủ bình thường
exit $ma
