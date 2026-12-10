import json,glob,re,os
for f in sorted(glob.glob('live/templates/product.club*.json')):
    t=open(f,encoding='utf-8-sig').read(); t=re.sub(r'/\*.*?\*/','',t,flags=re.S)
    d=json.loads(t)
    print(os.path.basename(f), [ (k+':'+d['sections'][k]['type'][8:]) + ('-OFF' if d['sections'][k].get('disabled') else '') for k in d['order']])
    for k in d['order']:
        s=d['sections'][k]
        if s['type']=='lg-club-tiles':
            print('   TILES', s['settings'].get('heading'), [ (b['settings'].get('title'), bool(b['settings'].get('vid') or b['settings'].get('image') or b['settings'].get('media_n'))) for b in s.get('blocks',{}).values()])
