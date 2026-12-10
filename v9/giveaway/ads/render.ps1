param([string]$Name, [int]$W = 1080, [int]$H = 1350)
$dir = Split-Path -Parent $MyInvocation.MyCommand.Path
$html = Join-Path $dir "$Name.html"
$out = Join-Path $dir "out\$Name.png"
New-Item -ItemType Directory -Force (Join-Path $dir 'out') | Out-Null
$chrome = 'C:\Program Files\Google\Chrome\Application\chrome.exe'
$prof = Join-Path $env:TEMP 'lg-ad-render-web'
& $chrome --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --user-data-dir="$prof" --window-size="$W,$H" --virtual-time-budget=3000 --screenshot="$out" ("file:///" + ($html -replace '\\','/')) 2>$null | Out-Null
Write-Output $out

