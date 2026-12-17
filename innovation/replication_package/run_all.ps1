<#
One-command rebuild of the Niagara Succession Signal data layer, tests, checks and figures.

Run from anywhere (PowerShell):
    powershell -ExecutionPolicy Bypass -File innovation\replication_package\run_all.ps1 [-SkipInstall] [-Record] [-PythonExe <path>]

  -SkipInstall   do not create a virtual environment or install packages (use the current one)
  -Record        also write innovation\replication_package\CLEAN_RUN_RECORD.md (for the pull request)
  -PythonExe     the Python used to create .venv (default: python). Use Python 3.12.10.

Nothing here edits data\raw\. The build fixes seed 42 (PYTHONHASHSEED and random.seed).
This script mirrors run_all.sh.
#>
param(
    [switch]$SkipInstall,
    [switch]$Record,
    [string]$PythonExe = "python"
)

# Native programs (pip, pytest) write warnings to stderr; "Stop" would treat that as a failure.
# Success is decided by each program's exit code instead.
$ErrorActionPreference = "Continue"

$Here = $PSScriptRoot
$Root = (Resolve-Path (Join-Path $Here "..\..")).Path
Set-Location $Root
$env:PYTHONHASHSEED = "42"
$ExpectedPy = "3.12.10"
$Py = $PythonExe

# --- clean environment: create .venv unless told to use the current one
if ((-not $SkipInstall) -and (-not $env:VIRTUAL_ENV)) {
    Write-Host "Creating virtual environment in .venv ..."
    & $PythonExe -m venv .venv
    if ($LASTEXITCODE -ne 0) { Write-Host "Could not create .venv"; exit 2 }
    $Py = Join-Path $Root ".venv\Scripts\python.exe"
}
elseif ($env:VIRTUAL_ENV) {
    $Py = "python"
}

$PyVer = (& $Py -c "import platform;print(platform.python_version())").Trim()
Write-Host "Python $PyVer (the release was built and tested on $ExpectedPy)"
if ($PyVer -ne $ExpectedPy) {
    Write-Host "WARNING: Python version differs from $ExpectedPy. Report this in the run record."
}

$script:Rows = @()
$script:TotalSw = [Diagnostics.Stopwatch]::StartNew()

function Add-Row([string]$Name, [string]$Result, [int]$Secs) {
    $script:Rows += [pscustomobject]@{ Step = $Name; Result = $Result; Seconds = $Secs }
}

function Show-Summary {
    Write-Host ""
    Write-Host "---------------- summary ----------------"
    ($script:Rows | Format-Table -AutoSize | Out-String) | Write-Host
    $total = [int][math]::Round($script:TotalSw.Elapsed.TotalSeconds)
    Write-Host "Total seconds: $total"
    if ($Record) {
        $pk = (& $Py -m pip freeze 2>$null | Select-String -Pattern '^(pandas|numpy|pytest|matplotlib|pillow)==' | ForEach-Object { $_.Line }) -join " "
        $lines = @(
            "# Clean-environment run record", "",
            "- Date: $(Get-Date -Format 'yyyy-MM-dd')",
            "- Python: $PyVer (expected $ExpectedPy)",
            "- System: Windows PowerShell $($PSVersionTable.PSVersion)",
            "- Packages: $pk", "",
            "| Step | Result | Seconds |", "|---|---|---|"
        )
        foreach ($r in $script:Rows) { $lines += "| $($r.Step) | $($r.Result) | $($r.Seconds) |" }
        $lines += ""
        $lines += "Total seconds: $total"
        $lines | Set-Content -Path (Join-Path $Here "CLEAN_RUN_RECORD.md") -Encoding UTF8
        Write-Host "Wrote innovation/replication_package/CLEAN_RUN_RECORD.md"
    }
}

function Invoke-Step([string]$Name, [scriptblock]$Block) {
    Write-Host ""
    Write-Host "=== $Name"
    $sw = [Diagnostics.Stopwatch]::StartNew()
    $global:LASTEXITCODE = 0
    & $Block
    $code = $LASTEXITCODE
    $secs = [int][math]::Round($sw.Elapsed.TotalSeconds)
    if ($code -ne 0) {
        Add-Row $Name "FAILED (exit $code)" $secs
        Show-Summary
        Write-Host "STOPPED at: $Name"
        exit 1
    }
    Add-Row $Name "passed" $secs
}

function Skip-Step([string]$Name, [string]$Why) {
    Write-Host ""
    Write-Host "=== ${Name}: $Why"
    Add-Row $Name $Why 0
}

# ------------------------------------------------------------------ steps
if (-not $SkipInstall) {
    Invoke-Step "Install pinned packages" { & $Py -m pip install -r requirements.txt }
} else {
    Skip-Step "Install pinned packages" "skipped (-SkipInstall)"
}
Invoke-Step "Rebuild data layer (8 steps)" { & $Py src\build_data_layer.py }
Invoke-Step "Layer tests"                  { & $Py -m pytest tests\test_data_layer.py -q }
Invoke-Step "Consistency checks"           { & $Py src\check_consistency.py }
Invoke-Step "Totals checks"                { & $Py src\check_totals.py }
Invoke-Step "Spot checks"                  { & $Py src\check_spot.py }
Invoke-Step "Build figures"                { & $Py src\build_figures.py }
if (Test-Path "tests\test_figures.py") {
    Invoke-Step "Figure tests" { & $Py -m pytest tests\test_figures.py -q }
} else {
    Skip-Step "Figure tests" "not run (tests\test_figures.py not found)"
}

# ---- MODEL STEPS: PLACEHOLDER. Fill in when the 4.5 steps are documented and released.
# Known so far (MODEL_SPEC.md section 11): notebooks\05_modelling\01_model_table.ipynb builds models\inputs\model_table.csv.
# Not yet documented: the fit/forecast and scenario steps that write models\outputs\*.csv.
Skip-Step "Model steps (4.5)" "PLACEHOLDER: not run"

# The rebuilt layer must match the committed files.
Invoke-Step "Layer unchanged after rebuild" {
    $git = Get-Command git -ErrorAction SilentlyContinue
    if (-not $git) { Write-Host "git not available: not checked"; $global:LASTEXITCODE = 0; return }
    $changed = & git status --porcelain -- data/processed/layer
    if ($changed) {
        Write-Host "Layer files differ from the committed ones:"
        $changed | ForEach-Object { Write-Host $_ }
        $global:LASTEXITCODE = 1
    } else {
        Write-Host "No changes under data/processed/layer/"
        $global:LASTEXITCODE = 0
    }
}

Show-Summary
Write-Host "ALL STEPS PASSED"
