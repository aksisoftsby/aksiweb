$ErrorActionPreference = 'Stop'

# Generate both Aksisoft company profile PDFs (Indonesian and English) from their HTML sources.
$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$pdfDir = Join-Path $repoRoot 'assets\downloads'
New-Item -ItemType Directory -Force -Path $pdfDir | Out-Null

$browserCandidates = @(
    (Join-Path $env:ProgramFiles 'Microsoft\Edge\Application\msedge.exe'),
    (Join-Path ${env:ProgramFiles(x86)} 'Microsoft\Edge\Application\msedge.exe'),
    (Join-Path $env:ProgramFiles 'Google\Chrome\Application\chrome.exe'),
    (Join-Path ${env:ProgramFiles(x86)} 'Google\Chrome\Application\chrome.exe'),
    (Join-Path $env:LOCALAPPDATA 'Google\Chrome\Application\chrome.exe')
) | Where-Object { $_ -and (Test-Path $_) }

if (-not $browserCandidates) {
    throw 'Microsoft Edge or Google Chrome was not found. Install either browser, then run this script again.'
}
$browser = $browserCandidates[0]
Write-Host "Browser : $browser"

$jobs = @(
    @{ Html = 'company-profile.html';    Name = 'compro-aksisoft.pdf' },
    @{ Html = 'company-profile-en.html'; Name = 'compro-aksisoft-en.pdf' }
)

foreach ($job in $jobs) {
    $htmlPath = Join-Path $repoRoot $job.Html
    $pdfPath = Join-Path $pdfDir $job.Name
    $rootPdfPath = Join-Path $repoRoot $job.Name

    if (-not (Test-Path $htmlPath)) {
        throw "Source HTML not found: $htmlPath"
    }

    $htmlUri = ([System.Uri]$htmlPath).AbsoluteUri
    $chromeArgs = @(
        '--headless=new',
        '--disable-gpu',
        '--no-first-run',
        '--disable-extensions',
        '--no-pdf-header-footer',
        '--run-all-compositor-stages-before-draw',
        '--virtual-time-budget=8000',
        "--print-to-pdf=$pdfPath",
        $htmlUri
    )

    Write-Host "Source  : $htmlPath"
    Write-Host "Output  : $pdfPath"
    $process = Start-Process -FilePath $browser -ArgumentList $chromeArgs -Wait -PassThru -WindowStyle Hidden

    if (-not (Test-Path $pdfPath)) {
        throw "PDF generation failed for $($job.Html) (browser exit code: $($process.ExitCode))."
    }
    $pdf = Get-Item $pdfPath
    if ($pdf.Length -lt 100000) {
        throw "Generated PDF looks incomplete ($($pdf.Length) bytes). Check the browser output."
    }

    Copy-Item -Force $pdfPath $rootPdfPath
    Write-Host ("PDF generated: {0} ({1:N0} bytes)" -f $job.Name, $pdf.Length)
}

Write-Host 'Updated assets\downloads\compro-aksisoft.pdf, compro-aksisoft-en.pdf and the root copies.'