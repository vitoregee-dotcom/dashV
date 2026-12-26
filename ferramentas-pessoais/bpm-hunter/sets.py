# -*- coding: utf-8 -*-
"""BPM Hunter v3.0 — 🎛 Sets: biblioteca, classificação (BPM, tom, energia, vocal) e montagem do set.

Tudo roda no próprio Mac. Guarda em ~/.bpm-hunter/faixas.json (classificação) e sets.json (sets salvos).
"""
import glob, hashlib, json, math, os, random, re, shutil, subprocess, sys, threading, time, unicodedata
from pathlib import Path

AUDIO = (".mp3", ".wav", ".aiff", ".aif", ".flac", ".m4a")
CASA = Path.home() / ".bpm-hunter"
DB_ARQ = CASA / "faixas.json"
SETS_ARQ = CASA / "sets.json"
LANC_ARQ = CASA / "lancamentos.json"   # v3.17: data de lançamento (Spotify)
MESA_ARQ = CASA / "mesa.json"          # v3.17: cópias dos sets na Mesa
LANC = {"tem": {}, "falta": []}

DB = {}          # id -> faixa
SETS = []        # sets salvos
TR = threading.Lock()
ST = {"lendo": False, "analise": "", "an_feito": 0, "an_total": 0, "vocal": "", "vo_feito": 0, "vo_total": 0, "cue": "", "cue_feito": 0, "cue_total": 0,
      "libs": "", "ts": 0}
_LOG = print
_PASTA = [None]
VOCAL_PEDIDO = threading.Event()
CUE_PEDIDO = threading.Event()     # v3.19: 🎯 marcar hot cues
CUE_PARAR = threading.Event()
SUJO = [None]                      # v3.19: função do bpm_hunter que diz se o nome do arquivo está bagunçado
VOCAL_PARAR = threading.Event()

VOC_NOMES = ["Sem vocal", "Pouco", "Médio", "Muito"]


def init(log, pasta):
    global _LOG
    _LOG = log
    _PASTA[0] = Path(pasta)
    carregar()
    num_carregar()
    hist_carregar()
    auto_pendente()
    threading.Thread(target=_laco, daemon=True).start()


def log(*a):
    try:
        _LOG(*a)
    except Exception:
        print(*a)


def _norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


# ---------------------------------------------------------------- guardar
def carregar():
    try:
        d = json.loads(DB_ARQ.read_text(encoding="utf-8"))
        DB.clear()
        DB.update(d.get("faixas") or {})
    except Exception:
        pass
    try:
        SETS[:] = json.loads(SETS_ARQ.read_text(encoding="utf-8")).get("sets") or []
    except Exception:
        pass
    try:
        LANC.update(json.loads(LANC_ARQ.read_text(encoding="utf-8")))
    except Exception:
        pass


def gravar():
    try:
        CASA.mkdir(parents=True, exist_ok=True)
        with TR:
            txt = json.dumps({"faixas": DB, "ts": time.time()}, ensure_ascii=False)
        tmp = DB_ARQ.with_suffix(".tmp")
        tmp.write_text(txt, encoding="utf-8")
        os.replace(tmp, DB_ARQ)
    except Exception as e:
        log("⚠ Não gravei a classificação das músicas:", e)


def gravar_sets():
    try:
        CASA.mkdir(parents=True, exist_ok=True)
        SETS_ARQ.write_text(json.dumps({"sets": SETS}, ensure_ascii=False), encoding="utf-8")
    except Exception as e:
        log("⚠ Não gravei os sets:", e)
    rekordbox_xml()


# ---------------------------------------------------------------- Rekordbox (arquivo XML oficial)
# v3.10 - A pedido do Vitor: o set salvo vai pro Rekordbox sem exportar. O Rekordbox lê
# ~/Music/BPM Hunter/rekordbox.xml (Preferências › Avançado › Banco de dados › rekordbox xml)
# e mostra "BPM Hunter" com os sets e as playlists, com BPM, tom, gênero, estrelas e comentário.
CAM_TOM = {"1A": "Abm", "2A": "Ebm", "3A": "Bbm", "4A": "Fm", "5A": "Cm", "6A": "Gm", "7A": "Dm", "8A": "Am",
           "9A": "Em", "10A": "Bm", "11A": "F#m", "12A": "Dbm", "1B": "B", "2B": "F#", "3B": "Db", "4B": "Ab",
           "5B": "Eb", "6B": "Bb", "7B": "F", "8B": "C", "9B": "G", "10B": "D", "11B": "A", "12B": "E"}
_XML_ULT = [0.0]


def xml_caminho():
    return (_PASTA[0] / "rekordbox.xml") if _PASTA[0] else None


def _x(v):
    from xml.sax.saxutils import quoteattr
    return quoteattr("" if v is None else str(v))


def _rb_track(n, f, p):
    """Linhas <TRACK> do Rekordbox (p = onde está o arquivo)."""
    from urllib.parse import quote
    L = []
    ext = os.path.splitext(p)[1].lower().lstrip(".")
    kind = {"mp3": "MP3 File", "wav": "WAV File", "aiff": "AIFF File", "aif": "AIFF File",
            "flac": "FLAC File", "m4a": "M4A File"}.get(ext, "MP3 File")
    try:
        tam = os.path.getsize(p)
    except Exception:
        tam = 0
    est = int(f.get("est") or 0)
    com = []
    for chave, rot in (("int", ""), ("mom", ""), ("clima", ""), ("desc", "Descobri em: ")):
        v = f.get(chave)
        if v:
            com.append(rot + (", ".join(v) if isinstance(v, list) else str(v)))
    if f.get("cla"):
        com.append("clássica")
    at = {"TrackID": n, "Name": f.get("t") or os.path.basename(p), "Artist": f.get("a") or "",
          "Genre": gen_de(f), "Kind": kind, "Size": tam, "TotalTime": int(f.get("dur") or 0),
          "Location": "file://localhost" + quote(p), "Comments": " · ".join(com)}
    if f.get("bpm"):
        at["AverageBpm"] = "%.2f" % float(f["bpm"])
    if f.get("tom"):
        at["Tonality"] = CAM_TOM.get(str(f["tom"]).upper(), f["tom"])
    if f.get("ano"):
        at["Year"] = f["ano"]
    if f.get("label"):
        at["Label"] = f["label"]
    if est:
        at["Rating"] = {1: 51, 2: 102, 3: 153, 4: 204, 5: 255}.get(est, 0)
    cues = f.get("cues") or []
    if not cues:
        L.append("    <TRACK " + " ".join("%s=%s" % (a, _x(v)) for a, v in at.items()) + "/>")
    else:                                  # v3.19: hot cues A–E
        L.append("    <TRACK " + " ".join("%s=%s" % (a, _x(v)) for a, v in at.items()) + ">")
        for c in cues:
            r, g, b = CUE_COR[c["n"] % 5]
            L.append('      <POSITION_MARK Name=%s Type="0" Start="%.3f" Num="%d" Red="%d" Green="%d" Blue="%d"/>' % (
                _x(CUE_NOMES[c["n"] % 5]), c["t"], c["n"], r, g, b))
        L.append("    </TRACK>")
    return L


def rekordbox_xml():
    """Grava o rekordbox.xml com toda a biblioteca + os sets salvos + as playlists."""
    arq = xml_caminho()
    if not arq:
        return None
    try:
        from urllib.parse import quote
        with TR:
            fx = [(k, dict(f)) for k, f in DB.items() if os.path.exists(f.get("p") or "")]
            sets = [dict(s) for s in SETS]
        tid = {}
        L = ['<?xml version="1.0" encoding="UTF-8"?>', '<DJ_PLAYLISTS Version="1.0.0">',
             '  <PRODUCT Name="BPM Hunter" Version="1" Company="BPM Hunter"/>', '  <COLLECTION Entries="%d">' % len(fx)]
        for n, (k, f) in enumerate(fx, 1):
            tid[k] = n
            L += _rb_track(n, f, f["p"])
        L.append("  </COLLECTION>")
        pls = {}
        for k, f in fx:
            for pl in (f.get("pls") or []):
                pls.setdefault(pl, []).append(k)
        def lista(nome, ids):
            ids = [i for i in ids if i in tid]
            out = ['        <NODE Name=%s Type="1" KeyType="0" Entries="%d">' % (_x(nome), len(ids))]
            out += ['          <TRACK Key="%d"/>' % tid[i] for i in ids]
            out.append("        </NODE>")
            return out
        L += ["  <PLAYLISTS>", '    <NODE Type="0" Name="ROOT" Count="1">',
              '      <NODE Type="0" Name="BPM Hunter" Count="2">',
              '      <NODE Type="0" Name="Sets" Count="%d">' % len(sets)]
        for s in sets:
            L += lista(s.get("nome") or "Set", s.get("ids") or [])
        L += ["      </NODE>", '      <NODE Type="0" Name="Playlists" Count="%d">' % len(pls)]
        for nome in sorted(pls):
            L += lista(nome, pls[nome])
        L += ["      </NODE>", "      </NODE>", "    </NODE>", "  </PLAYLISTS>", "</DJ_PLAYLISTS>", ""]
        tmp = arq.with_suffix(".tmp")
        tmp.write_text("\n".join(L), encoding="utf-8")
        os.replace(tmp, arq)
        _XML_ULT[0] = time.time()
        mesa_atualizar()                           # v3.29: a cópia da Mesa ganha os hot cues novos
        return str(arq)
    except Exception as e:
        log("⚠ Não gravei o arquivo do Rekordbox:", e)
        return None


# ---------------------------------------------------------------- biblioteca
def _tags(p):
    """artista, título, gênero, duração e data (v3.17) pelas etiquetas do arquivo."""
    a = t = g = dt = ""
    d = 0
    try:
        from mutagen import File as MF
        f = MF(p, easy=True)
        if f is not None:
            if f.tags:
                a = ", ".join(dict.fromkeys(x.strip() for x in (f.tags.get("artist") or [""]) if x and x.strip()))   # v3.39: todos
                t = (f.tags.get("title") or [""])[0]
                g = (f.tags.get("genre") or [""])[0]
                dt = str((f.tags.get("originaldate") or f.tags.get("date") or [""])[0] or "")
            d = int(getattr(f.info, "length", 0) or 0)
    except Exception:
        pass
    return a, t, g, d, dt


