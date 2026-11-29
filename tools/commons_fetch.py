"""Search Wikimedia Commons and download photos (thumb width 1280) with license + author. usage: commons.py outdir name "query" [n]"""
import sys, json, time, urllib.parse, urllib.request, os, re, html
UA = "NextBigNowVideo/1.0 (https://github.com/AshishSnow/nextbignow-videos; ashish@nextbignow.com)"
import subprocess
def get(url, raw=False):
    for k in range(8):
        try:
            p = subprocess.run(['curl', '-s', '-f', '--compressed', '-A', UA, '-H', 'Accept: image/avif,image/webp,image/jpeg,*/*' if raw else 'Accept: application/json', '--max-time', '40', url], capture_output=True)
            if p.returncode: raise Exception('curl rc %d' % p.returncode)
            d = p.stdout
            return d if raw else json.loads(d)
        except Exception as e:
            err = e; print('retry', url[:80], e, flush=True); time.sleep(45)
            if '403' in str(e): break
    raise err
out, name, q = sys.argv[1], sys.argv[2], sys.argv[3]; n = int(sys.argv[4]) if len(sys.argv) > 4 else 4
os.makedirs(out, exist_ok=True)
api = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(dict(action='query', generator='search', gsrsearch=q + ' filetype:bitmap', gsrnamespace=6, gsrlimit=25,
    prop='imageinfo', iiprop='url|size|extmetadata|mime', iiurlwidth=960, iiextmetadatafilter='LicenseShortName|Artist|ObjectName', format='json'))
pages = sorted(get(api).get('query', {}).get('pages', {}).values(), key=lambda p: p.get('index', 99))
got = 0; meta = []
for p in pages:
    ii = p['imageinfo'][0]
    if ii.get('mime') != 'image/jpeg' or ii['width'] < 1000: continue
    lic = ii['extmetadata'].get('LicenseShortName', {}).get('value', '')
    if not re.search(r'CC0|Public domain|PD|CC BY', lic, re.I) or 'NC' in lic or 'ND' in lic: continue
    art = re.sub('<[^>]+>', '', html.unescape(ii['extmetadata'].get('Artist', {}).get('value', '')))[:60].strip()
    fn = f'{out}/{name}_{got}.jpg'
    try: open(fn, 'wb').write(get(ii['thumburl'].replace('thumb.wikimedia.org', 'upload.wikimedia.org'), raw=True))
    except Exception as e: print('skip', e); continue
    meta.append(dict(file=fn, title=p['title'], license=lic, author=art, w=ii['width'], h=ii['height'])); got += 1; time.sleep(20)
    if got >= n: break
json.dump(meta, open(f'{out}/{name}.json', 'w'), indent=1)
for m in meta: print(m['file'], '|', m['title'][5:70], '|', m['license'], '|', m['author'][:30])
