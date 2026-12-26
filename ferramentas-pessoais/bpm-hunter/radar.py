# -*- coding: utf-8 -*-
"""📡 Radar do BPM Hunter (v3.25)

O algoritmo próprio:
  1. Aprende o seu gosto pela sua biblioteca (gênero, BPM, energia, artistas e o
     "timbre" de cada música — grave, brilho, voz, ritmo — medido com o librosa).
  2. 🆕 Novidades: olha o "My Beatport" (o que saiu de quem você segue no Beatport).
  3. ✨ Pode gostar: pega os artistas que você mais tem → acha as gravadoras onde
     eles lançam → acha os OUTROS artistas dessas gravadoras que você ainda não tem.
  4. 🎵 Shazam: o que você shazamou (app do Shazam no Mac ou a playlist
     "My Shazam Tracks" do Spotify) entra como gosto forte.
  5. Escuta a prévia de 2 min de cada música e dá uma nota 0–100 "combina com você".
  6. Aprende com o 👍/👎 (calibragem).
  7. Avisa no celular (app gratuito ntfy) quando sai coisa com a sua cara.

O que usa o navegador (Beatport) roda dentro do trabalho do BPM Hunter
(`rodar(trab)`); o resto (ouvir prévias, medir o timbre) roda num fio próprio.
"""
import glob, hashlib, json, math, os, random, re, shutil, sqlite3, tempfile, threading, time, unicodedata
import urllib.parse, urllib.request
from pathlib import Path

CASA = Path.home() / ".bpm-hunter"
ARQ = CASA / "radar.json"
PREV = CASA / "radar-prev"
DIAG = CASA / "diagnostico"
TR = threading.Lock()
BP = "https://www.beatport.com"

R = {"itens": {}, "grafo": {"art": {}, "lab": {}}, "seg": {"art": {}, "lab": {}},
     "fb": {"art": {}, "lab": {}, "gen": {}}, "shz": {}, "sc": {}, "yt": {}, "ult": 0, "prox": 0,
     "cfg": {"on": True, "horas": 4, "notMin": 70},
     "notif": {"topico": "", "on": False, "enviadas": []},
     "beatport": "", "rodando": "", "passo": "", "erro": ""}
ST = {"an": "", "an_feito": 0, "an_total": 0}
_LOG = [print]
_SETS = [None]          # módulo sets (biblioteca)
_PAINEL = [None]        # função que devolve o endereço do painel (pro aviso no celular)
_PL = [None]            # função que devolve as playlists do Spotify (pra achar a "My Shazam Tracks")
_PERFIL = {"ts": 0}
BLOQ = [lambda *a: False]    # v3.25: 📶 modo economia (o bpm_hunter troca)


def log(*a):
    try:
        _LOG[0](*a)
    except Exception:
        print(*a)


def norm(s):
    s = unicodedata.normalize("NFKD", str(s or "")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def separa_artistas(s):
    s = re.sub(r"\s+(feat\.?|ft\.?|featuring|vs\.?|x|&|and|e)\s+", ",", str(s or ""), flags=re.I)
    return [x.strip() for x in re.split(r"[,;/]", s) if x.strip()]


# ---------------------------------------------------------------- guardar
def carregar():
    try:
        d = json.loads(ARQ.read_text(encoding="utf-8"))
        for k, v in d.items():
            if isinstance(R.get(k), dict) and isinstance(v, dict):
                R[k].update(v)
            else:
                R[k] = v
    except Exception:
        pass
    if not R["notif"].get("topico"):
        R["notif"]["topico"] = "bpmhunter-" + hashlib.sha1(os.urandom(16)).hexdigest()[:12]
        gravar()


def gravar():
    try:
        CASA.mkdir(parents=True, exist_ok=True)
        with TR:
            txt = json.dumps({k: R[k] for k in ("itens", "grafo", "seg", "fb", "shz", "sc", "yt", "ult", "prox", "cfg", "notif", "beatport")},
                             ensure_ascii=False)
        tmp = ARQ.with_suffix(".tmp")
        tmp.write_text(txt, encoding="utf-8")
        os.replace(tmp, ARQ)
    except Exception as e:
        log("⚠ Radar: não consegui gravar (%s)" % e)


def init(logf, sets_mod, painel_url=None, playlists=None):
    _LOG[0] = logf
    _SETS[0] = sets_mod
    _PAINEL[0] = painel_url
    _PL[0] = playlists
    carregar()
    for k in ("bp", "sc", "yt"):          # v3.35: fechou no meio do login = volta o botão Entrar
        if _login_st(k) == "entrando":
            _login_st(k, "sair")
    PREV.mkdir(parents=True, exist_ok=True)
    threading.Thread(target=_laco_ouvir, daemon=True).start()


# ---------------------------------------------------------------- o seu gosto (pela biblioteca)
def _db():
    S = _SETS[0]
    if S is None:
        return {}
    with S.TR:
        return {k: dict(v) for k, v in S.DB.items()}


def perfil(forcar=False):
    """Retrato do seu gosto: gêneros, BPM, energia, artistas e a média do timbre."""
    if not forcar and time.time() - _PERFIL["ts"] < 120:
        return _PERFIL
    db = _db()
    gens, arts, bpms, ens, tims = {}, {}, [], [], []
    S = _SETS[0]
    for f in db.values():
        g = (S.gen_de(f) if S else f.get("genTag")) or ""
        for gg in re.split(r"[/,;]", g):
            gg = norm(gg)
            if gg:
                gens[gg] = gens.get(gg, 0) + 1
        for a in separa_artistas(f.get("a")):
            na = norm(a)
            if na:
                arts[na] = arts.get(na, 0) + 1
        if isinstance(f.get("bpm"), (int, float)) and f["bpm"]:
            bpms.append(float(f["bpm"]))
        if isinstance(f.get("enB"), (int, float)):
            ens.append(float(f["enB"]))
        if isinstance(f.get("tim"), list):
            tims.append(f["tim"])
    bpms.sort()
    p = {"ts": time.time(), "n": len(db), "gens": gens, "arts": arts, "nomes": {},
         "bmin": bpms[int(len(bpms) * 0.1)] if bpms else 118, "bmax": bpms[int(len(bpms) * 0.9) - 1] if len(bpms) > 2 else 130,
         "tims": tims}
    for f in db.values():
        for a in separa_artistas(f.get("a")):
            p["nomes"].setdefault(norm(a), a)
    # média e desvio de cada medida do timbre (pra comparar de igual pra igual)
    if tims:
        d = len(tims[0])
        med = [sum(t[i] for t in tims) / len(tims) for i in range(d)]
        dp = [math.sqrt(sum((t[i] - med[i]) ** 2 for t in tims) / len(tims)) or 1.0 for i in range(d)]
        p["med"], p["dp"] = med, dp
        p["timsZ"] = [[(t[i] - med[i]) / dp[i] for i in range(d)] for t in tims]
    tot = sum(gens.values()) or 1
    p["topGen"] = sorted(((g, n * 100.0 / tot) for g, n in gens.items()), key=lambda x: -x[1])[:5]
    p["topArt"] = sorted(arts.items(), key=lambda x: -x[1])[:40]
    _PERFIL.clear()
    _PERFIL.update(p)
    return _PERFIL


def gosto_resumo():
    p = perfil()
    labs = {}
    with TR:
        for a, n in p.get("topArt", [])[:25]:
            g = R["grafo"]["art"].get(a) or {}
            for l, x in (g.get("labs") or {}).items():
                labs[l] = labs.get(l, 0) + x.get("n", 1) * n
    return {"n": p.get("n", 0), "gens": [[g.title(), round(v)] for g, v in p.get("topGen", [])],
            "bmin": round(p.get("bmin") or 0), "bmax": round(p.get("bmax") or 0),
            "arts": [p["nomes"].get(a, a) for a, _ in p.get("topArt", [])[:8]],
            "labs": [R["grafo"]["lab"].get(l, {}).get("nome") or l for l, _ in sorted(labs.items(), key=lambda x: -x[1])[:6]],
            "timbre": len(p.get("tims") or []), "semTimbre": p.get("n", 0) - len(p.get("tims") or [])}


# ---------------------------------------------------------------- timbre (a "digital" do som)
def timbre(path, inicio=None, seg=30):
    """20 números que descrevem o som: 13 do timbre (MFCC), brilho, largura, agudos,
    "chiado", volume, quanto é grave e quanto tem batida."""
    import numpy as np
    import librosa
    off = inicio if inicio is not None else 0.0
    y, sr = librosa.load(path, sr=22050, mono=True, offset=off, duration=seg)
    if len(y) < sr * 8:
        y, sr = librosa.load(path, sr=22050, mono=True, duration=seg)
    if len(y) < sr * 4:
        raise ValueError("áudio curto demais")
    mf = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13).mean(axis=1)
    S = np.abs(librosa.stft(y, n_fft=2048, hop_length=512))
    fr = librosa.fft_frequencies(sr=sr, n_fft=2048)
    cen = float(librosa.feature.spectral_centroid(S=S, sr=sr).mean())
    bw = float(librosa.feature.spectral_bandwidth(S=S, sr=sr).mean())
    ro = float(librosa.feature.spectral_rolloff(S=S, sr=sr).mean())
    zcr = float(librosa.feature.zero_crossing_rate(y).mean())
    rms = float(20 * math.log10(float(np.sqrt(np.mean(y ** 2))) + 1e-9))
    tot = float(S.sum()) + 1e-9
    grave = float(S[(fr >= 30) & (fr <= 150)].sum()) / tot
    ons = float(librosa.onset.onset_strength(y=y, sr=sr).mean())
    return [round(float(x), 4) for x in list(mf)] + [round(cen / 1000, 4), round(bw / 1000, 4), round(ro / 1000, 4),
                                                       round(zcr * 10, 4), round(rms / 10, 4), round(grave * 10, 4), round(ons, 4)]


