import hashlib, urllib.parse, subprocess, time, os, sys
UA = 'FreshNestHub-media/1.0 (https://freshnesthub.com)'
A = '/home/claude/studio/assets/77/'
def url(n, kind, w=None):
    n = n.replace(' ', '_'); h = hashlib.md5(n.encode()).hexdigest(); q = urllib.parse.quote(n)
    if kind == 'orig': return f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}"
    if kind == 'thumb': return f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}" + ('.jpg' if n.lower().endswith(('.pdf', '.png')) and False else '')
    if kind == 'pdf': return f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/page1-{w}px-{q}.jpg"
    if kind == 'tr': return f"https://upload.wikimedia.org/wikipedia/commons/transcoded/{h[0]}/{h[:2]}/{q}/{q}.{w}"
JOBS = [("Pumpkin Seeds macro 1.jpg", "pumpkin.jpg", 'thumb', 3840), ("Black sesame seeds.jpg", "sesame.jpg", 'thumb', 1920),
        ("Germination of two little plants.webm", "germ.webm", 'tr', '1080p.vp9.webm'),
        ("Roasted Sunflower Seeds.jpg", "sunseed.jpg", 'thumb', 1920), ("Ground flax seeds in a glass jar illuminated by window light (51173270515).jpg", "flaxjar.jpg", 'thumb', 1920),
        ("Helianthus annuus fc04.ogg", "sunfield.webm", 'tr', '720p.vp9.webm'),
        ("India satellite image.png", "india.png", 'thumb', 1280), ("Comb for hair.jpg", "comb.jpg", 'thumb', 1920),
        ("Pills and medicines 01.jpg", "pills.jpg", 'thumb', 1920), ("Fenugreek seeds(মেথি).JPG", "methi2.jpg", 'thumb', 1280),
        ("Pepita de calabaza.jpg", "pumpkin2.jpg", 'thumb', 1920), ("Brown Flax Seeds.jpg", "flax.jpg", 'thumb', 1920),
        ("Fenugreek Seeds 01.jpg", "methi.jpg", 'thumb', 1920), ("Schematic representations of the anatomy of the hair follicle.png", "follicle.png", 'thumb', 1920),
        ("Man cutting his hair with scissors and comb, ca. 1915 - Arthur William Emmerton (15935109255).jpg", "old1915.jpg", 'thumb', 960),
        ("Prevention of falling hair, (IA preventionoffall00carl).pdf", "oldbook.jpg", 'pdf', 1280)]
time.sleep(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
for n, o, kind, w in JOBS:
    if os.path.exists(A + o) and os.path.getsize(A + o) > 30000: continue
    u = url(n, kind, w)
    for k in range(10):
        r = subprocess.run(['curl', '-sL', '-m', '900', '-A', UA, '-o', A + o, '-w', '%{http_code} %{size_download}', u], capture_output=True, text=True).stdout
        print(o, r, flush=True)
        if r.startswith('200'): break
        if r.startswith(('404', '400')):
            print('skip', o, flush=True); break
        time.sleep(60 + 30 * k)
    open(A + o + '.credit', 'w').write(n + '\n')
    time.sleep(20)
print('DONE', flush=True)
