<#
.SYNOPSIS
  Partial Hugo build (a few languages), outside public/, to check the site quickly.
.DESCRIPTION
  Disables every language that is not in -Langs (HUGO_DISABLELANGUAGES; "en", the default language,
  is never disabled), then runs hugo without --minify into $env:TEMP\hugo-quick.
  The environment variable is restored even on error. public/ is never touched.
.EXAMPLE
  .\scripts\quick_build.ps1 -Langs "en,fr"
#>
param(
    [string]$Langs = "en,fr"
)

$all = @("en", "fr", "ja", "zh-hans", "ar", "de", "es", "it", "ko", "pt-br", "pt-pt", "nl")
$wanted = @($Langs -split "[,\s]+" | Where-Object { $_ } | ForEach-Object { $_.ToLower() })
$unknown = @($wanted | Where-Object { $all -notcontains $_ })
if ($unknown.Count) { Write-Error "Unknown language(s): $($unknown -join ', ')"; exit 2 }
$disable = @($all | Where-Object { $_ -ne "en" -and $wanted -notcontains $_ })

$root = Split-Path -Parent $PSScriptRoot
$dest = Join-Path $env:TEMP "hugo-quick"
$saved = $env:HUGO_DISABLELANGUAGES
$sw = [Diagnostics.Stopwatch]::StartNew()
Push-Location $root
try {
    if ($disable.Count) { $env:HUGO_DISABLELANGUAGES = $disable -join " " } else { Remove-Item Env:HUGO_DISABLELANGUAGES -ErrorAction SilentlyContinue }
    $out = & hugo --destination $dest --cleanDestinationDir 2>&1 | ForEach-Object { "$_" }
    $code = $LASTEXITCODE
}
finally {
    if ($null -eq $saved) { Remove-Item Env:HUGO_DISABLELANGUAGES -ErrorAction SilentlyContinue } else { $env:HUGO_DISABLELANGUAGES = $saved }
    Pop-Location
}
$sw.Stop()

$errors = @($out | Where-Object { $_ -match "\bERROR\b" })
$warns = @($out | Where-Object { $_ -match "\bWARN\b" })
$pagesRow = $out | Where-Object { $_ -match "^\s*Pages\s+[^0-9A-Za-z\s]" } | Select-Object -First 1
$pages = 0
if ($pagesRow) { $pages = ($pagesRow -split "[^0-9A-Za-z\s]" | Select-Object -Skip 1 | ForEach-Object { $_.Trim() } | Where-Object { $_ -match "^\d+$" } | ForEach-Object { [int]$_ } | Measure-Object -Sum).Sum }
$html = if (Test-Path $dest) { @(Get-ChildItem $dest -Recurse -Filter index.html).Count } else { 0 }

$errors | Select-Object -First 10 | ForEach-Object { Write-Host $_ }
"Languages : $($wanted -join ', ')  (disabled: $(if ($disable.Count) { $disable -join ', ' } else { 'none' }))"
"Duration  : {0:N1} s" -f $sw.Elapsed.TotalSeconds
"ERROR     : $($errors.Count)"
"WARN      : $($warns.Count)"
"Pages     : $pages (index.html in $dest : $html)"
if ($code -ne 0 -or $errors.Count) { exit 1 }