def _analise_prev(path):
    """BPM, tom e timbre de uma prévia (os 2 min que o Beatport dá)."""
    S = _SETS[0]
    bpm = tom = None
    try:
        if S is not None:
            bpm, tom, _ = S.analisar_faixa(path, 120)
    except Exception:
        pass
    return bpm, tom, timbre(path, 20, 40)


def _laco_ouvir():
    """Fica rodando: mede o timbre das suas músicas (1x) e ouve as prévias novas do Radar."""
    time.sleep(40)
    while True:
        try:
            S = _SETS[0]
            if S is not None and S._librosa():
                _medir_biblioteca(S)
                if not BLOQ[0]():
                    _ouvir_previas()
        except Exception as e:
            log("⚠ Radar (ouvir): %s" % e)
        time.sleep(30)


def _medir_biblioteca(S):
    with S.TR:
        falta = [(k, f["p"], f.get("dur") or 0) for k, f in S.DB.items() if "tim" not in f and not f.get("timErr") and "bpm" in f]
    if not falta:
        return
    ST["an_total"], ST["an_feito"] = len(falta), 0
    log("📡 Radar: aprendendo o som das suas %d músicas (só na 1ª vez, ~1 s cada)…" % len(falta))
    for n, (k, p, d) in enumerate(falta):
        ST["an"] = "Aprendendo o som da sua biblioteca: %d de %d" % (n + 1, len(falta))
        S.vivo("som", n, len(falta), os.path.basename(p), pronta={"n": os.path.splitext(os.path.basename(p))[0], "t": []} if n % 3 == 0 else None)
        try:
            v = timbre(p, max(0.0, d * 0.4 - 5) if d else None)
            with S.TR:
                if k in S.DB:
                    S.DB[k]["tim"] = v
        except Exception as e:
            with S.TR:
                if k in S.DB:
                    S.DB[k]["timErr"] = str(e)[:80]
        ST["an_feito"] = n + 1
        if n % 25 == 24:
            S.gravar()
    S.gravar()
    ST["an"] = ""
    S.vivo_fim("som")
    perfil(True)
    reavaliar()
    log("✔ Radar: aprendi o som das suas músicas.")


def _baixar_prev(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Macintosh) BPMHunter", "Referer": BP + "/"})
    with urllib.request.urlopen(req, timeout=40) as r, open(dest, "wb") as f:
        shutil.copyfileobj(r, f)


