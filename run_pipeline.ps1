<##
.SYNOPSIS
    Orkestrator ekstraksi paper dan pemeriksaan duplikasi.

.EXAMPLE
    .\run_pipeline.ps1 -Setup
    .\run_pipeline.ps1
    .\run_pipeline.ps1 -Force -KeepRefs
    .\run_pipeline.ps1 -Only Paper
##>

[CmdletBinding()]
param(
    [switch]$Setup,
    [switch]$Force,
    [switch]$KeepRefs,
    [switch]$SkipDuplicates,
    [string[]]$Only
)

$ErrorActionPreference = 'Stop'
$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$VenvDir = Join-Path $ProjectRoot '.venv'
$Python = Join-Path $VenvDir 'Scripts\python.exe'

if (-not (Test-Path -LiteralPath $Python)) {
    if (-not $Setup) {
        Write-Host 'Virtual environment belum ada.' -ForegroundColor Yellow
        Write-Host 'Jalankan terlebih dahulu: .\run_pipeline.ps1 -Setup'
        exit 2
    }

    Write-Host '[1/3] Membuat virtual environment...' -ForegroundColor Cyan
    & python -m venv $VenvDir
    if ($LASTEXITCODE -ne 0) { throw 'Gagal membuat virtual environment.' }
}

if ($Setup) {
    Write-Host '[2/3] Memasang dependency dari requirements.txt...' -ForegroundColor Cyan
    & $Python -m pip install --upgrade pip
    if ($LASTEXITCODE -ne 0) { throw 'Gagal memperbarui pip.' }
    & $Python -m pip install -r (Join-Path $ProjectRoot 'requirements.txt')
    if ($LASTEXITCODE -ne 0) { throw 'Gagal memasang dependency.' }
}

Write-Host '[3/3] Menjalankan ekstraksi paper...' -ForegroundColor Cyan
$extractArgs = @((Join-Path $ProjectRoot 'extract.py'))
if ($Force) { $extractArgs += '--force' }
if ($KeepRefs) { $extractArgs += '--keep-refs' }
if ($Only) { $extractArgs += '--only'; $extractArgs += $Only }
& $Python @extractArgs
if ($LASTEXITCODE -ne 0) { throw 'Ekstraksi gagal.' }

if (-not $SkipDuplicates) {
    Write-Host 'Menjalankan pemeriksaan duplikasi...' -ForegroundColor Cyan
    & $Python (Join-Path $ProjectRoot 'check_duplicates.py')
    if ($LASTEXITCODE -eq 1) {
        Write-Host 'Pipeline selesai, tetapi ditemukan duplikat paper.' -ForegroundColor Yellow
        exit 1
    }
    if ($LASTEXITCODE -ne 0) { throw 'Pemeriksaan duplikasi gagal.' }
}

Write-Host 'Pipeline selesai.' -ForegroundColor Green