def _ident(p):
    return hashlib.sha1(os.path.realpath(p).encode("utf-8")).hexdigest()[:14]


RENOM = {}         # v3.34: caminho antigo → novo (a lista biblioteca.json demora a ser regravada)
_NOVOS = set()     # v3.34: mudaram de nome enquanto a biblioteca era lida (não apagar)


def renomeou(orig, final):
    """v3.34: o arquivo mudou de nome/lugar ou ganhou etiquetas. O código da música é o caminho dela, então
    antes ela virava "outra" e perdia BPM, hot cues, estrelas e saía dos sets salvos. Agora leva tudo junto."""
    orig, final = str(orig), str(final)
    try:
        pasta = os.path.realpath(os.path.dirname(orig))
        velho_id = hashlib.sha1(os.path.join(pasta, os.path.basename(orig)).encode("utf-8")).hexdigest()[:14]
        novo_id = _ident(final)
        a, t, g, d, dt = _tags(final)
        tam = os.stat(final).st_size
        mexeu = False
        with TR:
            if orig != final:
                RENOM.pop(final, None)
                RENOM[orig] = final
            f = DB.get(velho_id)
            if f is None:
                return
            f.setdefault("ini", {x: (1 if v else 0) for x, v in _falta(f).items()})
            f.update(p=final, s=tam, genTag=g or f.get("genTag") or "", lancTag=dt or f.get("lancTag") or "")
            if a:
                f["a"] = a
            if t:
                f["t"] = t
            if novo_id != velho_id:
                DB[novo_id] = DB.pop(velho_id)
                _NOVOS.add(novo_id)
                for s in SETS:
                    if velho_id in (s.get("ids") or []):
                        s["ids"] = [novo_id if x == velho_id else x for x in s["ids"]]
                        mexeu = True
                for e in HIST.get("ev") or []:
                    if len(e) > 1 and e[1] == velho_id:
                        e[1] = novo_id
        if mexeu:
            gravar_sets()
    except Exception as e:
        print("renomeou:", e)


def junta(sai, fica):
    """v3.46: tirando uma música repetida: o que ela tinha (hot cues, estrelas, sets) passa pra que fica."""
    a, b = _ident(sai), _ident(fica)
    mexeu = False
    with TR:
        x, y = DB.get(a), DB.get(b)
        if y is None or a == b:
            if any(a in (s.get("ids") or []) for s in SETS):
                raise RuntimeError("a que fica ainda não está na biblioteca dos sets")
            return
        for k in ("bpm", "tom", "cues", "est", "cla", "voc", "gen", "mom", "cli", "int"):
            if x and x.get(k) and not y.get(k):
                y[k] = x[k]
        for s in SETS:
            if a in (s.get("ids") or []):
                s["ids"] = list(dict.fromkeys(b if i == a else i for i in s["ids"]))
                mexeu = True
        for e in HIST.get("ev") or []:
            if len(e) > 1 and e[1] == a:
                e[1] = b
    if mexeu:
        gravar_sets()


def ler_biblioteca():
    """Lê ~/Music/BPM Hunter (todas as pastas) e junta com a classificação guardada."""
    pasta = _PASTA[0]
    if not pasta or not pasta.exists():
        return 0
    ST["lendo"] = True
    try:
        vistos, por_inode, novos = set(), {}, 0
        _NOVOS.clear()
        lista = []
        for dp, dns, fns in os.walk(pasta):
            dns[:] = [d for d in dns if not d.startswith(".") and d != "Sets"]
            pl = os.path.relpath(dp, pasta)
            pl = "" if pl == "." else pl.split(os.sep)[0]
            for fn in fns:
                lista.append((dp, fn, pl))
        # v3.18: as músicas do Mac que ficaram nas pastas de sempre (quem organiza do seu jeito) também entram
        try:
            bpm = str(pasta.resolve())
            nao = re.compile(r"(PioneerDJ|rekordbox|Serato|Ableton|Logic|GarageBand|Native Instruments|Splice|Samples?\b|Sample Packs?)", re.I)
            for a in json.loads((CASA / "biblioteca.json").read_text(encoding="utf-8")).get("arqs") or []:
                q = a.get("p") or ""
                for _ in range(5):
                    if q not in RENOM or os.path.exists(q):
                        break
                    q = RENOM[q]
                if q and not q.startswith(bpm) and not nao.search(q):
                    lista.append((os.path.dirname(q), os.path.basename(q), os.path.basename(os.path.dirname(q))))
        except Exception:
            pass
        if True:
            for dp, fn, pl in lista:
                if fn.startswith(".") or not fn.lower().endswith(AUDIO):
                    continue
                p = os.path.join(dp, fn)
                try:
                    stt = os.stat(p)
                except Exception:
                    continue
                ino = (stt.st_dev, stt.st_ino)
                if ino in por_inode:              # a mesma música em 2 playlists (link) = uma faixa só
                    f = DB.get(por_inode[ino])
                    if f is not None and pl and pl not in f["pls"]:
                        f["pls"].append(pl)
                    continue
                fid = _ident(p)
                por_inode[ino] = fid
                vistos.add(fid)
                with TR:
                    f = DB.get(fid)
                    if f and f.get("s") == stt.st_size:
                        f["p"], f["pls"] = p, [pl] if pl else []
                        if "lancTag" in f:
                            continue
                if f and f.get("s") == stt.st_size:      # v3.17: só falta a data da etiqueta
                    with TR:
                        f["lancTag"] = _tags(p)[4]
                    novos += 1
                    continue
                a, t, g, d, dt = _tags(p)
                stem = os.path.splitext(fn)[0]
                if " - " in stem and not (a and t):
                    fa, ft = [x.strip() for x in stem.split(" - ", 1)]
                    a, t = a or fa, t or ft
                chegou = getattr(stt, "st_birthtime", 0) or stt.st_mtime
                novo = {"p": p, "s": stt.st_size, "a": a or "", "t": t or stem, "pls": [pl] if pl else [],
                        "add": int(chegou), "dur": d, "genTag": g or "", "lancTag": dt or ""}
                with TR:
                    velho = DB.get(fid) or {}
                    # v3.34: mudou só a etiqueta (mesma duração) = guarda tudo que já sabia (BPM, hot cues, estrelas…).
                    # Duração diferente = outro áudio: guarda só o que foi marcado à mão.
                    if velho:
                        junto = dict(velho)
                        if velho.get("s") and abs((velho.get("dur") or 0) - (d or 0)) > 2:
                            for k in ("bpm", "tom", "en", "enB", "tim", "timErr", "vocAuto", "vocPct", "anErr", "voErr", "cues", "cueErr"):
                                junto.pop(k, None)
                        junto.update(novo, add=min(velho.get("add") or novo["add"], novo["add"]))
                        novo = junto
                    DB[fid] = novo
                novos += 1
        with TR:
            for k in [k for k in DB if k not in vistos and k not in _NOVOS]:
                del DB[k]
        ST["ts"] = time.time()
        if novos:
            gravar()
        return len(DB)
    finally:
        ST["lendo"] = False


# ---------------------------------------------------------------- análise (BPM, tom, energia)
CAMELOT_MAI = {0: "8B", 7: "9B", 2: "10B", 9: "11B", 4: "12B", 11: "1B", 6: "2B", 1: "3B", 8: "4B", 3: "5B", 10: "6B", 5: "7B"}
CAMELOT_MEN = {9: "8A", 4: "9A", 11: "10A", 6: "11A", 1: "12A", 8: "1A", 3: "2A", 10: "3A", 5: "4A", 0: "5A", 7: "6A", 2: "7A"}
KS_MAI = [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]
KS_MEN = [6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]


def _pip(*pacotes, rotulo=""):
    try:
        log("   (instalando %s — só na 1ª vez, pode levar alguns minutos…)" % (rotulo or " ".join(pacotes)))
        r = subprocess.run([sys.executable, "-m", "pip", "install", "-q"] + list(pacotes), timeout=3600,
                           capture_output=True, text=True)
        if r.returncode != 0:
            log("⚠ Não consegui instalar %s: %s" % (rotulo or pacotes[0], (r.stderr or "")[-300:]))
            return False
        return True
    except Exception as e:
        log("⚠ Não consegui instalar %s: %s" % (rotulo or pacotes[0], e))
        return False


def _librosa():
    try:
        import librosa  # noqa
        import numpy  # noqa
        return True
    except ImportError:
        ST["libs"] = "instalando o medidor de BPM e tom…"
        ok = _pip("librosa", "soundfile", rotulo="o medidor de BPM e tom")
        ST["libs"] = ""
        if not ok:
            return False
        try:
            import librosa  # noqa
            return True
        except Exception:
            return False


def _carrega(p, dur, seg=60, sr=22050, inicio=None):
    import librosa
    off = inicio if inicio is not None else max(0.0, (dur or 0) * 0.35 - 5)
    y, sr = librosa.load(p, sr=sr, mono=True, offset=off, duration=seg)
    if len(y) < sr * 10:  # música curta: lê do começo
        y, sr = librosa.load(p, sr=sr, mono=True, duration=seg)
    return y, sr


def analisar_faixa(p, dur):
    import numpy as np
    import librosa
    y, sr = _carrega(p, dur)
    tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
    bpm = float(np.atleast_1d(tempo)[0]) if tempo is not None else 0.0
    while bpm and bpm < 95:
        bpm *= 2
    while bpm > 175:
        bpm /= 2
    chroma = librosa.feature.chroma_cqt(y=y, sr=sr).mean(axis=1)
    melhor, tom = -9, ""
    for i in range(12):
        for prof, tab in ((KS_MAI, CAMELOT_MAI), (KS_MEN, CAMELOT_MEN)):
            c = float(np.corrcoef(chroma, np.roll(prof, i))[0, 1])
            if c > melhor:
                melhor, tom = c, tab[i]
    rms = float(np.sqrt(np.mean(y ** 2)) + 1e-9)
    onset = float(librosa.onset.onset_strength(y=y, sr=sr).mean())
    bruto = 20 * math.log10(rms) + onset * 2.0   # mais alto e mais batida = mais energia
    return round(bpm, 1), tom, round(bruto, 3)