def _ouvir_previas():
    with TR:
        falta = [(k, x.get("prev")) for k, x in R["itens"].items()
                 if x.get("prev") and "tim" not in x and not x.get("prevErr") and x.get("st") != "nao"]
    if not falta:
        return
    falta.sort(key=lambda kv: -(R["itens"][kv[0]].get("ts") or 0))
    ST["an_total"], ST["an_feito"] = len(falta), 0
    for n, (k, url) in enumerate(falta[:60]):
        ST["an"] = "Ouvindo as prévias do Beatport: %d de %d" % (n + 1, min(60, len(falta)))
        dest = PREV / (hashlib.sha1(url.encode()).hexdigest()[:16] + ".mp3")
        try:
            if not dest.exists():
                _baixar_prev(url, dest)
            bpm, tom, tim = _analise_prev(str(dest))
            with TR:
                x = R["itens"].get(k)
                if x is not None:
                    x["tim"] = tim
                    if not x.get("bpm") and bpm:
                        x["bpm"] = bpm
                    if not x.get("tom") and tom:
                        x["tom"] = tom
        except Exception as e:
            with TR:
                if k in R["itens"]:
                    R["itens"][k]["prevErr"] = str(e)[:80]
        finally:
            try:
                if dest.exists():
                    dest.unlink()      # a prévia é só pra ouvir; não guarda
            except Exception:
                pass
        ST["an_feito"] = n + 1
    ST["an"] = ""
    reavaliar()
    gravar()
    avisar_novas()


# ---------------------------------------------------------------- a nota "combina com você"
def _cos(a, b):
    sa = math.sqrt(sum(x * x for x in a)) or 1.0
    sb = math.sqrt(sum(x * x for x in b)) or 1.0
    return sum(x * y for x, y in zip(a, b)) / (sa * sb)


def _z(t, p):
    return [(t[i] - p["med"][i]) / p["dp"][i] for i in range(min(len(t), len(p["med"])))]


def _parecidas(tz, p, k=8):
    sims = sorted((_cos(tz, b) for b in p.get("timsZ") or []), reverse=True)[:k]
    return sum(sims) / len(sims) if sims else None


def avaliar(x, p=None):
    """Nota de 0 a 100 + os motivos em português."""
    p = p or perfil()
    pts, mot = 0.0, []
    arts = [norm(a) for a in (x.get("artistas") or [])] + [norm(a) for a in (x.get("remix") or [])]
    nomes = x.get("artistas") or []
    # artistas: tem na biblioteca / segue no Beatport / shazamou
    tem = [(a, p["arts"].get(a, 0)) for a in arts if p["arts"].get(a)]
    if tem:
        a, n = max(tem, key=lambda t: t[1])
        pts += min(24, 10 + n)
        mot.append("🎤 você tem %d música%s de %s" % (n, "s" if n > 1 else "", p["nomes"].get(a, a)))
    seg = [a for a in arts if a in R["seg"]["art"]]
    if seg:
        pts += 16
        mot.append("⭐ você segue %s" % (R["seg"]["art"][seg[0]].get("nome") or seg[0]))
    sh = [a for a in arts if a in R["shz"].get("arts", {})]
    if sh:
        pts += 12
        mot.append("🎵 você shazamou %s" % R["shz"]["arts"][sh[0]])
    for chave, nomeS in (("sc", "SoundCloud"), ("yt", "YouTube")):     # v3.27
        ok = [a for a in arts if a in (R.get(chave) or {}).get("arts", {})]
        if ok:
            pts += 10
            mot.append("❤️ você curte %s no %s" % (R[chave]["arts"][ok[0]], nomeS))
            break
    lab = norm(x.get("gravadora"))
    if lab:
        if lab in R["seg"]["lab"]:
            pts += 12
            mot.append("🏷 gravadora que você segue")
        g = R["grafo"]["lab"].get(lab)
        if g and g.get("seeds"):
            sd = g["seeds"]
            pts += min(14, 4 + 2 * len(sd))
            if not tem:
                mot.append("🏷 mesma gravadora de %s" % ", ".join(p["nomes"].get(s, s) for s in sd[:2]))
    # gênero e BPM
    gn = norm(x.get("genero"))
    if gn and p["gens"]:
        tot = sum(p["gens"].values()) or 1
        share = max((v for g, v in p["gens"].items() if g and (g in gn or gn in g)), default=0) / tot
        pts += min(14, share * 40)
        if share >= 0.15:
            mot.append("💿 %s é %d%% da sua biblioteca" % (x.get("genero"), round(share * 100)))
    b = x.get("bpm")
    if isinstance(b, (int, float)) and b:
        if p["bmin"] - 1 <= b <= p["bmax"] + 1:
            pts += 8
        elif abs(b - (p["bmin"] + p["bmax"]) / 2) > 15:
            pts -= 6
    # o som (prévia × suas músicas)
    if isinstance(x.get("tim"), list) and p.get("med"):
        s = _parecidas(_z(x["tim"], p), p)
        if s is not None:
            q = max(0.0, min(1.0, (s - 0.25) / 0.55))
            pts += q * 28
            if q >= 0.6:
                mot.append("🔊 o som parece com as suas músicas")
            elif q < 0.25:
                mot.append("🔊 o som é bem diferente do seu normal")
    # o que você já disse (👍/👎)
    fb = R["fb"]
    for a in arts:
        v = fb["art"].get(a, 0)
        if v:
            pts += max(-20, min(15, v * 7))
    if lab and fb["lab"].get(lab):
        pts += max(-12, min(10, fb["lab"][lab] * 4))
    if gn and fb["gen"].get(gn):
        pts += max(-10, min(8, fb["gen"][gn] * 2))
    if isinstance(x.get("tim"), list) and p.get("med"):
        tz = _z(x["tim"], p)
        perto = None
        with TR:
            for y in R["itens"].values():
                if y is x or y.get("st") not in ("curti", "nao") or not isinstance(y.get("tim"), list):
                    continue
                c = _cos(tz, _z(y["tim"], p))
                if perto is None or c > perto[0]:
                    perto = (c, y["st"], y)
        if perto and perto[0] > 0.8:
            if perto[1] == "curti":
                pts += 10
                mot.append("👍 parece com “%s”, que você curtiu" % perto[2].get("titulo"))
            else:
                pts -= 14
                mot.append("👎 parece com “%s”, que você não curtiu" % perto[2].get("titulo"))
    if not mot:
        mot.append("✨ artista novo pra você")
    return max(0, min(100, int(round(pts)))), mot[:3]


def reavaliar():
    p = perfil()
    with TR:
        itens = list(R["itens"].values())
    for x in itens:
        try:
            x["nota"], x["mot"] = avaliar(x, p)
        except Exception:
            pass


# ---------------------------------------------------------------- Beatport (no navegador do BPM Hunter)
def _bp_url_info(u):
    m = re.search(r"/(artist|label|track|release)/([^/]+)/(\d+)", u or "")
    return (m.group(1), m.group(2), m.group(3)) if m else (None, None, None)


