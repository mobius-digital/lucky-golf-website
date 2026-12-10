# Renders every fyf-*.html to out\ (stories at 1080x1920). Own Chrome profile (lg-fyf-render) so it never
# collides with render.ps1's lg-ad-render when both chats render at once.
$dir = Split-Path -Parent $MyInvocation.MyCommand.Path
$chrome = 'C:\Program Files\Google\Chrome\Application\chrome.exe'
$prof = Join-Path $env:TEMP 'lg-fyf-render'
New-Item -ItemType Directory -Force (Join-Path $dir 'out') | Out-Null
Get-ChildItem -Path $dir -Filter 'fyf-*.html' | ForEach-Object {
  $h = 1350; if ($_.BaseName -like '*-story') { $h = 1920 }
  $out = Join-Path $dir "out\$($_.BaseName).png"
  & $chrome --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --user-data-dir="$prof" --window-size="1080,$h" --virtual-time-budget=3000 --screenshot="$out" ("file:///" + ($_.FullName -replace '\\','/')) 2>$null | Out-Null
  Write-Output $out
}
