"""DP-align script tokens (Devanagari + Latin) to whisper words (mostly Devanagari), comparing romanized forms."""
import json, re, difflib, numpy as np
from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate
S = json.load(open('work/script_tokens.json'))
A = json.load(open('work/whisper.json'))
A.sort(key=lambda x: x[1])
ded = []
for w in A:                                   # drop duplicates from overlapping windows
    if ded and abs(w[1] - ded[-1][1]) < 0.12: continue
    ded.append(w)
A = ded


def rom(s):
    s = s.strip('.,।?!"…:;\'’‘“”-')
    if re.search(r'[\u0900-\u097F]', s): s = transliterate(s, sanscript.DEVANAGARI, sanscript.ITRANS)
    s = s.lower()
    s = re.sub(r'[^a-z0-9]', '', s)
    s = s.replace('aa', 'a').replace('ee', 'i').replace('oo', 'u').replace('w', 'v').replace('z', 'j').replace('ph', 'f').replace('sh', 's')
    return s


RS = [rom(x) for x in S]; RA = [rom(x[0]) for x in A]
n, m = len(S), len(A)
INF = 1e9; band = 90
D = np.full((n + 1, m + 1), INF); B = np.zeros((n + 1, m + 1), np.int8)
D[0, :] = np.arange(m + 1) * 0.6; D[:, 0] = np.arange(n + 1) * 0.6
for i in range(1, n + 1):
    c = int(i * m / n)
    for j in range(max(1, c - band), min(m, c + band) + 1):
        sim = difflib.SequenceMatcher(None, RS[i - 1], RA[j - 1]).ratio() if RS[i - 1] and RA[j - 1] else 0
        o = (D[i - 1, j - 1] + (1 - sim), D[i - 1, j] + 0.6, D[i, j - 1] + 0.6)
        k = int(np.argmin(o)); D[i, j] = o[k]; B[i, j] = k
i, j = n, m; match = {}
while i > 0 and j > 0:
    k = B[i, j]
    if k == 0:
        if difflib.SequenceMatcher(None, RS[i - 1], RA[j - 1]).ratio() > 0.34: match[i - 1] = A[j - 1]
        i -= 1; j -= 1
    elif k == 1: i -= 1
    else: j -= 1
out = [[w, match[x][1], match[x][2]] if x in match else [w, None, None] for x, w in enumerate(S)]
for x in range(len(out)):
    if out[x][1] is None:
        p = max([k for k in range(x) if out[k][1] is not None], default=None)
        q = min([k for k in range(x + 1, len(out)) if out[k][1] is not None], default=None)
        t0 = out[p][2] if p is not None else 0.0; t1 = out[q][1] if q is not None else t0 + 0.5
        gap = (q if q is not None else x + 1) - (p if p is not None else -1); pos = x - (p if p is not None else -1)
        st = t0 + (t1 - t0) * (pos - 1) / gap; out[x][1] = round(st, 3); out[x][2] = round(st + (t1 - t0) / gap * 0.9, 3)
for x in range(1, len(out)):                  # monotonic
    if out[x][1] < out[x - 1][1]: out[x][1] = out[x - 1][1] + 0.01
json.dump(out, open('work/align.json', 'w'), ensure_ascii=False)
print(n, m, len(match))