def _img(o):
    for k in ("image", "release_image", "track_image"):
        v = o.get(k)
        if isinstance(v, dict) and (v.get("uri") or v.get("dynamic_uri")):
            u = v.get("uri") or v.get("dynamic_uri").replace("{w}x{h}", "250x250")
            return u
    for k in ("track_image_uri", "release_image_uri", "image_uri"):
        if isinstance(o.get(k), str):
            return o[k]
    rel = o.get("release")
    if isinstance(rel, dict):
        return _img(rel)
    return ""


def bp_faixas(dado):
    """Acha as músicas no JSON do Beatport (página ou respostas da API). Procura pela forma."""
    out = []
    def nm(a):
        return (a.get("name") or a.get("artist_name") or "") if isinstance(a, dict) else str(a or "")
    def anda(o, d=0):
        if d > 16:
            return
        if isinstance(o, list):
            for v in o:
                anda(v, d + 1)
            return
        if not isinstance(o, dict):
            return
        nome = o.get("track_name") or (o.get("name") if ("mix_name" in o or "bpm" in o or "sample_url" in o) else None)
        arts = o.get("artists")
        if nome and isinstance(arts, list) and arts:
            g = o.get("genre") or o.get("genres") or ""
            if isinstance(g, list):
                g = nm(g[0]) if g else ""
            elif isinstance(g, dict):
                g = g.get("name") or g.get("genre_name") or ""
            k = o.get("key") or o.get("key_name") or ""
            if isinstance(k, dict):
                cl = "%s%s" % (k.get("camelot_number") or "", (k.get("camelot_letter") or "").upper())
                k = cl if len(cl) >= 2 else (k.get("name") or "")
            rel = o.get("release") if isinstance(o.get("release"), dict) else {}
            lb = o.get("label") or rel.get("label") or o.get("label_name") or ""
            lbid, lbslug = "", ""
            if isinstance(lb, dict):
                lbid, lbslug = str(lb.get("id") or lb.get("label_id") or ""), lb.get("slug") or ""
                lb = lb.get("name") or lb.get("label_name") or ""
            tid = str(o.get("id") or o.get("track_id") or "")
            out.append({
                "bid": tid, "titulo": str(nome), "mix": str(o.get("mix_name") or o.get("mix") or ""),
                "artistas": [nm(a) for a in arts if nm(a)][:4],
                "artIds": [[nm(a), str(a.get("id") or a.get("artist_id") or ""), a.get("slug") or ""] for a in arts if isinstance(a, dict)][:4],
                "remix": [nm(a) for a in (o.get("remixers") or []) if nm(a)][:3],
                "bpm": o.get("bpm") or None, "tom": str(k or ""), "genero": str(g or ""),
                "data": str(o.get("new_release_date") or o.get("publish_date") or o.get("release_date") or rel.get("new_release_date") or rel.get("release_date") or "")[:10],
                "gravadora": str(lb or ""), "labId": lbid, "labSlug": lbslug,
                "img": _img(o), "prev": o.get("sample_url") or o.get("preview_url") or "",
                "url": ("%s/track/%s/%s" % (BP, o.get("slug"), tid)) if o.get("slug") and tid else ""})
            return
        for v in o.values():
            anda(v, d + 1)
    anda(dado)
    vis, res = set(), []
    for x in out:
        k = x["bid"] or (norm(x["titulo"]), norm(x["mix"]), tuple(norm(a) for a in x["artistas"]))
        if k not in vis:
            vis.add(k)
            res.append(x)
    return res


class Barrado(BaseException):
    """v3.41: o Beatport pediu "verificação de segurança". Para na hora: não fica tentando de novo."""


class Pagina:
    """Uma aba escondida pro Beatport, que guarda também as respostas da API dele."""
    def __init__(self, ctx):
        self.ctx = ctx
        self.pg = None
        self.resp = []

    def _ok(self):
        if self.pg is None or self.pg.is_closed():
            self.pg = NOVA[0](self.ctx)
            self.pg.on("response", self._guarda)
        return self.pg

    def _guarda(self, r):
        try:
            u = r.url
            if ("api.beatport.com" in u or "/api/" in u or "_next/data" in u) and "json" in (r.headers.get("content-type") or ""):
                self.resp.append(r)          # lê depois (não dá pra ler dentro do aviso)
                if len(self.resp) > 30:
                    self.resp.pop(0)
        except Exception:
            pass

    def abrir(self, url, espera=3.5):
        if TIQUE[0]:
            TIQUE[0]()
        pg = self._ok()
        self.resp = []
        pg.goto(url, wait_until="domcontentloaded", timeout=40000)
        time.sleep(espera + random.random() * 1.5)
        try:
            tt = pg.title() or ""
        except Exception:
            tt = ""
        if "beatport.com" in url and re.search(r"um momento|just a moment|attention required", tt, re.I):
            raise Barrado("O Beatport pediu verificação de segurança e não deixou olhar agora. Tento de novo mais tarde.")
        try:
            pg.evaluate("window.scrollTo(0, document.body.scrollHeight/2)")
            time.sleep(1.2)
        except Exception:
            pass
        return pg

    def dados(self):
        pg = self._ok()
        d = []
        try:
            t = pg.evaluate("(document.getElementById('__NEXT_DATA__')||{}).textContent||''")
            if t:
                d.append(json.loads(t))
        except Exception:
            pass
        for r in list(self.resp):
            try:
                d.append(r.json())
            except Exception:
                pass
        return d

    def links(self, tipo):
        try:
            return self._ok().evaluate("""(t) => { const o=[], v=new Set();
              for (const a of document.querySelectorAll('a[href*="/'+t+'/"]')) {
                const h=a.getAttribute('href')||''; const m=h.match(new RegExp('/'+t+'/([^/?#]+)/(\\\\d+)')); if(!m||v.has(m[2])) continue;
                const n=(a.textContent||'').trim(); if(!n) continue; v.add(m[2]); o.push([n,m[2],m[1]]);
              } return o; }""", tipo)
        except Exception:
            return []

    def logado(self):
        try:
            u = self._ok().url or ""
            if "/account/login" in u or "account.beatport.com" in u or "/login" in u:
                return False
            return True
        except Exception:
            return False

    def salvar_diag(self, nome):
        try:
            DIAG.mkdir(parents=True, exist_ok=True)
            (DIAG / ("radar-%s.html" % nome)).write_text(self._ok().content(), encoding="utf-8")
        except Exception:
            pass