def energia_escala():
    """Transforma a energia bruta em 1–5 (pela posição entre as suas músicas)."""
    with TR:
        vals = sorted(f["enB"] for f in DB.values() if isinstance(f.get("enB"), (int, float)))
    if not vals:
        return lambda v: None
    def esc(v):
        if not isinstance(v, (int, float)):
            return None
        i = sum(1 for x in vals if x <= v)
        return max(1, min(5, int(math.ceil(i / len(vals) * 5))))
    return esc


# ---------------------------------------------------------------- v3.37: 👀 trabalhando ao vivo
# "e se mostrasse as tracks sendo renomeadas, tipo o sistema trabalhando" — cada trabalho conta aqui o que
# está fazendo (feito/total/atual) e as últimas prontas; o painel anima.
VIVO = {}
_VIVO_N = [0]
_VIVO_TR = threading.Lock()


def vivo(k, feito=None, total=None, atual=None, pronta=None, **mais):
    """pronta = {"o": como era, "n": como ficou, "t": [etiquetas], "ok": achou no Beatport}"""
    with _VIVO_TR:
        v = VIVO.setdefault(k, {"feito": 0, "total": 0, "atual": "", "ini": time.time(), "ult": []})
        v["ts"] = time.time()
        if feito is not None:
            v["feito"] = feito
        if total is not None:
            v["total"] = total
        if atual is not None:
            v["atual"] = atual
        v.update(mais)
        if pronta:
            _VIVO_N[0] += 1
            v["ult"] = [dict(pronta, k=_VIVO_N[0])] + v["ult"][:5]


def vivo_fim(k):
    with _VIVO_TR:
        VIVO.pop(k, None)


def vivos():
    with _VIVO_TR:
        return {k: dict(v) for k, v in VIVO.items() if time.time() - v.get("ts", 0) < 900}


