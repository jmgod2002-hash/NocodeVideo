# Secours quand transcribe.py ne peut pas télécharger son modèle : mesure le temps de chaque mot sans internet.
# Une voix de synthèse (espeak-ng) lit le même script avec des temps connus, puis chaque groupe de mots est posé sur les vrais silences de la voix.
# Usage (depuis le dossier de la vidéo) : python scripts/caler-sans-internet.py final → Audio/words-final.json, puis align.py
import ctypes, json, re, subprocess, sys
import numpy as np
v = sys.argv[1]; SR = 22050
brut = open(f"script/script-{v}.txt", encoding="utf-8").read().split()
mots, fins = [], set()  # fins : mots suivis d'un signe isolé (« ? », « : »)
for w in brut:
    if re.search(r"\w", w): mots.append(w)
    elif mots and re.search(r"[?!:»]", w): fins.add(len(mots) - 1)
lib = ctypes.CDLL("libespeak-ng.so.1")
class Ev(ctypes.Structure):
    _fields_ = [("type", ctypes.c_int), ("uid", ctypes.c_uint), ("text_position", ctypes.c_int), ("length", ctypes.c_int), ("audio_position", ctypes.c_int), ("sample", ctypes.c_int), ("user", ctypes.c_void_p), ("id", ctypes.c_char * 8)]
sr = lib.espeak_Initialize(1, 500, None, 0); assert sr == SR, sr
pcm = []
CB = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.POINTER(ctypes.c_short), ctypes.c_int, ctypes.POINTER(Ev))
def cb(w, n, e):
    if w and n: pcm.append(np.ctypeslib.as_array(w, (n,)).copy())
    return 0
keep = CB(cb); lib.espeak_SetSynthCallback(keep); lib.espeak_SetVoiceByName(b"fr-fr"); lib.espeak_SetParameter(1, 175, 0)
def dire(txt):
    pcm.clear(); b = txt.encode(); lib.espeak_Synth(b, len(b) + 1, 0, 1, 0, 1, None, None); lib.espeak_Synchronize()
    x = np.concatenate(pcm).astype(np.float32) / 32768; on = np.where(np.abs(x) > .004)[0]; return x[on[0]:on[-1] + 1]
# phrase par phrase ; dans une phrase, la fin du mot k = durée du début de phrase lu jusqu'à k (mesurée, puis remise à l'échelle)
sons, bornes, pos = [], [], 0; i = 0
while i < len(mots):
    j = i
    while j < len(mots) - 1 and not (re.search(r"[.,!?…:»]$", mots[j]) or j in fins): j += 1
    g = mots[i:j + 1]; x = dire(" ".join(g)); cum = [len(dire(" ".join(g[:k + 1]))) for k in range(len(g))]
    f = len(x) / cum[-1]; a = 0
    for c in cum: b = max(a + 400, int(c * f)); bornes.append([pos + a, pos + b]); a = b
    sil = np.zeros(int(SR * (.28 if re.search(r"[.!?…]$", mots[j]) else .12)), np.float32)
    sons += [x, sil]; pos += len(x) + len(sil); i = j + 1
# les groupes de mots (bornes de ponctuation) sont posés sur les vrais silences de la voix, au mieux des durées
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"Audio/voix-{v}.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.float32); H = 110; n = len(x) // H
e = np.sqrt(np.convolve(np.array([np.mean(x[k * H:(k + 1) * H] ** 2) for k in range(n)]), np.ones(3) / 3, "same")); db = 20 * np.log10(e + 1e-6); on = db > np.percentile(db, 95) - 27
par = []; k = 0
while k < n:
    if on[k]:
        j = k
        while j < n and on[j]: j += 1
        par.append([k * H / SR, j * H / SR]); k = j
    else: k += 1
par = [p for p in par if p[1] - p[0] > .03]; seg = [par[0]]
for p in par[1:]:
    if p[0] - seg[-1][1] < .09: seg[-1][1] = p[1]
    else: seg.append(p)
G = []; cur = []  # groupes : [indices des mots, durée de synthèse, ponctuation forte ?]
for k, w in enumerate(mots):
    cur.append(k)
    if re.search(r"[.,!?…:»]$", w) or k in fins or k == len(mots) - 1: G.append([cur, sum(bornes[q][1] - bornes[q][0] for q in cur) / SR, bool(re.search(r"[.!?…]$", w))]); cur = []
ns, ng = len(seg), len(G); parle = np.cumsum([0] + [b - a for a, b in seg]); r = parle[-1] / sum(g[1] for g in G); cumg = np.cumsum([0] + [g[1] * r for g in G])
gap = [seg[k + 1][0] - seg[k][1] for k in range(ns - 1)]
cost = np.full((ns + 1, ng + 1), np.inf); cost[0, 0] = 0; prev = {}
for a in range(1, ns + 1):
    for b in range(1, ng + 1):
        for a0 in range(max(0, a - 7), a):
            for b0 in range(max(0, b - 4), b):
                if cost[a0, b0] == np.inf: continue
                q = np.log((parle[a] - parle[a0] + .08) / (cumg[b] - cumg[b0] + .08)) * np.sqrt(cumg[b] - cumg[b0] + .3)
                c = cost[a0, b0] + 6 * q * q + sum(4 * max(0, gap[k] - .1) + .05 for k in range(a0, a - 1)) + sum(1.2 if G[k][2] else .35 for k in range(b0, b - 1))
                if c < cost[a, b]: cost[a, b] = c; prev[a, b] = (a0, b0)
out = [None] * len(mots); a, b = ns, ng; journal = []
while a:
    a0, b0 = prev[a, b]; idx = [k for g in G[b0:b] for k in g[0]]; d = np.array([bornes[k][1] - bornes[k][0] for k in idx], float); c = np.concatenate([[0], np.cumsum(d) / d.sum()]) * (parle[a] - parle[a0]) + parle[a0]
    def reel(p, fin):
        for k in range(a0, a):
            if p < parle[k + 1] - (0 if fin else .06) or k == a - 1: return seg[k][0] + p - parle[k]
    for q, k in enumerate(idx): out[k] = {"text": mots[k], "start": round(float(reel(c[q], 0)), 3), "end": round(float(reel(c[q + 1], 1)), 3)}
    journal.append(f"{seg[a0][0]:6.2f}-{seg[a-1][1]:6.2f}  x{(parle[a]-parle[a0])/(cumg[b]-cumg[b0]):.2f}  " + " ".join(mots[k] for k in idx)); a, b = a0, b0
json.dump(out, open(f"Audio/words-{v}.json", "w", encoding="utf-8"), ensure_ascii=False)
print("\n".join(journal[::-1])); print(len(out), "mots, coût", round(float(cost[ns, ng]), 1))