def _novo_item(f, origem, via):
    k = f.get("bid") or hashlib.sha1(("%s|%s" % (norm(f["titulo"]), norm(",".join(f["artistas"])))).encode()).hexdigest()[:14]
    with TR:
        x = R["itens"].get(k)
        if x:
            # já existe: só junta o caminho/origem e o que faltava
            for kk in ("img", "prev", "url", "gravadora", "genero", "bpm", "tom", "data", "labId", "labSlug"):
                if not x.get(kk) and f.get(kk):
                    x[kk] = f[kk]
            if origem == "novidade" and x.get("origem") != "novidade":
                x["origem"] = "novidade"
            if via and via not in (x.get("via") or []):
                x.setdefault("via", []).append(via)
            return x, False
        x = dict(f)
        x.update(id=k, origem=origem, via=[via] if via else [], ts=time.time(), st="")
        R["itens"][k] = x
        return x, True


_IDX = {"ts": 0, "l": []}


def _ja_tenho(f, p=None):
    """Já tenho essa música na biblioteca? (mesmo título e algum artista igual)"""
    t = norm(re.sub(r"\(.*?\)", "", f.get("titulo") or ""))
    if not t:
        return False
    if time.time() - _IDX["ts"] > 300:
        _IDX["l"] = [(norm(g.get("t")), norm(g.get("a"))) for g in _db().values()]
        _IDX["ts"] = time.time()
    arts = [norm(a) for a in f.get("artistas") or [] if norm(a)]
    for gt, ga in _IDX["l"]:
        if t in gt and any(a in ga for a in arts):
            return True
    return False


def rodar(trab, parar=None, motivo="automático"):
    """Uma rodada do Radar (no navegador do BPM Hunter). ~2 a 5 min."""
    parar = parar or threading.Event()
    if getattr(trab, "ctx", None) is None:      # modo demonstração (sem navegador)
        R["prox"] = time.time() + 3600
        return
    if not R["cfg"].get("on", True) and motivo == "automático":
        return
    P = Pagina(trab.ctx)
    p = perfil(True)
    R["rodando"], R["erro"] = "Começando…", ""
    novos = {"novidade": 0, "grav": 0, "art": 0}
    try:
        _shazam()
        try:
            _sites(P)                 # v3.27: SoundCloud e YouTube (curtidas = gosto)
        except Exception:
            pass
        # 1) My Beatport = novidades de quem você segue
        R["rodando"] = "Olhando o My Beatport (o que saiu de quem você segue)…"
        P.abrir(BP + "/my-beatport")
        if not P.logado():
            R["beatport"] = "entrando" if "bp" in LOGIN_AB else "sair"
            log("📡 Radar: entre no Beatport 1x (clique em “Entrar no Beatport” no Radar). O navegador lembra depois.")
        else:
            R["beatport"] = "ok"
            fx = []
            for d in P.dados():
                fx += bp_faixas(d)
            if not fx:
                P.salvar_diag("my-beatport")
            for f in fx:
                if _ja_tenho(f, p):
                    continue
                x, nv = _novo_item(f, "novidade", "My Beatport")
                if nv:
                    novos["novidade"] += 1
                for a in f.get("artIds") or []:
                    R["seg"]["art"].setdefault(norm(a[0]), {"nome": a[0], "id": a[1], "slug": a[2], "de": "My Beatport"})
            # quem você segue (páginas da sua conta; se não existirem, tudo bem)
            for u, tp in (("/my-beatport/artists", "artist"), ("/my-beatport/labels", "label"),
                          ("/library/following/artists", "artist"), ("/library/following/labels", "label")):
                if parar.is_set():
                    break
                try:
                    P.abrir(BP + u, 2.5)
                    if "/my-beatport" not in (P.pg.url or "") and "/library" not in (P.pg.url or ""):
                        continue
                    for n, i, s in P.links(tp):
                        dst = R["seg"]["art" if tp == "artist" else "lab"]
                        dst.setdefault(norm(n), {"nome": n, "id": i, "slug": s, "de": "Beatport"})
                except Exception:
                    pass
        # 2) caminho das gravadoras: artistas que você mais tem → gravadoras → outros artistas
        semente = [a for a, _ in p.get("topArt", [])[:30]]
        semente += [a for a in R["shz"].get("arts", {}) if a not in semente][:10]
        semente += [a for a, v in R["fb"]["art"].items() if v > 0 and a not in semente][:10]
        agora = time.time()
        fazer = [a for a in semente if agora - (R["grafo"]["art"].get(a) or {}).get("ts", 0) > 14 * 86400][:6]
        for a in fazer:
            if parar.is_set():
                break
            nome = p["nomes"].get(a) or R["shz"].get("arts", {}).get(a) or a
            R["rodando"] = "Vendo em quais gravadoras %s lança…" % nome
            g = R["grafo"]["art"].setdefault(a, {"nome": nome, "labs": {}})
            g["ts"] = agora
            try:
                if not g.get("id"):
                    P.abrir(BP + "/search/artists?q=" + urllib.parse.quote(nome))
                    acha = [l for l in P.links("artist") if norm(l[0]) == a] or P.links("artist")[:1]
                    if not acha:
                        continue
                    g["id"], g["slug"] = acha[0][1], acha[0][2]
                P.abrir("%s/artist/%s/%s/tracks" % (BP, g["slug"], g["id"]))
                fx = []
                for d in P.dados():
                    fx += bp_faixas(d)
                for f in fx:
                    lb = norm(f.get("gravadora"))
                    if lb:
                        e = g["labs"].setdefault(lb, {"n": 0})
                        e["n"] += 1
                        gl = R["grafo"]["lab"].setdefault(lb, {"nome": f["gravadora"], "seeds": []})
                        if f.get("labId"):
                            gl["id"], gl["slug"] = f["labId"], f.get("labSlug") or gl.get("slug")
                        if a not in gl["seeds"]:
                            gl["seeds"].append(a)
                    # música recente do artista que você ainda não tem
                    if f.get("data") and f["data"] >= time.strftime("%Y-%m-%d", time.localtime(agora - 90 * 86400)) and not _ja_tenho(f, p):
                        x, nv = _novo_item(f, "art", "%s (você tem %d)" % (nome, p["arts"].get(a, 0)))
                        if nv:
                            novos["art"] += 1
                # gravadoras pelos links (se o JSON não trouxe)
                for n, i, s in P.links("label"):
                    lb = norm(n)
                    gl = R["grafo"]["lab"].setdefault(lb, {"nome": n, "seeds": []})
                    gl.setdefault("id", i)
                    gl.setdefault("slug", s)
                    if a not in gl["seeds"]:
                        gl["seeds"].append(a)
                    g["labs"].setdefault(lb, {"n": 1})
            except Exception as e:
                log("   📡 %s: %s" % (nome, str(e)[:80]))
        # seguidas à mão: acha o endereço no Beatport
        for tipo, tp in (("art", "artist"), ("lab", "label")):
            for k, s in [kv for kv in R["seg"][tipo].items() if not kv[1].get("id")][:4]:
                if parar.is_set():
                    break
                g = R["grafo"]["art"].get(k) if tipo == "art" else None
                if g and g.get("id"):
                    s["id"], s["slug"] = g["id"], g.get("slug")
                    continue
                try:
                    P.abrir(BP + "/search/%ss?q=%s" % (tp, urllib.parse.quote(s["nome"])), 2.5)
                    acha = [l for l in P.links(tp) if norm(l[0]) == k] or P.links(tp)[:1]
                    if acha:
                        s["id"], s["slug"] = acha[0][1], acha[0][2]
                        if tipo == "lab":
                            gl = R["grafo"]["lab"].setdefault(k, {"nome": s["nome"], "seeds": []})
                            gl["id"], gl["slug"] = s["id"], s["slug"]
                except Exception:
                    pass
        # 3) as gravadoras mais ligadas a você → o que saiu lá de quem você não tem
        rank = sorted(((l, len(g.get("seeds") or []) + (5 if l in R["seg"]["lab"] else 0)) for l, g in R["grafo"]["lab"].items() if g.get("id")),
                      key=lambda x: -x[1])
        for l, _ in [r for r in rank if agora - (R["grafo"]["lab"][r[0]].get("ts") or 0) > 5 * 86400][:6]:
            if parar.is_set():
                break
            gl = R["grafo"]["lab"][l]
            gl["ts"] = agora
            R["rodando"] = "Ouvindo o que saiu na %s…" % gl["nome"]
            try:
                P.abrir("%s/label/%s/%s/tracks" % (BP, gl.get("slug") or "x", gl["id"]))
                fx = []
                for d in P.dados():
                    fx += bp_faixas(d)
                sd = gl.get("seeds") or []
                via = "%s → %s" % (", ".join(p["nomes"].get(s, s) for s in sd[:2]) or "você segue", gl["nome"])
                for f in fx[:40]:
                    if any(p["arts"].get(norm(a)) for a in f["artistas"]):
                        continue             # artista que você já tem: aqui é pra conhecer gente nova
                    if _ja_tenho(f, p):
                        continue
                    x, nv = _novo_item(f, "grav", via)
                    if nv:
                        novos["grav"] += 1
            except Exception as e:
                log("   📡 %s: %s" % (gl["nome"], str(e)[:80]))
        # seguidas no Beatport: abre a página e pega o que saiu nos últimos 21 dias
        lim = time.strftime("%Y-%m-%d", time.localtime(agora - 21 * 86400))
        for tipo in ("art", "lab"):
            for k, s in list(R["seg"][tipo].items())[:400]:
                if parar.is_set() or not s.get("id") or agora - (s.get("ts") or 0) < 3 * 86400:
                    continue
                if sum(1 for v in R["seg"][tipo].values() if agora - (v.get("ts") or 0) < 600) >= 8:
                    break                    # no máx. 8 por rodada de cada tipo
                s["ts"] = agora
                R["rodando"] = "Vendo se %s lançou coisa nova…" % s["nome"]
                try:
                    P.abrir("%s/%s/%s/%s/tracks" % (BP, "artist" if tipo == "art" else "label", s.get("slug") or "x", s["id"]))
                    for d in P.dados():
                        for f in bp_faixas(d):
                            if f.get("data") and f["data"] >= lim and not _ja_tenho(f, p):
                                x, nv = _novo_item(f, "novidade", "%s %s" % ("⭐ você segue" if tipo == "art" else "🏷 gravadora que você segue", s["nome"]))
                                if nv:
                                    novos["novidade"] += 1
                except Exception:
                    pass
        R["ult"] = time.time()
        R["prox"] = R["ult"] + float(R["cfg"].get("horas") or 4) * 3600
        _limpar()
        reavaliar()
        gravar()
        log("📡 Radar: %d novidades · %d pelo caminho das gravadoras · %d de artistas que você tem." % (novos["novidade"], novos["grav"], novos["art"]))
        avisar_novas()
    except (Exception, Barrado) as e:
        R["erro"] = str(e)[:160]
        log("⚠ Radar: %s" % e)
        R["prox"] = time.time() + 3600
    finally:
        R["rodando"] = ""
        try:
            if P.pg is not None and not P.pg.is_closed():
                P.pg.close()
        except Exception:
            pass


