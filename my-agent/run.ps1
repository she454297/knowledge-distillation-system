param(
    [ValidateSet("test","check","release","rebuild","status","recover")]
    [string]$Action = "check"
)
$ErrorActionPreference = "Stop"
$taskCandidates = @()
$taskCommand = Get-Command python -ErrorAction SilentlyContinue
if ($taskCommand) { $taskCandidates += $taskCommand.Source }
$taskCandidates += "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe"
$taskCandidates += @(Get-ChildItem -LiteralPath "C:\Program Files\WindowsApps" -Directory -Filter "OpenAI.CodexPrimaryRuntime.*" -ErrorAction SilentlyContinue |
    Sort-Object Name -Descending | ForEach-Object { Join-Path $_.FullName "dependencies\python\python.exe" })
$taskPython = $null
foreach ($taskCandidate in $taskCandidates) {
    if (Test-Path -LiteralPath $taskCandidate -ErrorAction SilentlyContinue) {
        try { & $taskCandidate -V 2>$null | Out-Null; if ($LASTEXITCODE -eq 0) { $taskPython = $taskCandidate; break } } catch { }
    }
}
if (-not $taskPython) { throw "Python 3.10+ not found. Install Python or use its absolute path." }
$taskCommands = @{
    test = @(@{ Script="test_regressions.py"; Args=@() })
    check = @(@{ Script="check_pipeline.py"; Args=@("--allow-pending") })
    release = @(@{ Script="check_pipeline.py"; Args=@() })
    status = @(@{ Script="status.py"; Args=@("--check") })
    recover = @(@{ Script="verify_apply_evidence.py"; Args=@("--recover") })
    rebuild = @(
        @{ Script="status.py"; Args=@("--fix") },
        @{ Script="index.py"; Args=@() },
        @{ Script="structure_build.py"; Args=@() },
        @{ Script="graph.py"; Args=@() }
    )
}[$Action]
foreach ($taskSpec in $taskCommands) {
    $taskScript = Join-Path $PSScriptRoot ("05-scripts\" + $taskSpec.Script)
    $taskRest = @($taskSpec.Args)
    & $taskPython -X utf8 -B $taskScript @taskRest
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}
exit 0
