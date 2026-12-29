# tao_log_helper.ps1 — Tạo bản sao tu_dong_log.py cho một thư mục bài tập.
#
# Cách dùng:
#   .\tao_log_helper.ps1 code\29-12-2026
#
# Bản sao là hard link: cùng một file vật lý với tu_dong_log.py ở gốc repo,
# nên sửa file gốc là mọi bản sao thay đổi theo. Không tốn thêm dung lượng.

param(
    [Parameter(Mandatory = $true, Position = 0)]
    [string]$Folder
)

$ErrorActionPreference = 'Stop'

$goc = Join-Path $PSScriptRoot 'tu_dong_log.py'
$dich = Join-Path (Resolve-Path -LiteralPath $Folder).Path 'tu_dong_log.py'

if (-not (Test-Path -LiteralPath $goc)) {
    Write-Host "Khong tim thay file goc: $goc" -ForegroundColor Red
    exit 1
}

if (Test-Path -LiteralPath $dich) {
    Write-Host "Da co san: $dich" -ForegroundColor Yellow
    exit 0
}

New-Item -ItemType HardLink -Path $dich -Target $goc | Out-Null
Write-Host "Da tao: $dich" -ForegroundColor Cyan