def _limpar():
    """Guarda no máx. 1500 itens: tira os mais velhos que você não tocou."""
    with TR:
        if len(R["itens"]) <= 1500:
            return
        sobra = sorted((x for x in R["itens"].values() if not x.get("st")), key=lambda x: x.get("ts") or 0)
        for x in sobra[:len(R["itens"]) - 1500]:
            R["itens"].pop(x["id"], None)


def vez():
    return R["cfg"].get("on", True) and not R["rodando"] and time.time() >= (R.get("prox") or 0)


# v3.35: entrar no Beatport/SoundCloud/YouTube abre NA HORA. Antes o clique ficava na fila (atrás da leitura
# das playlists) e parecia que nada acontecia; e, com a tela aberta, travava o resto até você entrar.
NOVA = [lambda ctx: ctx.new_page()]      # v3.40: o bpm_hunter põe aqui o "guia nova na mesma janela"
LOGIN_PED = []      # pedidos novos
LOGIN_AB = {}       # abertas: k -> [página, hora]


def _login_st(k, v=None):
    if k == "bp":
        if v is not None:
            R["beatport"] = v
        return R.get("beatport")
    d = R.get(k) if isinstance(R.get(k), dict) else {}
    if v is not None:
        d["st"] = v
        R[k] = d
    return d.get("st")


def pedir_login(k):
    k = k if k in SITES else "bp"
    _login_st(k, "entrando")
    if k not in LOGIN_PED:
        LOGIN_PED.append(k)


