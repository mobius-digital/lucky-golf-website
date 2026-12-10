# Renders every gw-*.html to out/ (plus out/guides/ with the safe zone drawn) and prints each ad's safe-zone result.
import glob, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
PROF = os.path.join(tempfile.gettempdir(), 'lg-gw-render')
os.makedirs(os.path.join(HERE, 'out', 'guides'), exist_ok=True)
only = sys.argv[1:]
bad = 0
for f in sorted(glob.glob(os.path.join(HERE, 'gw-*.html'))):
    name = os.path.splitext(os.path.basename(f))[0]
    if only and not any(o in name for o in only):
        continue
    h = 1920 if '-s' in name[2:5] else 1350
    url = 'file:///' + f.replace(os.sep, '/')
    base = [CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1', f'--user-data-dir={PROF}',
            f'--window-size=1080,{h}', '--virtual-time-budget=3000', '--allow-file-access-from-files']
    subprocess.run(base + [f'--screenshot={os.path.join(HERE, "out", name + ".png")}', url], capture_output=True)
    subprocess.run(base + [f'--screenshot={os.path.join(HERE, "out", "guides", name + ".png")}', url + '#guides'], capture_output=True)
    dom = subprocess.run(base + ['--dump-dom', url], capture_output=True, text=True, encoding='utf-8').stdout
    m = re.search(r'data-safe="([^"]*)"', dom)
    res = m.group(1) if m else 'NO RESULT'
    bad += res != 'OK'
    print(f'{name:18} {res}')
print('ALL SAFE' if not bad else f'{bad} FAILING')