def _hms(s):
    return "%d:%02d" % (int(s) // 60, int(s) % 60)


def _laco():
    """Fica rodando: relê a biblioteca a cada 5 min e mede o que falta (BPM/tom/energia)."""
    time.sleep(8)
    ult = 0
    while True:
        try:
            if time.time() - ult > 300:
                ler_biblioteca()
                ult = time.time()
                rekordbox_xml()
            if time.time() - (HIST.get("ts") or 0) > 1800 and DB:
                try:
                    ler_historicos()          # v3.27: o que você tocou (Rekordbox/Traktor/Serato)
                except Exception as e:
                    HIST["ts"] = time.time()
                    log("⚠ Histórico: %s" % e)
            with TR:
                falta = [(k, f["p"], f.get("dur") or 0) for k, f in DB.items() if "bpm" not in f and not f.get("anErr")]
            if falta and _librosa():
                ST["an_total"], ST["an_feito"] = len(falta), 0
                log("🎛 Medindo BPM, tom e energia de %d músicas (só na 1ª vez, roda sozinho)…" % len(falta))
                for n, (k, p, d) in enumerate(falta):
                    ST["analise"] = os.path.basename(p)
                    vivo("bpm", n, len(falta), os.path.basename(p))
                    try:
                        bpm, tom, enb = analisar_faixa(p, d)
                        with TR:
                            if k in DB:
                                DB[k].update(bpm=bpm, tom=tom, enB=enb)
                        vivo("bpm", n + 1, pronta={"n": os.path.splitext(os.path.basename(p))[0], "t": ["%d BPM" % round(bpm or 0), str(tom or "")]})
                    except Exception as e:
                        with TR:
                            if k in DB:
                                DB[k]["anErr"] = str(e)[:120]
                    ST["an_feito"] = n + 1
                    if n % 20 == 19:
                        gravar()
                    if VOCAL_PEDIDO.is_set():
                        break
                gravar()
                ST["analise"] = ""
                vivo_fim("bpm")
                if not VOCAL_PEDIDO.is_set():
                    log("✔ BPM, tom e energia medidos.")
            if VOCAL_PEDIDO.is_set():
                VOCAL_PEDIDO.clear()
                medir_vocal()
            if CUE_PEDIDO.is_set():
                CUE_PEDIDO.clear()
                marcar_cues()
        except Exception as e:
            log("⚠ Sets: %s" % e)
        time.sleep(20)


# ---------------------------------------------------------------- v3.19: 🎯 hot cues automáticos
CUE_NOMES = ["Primeira batida", "Entra o grave", "Quebra", "Drop", "Outro"]
CUE_COR = [(40, 226, 20), (255, 176, 32), (157, 123, 255), (255, 46, 136), (62, 197, 255)]


def achar_cues(p, bpm=None):
    """A primeira batida, onde entra o grave, a quebra, o drop e o começo da outro — encaixados na batida."""
    import numpy as np
    import librosa
    sr = 11025
    y, sr = librosa.load(p, sr=sr, mono=True)
    if len(y) < sr * 30:
        return []
    hop = 512
    tempo, beats = librosa.beat.beat_track(y=y, sr=sr, hop_length=hop, start_bpm=float(bpm) if bpm else 120.0, units="frames")
    bt = librosa.frames_to_time(beats, sr=sr, hop_length=hop)
    if len(bt) < 64:
        return []
    S = np.abs(librosa.stft(y, n_fft=2048, hop_length=hop))
    fr = librosa.fft_frequencies(sr=sr, n_fft=2048)
    grave = S[(fr >= 30) & (fr <= 150)].sum(axis=0)
    # acerta a batida: o tempo do bumbo (grave forte), não o contratempo do chimbal; e volta até o começo da música
    per = float(np.median(np.diff(bt)))
    def forca(ts):
        fs = np.clip(librosa.time_to_frames(ts, sr=sr, hop_length=hop), 0, len(grave) - 1)
        return float(grave[fs].mean())
    if forca(bt + per / 2) > forca(bt) * 1.3:
        bt = bt + per / 2
    ini = bt[0]
    while ini - per >= -0.02:
        ini -= per
    bt = np.concatenate([np.arange(ini, bt[0] - per / 2, per), bt])
    bt = bt[bt < len(y) / sr]
    beats = np.clip(librosa.time_to_frames(bt, sr=sr, hop_length=hop), 0, len(grave) - 1)
    # o que SEGURA entre um bumbo e outro (a linha de baixo), não o bumbo: o mais baixo de cada batida
    gb = np.array([float(np.percentile(grave[beats[i]:beats[i + 1]], 30)) if beats[i + 1] > beats[i] else 0 for i in range(len(beats) - 1)] + [0.0])
    alto = float(np.percentile(gb, 75)) or 1.0
    gb = gb / alto
    n = len(gb)
    # a primeira batida "de verdade" = começo da grade (compassos de 4)
    a0 = 0
    grade = list(range(a0, n, 16))                    # de 4 em 4 compassos
    def media(i, j):
        i, j = max(0, i), min(n, j)
        return float(gb[i:j].mean()) if j > i else 0.0
    cues = [(0, bt[a0])]
    b = next((i for i in grade if i >= 16 and media(i, i + 16) > 0.6 and media(i - 16, i) < 0.45), None)
    if b is None:
        b = next((i for i in grade if media(i, i + 16) > 0.6), None)
    if b is not None:
        cues.append((1, bt[b]))
        c = next((i for i in grade if i > b + 16 and media(i, i + 8) < 0.35), None)
        if c is not None:
            cues.append((2, bt[c]))
            d = next((i for i in grade if i > c and media(i, i + 16) > 0.6), None)
            if d is not None:
                cues.append((3, bt[d]))
    e = next((i for i in reversed(grade) if i > (b or 0) + 32 and media(i - 16, i) > 0.55 and media(i, i + 16) < media(i - 16, i) * 0.7), None)
    if e is None and n > 48:
        e = grade[-3] if len(grade) > 3 else None
    if e is not None and bt[e] > cues[-1][1] + 8:
        cues.append((4, bt[e]))
    return [{"n": k, "t": round(float(t), 3)} for k, t in cues]


def marcar_cues():
    """Marca os hot cues nas músicas que ainda não têm (as que você marcou no Rekordbox não passam por aqui)."""
    if not _librosa():
        return
    CUE_PARAR.clear()
    with TR:
        falta = [(k, f["p"], f.get("bpm")) for k, f in DB.items() if "cues" not in f and not f.get("cueErr") and os.path.exists(f.get("p") or "")]
    ST["cue_total"], ST["cue_feito"] = len(falta), 0
    if not falta:
        log("🎯 Todas as músicas já têm hot cue.")
        return
    log("🎯 Marcando hot cues em %d músicas (primeira batida, grave, quebra, drop e outro)…" % len(falta))
    for i, (k, p, bpm) in enumerate(falta):
        if CUE_PARAR.is_set():
            log("⏹ Parei os hot cues. Clique de novo pra continuar de onde parou.")
            break
        ST["cue"] = os.path.basename(p)
        vivo("cue", i, len(falta), os.path.basename(p))
        try:
            cs = achar_cues(p, bpm)
            with TR:
                if k in DB:
                    DB[k]["cues"] = cs
            vivo("cue", i + 1, pronta={"n": os.path.splitext(os.path.basename(p))[0], "c": [[c["n"], CUE_NOMES[c["n"]], _hms(c["t"])] for c in cs]})
        except Exception as e:
            with TR:
                if k in DB:
                    DB[k]["cueErr"] = str(e)[:120]
        ST["cue_feito"] = i + 1
        if i % 20 == 19:
            gravar()
            rekordbox_xml()
    ST["cue"] = ""
    vivo_fim("cue")
    gravar()
    rekordbox_xml()
    log("✔ Hot cues marcados — no Rekordbox, puxe as músicas do \"rekordbox xml\" pra coleção e eles vêm junto.")


# ---------------------------------------------------------------- v3.19: 📊 números do que o BPM Hunter já fez
NUM_ARQ = CASA / "numeros.json"
NUM = {"desde": 0, "baixadas": 0}


def num_carregar():
    try:
        NUM.update(json.loads(NUM_ARQ.read_text(encoding="utf-8")))
    except Exception:
        pass
    if not NUM.get("desde"):
        NUM["desde"] = time.time()
        num_gravar()


def num_gravar():
    try:
        CASA.mkdir(parents=True, exist_ok=True)
        NUM_ARQ.write_text(json.dumps(NUM, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass


def num_baixou(n=1):
    NUM["baixadas"] = int(NUM.get("baixadas") or 0) + n
    num_gravar()


def _falta(f):
    """O que falta nessa música agora: nome bagunçado, gênero, data, BPM/tom, hot cue."""
    sujo = False
    try:
        sujo = bool(SUJO[0](f.get("p") or "")) if SUJO[0] else False
    except Exception:
        pass
    return {"n": sujo, "g": not gen_de(f), "d": not lanc_de(f)[0], "b": "bpm" not in f, "c": not f.get("cues")}


def numeros():
    """Antes (como a música estava quando o BPM Hunter viu ela pela 1ª vez) × hoje."""
    agora = {"n": 0, "g": 0, "d": 0, "b": 0, "c": 0}
    antes = dict(agora)
    feitos = {"ren": 0, "eti": 0, "bpm": 0, "cues": 0, "mus": 0}
    mudou = False
    with TR:
        itens = list(DB.items())
    for k, f in itens:
        fa = _falta(f)
        ini = f.get("ini")
        if ini is None:                       # 1ª vez que vê: guarda como estava
            ini = {x: (1 if v else 0) for x, v in fa.items()}
            with TR:
                if k in DB:
                    DB[k]["ini"] = ini
            mudou = True
        feitos["mus"] += 1
        for x in agora:
            if fa[x]:
                agora[x] += 1
            if ini.get(x):
                antes[x] += 1
        if ini.get("n") and not fa["n"]:
            feitos["ren"] += 1
        if (ini.get("g") and not fa["g"]) or (ini.get("d") and not fa["d"]):
            feitos["eti"] += 1
        if not fa["b"]:
            feitos["bpm"] += 1
        feitos["cues"] += len(f.get("cues") or [])
    if mudou:
        gravar()
    # v3.34: o que foi renomeado de verdade (registro da arrumação) — antes mostrava 0 mesmo depois de arrumar
    try:
        reg = json.loads((CASA / "arrumacao.json").read_text(encoding="utf-8"))
        ren = sum(1 for r in reg.get("rodadas") or [] for o, n in r.get("mov") or [] if os.path.basename(o) != os.path.basename(n))
        feitos["ren"] = max(feitos["ren"], ren)
    except Exception:
        pass
    antes["n"] = max(antes["n"], agora["n"] + feitos["ren"])
    baix = int(NUM.get("baixadas") or 0)
    horas = (feitos["ren"] * 1 + feitos["eti"] * 1 + feitos["cues"] * 0.5 + baix * 2 + feitos["bpm"] * 0.5) / 60.0
    return {"desde": NUM.get("desde"), "antes": antes, "hoje": agora, "feitos": feitos, "baixadas": baix,
            "sets": sum(1 for s in SETS if not s.get("auto")), "horas": round(horas, 1)}


# ---------------------------------------------------------------- vocal (separa a voz e mede quanto tem)
def _demucs():
    try:
        import demucs.pretrained  # noqa
        return True
    except ImportError:
        ST["libs"] = "instalando o separador de voz (~1 GB)…"
        ok = _pip("demucs", rotulo="o separador de voz (uns 1 GB)")
        ST["libs"] = ""
        if not ok:
            return False
        try:
            import demucs.pretrained  # noqa
            return True
        except Exception:
            return False


def nivel_vocal(pct):
    if pct < 0.04:
        return 0
    if pct < 0.18:
        return 1
    if pct < 0.45:
        return 2
    return 3


def medir_vocal():
    if not _demucs() or not _librosa():
        ST["vocal"] = ""
        return
    import numpy as np
    import torch
    import librosa
    from demucs.pretrained import get_model
    from demucs.apply import apply_model
    VOCAL_PARAR.clear()
    with TR:
        falta = [(k, f["p"], f.get("dur") or 0) for k, f in DB.items() if "vocAuto" not in f and not f.get("voErr")]
    if not falta:
        log("✔ Vocal: todas as músicas já estão medidas.")
        return
    log("🎤 Medindo o vocal de %d músicas (separa a voz do resto; demora um pouco por música)…" % len(falta))
    model = get_model("htdemucs")
    model.eval()
    vi = model.sources.index("vocals")
    ST["vo_total"], ST["vo_feito"] = len(falta), 0
    for n, (k, p, d) in enumerate(falta):
        if VOCAL_PARAR.is_set():
            log("⏹ Medição do vocal parada (continua de onde parou na próxima vez).")
            break
        ST["vocal"] = os.path.basename(p)
        try:
            tot = vox = 0
            for frac in (0.2, 0.45, 0.7):           # 3 trechos de 15 s ao longo da música
                ini = max(0.0, (d or 180) * frac)
                y, sr = librosa.load(p, sr=model.samplerate, mono=False, offset=ini, duration=15)
                if y.ndim == 1:
                    y = np.stack([y, y])
                if y.shape[1] < sr * 3:
                    continue
                wav = torch.tensor(y, dtype=torch.float32)
                ref = wav.mean(0)
                wav = (wav - ref.mean()) / (ref.std() + 1e-8)
                with torch.no_grad():
                    fontes = apply_model(model, wav[None], device="cpu", progress=False)[0]
                voz = fontes[vi].mean(0).numpy()
                mix = wav.mean(0).numpy()
                h = int(sr * 0.5)
                for i in range(0, len(voz) - h, h):
                    rv = float(np.sqrt(np.mean(voz[i:i + h] ** 2)))
                    rm = float(np.sqrt(np.mean(mix[i:i + h] ** 2)) + 1e-9)
                    tot += 1
                    if rv / rm > 0.22:
                        vox += 1
            pct = vox / tot if tot else 0
            with TR:
                if k in DB:
                    DB[k].update(vocAuto=nivel_vocal(pct), vocPct=round(pct, 3))
        except Exception as e:
            with TR:
                if k in DB:
                    DB[k]["voErr"] = str(e)[:120]
        ST["vo_feito"] = n + 1
        if n % 5 == 4:
            gravar()
    gravar()
    ST["vocal"] = ""
    log("✔ Vocal medido.")


# ---------------------------------------------------------------- lista pro painel
def voc_de(f):
    return f["voc"] if isinstance(f.get("voc"), int) else f.get("vocAuto")


def gen_de(f):
    return f.get("gen") or f.get("genTag") or ""


def faixas_painel():
    esc = energia_escala()
    with TR:
        out = []
        for k, f in DB.items():
            out.append({"id": k, "a": f.get("a"), "t": f.get("t"), "pls": f.get("pls") or [], "add": f.get("add"),
                        "dur": f.get("dur"), "bpm": f.get("bpm"), "tom": f.get("tom"), "en": esc(f.get("enB")),
                        "voc": voc_de(f), "vocMao": isinstance(f.get("voc"), int), "gen": gen_de(f),
                        "cla": bool(f.get("cla"))})
    out.sort(key=lambda x: -(x["add"] or 0))
    return out


def estado():
    with TR:
        n = len(DB)
        med = sum(1 for f in DB.values() if "bpm" in f)
        voc = sum(1 for f in DB.values() if voc_de(f) is not None)
        gens = sorted({gen_de(f) for f in DB.values() if gen_de(f)}, key=str.lower)
        cla = sum(1 for f in DB.values() if f.get("cla"))
    with TR:
        ncue = sum(1 for f in DB.values() if f.get("cues"))
        semcue = sum(1 for f in DB.values() if "cues" not in f and not f.get("cueErr"))
    return dict(ST, n=n, medidas=med, comVocal=voc, comCue=ncue, semCue=semcue, generos=gens, classicas=cla, xml=str(xml_caminho() or ""),
                xmlTs=_XML_ULT[0],
                sets=[{"id": s["id"], "nome": s["nome"], "n": len(s["ids"]), "ts": s.get("ts"), "auto": s.get("auto")} for s in SETS])


def mexer(c):
    """Classificação à mão: gênero, vocal, clássica."""
    fid = c.get("id")
    with TR:
        f = DB.get(fid)
        if not f:
            return False
        if "gen" in c:
            g = (c.get("gen") or "").strip()
            if g:
                f["gen"] = g
            else:
                f.pop("gen", None)
        if "voc" in c:
            v = c.get("voc")
            if v is None or v == "":
                f.pop("voc", None)
            else:
                f["voc"] = int(v)
        if "cla" in c:
            if c.get("cla"):
                f["cla"] = True
            else:
                f.pop("cla", None)
    gravar()
    return True


# ---------------------------------------------------------------- montar o set
def _cam(t):
    m = re.match(r"(\d+)([AB])", t or "")
    return (int(m.group(1)), m.group(2)) if m else None


def combina(a, b):
    x, y = _cam(a), _cam(b)
    if not x or not y:
        return None
    if x == y:
        return True
    if x[1] == y[1] and (abs(x[0] - y[0]) in (1, 11)):
        return True
    return x[0] == y[0]


def _curva(tipo, x):
    """Energia alvo (1–5) e fração de BPM (0–1) na posição x (0 = começo, 1 = fim)."""
    if tipo == "reta":
        return 3.5, 0.5
    if tipo == "pico":
        return 4.6, 0.85
    pico = 0.7                                       # esquenta → pico (~70%) → fecha
    if x <= pico:
        e = 2.2 + 2.6 * (x / pico) ** 1.2
        b = x / pico
    else:
        e = 4.8 - 1.6 * ((x - pico) / (1 - pico))
        b = 1 - 0.5 * ((x - pico) / (1 - pico))
    return e, b


# ---------------------------------------------------------------- v3.17: data de lançamento
def set_lanc(tem, falta):
    """tem = {nome do arquivo: data do Spotify}; falta = músicas das playlists que ainda não estão no Mac."""
    LANC["tem"] = {k.lower(): v for k, v in (tem or {}).items() if v}
    LANC["falta"] = [x for x in (falta or []) if x.get("lanc")]
    try:
        CASA.mkdir(parents=True, exist_ok=True)
        LANC_ARQ.write_text(json.dumps(LANC, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass


def _lanc_ts(v):
    """'2026-12-02' / '2026-12' / '2026' → (timestamp, só o ano?)."""
    m = re.match(r"(\d{4})(?:-(\d{1,2}))?(?:-(\d{1,2}))?", str(v or "").strip())
    if not m:
        return None, False
    try:
        y, mo, d = int(m.group(1)), int(m.group(2) or 1), int(m.group(3) or 1)
        if y < 1950:
            return None, False
        return time.mktime((y, mo, d, 12, 0, 0, 0, 0, -1)), not m.group(2)
    except Exception:
        return None, False


def lanc_de(f):
    """Data de lançamento: a do Spotify (pelo nome do arquivo) ou a da etiqueta do arquivo."""
    v = LANC["tem"].get(os.path.basename(f.get("p") or "").lower()) or f.get("lancTag") or ""
    ts, so_ano = _lanc_ts(v)
    return ts, so_ano, v


def _recente_lanc(f, dias, agora):
    ts, so_ano, _ = lanc_de(f)
    if not ts:
        return False
    if so_ano and dias < 365:             # só o ano: não dá pra saber se foi há 30 dias
        return False
    return agora - ts < dias * 86400 + (366 * 86400 if so_ano else 0)


def faltam_lancadas(dias):
    agora = time.time()
    out = []
    for x in LANC.get("falta") or []:
        ts, so_ano = _lanc_ts(x.get("lanc"))
        if ts and not so_ano and agora - ts < int(dias or 60) * 86400:
            out.append(dict(x, ts=ts))
    out.sort(key=lambda x: -x["ts"])
    return out


# ---------------------------------------------------------------- v3.27: 🔥 Tracks que fizeram a pista
HIST_ARQ = CASA / "historico.json"     # o que você TOCOU (Rekordbox, Traktor, Serato)
HIST = {"ev": [], "fontes": {}, "ts": 0}
ESQ_DIAS = 120                          # sem tocar há mais disso = esquecida
ESQ_MIN = 3                             # e tocou pelo menos isso


def hist_carregar():
    try:
        d = json.loads(HIST_ARQ.read_text(encoding="utf-8"))
        HIST.update(d)
    except Exception:
        pass


def _idx_musicas():
    """caminho real → id e "artista|título" → id (pra achar a música do histórico na biblioteca)."""
    por_cam, por_nome = {}, {}
    with TR:
        for k, f in DB.items():
            try:
                por_cam[os.path.realpath(f["p"])] = k
            except Exception:
                pass
            t = _norm(re.sub(r"\(.*?\)", "", f.get("t") or ""))
            a = _norm((f.get("a") or "").split(",")[0])
            if t:
                por_nome.setdefault(a + "|" + t, k)
                por_nome.setdefault("|" + t, k)
    return por_cam, por_nome


def _achar(cam, art, tit, pc, pn):
    if cam:
        k = pc.get(os.path.realpath(cam))
        if k:
            return k
        nm = os.path.splitext(os.path.basename(cam))[0]
        if not tit and " - " in nm:
            art, tit = [x.strip() for x in nm.split(" - ", 1)]
        elif not tit:
            tit = nm
    t = _norm(re.sub(r"\(.*?\)", "", tit or ""))
    a = _norm((art or "").split(",")[0])
    return pn.get(a + "|" + t) or (pn.get("|" + t) if t and len(t) > 6 else None)


def _hist_traktor(add):
    n = 0
    for arq in glob.glob(str(Path.home() / "Documents" / "Native Instruments" / "Traktor*" / "History" / "*.nml")):
        try:
            m = re.search(r"(\d{4})_(\d{2})_(\d{2})", os.path.basename(arq))
            ts = time.mktime((int(m.group(1)), int(m.group(2)), int(m.group(3)), 22, 0, 0, 0, 0, -1)) if m else os.path.getmtime(arq)
            import xml.etree.ElementTree as ET
            for e in ET.parse(arq).getroot().iter("ENTRY"):
                loc = e.find("LOCATION")
                cam = ""
                if loc is not None:
                    cam = "/Volumes/%s%s%s" % (loc.get("VOLUME") or "", (loc.get("DIR") or "").replace("/:", "/"), loc.get("FILE") or "")
                    if not os.path.exists(cam):
                        cam = (loc.get("DIR") or "").replace("/:", "/") + (loc.get("FILE") or "")
                add(ts, cam, e.get("ARTIST"), e.get("TITLE"), "Traktor")
                n += 1
        except Exception:
            pass
    return n


def _hist_serato(add):
    n = 0
    for arq in glob.glob(str(Path.home() / "Music" / "_Serato_" / "History" / "Sessions" / "*.session")):
        try:
            b = open(arq, "rb").read()
            ts = os.path.getmtime(arq)
            i = 0
            while True:
                i = b.find(b"pfil", i)
                if i < 0:
                    break
                ln = int.from_bytes(b[i + 4:i + 8], "big")
                if 0 < ln < 4000:
                    cam = b[i + 8:i + 8 + ln].decode("utf-16-be", "ignore")
                    if not cam.startswith("/"):
                        cam = "/" + cam
                    add(ts, cam, "", "", "Serato")
                    n += 1
                i += 8
        except Exception:
            pass
    return n


def _hist_rekordbox(add):
    """O histórico do Rekordbox fica num banco trancado: lê pelo pyrekordbox (instala na 1ª vez)."""
    base = Path.home() / "Library" / "Pioneer" / "rekordbox"
    if not (base / "master.db").exists():
        return 0, ""
    try:
        import pyrekordbox  # noqa
    except ImportError:
        if not _pip("pyrekordbox", "sqlcipher3-wheels", rotulo="o leitor do Rekordbox"):
            return 0, "não consegui instalar o leitor do Rekordbox"
    try:
        from pyrekordbox import Rekordbox6Database
        db = Rekordbox6Database()
        n = 0
        for h in db.get_history():
            try:
                dt = getattr(h, "DateCreated", None) or getattr(h, "created_at", None)
                ts = time.mktime(time.strptime(str(dt)[:10], "%Y-%m-%d")) if dt else 0
            except Exception:
                ts = 0
            try:
                songs = db.get_history_songs(HistoryID=h.ID)
            except Exception:
                songs = []
            for sh in songs:
                c = getattr(sh, "Content", None)
                if c is None:
                    continue
                art = getattr(getattr(c, "Artist", None), "Name", "") if getattr(c, "Artist", None) else ""
                add(ts or time.time(), getattr(c, "FolderPath", "") or "", art, getattr(c, "Title", "") or "", "Rekordbox")
                n += 1
        db.close()
        return n, ""
    except Exception as e:
        return 0, str(e)[:120]


def ler_historicos():
    """Junta o que você tocou no Rekordbox, Traktor e Serato (cada um com o que tiver)."""
    pc, pn = _idx_musicas()
    ev, vis = [], set()
    def add(ts, cam, art, tit, fonte):
        k = _achar(cam, art, tit, pc, pn)
        if not k:
            return
        ch = (k, int(ts // 3600))
        if ch in vis:
            return
        vis.add(ch)
        ev.append([int(ts), k, fonte])
    fontes = {}
    fontes["Traktor"] = {"n": _hist_traktor(add)}
    fontes["Serato"] = {"n": _hist_serato(add)}
    n, err = _hist_rekordbox(add)
    fontes["Rekordbox"] = {"n": n, "erro": err}
    HIST.update(ev=ev, fontes=fontes, ts=time.time())
    try:
        HIST_ARQ.write_text(json.dumps(HIST, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass
    achou = [f for f, v in fontes.items() if v.get("n")]
    if achou:
        log("🔥 Histórico do que você tocou: %d vezes (%s)." % (len(ev), ", ".join("%s %d" % (f, fontes[f]["n"]) for f in achou)))
    return len(ev)


def pista():
    """Quantas vezes cada track entrou nos seus sets (BPM Hunter + o que tocou no Rekordbox/Traktor/Serato)."""
    agora = time.time()
    uso = {}
    def soma(k, ts, de):
        u = uso.setdefault(k, {"n": 0, "ult": 0, "de": set(), "sets": []})
        u["n"] += 1
        u["ult"] = max(u["ult"], ts)
        u["de"].add(de)
    for st in SETS:
        if st.get("auto"):                             # v3.32: rascunho não conta como tocado
            continue
        for k in st.get("ids") or []:
            soma(k, st.get("ts") or 0, "BPM Hunter")
            uso[k]["sets"].append(st.get("nome") or "Set")
    for ts, k, de in HIST.get("ev") or []:
        soma(k, ts, de)
    with TR:
        out = []
        for k, u in uso.items():
            f = DB.get(k)
            if not f:
                continue
            out.append({"id": k, "a": f.get("a") or "", "t": f.get("t") or "", "bpm": f.get("bpm"), "tom": f.get("tom"),
                        "gen": gen_de(f), "n": u["n"], "ult": u["ult"], "de": sorted(u["de"]), "sets": u["sets"][-6:],
                        "esq": u["n"] >= ESQ_MIN and agora - u["ult"] > ESQ_DIAS * 86400})
    out.sort(key=lambda x: (-x["n"], -x["ult"]))
    ano = [x for x in out if agora - x["ult"] < 365 * 86400]
    return {"ok": True, "n": len(out), "sets": sum(1 for s in SETS if not s.get("auto")) + len({int(e[0] // 3600) for e in HIST.get("ev") or []}),
            "esquecidas": [x for x in out if x["esq"]][:150], "top": ano[:60], "todas": out[:400],
            "fontes": HIST.get("fontes") or {}, "lido": HIST.get("ts") or 0, "esqDias": ESQ_DIAS}


def esquecidas_ids():
    try:
        return [x["id"] for x in pista()["esquecidas"]]
    except Exception:
        return []


def montar(prm):
    """prm: dur (min), novas/ale/cla (%), dias, porPasta, gens [], vocs [], semRepetir, curva, bmin, bmax, tom, fixas [ids]."""
    esc = energia_escala()
    agora = time.time()
    dias = int(prm.get("dias") or 30)
    gens = {g.lower() for g in (prm.get("gens") or [])}
    vocs = set(int(v) for v in (prm.get("vocs") or []))
    bmin, bmax = float(prm.get("bmin") or 0), float(prm.get("bmax") or 0)
    excluir = set(prm.get("excluir") or [])        # v3.17: ➕ continuar o set (as que já estão)
    with TR:
        todas = []
        for k, f in DB.items():
            if k in excluir or not os.path.exists(f.get("p") or ""):
                continue
            g = gen_de(f).lower()
            if gens and g and not any(x in g for x in gens):
                continue
            v = voc_de(f)
            if vocs and v is not None and v not in vocs:
                continue
            if bmin and f.get("bpm") and f["bpm"] < bmin - 2:
                continue
            if bmax and f.get("bpm") and f["bpm"] > bmax + 2:
                continue
            todas.append(dict(f, id=k, en=esc(f.get("enB"))))
    if not todas:
        return {"ok": False, "msg": "Nenhuma música passa nesses filtros. Afrouxe o gênero, o vocal ou o BPM."}
    durT = int(prm.get("dur") or 90) * 60
    med = sum((f.get("dur") or 240) for f in todas) / len(todas)
    alvoN = max(3, int(round(durT / max(120, med))))
    pct = {"nova": float(prm.get("novas") or 0), "ale": float(prm.get("ale") or 0), "cla": float(prm.get("cla") or 0)}
    soma = sum(pct.values()) or 1
    cla = [f for f in todas if f.get("cla")]
    tipo = prm.get("novTipo") or "baixadas"          # v3.17: baixadas | lancadas | duas
    diasL = int(prm.get("diasL") or 60)

    def eh_nova(f):
        b = agora - (f.get("add") or 0) < dias * 86400
        if tipo == "baixadas":
            return b
        lc = _recente_lanc(f, diasL, agora)
        return lc if tipo == "lancadas" else (b or lc)
    novas = [f for f in todas if not f.get("cla") and eh_nova(f)]
    idn = {f["id"] for f in novas}
    resto = [f for f in todas if not f.get("cla") and f["id"] not in idn]
    # aleatórias: até N de cada pasta antiga
    por_pasta = {}
    for f in resto:
        por_pasta.setdefault((f.get("pls") or ["?"])[0], []).append(f)
    npp = int(prm.get("porPasta") or 2)
    ale = []
    for pl, lst in por_pasta.items():
        random.shuffle(lst)
        ale += lst[:npp]
    random.shuffle(cla)
    random.shuffle(novas)
    random.shuffle(ale)
    quero = {k: (max(1, int(round(alvoN * v / soma))) if v > 0 else 0) for k, v in pct.items()}
    fixas = set(prm.get("fixas") or [])
    esc_ = []
    usados, artistas = set(), set()
    sem_rep = prm.get("semRepetir", True)
    if sem_rep:
        artistas |= {_norm(a) for a in (prm.get("artEx") or []) if a}

    def pega(lst, n, orig):
        for f in lst:
            if n <= 0:
                break
            if f["id"] in usados:
                continue
            art = _norm((f.get("a") or "").split(",")[0])
            if sem_rep and art and art in artistas:
                continue
            usados.add(f["id"])
            if art:
                artistas.add(art)
            esc_.append(dict(f, orig=orig))
            n -= 1
        return n

    for f in todas:                      # as que você travou ficam
        if f["id"] in fixas:
            usados.add(f["id"])
            esc_.append(dict(f, orig="fixa"))
    if prm.get("volta"):                 # v3.27: 🔥 trazer de volta 1 esquecida a cada 10
        eids = esquecidas_ids()
        pos = {k: i for i, k in enumerate(eids)}
        esq = sorted((f for f in todas if f["id"] in pos), key=lambda f: pos[f["id"]])
        pega(esq, max(1, alvoN // 10), "volta")
    sobra = pega(novas, quero["nova"], "nova")
    sobra += pega(ale, quero["ale"], "ale")
    sobra += pega(cla, quero["cla"], "cla")
    if sobra > 0:                         # faltou de algum tipo: completa com o que tiver
        pega(novas + ale + resto, sobra, "ale")
    if prm.get("_cru"):
        return esc_
    ordem = ordenar(esc_, prm.get("curva") or "arco", bmin, bmax, bool(prm.get("tom", True)))
    return {"ok": True, "faixas": [_saida(f) for f in ordem]}


def continuar(prm, ids, mins, onde):
    """v3.17: mais N min no MESMO set — busca músicas novas sem mexer nas que já estão."""
    esc = energia_escala()
    with TR:
        ja = [dict(DB[k], id=k, en=esc(DB[k].get("enB"))) for k in ids if k in DB]
    p = dict(prm or {}, dur=int(mins or 30), excluir=list(ids), artEx=[(f.get("a") or "").split(",")[0] for f in ja],
             fixas=[], _cru=True)
    novas = montar(p)
    if isinstance(novas, dict):
        return novas
    if not novas:
        return {"ok": False, "msg": "Não achei mais músicas nesses filtros que ainda não estão no set."}
    tom = bool(p.get("tom", True))
    if onde == "comeco":
        ponta = ja[0] if ja else None
        ordem = ordenar(novas, "reta", 0, 0, tom, ant0=ponta)
        ordem.reverse()                          # a última das novas encaixa na 1ª do set
    else:
        ponta = ja[-1] if ja else None
        b = (ponta or {}).get("bpm")
        ordem = ordenar(novas, "reta", (b - 1) if b else 0, (b + 3) if b else 0, tom, ant0=ponta)
    for f in ordem:
        f["orig"] = f.get("orig") or "ale"
    return {"ok": True, "faixas": [dict(_saida(f), mais=1) for f in ordem], "onde": onde}


def ordenar(lst, curva, bmin, bmax, tom, ant0=None):
    if not lst:
        return []
    bpms = [f["bpm"] for f in lst if f.get("bpm")]
    lo = bmin or (min(bpms) if bpms else 120)
    hi = bmax or (max(bpms) if bpms else 128)
    rest = list(lst)
    out = []
    n = len(rest)
    while rest:
        x = len(out) / max(1, n - 1)
        e_al, b_fr = _curva(curva, x)
        b_al = lo + (hi - lo) * b_fr
        ant = out[-1] if out else ant0
        def custo(f):
            c = abs((f.get("en") or 3) - e_al)
            if f.get("bpm"):
                c += abs(f["bpm"] - b_al) / 3.0
                if ant and ant.get("bpm"):
                    c += max(0, abs(f["bpm"] - ant["bpm"]) - 3) / 2.0
            else:
                c += 1.0
            if tom and ant:
                ok = combina(ant.get("tom"), f.get("tom"))
                c += 0 if ok else (1.6 if ok is False else 0.6)
            return c + random.random() * 0.3
        f = min(rest, key=custo)
        rest.remove(f)
        out.append(f)
    return out


def _saida(f):
    return {"id": f["id"], "a": f.get("a"), "t": f.get("t"), "pls": f.get("pls") or [], "dur": f.get("dur"),
            "bpm": f.get("bpm"), "tom": f.get("tom"), "en": f.get("en"), "voc": voc_de(f), "gen": gen_de(f),
            "cla": bool(f.get("cla")), "orig": f.get("orig"), "add": f.get("add"), "lanc": lanc_de(f)[2]}


def trocar(prm, ids, pos):
    """Troca a música da posição pos por outra parecida (BPM, tom, energia, vocal), que não esteja no set."""
    esc = energia_escala()
    with TR:
        cur = DB.get(ids[pos])
        if not cur:
            return None
        ant = DB.get(ids[pos - 1]) if pos > 0 else None
        cand = []
        for k, f in DB.items():
            if k in ids or not os.path.exists(f.get("p") or ""):
                continue
            c = abs((esc(f.get("enB")) or 3) - (esc(cur.get("enB")) or 3))
            if f.get("bpm") and cur.get("bpm"):
                c += abs(f["bpm"] - cur["bpm"]) / 3
            else:
                c += 1
            if ant:
                ok = combina(ant.get("tom"), f.get("tom"))
                c += 0 if ok else 1
            if (voc_de(f) or 0) != (voc_de(cur) or 0):
                c += 0.7
            g1, g2 = gen_de(f).lower(), gen_de(cur).lower()
            if g1 and g2 and g1 != g2:
                c += 1
            cand.append((c + random.random() * 0.8, k))
    if not cand:
        return None
    cand.sort()
    k = cand[0][1]
    with TR:
        f = dict(DB[k], id=k, en=esc(DB[k].get("enB")), orig="troca")
    return _saida(f)


def salvar_set(nome, ids, prm, sid=None, auto=None):
    nome = (nome or "Set").strip()[:80]
    r = _rascunho(auto)
    if r is not None and not (sid and any(x["id"] == sid for x in SETS)):
        sid = r["id"]                                  # o rascunho vira o set (aproveita a cópia da Mesa)
        r = None
    elif r is not None:
        SETS.remove(r)
    s = next((x for x in SETS if x["id"] == sid), None) if sid else None
    if s is None:
        s = {"id": hashlib.sha1(("%s%f" % (nome, time.time())).encode()).hexdigest()[:10]}
        SETS.insert(0, s)
    s.update(nome=nome, ids=list(ids), prm=prm or {}, ts=time.time())
    s.pop("auto", None)
    gravar_sets()
    threading.Thread(target=copiar_mesa, args=(s["id"], nome, list(ids), r and r["id"]), daemon=True).start()
    return s["id"]


# ---------------------------------------------------------------- v3.32: salva sozinho
# A pedido do Vitor: "os 2 últimos sets são salvos automaticamente na Mesa, mesmo que você esqueça de salvar".
# O que está na tela vira um rascunho (auto=True) — NUNCA grava por cima de um set que você salvou.
AUTO_QTD = 2
AUTO_ESPERA = 60       # segundos sem mexer antes de copiar as músicas pra Mesa
_AUTO_T = {}


def _rascunho(aid):
    return next((x for x in SETS if x["id"] == aid and x.get("auto")), None) if aid else None


def salvar_auto(nome, ids, prm, aid=None):
    nome = (nome or "Set").strip()[:80]
    s = _rascunho(aid)
    if s is None:
        s = {"id": hashlib.sha1(("auto%s%f" % (nome, time.time())).encode()).hexdigest()[:10], "auto": True}
        SETS.insert(0, s)
    s.update(nome=nome, ids=list(ids), prm=prm or {}, ts=time.time())
    for x in sorted([x for x in SETS if x.get("auto")], key=lambda x: -(x.get("ts") or 0))[AUTO_QTD:]:
        SETS.remove(x)
    gravar_sets()
    _auto_agenda(s["id"], AUTO_ESPERA)
    return s["id"]


def _auto_agenda(aid, seg):
    t = _AUTO_T.pop(aid, None)
    if t:
        t.cancel()
    t = threading.Timer(seg, _auto_mesa, args=(aid,))
    t.daemon = True
    _AUTO_T[aid] = t
    t.start()


def _auto_mesa(aid):
    _AUTO_T.pop(aid, None)
    s = _rascunho(aid)                                 # já salvou à mão ou apagou = não copia
    if s:
        copiar_mesa(aid, s["nome"] + " (automático)", list(s["ids"]), ts=s.get("ts"))


def auto_pendente():
    """Fechou o BPM Hunter antes de copiar: termina na próxima vez que abrir."""
    try:
        reg = json.loads(MESA_ARQ.read_text(encoding="utf-8"))
    except Exception:
        reg = {}
    for s in sorted(SETS, key=lambda x: -(x.get("ts") or 0))[:MESA_QTD]:
        if s.get("auto") and (reg.get(s["id"]) or {}).get("ts", 0) < (s.get("ts") or 0):
            _auto_agenda(s["id"], 30)


# ---------------------------------------------------------------- v3.17: cópia dos 2 últimos sets na Mesa
MESA_NOME = "BPM Hunter – Sets"
MESA_QTD = 2
_MESA_TR = threading.Lock()


def _nome_arq(s):
    return re.sub(r'[\\/:*?"<>|]+', " ", s or "").strip()[:110]


def _tags_dj(p, f):
    """v3.29: BPM e tom DENTRO do arquivo copiado (vale em qualquer programa e computador). Só o que falta;
    a música original não é mexida."""
    bpm, tom = f.get("bpm"), CAM_TOM.get(str(f.get("tom") or "").upper(), "")
    if not bpm and not tom:
        return
    try:
        from mutagen import File as MF
        from mutagen.id3 import TBPM, TKEY, ID3
        m = MF(p)
        if m is None:
            return
        ext, mudou = os.path.splitext(p)[1].lower(), False
        if ext in (".mp3", ".aif", ".aiff", ".wav"):
            if m.tags is None:
                m.add_tags()
            if not isinstance(m.tags, ID3):
                return
            if bpm and not m.tags.getall("TBPM"):
                m.tags.add(TBPM(encoding=3, text=str(int(round(float(bpm)))))); mudou = True
            if tom and not m.tags.getall("TKEY"):
                m.tags.add(TKEY(encoding=3, text=tom)); mudou = True
        elif ext == ".flac":
            if bpm and not m.get("bpm"):
                m["bpm"] = str(int(round(float(bpm)))); mudou = True
            if tom and not m.get("initialkey"):
                m["initialkey"] = tom; mudou = True
        elif ext == ".m4a":
            if bpm and not (m.tags or {}).get("tmpo"):
                m["tmpo"] = [int(round(float(bpm)))]; mudou = True
        if mudou:
            m.save()
    except Exception:
        pass


def _disco_mac():
    """Nome do disco do Mac (o Traktor guarda o caminho como "Macintosh HD/:Users/:…")."""
    for d in glob.glob("/Volumes/*"):
        try:
            if os.path.realpath(d) == "/":
                return os.path.basename(d)
        except Exception:
            pass
    return "Macintosh HD"


# tom no Traktor: 0–11 = dó maior … si maior, 12–23 = dó menor … si menor
_TK_NOTA = {"C": 0, "Db": 1, "C#": 1, "D": 2, "Eb": 3, "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7, "Ab": 8, "A": 9, "Bb": 10, "B": 11}


def _mesa_xml(pasta, nome, itens):
    L = ['<?xml version="1.0" encoding="UTF-8"?>', '<DJ_PLAYLISTS Version="1.0.0">',
         '  <PRODUCT Name="BPM Hunter" Version="1" Company="BPM Hunter"/>', '  <COLLECTION Entries="%d">' % len(itens)]
    for n, (f, p) in enumerate(itens, 1):
        L += _rb_track(n, f, str(p))
    L += ["  </COLLECTION>", "  <PLAYLISTS>", '    <NODE Type="0" Name="ROOT" Count="1">',
          '      <NODE Name=%s Type="1" KeyType="0" Entries="%d">' % (_x(nome), len(itens))]
    L += ['        <TRACK Key="%d"/>' % n for n in range(1, len(itens) + 1)]
    L += ["      </NODE>", "    </NODE>", "  </PLAYLISTS>", "</DJ_PLAYLISTS>", ""]
    return "\n".join(L)


def _mesa_nml(pasta, nome, itens, vol):
    """Playlist do Traktor (.nml) com BPM, tom, estrelas e hot cues."""
    col, pl = [], []
    for f, p in itens:
        d = "/:" + "".join(x + "/:" for x in p.parent.parts[1:])
        L = ["<ENTRY TITLE=%s ARTIST=%s>" % (_x(f.get("t") or p.stem), _x(f.get("a") or "")),
             "<LOCATION DIR=%s FILE=%s VOLUME=%s VOLUMEID=%s></LOCATION>" % (_x(d), _x(p.name), _x(vol), _x(vol))]
        tom = CAM_TOM.get(str(f.get("tom") or "").upper(), "")
        inf = {"GENRE": gen_de(f), "PLAYTIME": int(f.get("dur") or 0)}
        if f.get("label"):
            inf["LABEL"] = f["label"]
        if tom:
            inf["KEY"] = tom
        if f.get("est"):
            inf["RANKING"] = {1: 51, 2: 102, 3: 153, 4: 204, 5: 255}.get(int(f["est"]), 0)
        L.append("<INFO " + " ".join("%s=%s" % (a, _x(v)) for a, v in inf.items()) + "></INFO>")
        if f.get("bpm"):
            L.append('<TEMPO BPM="%.6f" BPM_QUALITY="100.000000"></TEMPO>' % float(f["bpm"]))
        nota = _TK_NOTA.get(tom.rstrip("m"))
        if nota is not None:
            L.append('<MUSICAL_KEY VALUE="%d"></MUSICAL_KEY>' % (nota + (12 if tom.endswith("m") else 0)))
        for c in f.get("cues") or []:
            L.append('<CUE_V2 NAME=%s DISPL_ORDER="0" TYPE="0" START="%.6f" LEN="0.000000" REPEATS="-1" HOTCUE="%d"></CUE_V2>' % (
                _x(CUE_NOMES[c["n"] % 5]), c["t"] * 1000, c["n"]))
        L.append("</ENTRY>")
        col += L
        pl.append('<ENTRY><PRIMARYKEY TYPE="TRACK" KEY=%s></PRIMARYKEY></ENTRY>' % _x(vol + d + p.name))
    return "\n".join(['<?xml version="1.0" encoding="UTF-8" standalone="no" ?>', '<NML VERSION="19">',
                      '<HEAD COMPANY="www.native-instruments.com" PROGRAM="Traktor"></HEAD>', '<COLLECTION ENTRIES="%d">' % len(itens)]
                     + col + ["</COLLECTION>", '<PLAYLISTS><NODE TYPE="FOLDER" NAME="$ROOT"><SUBNODES COUNT="1">',
                              '<NODE TYPE="PLAYLIST" NAME=%s>' % _x(nome),
                              '<PLAYLIST ENTRIES="%d" TYPE="LIST" UUID="%s">' % (len(itens), hashlib.md5((str(pasta) + nome).encode("utf-8")).hexdigest())]
                     + pl + ["</PLAYLIST></NODE></SUBNODES></NODE></PLAYLISTS>", "</NML>", ""])


MESA_LEIA = """BPM HUNTER - ESTA PASTA É A CÓPIA DO SET

ESQUECEU O PENDRIVE?
Copie esta pasta inteira pra qualquer pendrive. No CDJ, navegue pela pasta: as músicas estão numeradas na ordem do set.
(Forma de onda pronta e hot cues no CDJ só com o pendrive exportado pelo Rekordbox.)

TOCAR NO TRAKTOR (neste Mac)
Botão direito em Playlists > Import Playlist > Traktor.nml

TOCAR NO REKORDBOX (neste Mac)
Preferências > Avançado > Banco de dados > rekordbox xml > escolha o Rekordbox.xml desta pasta.
(Se o BPM Hunter já está ligado no seu Rekordbox, o set já está lá.)

EM OUTRO COMPUTADOR
Arraste as músicas desta pasta pro programa. O BPM e o tom vão dentro de cada música; os hot cues, não.
"""


def _mesa_dj(pasta, nome, arqs):
    """v3.29: Rekordbox.xml + Traktor.nml + COMO USAR.txt na pasta da Mesa. arqs = {id: arquivo} na ordem."""
    with TR:
        itens = [(dict(DB[k]), pasta / a) for k, a in arqs.items() if k in DB and (pasta / a).exists()]
    for arq, txt in (("Rekordbox.xml", _mesa_xml(pasta, nome, itens)), ("Traktor.nml", _mesa_nml(pasta, nome, itens, _disco_mac())),
                     ("COMO USAR.txt", MESA_LEIA)):
        q = pasta / arq
        try:
            if q.exists() and q.read_text(encoding="utf-8") == txt:
                continue                               # igual: não regrava (o iCloud não sobe de novo)
        except Exception:
            pass
        q.write_text(txt, encoding="utf-8")


def mesa_atualizar():
    """Refaz os arquivos do Rekordbox/Traktor das cópias que já estão na Mesa (ex.: hot cues marcados depois)."""
    if not _MESA_TR.acquire(blocking=False):
        return
    try:
        if not MESA_ARQ.exists():
            return
        for v in json.loads(MESA_ARQ.read_text(encoding="utf-8")).values():
            q = Path.home() / "Desktop" / MESA_NOME / (v.get("pasta") or "-")
            if v.get("pasta") and q.is_dir():
                _mesa_dj(q, v.get("nome") or "Set", v.get("arqs") or {})
    except Exception as e:
        log("⚠ Não atualizei a cópia da Mesa: %s" % e)
    finally:
        _MESA_TR.release()


def copiar_mesa(sid, nome, ids, tirar=None, ts=None):
    """Pasta na Mesa do Mac com os arquivos numerados na ordem do set (copia pro pendrive e toca).
    Ficam só os 2 últimos sets; com o iCloud "Mesa e Documentos" ligado vai pra nuvem."""
    with _MESA_TR:
        try:
            raiz = Path.home() / "Desktop" / MESA_NOME
            raiz.mkdir(parents=True, exist_ok=True)
            try:
                reg = json.loads(MESA_ARQ.read_text(encoding="utf-8"))
            except Exception:
                reg = {}
            fora = reg.pop(tirar, None) if tirar else None
            if fora and fora.get("pasta") and (raiz / fora["pasta"]).parent == raiz:
                shutil.rmtree(raiz / fora["pasta"], ignore_errors=True)   # rascunho do set que você acabou de salvar
            velho = reg.get(sid) or {}
            pasta = raiz / _nome_arq(time.strftime("%Y-%m-%d") + " " + (nome or "Set"))
            usadas = {v.get("pasta") for k, v in reg.items() if k != sid}
            base, n = pasta.name, 2
            while pasta.name in usadas:                # v3.32: dois sets com o mesmo nome no mesmo dia
                pasta = raiz / ("%s (%d)" % (base, n))
                n += 1
            vp = raiz / velho["pasta"] if velho.get("pasta") else None
            if vp and vp.exists() and vp != pasta:
                os.replace(vp, pasta)                  # mudou o nome do set: aproveita o que já foi copiado
            pasta.mkdir(parents=True, exist_ok=True)
            antes = {}                                 # fid -> arquivo que já está lá
            for fid, arq in (velho.get("arqs") or {}).items():
                if (pasta / arq).exists():
                    antes[fid] = pasta / arq
            with TR:
                fs = [(k, DB[k]) for k in ids if k in DB]
            novos, linhas, tmp = {}, ["#EXTM3U"], []
            for i, (k, f) in enumerate(fs, 1):
                src = f.get("p") or ""
                if not os.path.exists(src):
                    continue
                ext = os.path.splitext(src)[1]
                arq = _nome_arq("%02d - %s - %s" % (i, f.get("a") or "", f.get("t") or "")) + ext
                if k in antes:
                    t = pasta / (".mv%d%s" % (i, ext))
                    os.replace(antes[k], t)
                    tmp.append((t, pasta / arq))
                else:
                    tmp.append((None, pasta / arq, src))
                novos[k] = arq
                linhas.append("#EXTINF:%d,%s - %s" % (f.get("dur") or 0, f.get("a") or "", f.get("t") or ""))
                linhas.append(arq)
            for x in tmp:
                if x[0] is not None:
                    os.replace(x[0], x[1])
            n_cop = 0
            for x in tmp:
                if x[0] is None and not x[1].exists():
                    shutil.copy2(x[2], x[1])
                    n_cop += 1
            for k, arq in novos.items():               # v3.29: BPM e tom dentro da cópia
                if (pasta / arq).exists():
                    _tags_dj(str(pasta / arq), DB.get(k) or {})
            manter = set(novos.values()) | {"set.m3u8"}
            for q in pasta.iterdir():                  # tira o que saiu do set
                if q.is_file() and q.name not in manter and (q.suffix.lower() in AUDIO or q.name.startswith(".mv")):
                    q.unlink()
            (pasta / "set.m3u8").write_text("\n".join(linhas) + "\n", encoding="utf-8")
            try:
                _mesa_dj(pasta, nome or "Set", novos)
            except Exception as e:
                log("⚠ A cópia da Mesa ficou sem o arquivo do Rekordbox/Traktor: %s" % e)
            reg[sid] = {"pasta": pasta.name, "arqs": novos, "ts": ts or time.time(), "nome": nome}
            ordem = sorted(reg.items(), key=lambda kv: -kv[1].get("ts", 0))
            for k, v in ordem[MESA_QTD:]:              # só os 2 últimos
                q = raiz / v.get("pasta", "")
                if v.get("pasta") and q.exists() and q.parent == raiz:
                    shutil.rmtree(q, ignore_errors=True)
                reg.pop(k, None)
            MESA_ARQ.write_text(json.dumps(reg, ensure_ascii=False), encoding="utf-8")
            log("🖥 Cópia do set na Mesa: %s (%d músicas%s)" % (pasta.name, len(novos), ", %d copiadas agora" % n_cop if n_cop else ""))
        except Exception as e:
            log("⚠ Não consegui copiar o set pra Mesa: %s" % e)


def abrir_set(sid):
    s = next((x for x in SETS if x["id"] == sid), None)
    if not s:
        return None
    esc = energia_escala()
    out = []
    with TR:
        for k in s["ids"]:
            f = DB.get(k)
            if f:
                out.append(_saida(dict(f, id=k, en=esc(f.get("enB")), orig="")))
    return {"id": s["id"], "nome": s["nome"], "auto": s.get("auto"), "prm": s.get("prm") or {}, "faixas": out}


def apagar_set(sid):
    SETS[:] = [x for x in SETS if x["id"] != sid]
    gravar_sets()


def exportar(nome, ids):
    """Cria a playlist .m3u8 em ~/Music/BPM Hunter/Sets (o Rekordbox e o Serato importam)."""
    pasta = _PASTA[0] / "Sets"
    pasta.mkdir(parents=True, exist_ok=True)
    arq = pasta / (re.sub(r'[\\/:*?"<>|]+', " ", nome or "Set").strip() + ".m3u8")
    linhas = ["#EXTM3U"]
    with TR:
        for k in ids:
            f = DB.get(k)
            if f:
                linhas.append("#EXTINF:%d,%s - %s" % (f.get("dur") or 0, f.get("a") or "", f.get("t") or ""))
                linhas.append(f["p"])
    arq.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return str(arq)


def caminho(fid):
    with TR:
        f = DB.get(fid)
        return f.get("p") if f else None


# ---------------------------------------------------------------- v3.27: 💾 pendrive "pasta" (sem Rekordbox)
def pendrive_volumes():
    """Pendrives/HDs externos ligados no Mac (fora o disco do sistema)."""
    out = []
    for d in sorted(glob.glob("/Volumes/*")):
        try:
            if os.path.realpath(d) == "/" or not os.path.isdir(d) or not os.access(d, os.W_OK):
                continue
            st = shutil.disk_usage(d)
            out.append({"p": d, "nome": os.path.basename(d), "livre": st.free, "tot": st.total})
        except Exception:
            pass
    return out


def pendrive(nome, ids, vol):
    """Copia o set pro pendrive: /BPM Hunter/<set>/01 - Artista - Música.mp3 (o CDJ navega por pasta)."""
    if not vol or not os.path.isdir(vol) or os.path.realpath(vol) == "/":
        return {"ok": False, "msg": "Escolha um pendrive."}
    pasta = os.path.join(vol, "BPM Hunter", _nome_arq(nome or "Set"))
    os.makedirs(pasta, exist_ok=True)
    with TR:
        fs = [DB.get(k) for k in ids]
    fs = [f for f in fs if f and os.path.exists(f.get("p") or "")]
    precisa = sum(os.path.getsize(f["p"]) for f in fs)
    if shutil.disk_usage(vol).free < precisa + 20 * 1024 * 1024:
        return {"ok": False, "msg": "Não cabe no pendrive (precisa de %.0f MB)." % (precisa / 1048576)}
    lst = []
    for i, f in enumerate(fs, 1):
        ext = os.path.splitext(f["p"])[1]
        nm = "%02d - %s" % (i, _nome_arq(("%s - %s" % (f.get("a"), f.get("t"))) if f.get("a") else (f.get("t") or os.path.basename(f["p"]))))
        dst = os.path.join(pasta, nm + ext)
        if not os.path.exists(dst) or os.path.getsize(dst) != os.path.getsize(f["p"]):
            shutil.copy2(f["p"], dst)
        lst.append(nm + ext)
    try:
        with open(os.path.join(pasta, "set.m3u8"), "w", encoding="utf-8") as fh:
            fh.write("#EXTM3U\n" + "\n".join(lst) + "\n")
    except Exception:
        pass
    log("💾 Set “%s” no pendrive %s: %d músicas (pasta BPM Hunter › %s)." % (nome, os.path.basename(vol), len(lst), os.path.basename(pasta)))
    return {"ok": True, "n": len(lst), "pasta": pasta}