def login_tick(trab):
    """Chamado o tempo todo pelo trabalho principal: abre as telas pedidas e confere se já entrou. Não espera."""
    while LOGIN_PED and getattr(trab, "ctx", None):
        k = LOGIN_PED.pop(0)
        nome = SITES[k]["nome"] if k in SITES else "Beatport"
        ab = LOGIN_AB.get(k)
        try:
            pg = ab[0] if ab and not ab[0].is_closed() else NOVA[0](trab.ctx)
            LOGIN_AB[k] = [pg, time.time()]
            if not ab or (pg.url or "") in ("", "about:blank"):
                pg.goto(SITES[k]["login"] if k in SITES else BP + "/account/login", wait_until="commit", timeout=30000)
            pg.bring_to_front()
            log("🔑 Abri a tela do %s: entre com a sua conta na janela do BPM Hunter." % nome)
            if MOSTRAR[0]:
                MOSTRAR[0]()
        except Exception as e:
            log("⚠ Não consegui abrir a tela do %s (%s). Tente de novo." % (nome, str(e)[:90]))
            _login_st(k, "sair")
            ab = LOGIN_AB.pop(k, None)
            try:
                ab and ab[0].close()
            except Exception:
                pass
    for k in list(LOGIN_AB):
        pg, t0 = LOGIN_AB[k]
        nome = SITES[k]["nome"] if k in SITES else "Beatport"
        fim = ""
        try:
            if pg.is_closed():
                fim = "sair"                       # fechou a janela sem entrar
            elif time.time() - t0 > 900:
                fim = "sair"
            elif time.time() - t0 > 5:
                u = pg.url or ""
                fora = re.search(r"login|signin|authorize|challenge|accounts\.google|account\.beatport\.com|about:blank|chrome-error", u)
                if u.startswith("http") and not fora:
                    fim = "ok"
        except Exception:
            fim = "sair"
        if not fim:
            continue
        LOGIN_AB.pop(k, None)
        _login_st(k, fim)
        if fim == "ok":
            if k in SITES:
                R[k].pop("off", None)
            log("✔ %s conectado. O Radar usa na próxima olhada." % nome)
        try:
            if not pg.is_closed():
                pg.close()
        except Exception:
            pass


TIQUE = [None]      # atende os cliques no meio do trabalho (bpm_hunter)
MOSTRAR = [None]    # quem traz a janela do navegador pra frente (bpm_hunter)


# ---------------------------------------------------------------- 🎵 Shazam
def _shazam():
    """O que você shazamou: 1) app do Shazam no Mac (mesma conta do iPhone); 2) playlist
    'My Shazam Tracks' do Spotify (Shazam › Ajustes › Conectar o Spotify)."""
    musicas = []
    fonte = ""
    for base in glob.glob(str(Path.home() / "Library" / "Group Containers" / "*hazam*")) + \
            glob.glob(str(Path.home() / "Library" / "Containers" / "*hazam*")):
        for arq in glob.glob(base + "/**/*.sqlite", recursive=True):
            try:
                tmp = Path(tempfile.mkdtemp()) / "s.sqlite"
                shutil.copy2(arq, tmp)
                con = sqlite3.connect(str(tmp))
                for (tb,) in con.execute("select name from sqlite_master where type='table'"):
                    cols = [c[1] for c in con.execute("pragma table_info('%s')" % tb)]
                    ct = next((c for c in cols if re.search(r"(TRACK)?(TITLE|TRACKNAME)$", c, re.I)), None)
                    ca = next((c for c in cols if re.search(r"ARTIST", c, re.I) and not re.search(r"(ID|URL|IMAGE)$", c, re.I)), None)
                    if ct and ca:
                        for t, a in con.execute('select "%s","%s" from "%s" limit 3000' % (ct, ca, tb)):
                            if t and a and isinstance(t, str) and isinstance(a, str):
                                musicas.append((t, a))
                con.close()
                shutil.rmtree(tmp.parent, ignore_errors=True)
                if musicas:
                    fonte = "app do Shazam no Mac"
            except Exception:
                pass
    try:
        for pl in (_PL[0]() if _PL[0] else []) or []:
            if "shazam" in (pl.get("nome") or "").lower():
                for m in pl.get("musicas") or []:
                    musicas.append((m.get("titulo"), m.get("artista")))
                fonte = fonte or ("playlist “%s” do Spotify" % pl.get("nome"))
    except Exception:
        pass
    if not musicas:
        R["shz"]["fonte"] = ""
        return
    arts, vis = {}, set()
    for t, a in musicas:
        if (t, a) in vis:
            continue
        vis.add((t, a))
        for x in separa_artistas(a):
            arts[norm(x)] = x
    R["shz"].update(fonte=fonte, n=len(vis), arts=arts, ts=time.time(),
                    ult=[[t, a] for t, a in list(vis)[:60]])


# ---------------------------------------------------------------- 👍 / 👎 (calibragem)
def nota_usuario(iid, st):
    with TR:
        x = R["itens"].get(iid)
        if not x:
            return False
        antes = x.get("st") or ""
        x["st"] = st
        x["stEm"] = time.time()
    def soma(dic, k, v):
        if k:
            dic[k] = round(dic.get(k, 0) + v, 2)
    for a in (x.get("artistas") or [])[:2]:
        soma(R["fb"]["art"], norm(a), {"curti": 1, "nao": -1}.get(st, 0) - {"curti": 1, "nao": -1}.get(antes, 0))
    soma(R["fb"]["lab"], norm(x.get("gravadora")), {"curti": 1, "nao": -1}.get(st, 0) - {"curti": 1, "nao": -1}.get(antes, 0))
    soma(R["fb"]["gen"], norm(x.get("genero")), ({"curti": 1, "nao": -1}.get(st, 0) - {"curti": 1, "nao": -1}.get(antes, 0)) * 0.5)
    reavaliar()
    gravar()
    return True


def calibragem():
    """Quanto o algoritmo acerta: das que você deu nota, a nota dele concordou?"""
    with TR:
        it = [x for x in R["itens"].values() if x.get("st") in ("curti", "nao")]
    if not it:
        return {"n": 0}
    ac = sum(1 for x in it if (x["st"] == "curti") == ((x.get("nota") or 0) >= 60))
    return {"n": len(it), "acerto": round(ac * 100 / len(it)), "curti": sum(1 for x in it if x["st"] == "curti")}


# ---------------------------------------------------------------- 📱 aviso no celular (ntfy)
def notificar(titulo, msg, prio=3, url=None):
    top = R["notif"].get("topico")
    if not top:
        return False
    corpo = {"topic": top, "title": titulo, "message": msg, "priority": prio, "tags": ["headphones"]}
    u = url or (_PAINEL[0]() if _PAINEL[0] else "")
    if u:
        corpo["click"] = u
    try:
        req = urllib.request.Request("https://ntfy.sh/", data=json.dumps(corpo).encode("utf-8"),
                                     headers={"Content-Type": "application/json"})
        urllib.request.urlopen(req, timeout=15).read()
        return True
    except Exception as e:
        log("⚠ Radar: não consegui mandar o aviso pro celular (%s)" % e)
        return False


def avisar_novas():
    """Avisa (1x) o que saiu com a sua cara."""
    if not R["notif"].get("on"):
        return
    lim = int(R["cfg"].get("notMin") or 70)
    env = set(R["notif"].get("enviadas") or [])
    with TR:
        boas = [x for x in R["itens"].values() if x["id"] not in env and not x.get("st")
                and (x.get("nota") or 0) >= (lim if x.get("origem") == "novidade" else lim + 12) and "tim" in x]
    if not boas:
        return
    boas.sort(key=lambda x: -(x.get("nota") or 0))
    nov = [x for x in boas if x.get("origem") == "novidade"]
    if len(boas) == 1:
        x = boas[0]
        tit = "📡 %s — %s" % (", ".join(x.get("artistas") or [])[:60], x.get("titulo"))
        msg = "%d · %s\n%s" % (x["nota"], x.get("gravadora") or "", " · ".join(x.get("mot") or []))
    else:
        tit = "📡 %d músicas com a sua cara%s" % (len(boas), (" · %d novidades" % len(nov)) if nov else "")
        msg = "\n".join("%d · %s — %s" % (x["nota"], ", ".join(x.get("artistas") or [])[:40], x.get("titulo")) for x in boas[:5])
    if notificar(tit, msg, 4 if nov else 3):
        R["notif"]["enviadas"] = (list(env) + [x["id"] for x in boas])[-3000:]
        gravar()


# ---------------------------------------------------------------- pro painel
def estado():
    with TR:
        itens = list(R["itens"].values())
    lst = []
    for x in itens:
        lst.append({k: x.get(k) for k in ("id", "titulo", "mix", "artistas", "remix", "gravadora", "genero", "bpm", "tom", "data",
                                          "img", "prev", "url", "origem", "via", "ts", "st", "nota", "mot")})
        lst[-1]["ouviu"] = "tim" in x
    lst.sort(key=lambda x: (-(x.get("nota") or 0), -(x.get("ts") or 0)))
    return {"itens": lst[:600], "n": len(itens),
            "ult": R["ult"], "prox": R["prox"], "rodando": R["rodando"], "erro": R["erro"],
            "beatport": R["beatport"], "cfg": R["cfg"], "an": ST["an"],
            "notif": {"on": R["notif"].get("on"), "topico": R["notif"].get("topico")},
            "seg": {"art": len(R["seg"]["art"]), "lab": len(R["seg"]["lab"])},
            "shz": {"fonte": R["shz"].get("fonte", ""), "n": R["shz"].get("n", 0)},
            "sc": {"st": (R.get("sc") or {}).get("st", ""), "n": (R.get("sc") or {}).get("n", 0)},
            "yt": {"st": (R.get("yt") or {}).get("st", ""), "n": (R.get("yt") or {}).get("n", 0)},
            "grafo": {"art": len(R["grafo"]["art"]), "lab": len(R["grafo"]["lab"])},
            "gosto": gosto_resumo(), "calib": calibragem()}


def seguir(nome, tipo):
    """Seguir à mão (artista ou gravadora): o Radar procura o endereço no Beatport na próxima rodada."""
    nome = (nome or "").strip()
    if not nome:
        return False
    dst = R["seg"]["art" if tipo == "art" else "lab"]
    dst.setdefault(norm(nome), {"nome": nome, "de": "você"})
    if tipo == "art":
        R["grafo"]["art"].setdefault(norm(nome), {"nome": nome, "labs": {}})
        R["fb"]["art"][norm(nome)] = max(1, R["fb"]["art"].get(norm(nome), 0))
    R["prox"] = 0
    gravar()
    return True


# ---------------------------------------------------------------- v3.27: SoundCloud e YouTube (só gosto, não baixa nada)
SITES = {
    "sc": {"nome": "SoundCloud", "login": "https://soundcloud.com/signin",
           "pags": ["https://soundcloud.com/you/likes", "https://soundcloud.com/you/following"]},
    "yt": {"nome": "YouTube", "login": "https://accounts.google.com/ServiceLogin?service=youtube&continue=https://music.youtube.com/",
           "pags": ["https://music.youtube.com/playlist?list=LM", "https://www.youtube.com/playlist?list=LL"]},
}
SITE_JS = r"""(q) => { const o=[], v=new Set(), add=(t,a)=>{t=(t||'').trim();a=(a||'').trim(); if(!t||t.length>140) return; const k=t+'|'+a; if(v.has(k)) return; v.add(k); o.push([t,a]);};
  if(q==='sc'){ for(const it of document.querySelectorAll('.soundList__item,.sound,.badgeList__item')){
      const t=it.querySelector('.soundTitle__title,.playableTile__heading,.sc-link-primary'); const a=it.querySelector('.soundTitle__username,.playableTile__usernameHeading,.sc-link-secondary');
      add(t&&t.textContent, a&&a.textContent); }
    for(const a of document.querySelectorAll('.userBadge__usernameLink,.userBadgeListItem__heading')) add('', a.textContent);
  } else { for(const r of document.querySelectorAll('ytmusic-responsive-list-item-renderer,ytd-playlist-video-renderer')){
      const t=r.querySelector('.title,#video-title'); const a=r.querySelector('.secondary-flex-columns yt-formatted-string a, #channel-name a, .flex-column a');
      add(t&&(t.getAttribute('title')||t.textContent), a&&a.textContent); } }
  return o; }"""


def _sites(P):
    for k, S in SITES.items():
        d = R.setdefault(k, {})
        if d.get("off"):
            continue
        musicas = []
        try:
            for u in S["pags"]:
                P.abrir(u, 4)
                if re.search(r"signin|accounts\.google|/login", P.pg.url or ""):
                    d["st"] = "sair"
                    break
                for _ in range(6):
                    try:
                        P.pg.evaluate("window.scrollBy(0, 2500)")
                    except Exception:
                        pass
                    time.sleep(1.2)
                musicas += P.pg.evaluate(SITE_JS, k) or []
        except Exception as e:
            d["erro"] = str(e)[:100]
        if not musicas:
            if d.get("st") != "sair":
                d["st"] = d.get("st") or ""
            continue
        arts = {}
        for t, a in musicas:
            for x in separa_artistas(a):
                if x and len(x) < 60:
                    arts[norm(x)] = x
        d.update(st="ok", n=len(musicas), arts=arts, ts=time.time(), ult=[[t, a] for t, a in musicas[:60]])
        log("📡 %s: %d curtidas/seguidos lidos pro seu gosto." % (S["nome"], len(musicas)))
