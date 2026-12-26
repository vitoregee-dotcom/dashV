#!/usr/bin/env python3
# BPM Hunter — v1.0
# Seu organizador de músicas pra montar os sets: lê as playlists do Spotify,
# mostra o que você já tem na pasta e o que falta, e baixa o que falta do MuzJet
# (a sua conta paga). Roda no SEU Mac: abre a interface no navegador e uma janela
# separada onde você entra no Spotify e no MuzJet uma vez (o login fica guardado).
#
# Uso:  ./abrir.command        (ou: .venv/bin/python bpm_hunter.py)
#       --csv pasta   usa CSVs do exportify.app em vez de ler o Spotify
#       --demo        só a interface, com músicas de exemplo (pra ver a cara)

import argparse, csv, json, os, queue, random, re, subprocess, sys, threading, time, traceback, unicodedata, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

VERSAO = "3.46"
AQUI = Path(__file__).resolve().parent
CASA = Path.home() / ".bpm-hunter"
PERFIL = CASA / "perfil-navegador"          # guarda os logins (Spotify e MuzJet)
DIAG = CASA / "diagnostico"                 # páginas salvas quando algo não dá certo
PASTA_PADRAO = Path.home() / "Music" / "BPM Hunter"
MUZJET = "https://srv.muzjet.com/"
PORTA = 8765

try:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import sets as SETS_MOD   # v3.0: 🎛 Sets
except Exception as _e:
    SETS_MOD = None
    print("sets.py não carregou:", _e)

try:
    import radar as RADAR_MOD   # v3.25: 📡 Radar
except Exception as _e:
    RADAR_MOD = None
    print("radar.py não carregou:", _e)

try:
    from playwright.sync_api import sync_playwright, TimeoutError as PWTimeout
except ImportError:
    sync_playwright = None
    class PWTimeout(Exception):
        pass

# estado compartilhado com a interface
EST = {
    "versao": VERSAO, "pasta": "", "spotify": "desligado", "muzjet": "desligado",
    "aviso": "", "ocupado": "", "playlists": [], "log": [], "prog": None,
    "auto": True, "intervalo": 10, "ignorar": [], "extras": [], "proxima": 0, "ultima": 0,
    "varr": {}, "varrRel": None, "varrOlhando": False, "arr": None,   # v3.18: autorização da varredura e o relatório dela
}
CFG_ARQ = CASA / "config.json"
PERFIL = [""]    # v3.4: perfil do Chrome onde o painel abre ("" = ainda não escolheu, "padrao" = navegador padrão)
NAO_ACHOU = {}   # "artista|titulo" -> quando não achou (o automático não tenta de novo por 24 h)


def chave(m):
    return (m["artista"].split(",")[0] + "|" + m["titulo"]).lower()


def cfg_ler():
    try:
        c = json.loads(CFG_ARQ.read_text(encoding="utf-8"))
    except Exception:
        c = {}
    EST["auto"] = c.get("auto", True)
    EST["intervalo"] = int(c.get("intervalo") or 10)
    EST["ignorar"] = c.get("ignorar") or []
    EST["extras"] = c.get("extras") or []
    EST["varr"] = c.get("varr") or {}
    PERFIL[0] = c.get("perfil") or ""
    NAO_ACHOU.update(c.get("nao_achou") or {})


def cfg_gravar():
    agora = time.time()
    for k in [k for k, t in NAO_ACHOU.items() if agora - t > 30 * 86400]:
        del NAO_ACHOU[k]
    try:
        CASA.mkdir(parents=True, exist_ok=True)
        CFG_ARQ.write_text(json.dumps({"auto": EST["auto"], "intervalo": EST["intervalo"],
                                       "ignorar": EST["ignorar"], "extras": EST["extras"], "varr": EST["varr"], "perfil": PERFIL[0], "nao_achou": NAO_ACHOU}, ensure_ascii=False), encoding="utf-8")
    except Exception as e:
        print("não gravei a config:", e)
TRAVA = threading.Lock()
PAUSA = threading.Event()   # v3.38: "Fazer agora": para o que está fazendo, faz o outro e depois volta


class Fila:
    """v3.38: a fila de trabalhos, que dá pra ver e mudar a ordem no painel."""
    NOMES = {"atualizar": "Ler as playlists do Spotify", "organizar": "Procurar no Mac as músicas das playlists",
             "arrumar": "Arrumar as músicas do Mac", "autorizar": "Arrumar as músicas do Mac", "desarrumar": "Desfazer a arrumação", "consertar": "Devolver os artistas e as versões", "devolver_gen": "Devolver os gêneros que eu troquei",
             "conferir": "Conferir a pasta", "baixar": "Baixar músicas", "baixa_auto": "Baixar o que falta (automático)",
             "radar": "Olhar o Radar", "radar_baixar": "Baixar do Radar", "agora": "Conferir o Spotify e baixar o novo", "varredura": "Olhar as músicas do Mac"}

    def __init__(self):
        self.L, self.c, self.n, self.agora = [], threading.Condition(), 0, None

    def put(self, c, pos=None):
        c = dict(c)
        with self.c:
            if c.get("acao") in ("atualizar", "arrumar", "autorizar", "baixa_auto", "radar", "agora", "organizar") and \
                    any(self.NOMES.get(x["acao"]) == self.NOMES.get(c["acao"]) for x in self.L):
                return                       # já está na fila
            self.n += 1
            c["_id"] = self.n
            if pos is None:
                pos = len(self.L)
                # ler as playlists é o mais demorado e o menos urgente: o que você clica passa na frente dela
                if c.get("acao") not in ("atualizar", "baixa_auto", "agora"):
                    while pos > 0 and self.L[pos - 1].get("acao") in ("atualizar", "baixa_auto", "agora"):
                        pos -= 1
            self.L.insert(pos, c)
            self.c.notify()

    def get(self, timeout=None):
        with self.c:
            if not self.L:
                self.c.wait(timeout)
            if not self.L:
                raise queue.Empty
            return self.L.pop(0)

    def get_nowait(self):
        return self.get(0)

    def empty(self):
        return not self.L

    def lista(self):
        with self.c:
            return [{"id": x["_id"], "ac": x["acao"], "n": self.NOMES[x["acao"]]} for x in self.L if x.get("acao") in self.NOMES]

    def mexe(self, i, o):
        """o: agora (1º da fila) | sobe | desce | tira"""
        with self.c:
            k = next((k for k, x in enumerate(self.L) if x["_id"] == i), None)
            if k is None:
                return False
            x = self.L.pop(k)
            if o != "tira":
                self.L.insert({"agora": 0, "sobe": max(0, k - 1), "desce": k + 1}.get(o, k), x)
            elif x["acao"] in ("arrumar", "autorizar"):
                EST["varr"].pop("pend", None)
                muda(arr=None)
                cfg_gravar()
            return True


CMDS = Fila()
CONTINUA = ("atualizar", "arrumar", "autorizar", "baixar", "baixa_auto", "organizar", "agora", "consertar", "devolver_gen")     # dá pra pausar e continuar depois
PARAR = threading.Event()
FECHAR = threading.Event()


def log(*a):
    txt = " ".join(str(x) for x in a)
    print(txt, flush=True)
    try:  # v1.4: tudo também vai pra ~/.bpm-hunter/log.txt (pra saber o que houve)
        CASA.mkdir(parents=True, exist_ok=True)
        with open(CASA / "log.txt", "a", encoding="utf-8") as f:
            f.write(time.strftime("%d/%m %H:%M:%S ") + txt.strip() + "\n")
    except Exception:
        pass
    with TRAVA:
        EST["log"].append({"t": time.strftime("%H:%M:%S"), "m": txt.strip()})
        EST["log"] = EST["log"][-300:]


def muda(**kw):
    with TRAVA:
        EST.update(kw)


# ---------------------------------------------------------------- utilidades
def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()

LIXO = re.compile(r"\s*[\(\[][^)\]]*(remaster|version|edit|mono|stereo|live|ao vivo|feat|ft\.|with|from|deluxe|bonus)[^)\]]*[\)\]]", re.I)

def limpa_titulo(t):
    t = LIXO.sub("", t or "")
    t = re.sub(r"\s+-\s+.*(remaster|version|edit|mix|live|ao vivo).*$", "", t, flags=re.I)
    return t.strip()

def palavras(s):
    return [w for w in norm(s).split() if len(w) > 1]

def nota(texto, titulo, artista):
    """0..1: quanto o texto bate com título + artista."""
    tx = set(palavras(texto))
    tt, ta = palavras(limpa_titulo(titulo)), palavras(artista)
    if not tt:
        return 0
    pt = sum(1 for w in tt if w in tx) / len(tt)
    pa = (sum(1 for w in ta if w in tx) / len(ta)) if ta else 0.5
    return pt * 0.7 + pa * 0.3

def nome_arquivo(s):
    s = re.sub(r'[\\/:*?"<>|]+', " ", s).strip()
    return re.sub(r"\s+", " ", s)[:150] or "musica"

def pausa(a=1.5, b=3.5):
    time.sleep(random.uniform(a, b))

def pergunta(txt):
    try:
        return input(txt)
    except EOFError:
        return ""


FAKE_DRM_JS = r"""(()=>{try{if(!/spotify\.com$/.test(location.hostname))return;
const sess=()=>({addEventListener(){},removeEventListener(){},generateRequest(){return new Promise(()=>{})},load(){return Promise.resolve(false)},update(){return Promise.resolve()},remove(){return Promise.resolve()},close(){return Promise.resolve()},closed:new Promise(()=>{}),keyStatuses:new Map(),sessionId:'',expiration:NaN,onmessage:null,onkeystatuseschange:null});
const keys=()=>({createSession:sess,setServerCertificate(){return Promise.resolve(true)}});
const fake=(ks,cfg)=>({keySystem:ks,getConfiguration(){return (cfg&&cfg[0])||{}},createMediaKeys(){return Promise.resolve(keys())}});
const orig=navigator.requestMediaKeySystemAccess?navigator.requestMediaKeySystemAccess.bind(navigator):null;
Object.defineProperty(navigator,'requestMediaKeySystemAccess',{configurable:true,value:function(ks,cfg){return (orig?orig(ks,cfg):Promise.reject(new Error('x'))).catch(()=>fake(ks,cfg))}});
if(window.HTMLMediaElement&&HTMLMediaElement.prototype.setMediaKeys){const sm=HTMLMediaElement.prototype.setMediaKeys;HTMLMediaElement.prototype.setMediaKeys=function(k){return sm.call(this,k).catch(()=>{})}}
}catch(e){}
try{const pega=v=>{try{v=String(v||'');if(/^bearer\s+/i.test(v))window.__bpmTok=v.replace(/^bearer\s+/i,'')}catch(e){}};
const hv=(h,n)=>{try{if(!h)return '';if(h.get)return h.get(n)||'';for(const k in h)if(k.toLowerCase()===n)return h[k];}catch(e){}return ''};
const guarda=(u,r)=>{try{u=String(u||'');const mu=u.match(/\/user\/([^\/?#]+)\//);if(mu)window.__bpmUser=decodeURIComponent(mu[1]);
if(!/rootlist|pathfinder|library/i.test(u))return;r.clone().json().then(j=>{const L=window.__bpmLib=window.__bpmLib||[];L.push(j);if(L.length>40)L.shift()}).catch(()=>{})}catch(e){}};
const f0=window.fetch;window.fetch=function(a,o){let u='';try{u=(typeof a==='string')?a:(a&&a.url)||'';const h=(o&&o.headers)||(a&&a.headers);pega(hv(h,'authorization'));const ct=hv(h,'client-token');if(ct)window.__bpmCT=ct;}catch(e){}
const pr=f0.apply(this,arguments);try{pr.then(r=>guarda(u,r)).catch(()=>{})}catch(e){}return pr};
const sh=XMLHttpRequest.prototype.setRequestHeader;XMLHttpRequest.prototype.setRequestHeader=function(k,v){if(String(k).toLowerCase()==='authorization')pega(v);return sh.apply(this,arguments)};}catch(e){}
})();"""


# ---------------------------------------------------------------- Spotify
def tique():
    """v3.35: no meio de um trabalho demorado, atende o que você clicou (entrar nas contas)."""
    if TICK[0]:
        try:
            TICK[0]()
        except Exception:
            pass


class Spotify:
    def __init__(self, ctx):
        self.ctx, self.token = ctx, None
        ctx.on("request", self._olha)

    def _olha(self, req):
        if self.token:
            return
        h = req.headers.get("authorization", "")
        if h.lower().startswith("bearer ") and "spotify.com" in req.url:
            self.token = h.split(" ", 1)[1]

    PL_JS = r"""() => { const out=[], vis=new Set();
      for (const a of document.querySelectorAll('a[href*="/playlist/"]')) {
        const m=(a.getAttribute('href')||'').match(/playlist\/([A-Za-z0-9]+)/); if(!m||vis.has(m[1])) continue;
        const row=a.closest('[role="row"],li,[data-testid="rootlist-item"]')||a;
        let nome=(row.querySelector('[data-encore-id="text"],p,span')||a).textContent.trim()||a.textContent.trim()||a.getAttribute('title')||'';
        if(!nome) continue; vis.add(m[1]); out.push({id:m[1],nome:nome});
      } return out; }"""

    TR_JS = r"""() => { const out=[];
      for (const r of document.querySelectorAll('[data-testid="tracklist-row"]')) {
        const ri=(r.closest('[aria-rowindex]')||r).getAttribute('aria-rowindex')||'';
        const tl=r.querySelector('[data-testid="internal-track-link"]');
        const titulo=tl?tl.textContent.trim():'';
        if(!titulo) continue;
        const arts=[...new Set([...r.querySelectorAll('a[href*="/artist/"]')].map(a=>a.textContent.trim()).filter(Boolean))];
        let dur=0; for(const el of r.querySelectorAll('div,span')){const t=(el.textContent||'').trim(); if(/^\d{1,2}:\d{2}$/.test(t)&&!el.children.length){const [mm,ss]=t.split(':');dur=(+mm)*60+(+ss);}}
        out.push({k:ri+'|'+titulo, titulo, artista:arts.join(', '), dur});
      } return out; }"""

    ROLA_JS = r"""() => { const r=document.querySelector('[data-testid="tracklist-row"]'); let el=r;
      while(el&&el!==document.body){const cs=getComputedStyle(el); if(/(auto|scroll)/.test(cs.overflowY)&&el.scrollHeight>el.clientHeight+20) break; el=el.parentElement;}
      if(!el||el===document.body) el=document.querySelector('[data-overlayscrollbars-viewport],main')||document.scrollingElement;
      const antes=el.scrollTop; el.scrollTop=antes+el.clientHeight*0.8; return el.scrollTop!==antes; }"""

    def _pagina_logada(self, page):
        try:
            if "open.spotify.com" not in (page.url or ""):
                return False
            return page.locator('[data-testid="user-widget-link"],a[href*="/playlist/"]').count() > 0
        except Exception:
            return False

    def entrar(self, page):
        self.page = page
        self.modo_pagina = False
        log("\n🎧 Abrindo o Spotify…")
        page.goto("https://open.spotify.com/", wait_until="domcontentloaded")
        if not QUER_JANELA[0]:
            CONECTAR.clear()
        QUER_JANELA[0] = False
        for i in range(1800):
            if FUNDO[0] and i == 60:           # sem janela o Spotify não abriu logado: volta pro jeito com janela
                FUNDO_NAO[0] = True
                log("   ⚠ Sem janela o Spotify não respondeu. Vou usar a janela minimizada.")
                raise TrocaModo("janela")
            if FECHAR.is_set():
                return False
            if not TICK[0]:
                nav_tick()  # v3.16
            if TICK[0]:
                try:
                    TICK[0]()
                except Exception:
                    pass
            if CONECTAR.is_set():
                CONECTAR.clear()
                self.token = None
                try:
                    page.bring_to_front()
                    page.goto("https://accounts.spotify.com/pt-BR/login?continue=https%3A%2F%2Fopen.spotify.com%2F",
                              wait_until="domcontentloaded")
                    log("   👉 Abri a tela de login do Spotify na janela do Chrome. Entre lá.")
                except Exception:
                    pass
            # v1.8: pega a chave também de dentro da página (o pedido pode não aparecer pro BPM Hunter)
            if not self.token:
                for pg in list(self.ctx.pages):
                    try:
                        if "spotify.com" in (pg.url or ""):
                            t = pg.evaluate("window.__bpmTok||''")
                            if t:
                                self.token = t
                                log("   🔑 Peguei a chave do Spotify. Conferindo…")
                                break
                    except Exception:
                        pass
            if self.token and self._logado():
                log("   ✔ Spotify conectado.")
                return True
            # v1.9: o Spotify bloqueia (429) a leitura pela "porta da frente" com a chave do
            # web player. Se a página já está logada, lê as playlists direto da página.
            if i >= 8 and (getattr(self, "_ult_st", None) == 429 or i >= 25) and self._pagina_logada(page):
                self.modo_pagina = True
                log("   ✔ Spotify conectado (lendo pela página do Spotify).")
                return True
            if i == 10:
                log("   Se pedir, entre na sua conta do Spotify na janela do navegador.")
                log("   (Fico esperando. Depois do login a página abre sozinha.)")
            if i and i % 30 == 0:
                try:
                    if page.get_by_text("conteúdo protegido").count() or page.get_by_text("protected content").count():
                        log("   ⚠ O Spotify ainda diz 'conteúdo protegido'. Feche o BPM Hunter (⏻) e abra de novo pelo ícone.")
                except Exception:
                    pass
            if i and i % 20 == 0 and "accounts.spotify" not in (page.url or "") and not self.token:
                if i % 60 == 0:
                    log("   … a página do Spotify está aberta mas ainda não peguei a chave. Recarregando.")
                try:
                    page.reload(wait_until="domcontentloaded")
                except Exception:
                    pass
            time.sleep(1)
        return False

    def _get(self, url):
        r = self.ctx.request.get(url, headers={"Authorization": "Bearer " + self.token})
        if r.status == 401:
            return None
        if not r.ok:
            return {"_erro": r.status}
        return r.json()

    def _logado(self):
        # v1.7: conta no log o que o Spotify respondeu (antes ficava calado)
        try:
            r = self.ctx.request.get("https://api.spotify.com/v1/me",
                                     headers={"Authorization": "Bearer " + self.token})
            st = r.status
            ok = r.ok and bool((r.json() or {}).get("id"))
        except Exception as e:
            st, ok = str(e)[:80], False
        if not ok and st != getattr(self, "_ult_st", None):
            self._ult_st = st
            if st == 429:
                log("   ⏳ O Spotify pediu pra esperar um pouco (muitas perguntas). Tento de novo sozinho.")
            else:
                log("   ⚠ Peguei a chave do Spotify, mas ele respondeu %s. Tentando de novo…" % st)
        if st == 429:
            return False
        if not ok:
            self.token = None
        return ok

    def playlists(self):
        if getattr(self, "modo_pagina", False):
            return self._pl_pagina()
        out, url = [], "https://api.spotify.com/v1/me/playlists?limit=50"
        while url:
            j = self._get(url) or {}
            if "_erro" in j:
                log("   ⚠ O Spotify não deixou ler as playlists (erro %s)." % j["_erro"])
                break
            for p in j.get("items", []) or []:
                if p:
                    tot = (p.get("tracks") or p.get("items") or {}).get("total", "?")
                    out.append({"id": p["id"], "nome": p.get("name") or "Sem nome", "total": tot})
            url = j.get("next")
        return out

    def _desenha(self, liga=True):
        """v3.43: com a janela minimizada o Spotify não desenhava a lista (só 1 playlist aparecia). Faz a página se
        comportar como se estivesse aberta, num tamanho normal, sem mostrar nada na sua tela."""
        try:
            if liga:
                self._cdp = self.ctx.new_cdp_session(self.page)
                self._cdp.send("Emulation.setFocusEmulationEnabled", {"enabled": True})
                self._cdp.send("Emulation.setDeviceMetricsOverride", {"width": 1440, "height": 1800, "deviceScaleFactor": 1, "mobile": False})
            elif getattr(self, "_cdp", None):
                self._cdp.send("Emulation.clearDeviceMetricsOverride")
                self._cdp.detach()
                self._cdp = None
        except Exception:
            self._cdp = None

    def _pl_pagina(self):
        self._desenha()
        try:
            return self._pl_pagina2()
        finally:
            self._desenha(False)

    def _pl_pagina2(self):
        pg = self.page
        try:
            pg.goto("https://open.spotify.com/collection/playlists", wait_until="domcontentloaded")
        except Exception:
            pass
        vis = {}
        for _ in range(40):
            time.sleep(1.2)
            tique()
            try:
                for p in pg.evaluate(self.PL_JS):
                    vis.setdefault(p["id"], {"id": p["id"], "nome": p["nome"], "total": "?"})
                mexeu = pg.evaluate("""() => { let n=0; for (const el of document.querySelectorAll('*')) {
                    const cs=getComputedStyle(el); if(/(auto|scroll)/.test(cs.overflowY)&&el.scrollHeight>el.clientHeight+20&&el.querySelector('a[href*="/playlist/"]')){
                    const a=el.scrollTop; el.scrollTop=a+el.clientHeight*0.8; if(el.scrollTop!==a) n++; } } return n; }""")
            except Exception:
                mexeu = 0
            if vis and not mexeu and _ > 3:
                break
        n_dom = len(vis)
        # v3.9: a página só mostra as playlists de fora das pastas. Pega a lista
        # completa (com as de dentro das pastas) do jeito que o próprio Spotify usa.
        extra = []
        try:
            extra = pg.evaluate(self.LIB_JS) or []
        except Exception as e:
            log("   ⚠ lista completa (página): %s" % str(e)[:80])
        inteira = False
        try:
            usu = pg.evaluate(self.USU_JS) or EST["varr"].get("spUsu") or ""
            tok = pg.evaluate("window.__bpmTok||''") or getattr(self, "_tk", "") or self.token or ""
            inteira = bool(pg.evaluate(self.ROOT_JS.replace("%USU%", json.dumps(usu)).replace("%TOK%", json.dumps(tok))))
            if inteira and usu and usu != EST["varr"].get("spUsu"):
                EST["varr"]["spUsu"] = usu
                cfg_gravar()
            extra += pg.evaluate(self.LIB_JS) or []
        except Exception as e:
            log("   ⚠ lista completa (pastas): %s" % str(e)[:80])
        try:
            if self.token:
                url = "https://api.spotify.com/v1/me/playlists?limit=50"
                while url:
                    j = self._get(url) or {}
                    if "_erro" in j:
                        break
                    for p in j.get("items", []) or []:
                        if p:
                            extra.append({"id": p["id"], "nome": p.get("name") or "", "total": (p.get("tracks") or p.get("items") or {}).get("total", "?")})
                    url = j.get("next")
        except Exception:
            pass
        for p in extra:
            if not p.get("id"):
                continue
            v = vis.setdefault(p["id"], {"id": p["id"], "nome": p.get("nome") or "Sem nome", "total": "?"})
            if p.get("nome") and (v["nome"] in ("", "Sem nome")):
                v["nome"] = p["nome"]
            if p.get("pasta"):
                v["pasta"] = p["pasta"]
            if p.get("total") not in (None, "", "?"):
                v["total"] = p["total"]
        if not inteira:       # v3.43: o Spotify não deu a lista completa agora: não perde as que eu já conhecia
            n0 = len(vis)
            for x in list(EST["playlists"]) + pls_ler() + (EST["varr"].get("plsCon") or []):
                if x.get("id") and not str(x["id"]).startswith("csv"):
                    vis.setdefault(x["id"], {"id": x["id"], "nome": x.get("nome") or "Playlist", "total": "?", "pasta": x.get("pasta") or ""})
            if len(vis) > n0:
                log("   ⚠ O Spotify só mostrou %d playlists agora — uso também as %d que eu já conhecia." % (n0, len(vis) - n0))
        if len(vis) >= len(EST["varr"].get("plsCon") or []) or inteira:
            EST["varr"]["plsCon"] = [{"id": x["id"], "nome": x["nome"], "pasta": x.get("pasta") or ""} for x in vis.values()]
            cfg_gravar()
        log("   📚 Achei %d playlists no Spotify (%d na tela, %d com as das pastas)." % (len(vis), n_dom, len(vis) - n_dom))
        return list(vis.values())

    # v3.9: lê as respostas que o próprio Spotify baixou (lista da biblioteca)
    LIB_JS = r"""() => { const out=[], vis=new Set();
      const add=(uri,nome,tot,pasta)=>{const m=String(uri||'').match(/spotify:playlist:([A-Za-z0-9]+)/); if(!m||vis.has(m[1]))return; vis.add(m[1]); out.push({id:m[1],nome:nome||'',total:(tot==null?'?':tot),pasta:pasta||''});};
      const anda=(o,d)=>{ if(!o||typeof o!=='object'||d>40)return;
        if(o.contents&&Array.isArray(o.contents.items)){const it=o.contents.items, me=o.contents.metaItems||[]; let pasta=[];
          it.forEach((x,i)=>{const u=String(x.uri||''); if(u.indexOf(':start-group:')>=0){pasta.push(decodeURIComponent((u.split(':').pop()||'').replace(/\+/g,' ')));return}
            if(u.indexOf(':end-group:')>=0){pasta.pop();return}
            const mi=me[i]||{}; add(u,(mi.attributes||{}).name,mi.length,pasta.join(' / '));});}
        if(typeof o.uri==='string'&&o.uri.indexOf('spotify:playlist:')===0&&typeof o.name==='string') add(o.uri,o.name,(o.content&&o.content.totalCount)||(o.tracks&&o.tracks.total),'');
        for(const k in o) anda(o[k],d+1); };
      for(const j of (window.__bpmLib||[])) anda(j,0);
      return out; }"""

    ROOT_JS = r"""async () => { const u=window.__bpmUser||%USU%, t=window.__bpmTok||%TOK%; if(!u||!t) return [];
      const h={'Authorization':'Bearer '+t,'Accept':'application/json'}; if(window.__bpmCT) h['client-token']=window.__bpmCT;
      const r=await fetch('https://spclient.wg.spotify.com/playlist/v2/user/'+encodeURIComponent(u)+'/rootlist?decorate=revision,length,attributes,timestamp,owner&from=0&length=1000',{headers:h});
      if(!r.ok) return [];
      const j=await r.json(); (window.__bpmLib=window.__bpmLib||[]).push(j); return [1]; }"""

    # v3.43: o nome da conta, de onde der (respostas do player ou o que ele guarda no navegador)
    USU_JS = r"""() => { if(window.__bpmUser) return window.__bpmUser; let u='';
      const anda=(o,d)=>{ if(u||!o||typeof o!=='object'||d>9) return; if(o.me&&o.me.profile&&(o.me.profile.username||o.me.profile.uri)){u=o.me.profile.username||String(o.me.profile.uri).split(':').pop();return} for(const k in o) anda(o[k],d+1); };
      for(const j of (window.__bpmLib||[])) anda(j,0);
      if(!u){ const n={}; try{ for(let i=0;i<localStorage.length;i++){ const m=String(localStorage.key(i)).match(/^([A-Za-z0-9._-]{4,40}):/); if(m&&!/^(anonymous|https?|spotify|com|sp|loglevel)$/i.test(m[1])) n[m[1]]=(n[m[1]]||0)+1; } }catch(e){}
        const L=Object.entries(n).sort((a,b)=>b[1]-a[1]); if(L.length&&L[0][1]>=2) u=L[0][0]; }
      return u; }"""

    # v3.24: músicas tiradas das respostas que o próprio player baixa (pathfinder) — não depende do desenho da página
    PFT_JS = r"""() => { const out=[], vis=new Set();
      const anda=(o,d)=>{ if(!o||typeof o!=='object'||d>14) return;
        if(Array.isArray(o)){ for(const x of o) anda(x,d+1); return; }
        const nm=o.name, ar=o.artists, du=o.trackDuration||o.duration;
        if(typeof nm==='string' && ar && (Array.isArray(ar.items)||Array.isArray(ar)) && (o.__typename==='Track'||du||String(o.uri||'').indexOf('spotify:track:')===0)){
          const lista=(Array.isArray(ar.items)?ar.items:ar).map(a=>(a&&a.profile&&a.profile.name)||(a&&a.name)||'').filter(Boolean);
          const ms=(du&&(du.totalMilliseconds||du.milliseconds))||o.duration_ms||0;
          const k=String(o.uri||'')||(nm+'|'+lista.join(','));
          if(!vis.has(k)){ vis.add(k); out.push({k:'pf|'+k, titulo:nm, artista:lista.join(', '), dur:Math.round(ms/1000)}); }
          return; }
        for(const k in o) anda(o[k],d+1); };
      // só o que está dentro da playlist (playlistV2); sem isso, tudo
      const pls=[]; const acha=(o,d)=>{ if(!o||typeof o!=='object'||d>8) return; if(o.playlistV2){pls.push(o.playlistV2);return;} for(const k in o) acha(o[k],d+1); };
      for(const j of (window.__bpmLib||[])) acha(j,0);
      if(pls.length){ for(const p of pls) anda(p.content||p,0); } else { for(const j of (window.__bpmLib||[])) anda(j,0); }
      return out; }"""

    # v3.24: reserva pelo desenho — qualquer linha com link de música
    TR2_JS = r"""() => { const out=[], vis=new Set();
      for (const a of document.querySelectorAll('main a[href*="/track/"], [data-testid="playlist-tracklist"] a[href*="/track/"]')) {
        const m=(a.getAttribute('href')||'').match(/track\/([A-Za-z0-9]+)/); if(!m||vis.has(m[1])) continue;
        const r=a.closest('[role="row"],[data-testid="tracklist-row"],li')||a.parentElement; const titulo=a.textContent.trim(); if(!titulo) continue;
        vis.add(m[1]);
        const arts=[...new Set([...(r?r.querySelectorAll('a[href*="/artist/"]'):[])].map(x=>x.textContent.trim()).filter(Boolean))];
        let dur=0; if(r) for(const el of r.querySelectorAll('div,span')){const t=(el.textContent||'').trim(); if(/^\d{1,2}:\d{2}$/.test(t)&&!el.children.length){const [mm,ss]=t.split(':');dur=(+mm)*60+(+ss);}}
        out.push({k:'tk|'+m[1], titulo, artista:arts.join(', '), dur});
      } return out; }"""

    TOT_JS = r"""() => { let t=0; const acha=(o,d)=>{ if(t||!o||typeof o!=='object'||d>9) return;
        if(o.playlistV2&&o.playlistV2.content&&typeof o.playlistV2.content.totalCount==='number'){t=o.playlistV2.content.totalCount;return}
        for(const k in o) acha(o[k],d+1); };
      for(const j of (window.__bpmLib||[])) acha(j,0); return t; }"""

    # v3.38: pede a playlist direto pro Spotify, do mesmo jeito que o web player (sem abrir e rolar a página)
    DIR_JS = r"""async ([pid,t,ct,cache]) => { t=window.__bpmTok||t; ct=window.__bpmCT||ct; if(!t) return {erro:'sem chave'};
      const h={'Authorization':'Bearer '+t,'Accept':'application/json'}; if(ct) h['client-token']=ct;
      const B='https://spclient.wg.spotify.com/', pede=async u=>{const c=new AbortController(), x=setTimeout(()=>c.abort(),12000); try{return await fetch(u,{headers:h,signal:c.signal})}finally{clearTimeout(x)}};
      try{ let ids=[], tot=1;
        for(let de=0; de<tot && de<5000;){ const r=await pede(B+'playlist/v2/playlist/'+pid+'?from='+de+'&length=500'); if(!r.ok) return {erro:'playlist '+r.status};
          const j=await r.json(), it=((j.contents||{}).items)||[]; tot=j.length||it.length; if(!it.length) break; de+=it.length;
          for(const x of it){const m=String(x.uri||'').match(/^spotify:track:([A-Za-z0-9]{22})$/); if(m) ids.push(m[1]);} }
        const A='0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ', out={}, fila=[...new Set(ids)].filter(i=>!cache.includes(i)); let ruim='';
        const um=async()=>{ while(fila.length&&!ruim){ const id=fila.shift(); let n=0n; for(const c of id) n=n*62n+BigInt(A.indexOf(c));
          const r=await pede(B+'metadata/4/track/'+n.toString(16).padStart(32,'0')+'?market=from_token');
          if(!r.ok){ if(r.status===404) continue; ruim='música '+r.status; return; }
          const j=await r.json(), d=((j.album||{}).date)||{}; if(!j.name) continue;
          out[id]={titulo:j.name,artista:(j.artist||[]).map(a=>a.name).filter(Boolean).join(', '),dur:Math.round((j.duration||0)/1000),
            lanc:d.year?[d.year,d.month,d.day].filter(Boolean).map((x,i)=>String(x).padStart(i?2:4,'0')).join('-'):''}; } };
        await Promise.all([um(),um(),um(),um(),um(),um()]);
        return {ids,out,erro:ruim}; }catch(e){ return {erro:String(e).slice(0,90)} } }"""

    def _mus_direto(self, pid):
        """Lista da playlist, ou None se o Spotify não deixou (aí vai pela página)."""
        if getattr(self, "_dir_ruim", 0) >= 2:
            return None
        if not hasattr(self, "_trk"):
            self._trk = {}
        r = {}
        try:
            if "open.spotify.com" not in (self.page.url or ""):
                self.page.goto("https://open.spotify.com/", wait_until="domcontentloaded")
            for _ in range(8):           # guarda a chave (ela some quando a página troca)
                tk, ct = self.page.evaluate("[window.__bpmTok||'',window.__bpmCT||'']")
                self._tk, self._ct = tk or getattr(self, "_tk", "") or self.token or "", ct or getattr(self, "_ct", "")
                if self._tk:
                    break
                time.sleep(1)
            r = self.page.evaluate(self.DIR_JS, [pid, self._tk, self._ct, list(self._trk)]) or {}
        except Exception as e:
            r = {"erro": str(e)[:90]}
        self._trk.update(r.get("out") or {})
        if r.get("erro") or "ids" not in r:
            self._dir_ruim = getattr(self, "_dir_ruim", 0) + 1
            log("   🔎 leitura direta não deu (%s)%s" % (r.get("erro") or "?", " — vou pela página do Spotify" if self._dir_ruim >= 2 else ""))
            return None
        self._dir_ruim = 0
        return [dict(self._trk[i]) for i in r["ids"] if i in self._trk]

    def _mus_pagina(self, pid):
        d = self._mus_direto(pid)
        if d is not None:
            return d
        pg = self.page
        try:
            pg.goto("https://open.spotify.com/playlist/" + pid, wait_until="domcontentloaded")
        except Exception as e:
            log("   ⚠️ não abri a playlist %s (%s)" % (pid, str(e)[:80]))
            return []
        # espera aparecer música por qualquer um dos 3 jeitos (até 30 s)
        t0 = time.time()
        esp = getattr(self, "_esp", 30)
        while time.time() - t0 < esp:
            time.sleep(1.5)
            tique()
            try:
                n = pg.evaluate("() => document.querySelectorAll('[data-testid=\"tracklist-row\"]').length + document.querySelectorAll('main a[href*=\"/track/\"]').length")
                n += len(pg.evaluate(self.PFT_JS))
            except Exception:
                n = 0
            if n:
                break
        else:
            self._diag_playlist(pid)      # v3.38: já guarda o motivo na 1ª que vier vazia
            if esp < 30:
                return []
        vis, parado = {}, 0
        chaves = set()
        try:      # v3.25: quantas músicas a playlist tem (pra parar assim que pegar todas)
            tot = int(getattr(self, "_tot", 0) or 0)
        except Exception:
            tot = 0
        def junta(lista):
            nv = 0
            for t in lista:
                ch = (t["titulo"].lower().strip(), (t["artista"] or "").lower().split(",")[0].strip())
                if t["k"] in vis or ch in chaves:
                    continue
                vis[t["k"]] = t
                chaves.add(ch)
                nv += 1
            return nv
        for _ in range(400):
            time.sleep(0.5)
            tique()
            try:
                if not tot:
                    tot = int(pg.evaluate(self.TOT_JS) or 0)
                novas = junta(pg.evaluate(self.PFT_JS)) + junta(pg.evaluate(self.TR_JS)) + junta(pg.evaluate(self.TR2_JS))
                if tot and len(vis) >= tot:
                    break
                mexeu = pg.evaluate(self.ROLA_JS)
            except Exception:
                novas, mexeu = 0, False
            parado = 0 if (novas or mexeu) else parado + 1
            if parado >= 4:
                break
        if not vis:
            self._diag_playlist(pid)
        return [{"titulo": t["titulo"], "artista": t["artista"], "dur": t["dur"]} for t in vis.values()]

    def _diag_playlist(self, pid):
        """v3.24: guarda a página da 1ª playlist que veio vazia, pra eu ver o que o Spotify mudou."""
        if getattr(self, "_diag_pl_feito", False):
            return
        self._diag_pl_feito = True
        try:
            d = str(CASA / "diagnostico")
            os.makedirs(d, exist_ok=True)
            info = self.page.evaluate("""() => ({url:location.href, titulo:document.title,
                rows:document.querySelectorAll('[data-testid="tracklist-row"]').length,
                links:document.querySelectorAll('a[href*="/track/"]').length,
                lib:(window.__bpmLib||[]).length, tok:!!window.__bpmTok})""")
            log("   🔎 playlist vazia: %s" % json.dumps(info, ensure_ascii=False))
            with open(os.path.join(d, "playlist-vazia.html"), "w", encoding="utf-8") as f:
                f.write(self.page.content())
            self.page.screenshot(path=os.path.join(d, "playlist-vazia.png"))
        except Exception as e:
            log("   🔎 diagnóstico da playlist falhou: %s" % str(e)[:100])

    def nome_pl(self, pid):
        """v2.8: nome de uma playlist colada pelo link."""
        if getattr(self, "modo_pagina", False) and getattr(self, "_dir_ruim", 0) < 2:
            try:                               # v3.38: na leitura direta a página não abre na playlist
                return self.page.evaluate("""async ([p,t,ct]) => { const h={'Authorization':'Bearer '+(window.__bpmTok||t),'Accept':'application/json'}; ct=window.__bpmCT||ct; if(ct) h['client-token']=ct;
                    const r=await fetch('https://spclient.wg.spotify.com/playlist/v2/playlist/'+p+'?from=0&length=1',{headers:h}); return r.ok?(((await r.json()).attributes||{}).name||''):''; }""",
                                          [pid, getattr(self, "_tk", ""), getattr(self, "_ct", "")])
            except Exception:
                return ""
        if not getattr(self, "modo_pagina", False):
            try:
                j = self._get("https://api.spotify.com/v1/playlists/%s?fields=name" % pid) or {}
                if j.get("name"):
                    return j["name"]
            except Exception:
                pass
        try:
            t = self.page.title() or ""
            t = re.sub(r"\s*[-|–]\s*(playlist|Spotify).*$", "", t, flags=re.I).strip()
            if t and "spotify" not in t.lower():
                return t
        except Exception:
            pass
        return ""

    def musicas(self, pid):
        if getattr(self, "modo_pagina", False):
            return self._mus_pagina(pid)
        for rota in ("items", "tracks"):
            out, url = [], "https://api.spotify.com/v1/playlists/%s/%s?limit=100" % (pid, rota)
            ok = True
            while url:
                j = self._get(url) or {}
                if "_erro" in j:
                    ok = False
                    break
                for it in j.get("items", []) or []:
                    t = (it or {}).get("track") or (it or {}).get("item") or {}
                    if not t or t.get("type", "track") != "track" or not t.get("name"):
                        continue
                    out.append({
                        "titulo": t["name"],
                        "artista": ", ".join(a.get("name", "") for a in t.get("artists", []) if a),
                        "dur": int((t.get("duration_ms") or 0) / 1000),
                        "lanc": ((t.get("album") or {}).get("release_date") or ""),  # v3.17
                    })
                url = j.get("next")
            if ok:
                return out
        return []


def musicas_dos_csv(pasta):
    """CSVs do Exportify (exportify.app): um arquivo por playlist."""
    lista = []
    for f in sorted(Path(pasta).expanduser().glob("*.csv")):
        mus = []
        with open(f, newline="", encoding="utf-8-sig") as fh:
            for row in csv.DictReader(fh):
                t = row.get("Track Name") or row.get("Nome da faixa") or ""
                a = row.get("Artist Name(s)") or row.get("Nome do(s) artista(s)") or ""
                if t:
                    mus.append({"titulo": t, "artista": a.replace(";", ", "), "dur": 0})
        lista.append({"id": None, "nome": f.stem, "total": len(mus), "musicas": mus})
    return lista


# ---------------------------------------------------------------- MuzJet
BUSCA_SEL = [
    'input[type="search"]', 'input[placeholder*="earch" i]', 'input[placeholder*="usca" i]',
    'input[name*="search" i]', 'input[name="q"]', 'input[name*="query" i]', 'input[class*="search" i]',
]
DOWN_SEL = (
    'a[download], a[href*="download" i], a[href$=".mp3" i], a[href*=".mp3?" i], '
    '[title*="download" i], [aria-label*="download" i], [data-original-title*="download" i], '
    '[class*="download" i], [class*="dwnl" i], [class*="fa-download" i], [data-icon*="download" i]'
)

ACHA_LINHAS_JS = """
(sel) => {
  const vis = el => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  const out = []; const vistos = new Set();
  const alvos = Array.from(document.querySelectorAll(sel));
  document.querySelectorAll('a, button').forEach(b => {
    if (/^\\s*(download|dl|baixar|mp3|wav|aiff?)\\s*$/i.test(b.innerText || '')) alvos.push(b);
  });
  // ícone dentro do botão: sobe pro link/botão de verdade
  const unicos = [];
  alvos.forEach(b => { const c = b.closest('a, button') || b; if (!unicos.includes(c)) unicos.push(c); });
  unicos.forEach((b, i) => {
    if (!vis(b)) return;
    let row = b, n = 0;
    while (row.parentElement && n < 8) {
      const t = (row.innerText || '').trim();
      if (t.length > 6 && (row.tagName === 'TR' || row.tagName === 'LI' || t.length > 25)) break;
      row = row.parentElement; n++;
    }
    let txt = (row.innerText || '').replace(/\\s+/g, ' ').trim();
    if (txt.length > 400) txt = txt.slice(0, 400);
    b.setAttribute('data-crate', String(i));
    const chave = txt + '|' + (b.getAttribute('href') || '');
    if (vistos.has(chave)) return; vistos.add(chave);
    out.push({ i: String(i), txt, href: b.getAttribute('href') || '', rot: (b.innerText || b.title || b.getAttribute('aria-label') || '').trim().slice(0, 40) });
  });
  return out;
}
"""


class MuzJet:
    def __init__(self, ctx, pasta_diag):
        self.ctx, self.diag, self.page = ctx, pasta_diag, None
        self.diag_feito = False

    # v2.2: abre o MuzJet numa aba ATRÁS, sem trazer o navegador pra frente.
    # Já logado (o navegador lembra) = fica verde sozinho.
    def abrir_fundo(self):
        try:
            if self.page is None or self.page.is_closed():
                self.page = nova_guia(self.ctx)
                self.page.goto(MUZJET, wait_until="domcontentloaded", timeout=30000)
        except Exception as e:
            log("⚠ MuzJet não abriu agora (%s)." % str(e)[:80])

    def logado(self):
        try:
            if self.page is None or self.page.is_closed():
                return False
            host = re.sub(r"^https?://([^/]+).*$", r"\1", self.page.url or "")
            return bool(host) and host != "muzjet.com" and "muzjet" in host
        except Exception:
            return False

    def mostrar(self):
        try:
            if self.page is None or self.page.is_closed():
                self.abrir_fundo()
            self.page.bring_to_front()
            if "muzjet" not in (self.page.url or ""):
                self.page.goto(MUZJET, wait_until="domcontentloaded")
        except Exception:
            pass
        MJ_ESP[0] = not self.logado()
        trazer_chrome()

    def entrar(self):
        if self.logado():
            return True
        if self.page is None or self.page.is_closed():
            self.page = nova_guia(self.ctx)
        p = self.page
        log("\n💿 Abrindo o MuzJet…")
        p.goto(MUZJET, wait_until="domcontentloaded")
        if FUNDO[0]:
            for _ in range(8):                 # já logado? ele vai sozinho pra página de busca
                time.sleep(1)
                if self.logado():
                    return True
            MJ_FRENTE.set()
            log("🪟 O MuzJet pediu login: abrindo a janela pra você entrar.")
            raise TrocaModo("janela")
        try:
            p.bring_to_front()
        except Exception:
            pass
        MJ_ESP[0] = True
        trazer_chrome()
        MJ_FRENTE.clear()
        for i in range(1800):
            if FECHAR.is_set() or PARAR.is_set():
                return False
            nav_tick(self)  # v3.16
            if MJ_FRENTE.is_set():
                MJ_FRENTE.clear()
                try:
                    p.bring_to_front()
                    if "muzjet" not in p.url:
                        p.goto(MUZJET, wait_until="domcontentloaded")
                except Exception:
                    pass
            host = re.sub(r"^https?://([^/]+).*$", r"\1", p.url)
            if host and host != "muzjet.com" and "muzjet" in host:
                try:
                    p.wait_for_load_state("networkidle", timeout=15000)
                except PWTimeout:
                    pass
                log("   ✔ MuzJet conectado (%s)." % host)
                return True
            if i == 5:
                log("   Entre na sua conta do MuzJet na janela do navegador.")
                log("   (Fico esperando. Depois do login ele vai sozinho pra página de busca.)")
            time.sleep(1)
        return False

    def _campo_busca(self):
        p = self.page
        for s in BUSCA_SEL:
            loc = p.locator(s)
            for k in range(min(loc.count(), 5)):
                el = loc.nth(k)
                if el.is_visible():
                    return el
        loc = p.locator('input[type="text"], input:not([type])')
        for k in range(min(loc.count(), 10)):
            el = loc.nth(k)
            if el.is_visible():
                return el
        return None

    def salvar_diag(self, nome):
        try:
            self.diag.mkdir(parents=True, exist_ok=True)
            base = self.diag / nome_arquivo(nome)
            (base.with_suffix(".html")).write_text(self.page.content(), encoding="utf-8")
            self.page.screenshot(path=str(base.with_suffix(".png")), full_page=True)
            log("   📸 Salvei a página em %s (.html e .png) — mande pro Claude se der errado." % base)
        except Exception as e:
            log("   (não consegui salvar o diagnóstico: %s)" % e)

    def buscar(self, consulta):
        campo = self._campo_busca()
        if not campo:
            self.salvar_diag("sem-campo-de-busca")
            raise RuntimeError("não achei o campo de busca do MuzJet")
        campo.click()
        campo.fill("")
        campo.type(consulta, delay=25)
        campo.press("Enter")
        try:
            self.page.wait_for_load_state("networkidle", timeout=12000)
        except PWTimeout:
            pass
        time.sleep(1.2)
        return self.page.evaluate(ACHA_LINHAS_JS, DOWN_SEL)

    def baixar(self, mus, destino_base):
        """Procura e baixa. Devolve (situação, detalhe)."""
        tit, art = mus["titulo"], mus["artista"]
        principal = art.split(",")[0].strip()
        tentativas = [principal + " " + limpa_titulo(tit), limpa_titulo(tit)]
        melhor, nota_m = None, 0
        for q in tentativas:
            linhas = self.buscar(q)
            if not self.diag_feito:
                self.diag_feito = True
                self.salvar_diag("primeira-busca")
            for ln in linhas:
                n = nota(ln["txt"], tit, art)
                if n > nota_m:
                    melhor, nota_m = ln, n
            if nota_m >= 0.75:
                break
            pausa(0.8, 1.6)
        if not melhor or nota_m < 0.55:
            return "nao_achou", "melhor resultado: %.0f%%" % (nota_m * 100)

        alvo = self.page.locator('[data-crate="%s"]' % melhor["i"]).first
        try:
            with self.page.expect_download(timeout=25000) as dl:
                alvo.click()
            d = dl.value
        except PWTimeout:
            # alguns sites abrem um menu de versões: tenta o 1º link de download que apareceu
            novos = self.page.evaluate(ACHA_LINHAS_JS, DOWN_SEL)
            outros = [x for x in novos if x["i"] != melhor["i"]]
            if not outros:
                self.salvar_diag("clique-sem-download " + tit)
                return "erro", "cliquei mas não veio arquivo"
            try:
                with self.page.expect_download(timeout=25000) as dl:
                    self.page.locator('[data-crate="%s"]' % outros[0]["i"]).first.click()
                d = dl.value
            except PWTimeout:
                self.salvar_diag("clique-sem-download " + tit)
                return "erro", "cliquei mas não veio arquivo"
        ext = Path(d.suggested_filename or "").suffix or ".mp3"
        final = com_ext(destino_base, ext)
        d.save_as(str(final))
        return "ok", "%s (%.0f%%)" % (final.name, nota_m * 100)



# ---------------------------------------------------------------- pasta / o que já tenho
EXTS = (".mp3", ".wav", ".aiff", ".aif", ".flac", ".m4a", ".zip")


def nome_faixa(art, tit):
    """v3.39: 'Artista 1, Artista 2 - Música (versão)' com TODOS os artistas. Só corta artista se o nome passar do limite."""
    L = [x.strip() for x in (art or "").split(",") if x.strip()]
    while len(L) > 1 and len("%s - %s" % (", ".join(L), tit)) > 150:
        L.pop()
    return nome_arquivo("%s - %s" % (", ".join(L), tit) if L else tit)


def com_ext(base, e):
    """v3.39: o .with_suffix do Python cortava nome com ponto ('X feat. Y - Som' virava 'X feat')."""
    return base.parent / (base.name + e)


def base_da(pasta, pl_nome, m):
    return pasta / nome_arquivo(pl_nome) / nome_faixa(m["artista"], m["titulo"])


def _lista_pasta(d, cache=None):
    if cache is not None and d in cache:
        return cache[d]
    try:
        L = [f for f in os.listdir(d) if f.lower().endswith(EXTS) and not f.startswith("._")]
    except Exception:
        L = []
    if cache is not None:
        cache[d] = L
    return L


def _bate(f, base):
    """O arquivo é essa música? Vale o nome de hoje, o de antes (só o 1º artista) e com a versão no fim (Edit, Remix…)."""
    st = os.path.splitext(f)[0]
    nomes = [base.name]
    if " - " in base.name:
        a, t = base.name.split(" - ", 1)
        nomes.append(nome_arquivo("%s - %s" % (a.split(",")[0], t)))
    return any(st == n or (st.startswith(n + " (") and st.endswith(")")) for n in nomes)


def arquivo_de(base, cache=None):
    L = [f for f in _lista_pasta(base.parent, cache) if _bate(f, base)]
    return base.parent / min(L, key=len) if L else None


def acha_em_outra(pasta, base):
    """A mesma música já baixada em outra playlist? (aí só copia)"""
    try:
        ds = [d for d in Path(pasta).iterdir() if d.is_dir() and d != base.parent]
    except Exception:
        ds = []
    for d in ds:
        f = arquivo_de(d / base.name)
        if f:
            return f
    return None


def marcar_situacao(pasta):
    cache = {}
    with TRAVA:
        for pl in EST["playlists"]:
            tem = 0
            for m in pl["musicas"]:
                f = arquivo_de(base_da(pasta, pl["nome"], m), cache)
                if f:
                    m["st"], m["arq"] = "tem", f.name
                    tem += 1
                elif m.get("st") in (None, "tem", "baixando"):
                    m["st"], m["arq"] = "falta", ""
            pl["tem"] = tem
        # v3.17: data de lançamento pros 🎛 Sets (Novas lançadas) e as lançadas que faltam
        tem_l, falta_l, vistos = {}, [], set()
        for pl in EST["playlists"]:
            for m in pl["musicas"]:
                if not m.get("lanc"):
                    continue
                if m.get("st") == "tem" and m.get("arq"):
                    tem_l[m["arq"]] = m["lanc"]
                elif m.get("st") in ("falta", "nao_achou") and chave(m) not in vistos:
                    vistos.add(chave(m))
                    falta_l.append({"id": m["id"], "a": m["artista"], "t": m["titulo"], "lanc": m["lanc"], "pl": pl["nome"]})
    if SETS_MOD is not None and (tem_l or falta_l):
        try:
            SETS_MOD.set_lanc(tem_l, falta_l)
        except Exception:
            pass


def vivo(k, *a, **kw):
    """v3.37: conta pro painel "trabalhando ao vivo" o que está sendo feito."""
    if SETS_MOD is not None:
        SETS_MOD.vivo(k, *a, **kw)


def vivo_fim(k):
    if SETS_MOD is not None:
        SETS_MOD.vivo_fim(k)


PLS_ARQ = CASA / "playlists.json"     # v3.37: as playlists da última leitura (aparecem na hora quando abre)


def pls_ler():
    try:
        return json.loads(PLS_ARQ.read_text(encoding="utf-8")).get("lista") or []
    except Exception:
        return []


def montar_playlists(lista):
    out = []
    for i, p in enumerate(lista):
        mus = []
        for j, m in enumerate(p.get("musicas") or []):
            mus.append({"id": "%d-%d" % (i, j), "titulo": m["titulo"], "artista": m["artista"],
                        "dur": m.get("dur") or 0, "st": None, "det": "", "arq": "", "lanc": m.get("lanc") or ""})
            k = chave(mus[-1])
            if k in NAO_ACHOU:
                mus[-1]["st"], mus[-1]["det"] = "nao_achou", "não achei no MuzJet em " + time.strftime("%d/%m %H:%M", time.localtime(NAO_ACHOU[k]))
        out.append({"id": p.get("id") or "csv%d" % i, "nome": p["nome"], "pasta": p.get("pasta", ""), "total": len(mus), "tem": 0, "musicas": mus})
    return out


# ---------------------------------------------------------------- v2.3: biblioteca do Mac
# Procura as músicas que você já tem no Mac (Música, Downloads, Mesa, Documentos e
# HDs externos), limpa a "sujeira" do nome ([www.site.com], 320kbps, Free Download…)
# e, quando uma música de playlist já existe, MOVE pra pasta da playlist com o nome
# limpo "Artista - Música" (v2.4: mantém Extended/Remix; mesma música em 2 playlists = link).
AUDIO = (".mp3", ".wav", ".aiff", ".aif", ".flac", ".m4a")
BIB_ARQ = CASA / "biblioteca.json"
BIB = {"arqs": [], "idx": {}, "ts": 0}
URL_RE = re.compile(r"(https?://\S+|www\.\S+|\b[\w-]+\.(com|net|org|ru|info|biz|me|io|co|br|club|fm|to|cc|xyz|pro|online|site|top|eu|us|uk|in|at|de|fr|es|it|pl|tv|ws)(\.br)?\b\S*)", re.I)
SUJO = re.compile(r"\b(free\s*download|download|baixar|320\s*kbps|\d{3}\s*kbps|kbps|official\s*(music\s*)?(video|audio|lyric video|visualizer)?|"
                  r"music\s*video|lyrics?|letra|legendado|hq|hd|4k|clipe\s*oficial|video\s*oficial|audio\s*oficial|clipe|mp3|wav|flac|"
                  r"promo\s*only|dj\s*pool|djcity|bpm\s*supreme|zipdj|hearthis|soundcloud|youtube|full\s*song|exclusive|premiere)\b", re.I)
# grupos entre ( ) ou [ ] que são só sujeira (site, kbps, "official video"…)
GRUPO_SUJO = re.compile(r"\s*[\(\[\{]([^)\]\}]*)[\)\]\}]")


def limpa_desc(s):
    """Tira site, kbps, 'official video'… e deixa só o nome."""
    s = (s or "").replace("_", " ")
    def _g(mt):
        dentro = mt.group(1)
        if URL_RE.search(dentro) or SUJO.search(dentro) or re.fullmatch(r"\s*\d*\s*", dentro):
            return ""
        return mt.group(0)
    s = GRUPO_SUJO.sub(_g, s)
    s = URL_RE.sub(" ", s)
    s = SUJO.sub(" ", s)
    s = re.sub(r"^\s*\d{1,3}\s*[-._)]\s+", "", s)          # "01 - " / "07. " do começo
    s = re.sub(r"\s+[-–—|~]+\s*$", "", s)
    s = re.sub(r"^\s*[-–—|~]+\s*", "", s)
    s = re.sub(r"\s{2,}", " ", s).strip(" -–—.,|")
    s = re.sub(r"([)\]])\s*(?:[6-9]\d|1\d\d)$", r"\1", s)     # v3.39: BPM solto depois da versão: "(Extended Edit) 125"
    return s


def junta_art(v):
    """v3.39: a etiqueta pode ter vários artistas separados (antes só o 1º era lido)."""
    v = [v] if isinstance(v, str) else list(v or [])
    L = []
    for x in v:
        for y in re.split(r"\s*;\s*|\s+/\s+|\x00", str(x)):
            if y.strip() and y.strip() not in L:
                L.append(y.strip())
    return ", ".join(L)


def _tags(f, tudo=False):
    try:
        from mutagen import File as MF
        t = MF(str(f), easy=True)
        if not t or not t.tags:
            return ("", "", "", "") if tudo else ("", "")
        a, ti = junta_art(t.tags.get("artist")), (t.tags.get("title") or [""])[0]
        if tudo:   # v3.18: data e gênero pro relatório da varredura
            return a, ti, str((t.tags.get("originaldate") or t.tags.get("date") or [""])[0] or ""), (t.tags.get("genre") or [""])[0]
        return a, ti
    except Exception:
        return ("", "", "", "") if tudo else ("", "")


def garantir_mutagen():
    try:
        import mutagen  # noqa
        return True
    except ImportError:
        try:
            log("   (instalando a peça que lê as etiquetas das músicas…)")
            subprocess.run([sys.executable, "-m", "pip", "install", "-q", "mutagen"], timeout=180)
            import mutagen  # noqa
            return True
        except Exception:
            log("⚠ Não consegui instalar o leitor de etiquetas — vou usar só o nome do arquivo.")
            return False


def pastas_do_mac(pasta_bpm):
    h = Path.home()
    out = [h / "Music", h / "Downloads", h / "Desktop", h / "Documents"]
    vol = Path("/Volumes")
    if vol.exists():
        for v in vol.iterdir():
            if v.is_dir() and not v.name.startswith(".") and v.resolve() != Path("/"):
                out.append(v)
    return [p for p in out if p.exists()]


PULAR = {"Library", "node_modules", ".Trash", "Applications", "System", ".git", "venv", ".venv", "site-packages", "BPM Hunter – Sets", "BPM Hunter – Repetidas"}  # v3.17: cópia dos sets na Mesa não entra no Procurar no Mac


def varrer_mac(pasta_bpm, prog=None):
    garantir_mutagen()
    try:
        cache = {d["p"]: d for d in json.loads(BIB_ARQ.read_text(encoding="utf-8")).get("arqs", [])}
    except Exception:
        cache = {}
    arqs, vistos, n = [], 0, 0
    bpm = str(Path(pasta_bpm).resolve())
    for raiz in pastas_do_mac(pasta_bpm):
        for dp, dns, fns in os.walk(raiz, onerror=lambda e: None):
            if dp.startswith(bpm):
                dns[:] = []
                continue
            dns[:] = [d for d in dns if not d.startswith(".") and d not in PULAR and not d.endswith((".app", ".photoslibrary", ".logicx", ".band"))]
            for fn in fns:
                if fn.startswith("._") or not fn.lower().endswith(AUDIO):
                    continue
                p = os.path.join(dp, fn)
                try:
                    st = os.stat(p)
                except Exception:
                    continue
                if st.st_size < 500_000:  # menos de ~0,5 MB = trecho/sample, não música
                    continue
                vistos += 1
                c = cache.get(p)
                if c and c.get("s") == st.st_size and c.get("m") == int(st.st_mtime) and "g" in c:
                    arqs.append(c)
                    continue
                ta, tt, td, tg = _tags(p, True)
                stem = Path(fn).stem
                fa, ft = "", limpa_desc(stem)
                if " - " in ft:
                    fa, ft = [x.strip() for x in ft.split(" - ", 1)]
                art = limpa_desc(ta) or fa
                tit = limpa_desc(tt) or ft
                arqs.append({"p": p, "s": st.st_size, "m": int(st.st_mtime), "a": art, "t": tit,
                             "x": norm("%s %s %s" % (art, tit, limpa_desc(stem))), "d": td, "g": tg or ""})
                n += 1
                if prog and n % 200 == 0:
                    prog(vistos)
    BIB["arqs"], BIB["ts"] = arqs, time.time()
    _bib_indice()
    try:
        BIB_ARQ.write_text(json.dumps({"arqs": arqs, "ts": BIB["ts"]}, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass
    return len(arqs)


def _bib_indice():
    idx = {}
    for i, a in enumerate(BIB["arqs"]):
        for w in set(a["x"].split()):
            if len(w) > 2:
                idx.setdefault(w, []).append(i)
    BIB["idx"] = idx


def bib_carregar():
    if BIB["arqs"]:
        return True
    try:
        d = json.loads(BIB_ARQ.read_text(encoding="utf-8"))
        BIB["arqs"], BIB["ts"] = d.get("arqs") or [], d.get("ts") or 0
        _bib_indice()
        return bool(BIB["arqs"])
    except Exception:
        return False


VERSAO_RE = re.compile(r"\b(remix|rmx|edit|bootleg|vip|mashup|flip|rework|dub|acapella|instrumental|extended|radio|club|live|mix|re-?edit|refix|remake|version)\b", re.I)


def acha_no_mac_todos(m):
    """v2.5: TODAS as versões dessa música que estão no Mac (original, Remix, Dub, Edit, Extended…).
    Spotify pede a original e você tem o Remix/Dub/Edit = serve (fica com o nome da versão).
    Spotify pede uma versão específica (ex.: Remix) = só arquivo com essa versão."""
    if not BIB["arqs"]:
        return []
    tit = limpa_titulo(m["titulo"])
    tw = [w for w in palavras(tit) if len(w) > 2] or palavras(tit)
    if not tw:
        return []
    raro = min(tw, key=lambda w: len(BIB["idx"].get(w, [])) or 10 ** 9)
    cand = BIB["idx"].get(raro, [])
    if len(cand) > 4000:
        return []
    vers_sp = set(w.lower() for w in VERSAO_RE.findall(m["titulo"])) - {"extended", "radio", "club"}
    por_vers = {}
    for i in cand:
        a = BIB["arqs"][i]
        if not os.path.exists(a["p"]):
            continue
        n = nota(a["x"], m["titulo"], m["artista"])
        vers_f = set(w.lower() for w in VERSAO_RE.findall(a["t"] + " " + Path(a["p"]).stem))
        if vers_sp and not (vers_sp <= vers_f):
            n -= 0.25  # Spotify pediu uma versão que esse arquivo não é
        if n < 0.82:
            continue
        k = norm(versao_do_arquivo(a, m["titulo"])) or "original"
        b = por_vers.get(k)
        if not b or n > b[1] + 0.01 or (abs(n - b[1]) <= 0.01 and a["s"] > b[0]["s"]):
            por_vers[k] = (a, n)
    res = sorted(por_vers.values(), key=lambda x: -x[1])
    return [Path(a["p"]) for a, n in res]


def acha_no_mac(m):
    """A música da playlist já existe em algum lugar do Mac? Devolve o caminho (a melhor)."""
    t = acha_no_mac_todos(m)
    return t[0] if t else None


def gravar_tags(f, artista, titulo):
    """Etiquetas limpas na cópia: só artista e música, sem site/comentário."""
    try:
        from mutagen import File as MF
        t = MF(str(f), easy=True)
        if t is None:
            return
        if t.tags is None:
            try:
                t.add_tags()
            except Exception:
                return
        t["artist"], t["title"] = artista, titulo
        t.save()
        if str(f).lower().endswith(".mp3"):
            from mutagen.id3 import ID3
            id3 = ID3(str(f))
            for k in list(id3.keys()):
                if k.startswith(("COMM", "WXXX", "WOAR", "WOAS", "WORS", "WPUB", "WCOM", "WCOP", "USLT")) or \
                   (k.startswith(("TENC", "TCOP", "TPUB", "TXXX")) and URL_RE.search(str(id3[k]))):
                    del id3[k]
            id3.save()
    except Exception:
        pass


VAZIAS_V = {"mix", "version", "original", "the"}


def versoes_de(txt, pasta=False):
    """v3.39: as versões escritas no nome: (Extended Mix), (Fulano Remix), (Nic Edit)… e ' - Fulano Edit' no fim."""
    txt = limpa_desc(txt)
    out = [x for x in re.findall(r"[\(\[]([^()\[\]]*)[\)\]]", txt) if VERSAO_RE.search(x)]
    mt = re.search(r"\s-\s([^-()]*\b(mix|remix|rmx|edit|bootleg|vip|rework|dub|version|flip)\b[^-()]*)$", txt, re.I)
    if mt and (not pasta or txt[:mt.start()].count(" - ")):       # no nome do arquivo, o 1º " - " separa artista e música
        out.append(mt.group(1))
    return [x.strip() for x in out if x.strip()]


def pv(v):
    return set(norm(v).split()) - VAZIAS_V


def versao_do_arquivo(a, titulo_sp, antes=()):
    """v2.4: 'Extended Mix', 'Remix', 'Edit'… que está no arquivo e não no título — fica no nome.
    v3.39: olha a etiqueta, o nome do arquivo E o nome que ele tinha antes de arrumar."""
    tem = set(norm(titulo_sp).split())
    for txt, arq in [(a.get("t") or "", False), (Path(a["p"]).stem, True)] + [(x, True) for x in antes]:
        for v in versoes_de(txt, arq):
            if pv(v) and not pv(v) <= tem:
                return v
    return ""


def artistas_de(a, antes=()):
    """v3.39: TODOS os artistas. A etiqueta às vezes só tem o 1º; se o nome do arquivo (o de hoje ou o de antes
    de arrumar) tem esse mesmo artista e mais outros, vale o do nome."""
    art = junta_art(limpa_desc(a.get("a") or ""))
    base, melhor = set(norm(art).split()), art
    if not base:
        return art
    n = len([x for x in art.split(",") if x.strip()])
    for x in [Path(a["p"]).stem] + list(antes):
        x = limpa_desc(x)
        if " - " not in x:
            continue
        cand = x.split(" - ", 1)[0].strip()
        q = len([y for y in re.split(r",|\s&\s|\s(?:feat\.?|ft\.?|vs\.?|x)\s", cand, flags=re.I) if y.strip()])
        if q > n and base <= set(norm(cand).split()):
            melhor, n = cand, q
    return melhor


def mover_do_mac(origem, base, m, pasta_bpm):
    """v2.4: MOVE o arquivo pra pasta da playlist com o nome limpo (sem cópia repetida).
    Se ele já foi movido pra outra playlist, faz um link (mesmo arquivo, sem ocupar espaço)."""
    import shutil
    a = next((x for x in BIB["arqs"] if x["p"] == str(origem)), {"p": str(origem), "t": ""})
    titulo = m["titulo"]
    v = versao_do_arquivo(a, titulo)
    if v:
        titulo = "%s (%s)" % (titulo, v)
        base = base.parent / nome_faixa(m["artista"], titulo)
    ext = origem.suffix.lower() if origem.suffix.lower() != ".aif" else ".aiff"
    final = com_ext(base, ext)
    base.parent.mkdir(parents=True, exist_ok=True)
    if final.exists():
        return final
    ja_no_bpm = str(origem.resolve()).startswith(str(Path(pasta_bpm).resolve()))
    if ja_no_bpm:
        try:
            os.link(origem, final)
        except Exception:
            shutil.copy2(origem, final)
    else:
        shutil.move(str(origem), str(final))
        a["p"] = str(final)  # a próxima playlist com a mesma música acha aqui e só faz o link
    gravar_tags(final, m["artista"].strip(), titulo)
    if not ja_no_bpm:
        avisa_sets(origem, final)
    return final


# ---------------------------------------------------------------- v3.18: as que não estão no Spotify
# A pedido do Vitor: "o que não encontrar no Spotify, procure no Beatport" — analisadas e renomeadas.
BP_ARQ = CASA / "beatport.json"          # o que o Beatport respondeu (pra não perguntar 2x)
ARRUMA_ARQ = CASA / "arrumacao.json"     # de onde veio cada arquivo (↩ desfazer)
NAO_MEXER = re.compile(r"(PioneerDJ|rekordbox|Serato|Ableton|Logic|GarageBand|Native Instruments|Splice|Samples?\b|Sample Packs?)", re.I)
PASTA_DO_MAC = "Do Mac"


MUD_ARQ = CASA / "mudancas.json"         # v3.43: o que mudou em cada música (📋 O que mudou)
MUD = {}                                 # arquivo de hoje → {ts, de, antes:{a,t,g,d,l}, dep:{…}}


def mud_ler():
    if not MUD and MUD_ARQ.exists():
        try:
            MUD.update(json.loads(MUD_ARQ.read_text(encoding="utf-8")))
        except Exception:
            pass
    return MUD


def mud_gravar():
    try:
        tmp = MUD_ARQ.with_suffix(".novo")
        tmp.write_text(json.dumps(MUD, ensure_ascii=False), encoding="utf-8")
        os.replace(tmp, MUD_ARQ)
    except Exception:
        pass


def tags5(f):
    """artista, título, gênero, data e gravadora que estão DENTRO do arquivo."""
    try:
        from mutagen import File as MF
        t = MF(str(f), easy=True)
        g = (lambda k: str((t.tags.get(k) or [""])[0] or "")) if t is not None and t.tags else (lambda k: "")
        def gg(k):
            try:
                return g(k)
            except Exception:
                return ""
        return {"a": junta_art(t.tags.get("artist")) if t is not None and t.tags else "", "t": gg("title"), "g": gg("genre"),
                "d": gg("date"), "l": gg("organization")}
    except Exception:
        return {"a": "", "t": "", "g": "", "d": "", "l": ""}


def anota(de, para, antes):
    """Guarda como a música era e como ficou (se já mexi nela outra vez, vale o "antes" da primeira)."""
    de, para = str(de), str(para)
    mud_ler()
    x = MUD.pop(de, None) or {"de": de, "antes": antes}
    x.update(ts=time.time(), dep=tags5(para))
    if x["de"] != para or x["antes"] != x["dep"]:
        MUD[para] = x


def gravar_tags_bp(f, artista, titulo, info):
    """Etiquetas limpas + gênero, data e gravadora achados.
    v3.43: só preenche o que está VAZIO. Antes trocava o gênero que você já tinha (Tech House) pelo da Deezer (Electro)."""
    gravar_tags(f, artista, titulo)
    if not info:
        return
    try:
        from mutagen import File as MF
        t = MF(str(f), easy=True)
        if t is None:
            return
        for k, v in (("genre", info.get("genero")), ("date", info.get("data")), ("organization", info.get("gravadora"))):
            try:
                if v and not str((t.get(k) or [""])[0] or "").strip():
                    t[k] = v
            except Exception:
                pass
        t.save()
    except Exception:
        pass


def generos_dos_programas():
    """v3.43: o gênero que o Traktor / Apple Music guardou de cada arquivo (pra devolver os que eu troquei)."""
    import urllib.parse
    import xml.etree.ElementTree as ET
    out, h = {}, Path.home()
    arqs = []
    for raiz in (h / "Documents" / "Native Instruments", h / "Music" / "Traktor", h / "Music"):
        try:
            arqs += [x for x in raiz.glob("Traktor*/**/*.nml") if x.stat().st_size > 2000] if raiz.exists() else []
        except Exception:
            pass
    # o mais novo ganha; a coleção principal antes das cópias
    for f in sorted(set(arqs), key=lambda x: -x.stat().st_mtime)[:12]:
        try:
            for _, e in ET.iterparse(str(f)):
                if e.tag == "ENTRY":
                    lo, inf = e.find("LOCATION"), e.find("INFO")
                    if lo is not None and inf is not None and inf.get("GENRE"):
                        out.setdefault(norm(lo.get("FILE") or ""), inf.get("GENRE"))
                    e.clear()
        except Exception:
            pass
    for f in (h / "Music/iTunes/iTunes Library.xml", h / "Music/iTunes/iTunes Music Library.xml", h / "Music/Music/Library.xml"):
        try:
            if f.exists():
                import plistlib
                for x in plistlib.loads(f.read_bytes()).get("Tracks", {}).values():
                    if x.get("Genre") and x.get("Location"):
                        out.setdefault(norm(urllib.parse.unquote(x["Location"]).split("/")[-1]), x["Genre"])
        except Exception:
            pass
    return out


def _bp_faixas(dado):
    """Acha as músicas dentro do JSON da página do Beatport (o formato muda, então procura por forma)."""
    out = []
    def nome_de(x):
        return (x.get("artist_name") or x.get("name") or "") if isinstance(x, dict) else str(x or "")
    def anda(o, prof=0):
        if prof > 14:
            return
        if isinstance(o, dict):
            nm = o.get("track_name") or (o.get("name") if ("mix_name" in o or "bpm" in o) else None)
            arts = o.get("artists")
            if nm and isinstance(arts, list) and arts:
                g = o.get("genre") or o.get("genres") or ""
                if isinstance(g, list):
                    g = nome_de(g[0]) if g else ""
                elif isinstance(g, dict):
                    g = g.get("genre_name") or g.get("name") or ""
                k = o.get("key_name") or o.get("key") or ""
                if isinstance(k, dict):
                    k = k.get("name") or ""
                lb = o.get("label") or o.get("label_name") or ""
                if isinstance(lb, dict):
                    lb = lb.get("label_name") or lb.get("name") or ""
                rel = o.get("release") if isinstance(o.get("release"), dict) else {}
                if not lb and rel:
                    lb = (rel.get("label") or {}).get("name", "") if isinstance(rel.get("label"), dict) else ""
                out.append({"nome": str(nm), "mix": str(o.get("mix_name") or o.get("mix") or ""),
                            "artistas": [nome_de(a) for a in arts if nome_de(a)][:4],
                            "remix": [nome_de(a) for a in (o.get("remixers") or []) if nome_de(a)][:3],
                            "bpm": o.get("bpm") or None, "tom": str(k or ""), "genero": str(g or ""),
                            "data": str(o.get("release_date") or o.get("publish_date") or o.get("new_release_date") or rel.get("release_date") or ""),
                            "gravadora": str(lb or "")})
                return
            for v in o.values():
                anda(v, prof + 1)
        elif isinstance(o, list):
            for v in o:
                anda(v, prof + 1)
    anda(dado)
    vis, res = set(), []
    for x in out:
        k = (x["nome"].lower(), x["mix"].lower(), tuple(a.lower() for a in x["artistas"]))
        if k not in vis:
            vis.add(k)
            res.append(x)
    return res


def _json(url):
    import urllib.request
    rq = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
    return json.loads(urllib.request.urlopen(rq, timeout=12).read().decode("utf-8", "replace"))


def catalogo(busca):
    """v3.41: procura nos catálogos abertos da Deezer e, se não achar, do iTunes (sem abrir página nenhuma).
    A página do Beatport pedia "verificação de segurança" a cada busca e nunca trazia os dados. None = sem internet."""
    import urllib.parse
    q = urllib.parse.quote(busca)
    out, foi = [], False
    try:
        j = _json("https://api.deezer.com/search?limit=8&q=" + q)
        if "data" in j:
            foi = True
            for x in j["data"] or []:
                v = re.sub(r"^[\(\[]\s*|\s*[\)\]]$", "", (x.get("title_version") or "").strip())
                v = v if VERSAO_RE.search(v) else ""
                out.append({"nome": (x.get("title_short") if v else x.get("title")) or x.get("title") or "", "mix": v,
                            "artistas": [(x.get("artist") or {}).get("name") or ""], "remix": [], "bpm": None, "tom": "",
                            "genero": "", "data": "", "gravadora": "", "_dz": x.get("id"), "_al": (x.get("album") or {}).get("id")})
    except Exception:
        pass
    if not out:
        try:
            out = _itunes(q)
            foi = True
        except Exception:
            pass
    return out if foi else None


def _itunes(q):
    out = []
    for x in _json("https://itunes.apple.com/search?media=music&entity=song&limit=8&country=BR&term=" + q).get("results") or []:
        out.append({"nome": x.get("trackName") or "", "mix": "", "artistas": [x.get("artistName") or ""], "remix": [], "bpm": None, "tom": "",
                    "genero": x.get("primaryGenreName") or "", "data": str(x.get("releaseDate") or "")[:10], "gravadora": ""})
    return out


def completa(x):
    """Gênero, data de lançamento e gravadora da música escolhida (só dela, pra não perguntar à toa)."""
    if x.get("_dz"):
        try:
            t = _json("https://api.deezer.com/track/%s" % x["_dz"])
            al = _json("https://api.deezer.com/album/%s" % (x.get("_al") or (t.get("album") or {}).get("id")))
            d = str(t.get("release_date") or al.get("release_date") or "")
            x["data"] = "" if d.startswith("0000") else d
            x["genero"] = next((g.get("name") for g in ((al.get("genres") or {}).get("data") or []) if g.get("name")), "")
            x["gravadora"] = al.get("label") or ""
            ar = [c.get("name") for c in t.get("contributors") or [] if c.get("name")]
            x["artistas"] = ar or x["artistas"]
            x.pop("_dz", None)
            x.pop("_al", None)
        except Exception:
            pass
    return x


_ANTES = {"m": None, "d": {}}


def nomes_antes(p):
    """v3.39: os nomes que o arquivo tinha antes de eu arrumar (pelo registro do ↩ Desfazer)."""
    try:
        m = ARRUMA_ARQ.stat().st_mtime
    except Exception:
        return []
    if m != _ANTES["m"]:
        d = {}
        try:
            for rd in json.loads(ARRUMA_ARQ.read_text(encoding="utf-8"))["rodadas"]:
                for orig, novo in rd.get("mov") or []:
                    d[novo] = d.pop(orig, []) + [Path(orig).stem]
        except Exception:
            pass
        _ANTES.update(m=m, d=d)
    return _ANTES["d"].get(p) or []


def nome_limpo_de(a):
    """O nome que o arquivo deveria ter: 'Artista - Música (versão)'."""
    antes = nomes_antes(a["p"])
    art, tit = artistas_de(a, antes), limpa_desc(a.get("t") or "") or limpa_desc(Path(a["p"]).stem)
    v = versao_do_arquivo(a, tit, antes)
    if v:
        tit = "%s (%s)" % (tit, v)
    return nome_faixa(art, tit) or Path(a["p"]).stem


REP_PASTA = "BPM Hunter – Repetidas"
REP_ARQ = CASA / "repetidas.json"
REP = {"grupos": []}
REP_TR = threading.Lock()


def _som(p):
    """duração (s), qualidade (kbps; sem perda = 9999) do arquivo."""
    try:
        from mutagen import File as MF
        i = MF(str(p)).info
        ext = Path(p).suffix.lower()
        kb = 9999 if ext in (".wav", ".aiff", ".aif", ".flac") else int((getattr(i, "bitrate", 0) or 0) / 1000)
        return round(float(getattr(i, "length", 0) or 0), 1), kb
    except Exception:
        return 0, 0


def acha_repetidas(pasta_bpm):
    """v3.46: "somente um arquivo de cada música". Repetida = mesmo título COM a mesma versão, mesmo artista e mesma duração
    (até 2 s). Edit, Remix e Extended são músicas diferentes. Fica a de melhor qualidade."""
    if not bib_carregar():
        varrer_mac(pasta_bpm)
    garantir_mutagen()
    bpm = str(Path(pasta_bpm).resolve())
    arqs = [a["p"] for a in BIB["arqs"]]
    try:
        arqs += [str(f) for f in Path(pasta_bpm).rglob("*") if f.suffix.lower() in EXTS and f.suffix.lower() != ".zip" and not f.name.startswith("._")]
    except Exception:
        pass
    porp = {a["p"]: a for a in BIB["arqs"]}
    por_tit = {}
    for p in dict.fromkeys(arqs):
        if NAO_MEXER.search(p) or not os.path.exists(p):
            continue
        a = porp.get(p)
        if a is None:
            ta, tt = _tags(p)
            st = limpa_desc(Path(p).stem)
            a = {"p": p, "a": ta or (st.split(" - ", 1)[0] if " - " in st else ""), "t": tt or st.split(" - ", 1)[-1]}
        nm = nomes_antes(p)
        art, tit = artistas_de(a, nm), limpa_desc(a.get("t") or "") or limpa_desc(Path(p).stem)
        v = versao_do_arquivo(a, tit, nm)
        k = re.sub(r"\b(original mix|original version|original)\b", " ", norm("%s %s" % (tit, v)))
        k = " ".join(re.sub(r"\b(feat|ft|featuring)\b", " ", k).split())
        if k and art:
            por_tit.setdefault(k, []).append({"p": p, "a": set(norm(re.sub(r"\b(feat|ft)\b\.?", " ", art, flags=re.I)).split()), "bpm": os.path.realpath(p).startswith(bpm)})
    db = {}
    if SETS_MOD is not None:
        with SETS_MOD.TR:
            nos_sets = {i for x in SETS_MOD.SETS for i in x.get("ids") or []}
            db = {f.get("p"): dict(f, _set=i in nos_sets) for i, f in SETS_MOD.DB.items()}
    grupos = []
    for L in por_tit.values():
        if len(L) < 2:
            continue
        ino = set()
        for x in L:
            st = os.stat(x["p"])
            x["i"], x["s"] = (st.st_dev, st.st_ino), st.st_size
            x["d"], x["kb"] = _som(x["p"])
        L = [x for x in L if x["d"] > 0 and not (x["i"] in ino or ino.add(x["i"]))]     # o mesmo arquivo em 2 playlists (link) não é cópia
        while len(L) > 1:
            b = L.pop(0)
            G = [b] + [x for x in L if abs(x["d"] - b["d"]) <= 2 and (x["a"] <= b["a"] or b["a"] <= x["a"])]
            L = [x for x in L if x not in G]
            if len(G) < 2:
                continue
            def valor(x):
                f = db.get(x["p"]) or {}
                return (x["kb"] if x["kb"] == 9999 else round(x["kb"] / 16), x["bpm"], bool(f.get("_set")), bool(f.get("est") or f.get("cla")),
                        not re.search(r"\(\d\)$", Path(x["p"]).stem), -len(x["p"]))
            G.sort(key=valor, reverse=True)
            sai = [x for x in G[1:] if not x["bpm"]]          # as das pastas das playlists não saem (senão baixaria de novo)
            if sai:
                inf = lambda x: {"p": x["p"], "n": Path(x["p"]).name, "pasta": str(Path(x["p"]).parent).replace(str(Path.home()), "~"),
                                 "s": x["s"], "d": x["d"], "kb": x["kb"]}
                grupos.append({"fica": inf(G[0]), "sai": [inf(x) for x in sai]})
    grupos.sort(key=lambda g: g["fica"]["n"].lower())
    REP["grupos"] = grupos
    return grupos


def tira_repetidas(quais):
    """Move as repetidas escolhidas pra Música › BPM Hunter – Repetidas (não apaga). Hot cues, estrelas e sets passam pra que fica."""
    import shutil
    quais, mov, erros = set(quais), [], 0
    dest = Path.home() / "Music" / REP_PASTA
    dest.mkdir(parents=True, exist_ok=True)
    for g in REP["grupos"]:
        for x in g["sai"]:
            if x["p"] not in quais:
                continue
            if not os.path.exists(g["fica"]["p"]) or not os.path.exists(x["p"]):     # nunca tira se a que fica sumiu
                continue
            f = nome_vago(dest / x["n"], x["p"])
            try:
                if SETS_MOD is not None:
                    SETS_MOD.junta(x["p"], g["fica"]["p"])
                fa, sa = _tags(g["fica"]["p"]), _tags(x["p"])
                shutil.move(x["p"], str(f))
                mov.append([x["p"], str(f)])
                if len(sa[0].split(",")) > len(fa[0].split(",")) and set(norm(fa[0]).split()) <= set(norm(sa[0]).split()):
                    gravar_tags(g["fica"]["p"], sa[0], fa[1] or sa[1])       # a que saiu tinha mais artistas: não perde
                    b = next((y for y in BIB["arqs"] if y["p"] == g["fica"]["p"]), None)
                    if b:
                        b["a"] = sa[0]
                        b.pop("ok", None)
                        bib_marca(b)
            except Exception:
                erros += 1
    try:
        reg = json.loads(REP_ARQ.read_text(encoding="utf-8"))
    except Exception:
        reg = []
    if mov:
        reg.append({"ts": time.time(), "mov": mov})
        REP_ARQ.write_text(json.dumps(reg, ensure_ascii=False), encoding="utf-8")
    _rep_fim({m[0] for m in mov})
    log("🧹 Tirei %d repetidas: estão em Música › %s. Confira e apague a pasta quando quiser.%s" % (len(mov), REP_PASTA, " (%d não consegui mover)" % erros if erros else ""))
    return len(mov), erros


def _rep_fim(foram):
    BIB["arqs"] = [a for a in BIB["arqs"] if a["p"] not in foram]
    _bib_indice()
    bib_salvar()
    REP["grupos"] = []
    muda(varrRel=relatorio_mac(EST["pasta"]))
    if SETS_MOD is not None:
        threading.Thread(target=SETS_MOD.ler_biblioteca, daemon=True).start()


def volta_repetidas():
    import shutil
    try:
        reg = json.loads(REP_ARQ.read_text(encoding="utf-8"))
        u = reg.pop()
    except Exception:
        return 0
    n = 0
    for de, para in u["mov"]:
        try:
            if os.path.exists(para) and not os.path.exists(de):
                Path(de).parent.mkdir(parents=True, exist_ok=True)
                shutil.move(para, de)
                n += 1
        except Exception:
            pass
    REP_ARQ.write_text(json.dumps(reg, ensure_ascii=False), encoding="utf-8")
    BIB["ts"] = 0
    log("↩ Devolvi %d repetidas pro lugar de antes." % n)
    threading.Thread(target=varredura_mac, args=(EST["pasta"],), daemon=True).start()
    return n


def nome_vago(final, atual):
    """v3.46: o nome livre pra esse arquivo. Se o limpo já é de OUTRO arquivo (música repetida na mesma pasta), usa (2), (3)…
    e, se ele já está com um desses, fica como está (antes ficava trocando de (2) pra (3) e nunca acabava)."""
    final, atual = Path(final), Path(atual)
    base, k = final, 2
    while final.exists():
        try:
            if os.path.samefile(final, atual):
                return atual
        except Exception:
            pass
        final = base.parent / ("%s (%d)%s" % (base.name[:-len(base.suffix)] if base.suffix else base.name, k, base.suffix))
        k += 1
    return final


def repetida_de(a):
    """O outro arquivo da mesma pasta que já tem o nome limpo dessa música (ou "")."""
    p = Path(a["p"])
    alvo = p.parent / (nome_limpo_de(a) + p.suffix.lower())
    try:
        return str(alvo) if alvo.exists() and not os.path.samefile(alvo, p) else ""
    except Exception:
        return ""


def relatorio_mac(pasta_bpm):
    """v3.18: o que tem no Mac — quantas músicas, quantas com nome pra arrumar, sem data, sem gênero."""
    bpm = str(Path(pasta_bpm).resolve())
    r = {"ts": time.time(), "total": 0, "renomear": 0, "semData": 0, "semGenero": 0, "semArtista": 0,
         "protegidas": 0, "noBpm": 0, "pastas": 0, "ex": [], "rep": [], "nRep": 0}
    pastas = set()
    for a in BIB["arqs"]:
        if str(Path(a["p"]).resolve()).startswith(bpm):
            r["noBpm"] += 1
            continue
        if NAO_MEXER.search(a["p"]):
            r["protegidas"] += 1
            continue
        r["total"] += 1
        pastas.add(os.path.dirname(a["p"]))
        stem = Path(a["p"]).stem
        outro = repetida_de(a) if nome_limpo_de(a) != nome_arquivo(stem) else ""
        if outro:                                   # v3.46: não é nome sujo, é música repetida
            r["nRep"] += 1
            if len(r["rep"]) < 60:
                try:
                    igual = os.path.getsize(outro) == os.path.getsize(a["p"])
                except Exception:
                    igual = False
                r["rep"].append([Path(a["p"]).name, Path(outro).name, os.path.basename(os.path.dirname(a["p"])), 1 if igual else 0])
        elif nome_limpo_de(a) != nome_arquivo(stem):
            r["renomear"] += 1
            if len(r["ex"]) < 6:
                r["ex"].append([Path(a["p"]).name, nome_limpo_de(a) + Path(a["p"]).suffix.lower()])
        if not re.match(r"\d{4}", a.get("d") or ""):
            r["semData"] += 1
        if not (a.get("g") or "").strip():
            r["semGenero"] += 1
        if not (a.get("a") or "").strip():
            r["semArtista"] += 1
    r["pastas"] = len(pastas)
    return r


def nome_sujo(p):
    """v3.19: o nome do arquivo está bagunçado? (site, kbps, '01 - ', sem 'Artista - Música')."""
    st = Path(p).stem
    return nome_arquivo(limpa_desc(st)) != nome_arquivo(st) or " - " not in st


if SETS_MOD is not None:
    SETS_MOD.SUJO[0] = nome_sujo


VARR_TR = threading.Lock()


def varredura_mac(pasta):
    """v3.18/3.19: olha a biblioteca do Mac e mostra o relatório. Roda à parte (v3.19: antes ficava
    na fila atrás da leitura das playlists e o "Pode olhar" parecia não fazer nada)."""
    if not VARR_TR.acquire(blocking=False):
        log("⏳ Já estou olhando o Mac — espera terminar.")
        return
    try:
        muda(varrOlhando=True)
        log("🔎 Olhando as músicas do Mac (Música, Downloads, Mesa, Documentos e HDs) — só olhando, não mexo em nada.")
        n = varrer_mac(pasta, lambda v: muda(varrOlhando=v))
        rel = relatorio_mac(pasta)
        EST["varr"]["olhou"] = time.time()
        cfg_gravar()
        muda(varrRel=rel, varrOlhando=False)
        log("📋 No Mac: %d músicas em %d pastas · %d com o nome pra arrumar · %d sem data de lançamento · %d sem gênero." % (
            rel["total"], rel["pastas"], rel["renomear"], rel["semData"], rel["semGenero"]))
        if SETS_MOD is not None:
            threading.Thread(target=SETS_MOD.ler_biblioteca, daemon=True).start()
    except Exception as e:
        muda(varrOlhando=False)
        log("⚠ Não consegui olhar o Mac: %s" % e)
    finally:
        VARR_TR.release()


def tags_vivo(info, a):
    i = info or {}
    return [x for x in (a.get("g") or i.get("genero"), "%d BPM" % round(i["bpm"]) if i.get("bpm") else "", i.get("tom"),
                        str(a.get("d") or i.get("data") or "")[:4]) if x]


def avisa_sets(orig, final):
    """v3.34: a música mudou de nome/etiqueta: o 🎛 Sets leva BPM, hot cues, estrelas e os sets junto."""
    if SETS_MOD is not None:
        SETS_MOD.renomeou(orig, final)


def bib_marca(a):
    """v3.34: tamanho e data novos depois de mexer na etiqueta (senão a próxima olhada esquecia que já arrumou)."""
    try:
        st = os.stat(a["p"])
        a["s"], a["m"] = st.st_size, int(st.st_mtime)
    except Exception:
        pass


def bib_salvar():
    try:
        BIB_ARQ.write_text(json.dumps({"arqs": BIB["arqs"], "ts": BIB["ts"]}, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass


def ordem_playlists(pls):
    """v2.3: Pesquisa 29, 28, 27… primeiro; depois as outras."""
    def k(p):
        mt = re.match(r"\s*pesquisa\s*(\d+)", p["nome"], re.I)
        return (0, -int(mt.group(1))) if mt else (1, 0)
    return sorted(pls, key=k)


# ---------------------------------------------------------------- trabalho (fica no 1º plano)

CHROME_PORTA = 9333
# v3.46: depois que você já entrou nas contas, o navegador do BPM Hunter roda SEM JANELA NENHUMA (não aparece na tela
# nem no Dock). Só abre com janela quando precisa de você: 1ª vez, ou quando clica pra entrar numa conta.
FUNDO = [False]        # está rodando sem janela agora?
FUNDO_NAO = [False]    # sem janela não deu certo nesta sessão: fica no jeito antigo (minimizado)
QUER_JANELA = [False]  # você pediu pra entrar numa conta


class TrocaModo(BaseException):
    """Recomeça o navegador com ou sem janela (BaseException pra não ser engolida pelos "except Exception")."""


def ja_entrou():
    return bool(EST["varr"].get("spUsu") or EST["varr"].get("entrou") or pls_ler())


CONECTAR = threading.Event()
MJ_FRENTE = threading.Event()
TICK = [None]  # v2.2: quem confere o MuzJet enquanto o Spotify espera
CHROME_PID = [None]
CHROME_APP = [None]  # v3.2: o .app do navegador do BPM Hunter (pra trazer pra frente sem pedir permissão)

NAV_CTX = [None]
NAV_INI = [0.0]     # v3.42: quando o navegador escondido abriu
MJ_ESP = [False]    # v3.41: você clicou em MuzJet e ainda não entrou
NAV_LOGIN = [0.0]   # v3.16: última vez que precisou mostrar (login / você pediu)
NAV_EST = [None]    # "min" | "normal"
NAV_ULT = [0.0]


def nav_janela(estado):
    """v3.16: minimiza / mostra a janela do navegador do BPM Hunter (pela depuração, sem pedir permissão).
    v3.40: vale pra TODAS as janelas dele (antes só a 1ª sumia e as outras ficavam na tela)."""
    if FUNDO[0]:
        return False
    ctx = NAV_CTX[0]
    if not ctx or not ctx.pages:
        return False
    feitas, ok = set(), False
    for pg in list(ctx.pages):
        w = janela_de(ctx, pg, None if estado == "normal" and feitas else estado, feitas)
        ok = ok or bool(w)
    return ok


def janela_de(ctx, pg, estado=None, feitas=None):
    """O número da janela onde está a guia (e, se pedir, muda o estado dela)."""
    try:
        cdp = ctx.new_cdp_session(pg)
        try:
            w = cdp.send("Browser.getWindowForTarget")["windowId"]
            if estado and (feitas is None or w not in feitas):
                cdp.send("Browser.setWindowBounds", {"windowId": w, "bounds": {"windowState": estado}})
            if feitas is not None:
                feitas.add(w)
            return w
        finally:
            cdp.detach()
    except Exception:
        return None


def nova_guia(ctx):
    """v3.40: guia nova na MESMA janela (o navegador escondido às vezes abria uma janela pra cada site)."""
    base = next((x for x in ctx.pages if not x.is_closed()), None)
    if base is not None:
        try:
            cdp = ctx.new_cdp_session(base)
            try:
                with ctx.expect_page(timeout=5000) as nv:
                    cdp.send("Target.createTarget", {"url": "about:blank", "background": True})     # v3.41: atrás, sem trazer a janela
            finally:
                cdp.detach()
            pg = nv.value
            if janela_de(ctx, pg) == janela_de(ctx, base):
                return pg
            pg.close()
        except Exception:
            pass
        try:
            with ctx.expect_page(timeout=5000) as nv:
                base.evaluate("() => { window.open('about:blank', '_blank', 'noopener') }")
            return nv.value
        except Exception:
            pass
    pg = ctx.new_page()
    if NAV_EST[0] == "minimized":
        janela_de(ctx, pg, "minimized")
    return pg


def uma_janela_so(ctx):
    """v3.40: ao abrir, o navegador do BPM Hunter trazia de volta as guias e janelas da outra vez.
    Fecha todas menos uma e já esconde. (É o navegador próprio dele: as suas guias do Chrome não são mexidas.)"""
    try:
        pgs = [x for x in ctx.pages if not x.is_closed()]
        for x in pgs[1:]:
            try:
                x.close()
            except Exception:
                pass
        try:                 # as que o Playwright não enxerga (janela restaurada)
            c = ctx.new_cdp_session(pgs[0])
            fica = c.send("Target.getTargetInfo")["targetInfo"]["targetId"]
            for t in c.send("Target.getTargets")["targetInfos"]:
                if t["type"] == "page" and t["targetId"] != fica:
                    c.send("Target.closeTarget", {"targetId": t["targetId"]})
            c.detach()
        except Exception:
            pass
        NAV_EST[0] = "minimized" if nav_janela("minimized") else None
    except Exception:
        pass


# ---------------------------------------------------------------- v3.25: 📶 modo economia (internet do celular)
_REDE = {"ts": 0, "cel": False}


def rede_celular():
    """O Mac está na internet do iPhone/Android? (o roteador do iPhone é sempre 172.20.10.1)"""
    if time.time() - _REDE["ts"] < 20:
        return _REDE["cel"]
    cel = False
    try:
        if sys.platform == "darwin":
            r = subprocess.run(["route", "-n", "get", "default"], capture_output=True, text=True, timeout=4).stdout
            m = re.search(r"gateway:\s*(\S+)", r)
            gw = m.group(1) if m else ""
            cel = gw.startswith("172.20.10.") or gw == "192.168.43.1"     # iPhone / Android
            if not cel:
                try:
                    w = subprocess.run(["networksetup", "-getairportnetwork", "en0"], capture_output=True, text=True, timeout=4).stdout
                    cel = bool(re.search(r"iphone|android|galaxy|redmi|moto", w, re.I))
                except Exception:
                    pass
    except Exception:
        pass
    _REDE.update(ts=time.time(), cel=cel)
    _REDE["ja"] = _REDE.get("ja") or cel
    if EST.get("celular") != cel:
        muda(celular=cel)
        if cel and not EST.get("econForcar"):
            log("📶 O Mac está na internet do celular — economizando dados: pausei downloads, leitura das playlists e o Radar. (Hot cues, BPM e organizar continuam.)")
        elif not cel and _REDE.get("ja"):
            muda(econForcar=False)
            log("📶 Voltou pro Wi-Fi normal — sigo de onde parei.")
    return cel


def shutil_disco(pasta):
    import shutil
    pp = Path(pasta)
    while not pp.exists() and pp != pp.parent:
        pp = pp.parent
    return shutil.disk_usage(str(pp)).free


def economia_bloqueia(o_que=""):
    if EST.get("econForcar"):
        return False
    if rede_celular():
        if o_que and time.time() - _REDE.get("avisou", 0) > 120:
            _REDE["avisou"] = time.time()
            log("📶 Não vou %s agora: o Mac está na internet do celular. (Clique em “Usar mesmo assim” se quiser.)" % o_que)
        return True
    return False


def nav_tick(mj=None):
    """v3.16: a janela fica escondida; só aparece quando precisa entrar no Spotify/MuzJet."""
    if FUNDO[0]:
        return
    agora = time.time()
    if agora - NAV_ULT[0] < 3:
        return
    NAV_ULT[0] = agora
    ctx = NAV_CTX[0]
    if not ctx:
        return
    # v3.41: só aparece se VOCÊ pediu (clicou em Spotify, MuzJet ou Entrar em…). Antes ela pulava na tela sozinha
    # enquanto o MuzJet ainda carregava ou quando abria uma guia nova.
    pediu = agora - NAV_LOGIN[0]
    precisa = pediu < 25
    try:
        if not precisa and pediu < 900:
            for pg in list(ctx.pages):
                u = pg.url or ""
                if "accounts.spotify.com" in u or "/login" in u or "/signin" in u or "account.beatport.com" in u or "accounts.google.com" in u:
                    precisa = True
            if mj is not None and mj.page is not None and not mj.page.is_closed() and not mj.logado() and MJ_ESP[0]:
                precisa = True
    except Exception:
        pass
    quer = "normal" if precisa else "minimized"
    if quer == "minimized":
        # confere de verdade: guia nova às vezes traz a janela de volta sem avisar
        if NAV_EST[0] != quer or janela_aparece(ctx):
            NAV_EST[0] = quer if nav_janela(quer) else NAV_EST[0]
            devolve_frente()
            icone_dock(False)
        elif time.time() - NAV_INI[0] < 60:
            devolve_frente()
    elif NAV_EST[0] != quer and nav_janela(quer):
        NAV_EST[0] = quer


def janela_aparece(ctx):
    vis = set()
    for pg in list(ctx.pages):
        try:
            cdp = ctx.new_cdp_session(pg)
            try:
                w = cdp.send("Browser.getWindowForTarget")
                if w["windowId"] not in vis and w["bounds"].get("windowState") != "minimized":
                    return True
                vis.add(w["windowId"])
            finally:
                cdp.detach()
        except Exception:
            pass
    return False


def trazer_chrome(marcar=True):
    """Traz a janela do Chrome do BPM Hunter pra frente (Mac)."""
    if FUNDO[0]:
        QUER_JANELA[0] = True      # quem troca é o trabalho (mj_tick)
        NAV_LOGIN[0] = time.time()
        return
    if marcar:
        NAV_LOGIN[0] = time.time()
        NAV_EST[0] = None
    if sys.platform != "darwin":
        return
    # v3.2: "open -a" no .app do navegador — não precisa da permissão de "controlar" (o aviso do Mac)
    if not CHROME_APP[0]:
        return
    icone_dock(True)
    try:
        subprocess.Popen(["open", "-a", CHROME_APP[0]], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        pass

CHROME_APPS = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
               os.path.expanduser("~/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")]

def app_da_frente():
    """v3.42: qual programa está na frente no Mac (caminho do .app). Não precisa de permissão."""
    if sys.platform != "darwin":
        return ""
    try:
        q = subprocess.run(["lsappinfo", "front"], capture_output=True, text=True, timeout=3).stdout.strip()
        t = subprocess.run(["lsappinfo", "info", "-only", "bundlepath", q], capture_output=True, text=True, timeout=3).stdout
        mt = re.search(r'=\s*"([^"]+\.app)', t)
        return mt.group(1) if mt else ""
    except Exception:
        return ""


def mata_navegador(seg=5):
    """v3.44: fecha DE VERDADE o navegador do BPM Hunter (só o dele: acha pela pasta/porta próprias, nunca o seu Chrome).
    Antes só pedia pra fechar e não conferia: às vezes ficava um aberto no Dock a cada recomeço."""
    pads = ["remote-debugging-port=%d" % CHROME_PORTA, "user-data-dir=" + str(CASA / "chromium-real"), "user-data-dir=" + str(CASA / "chrome-real")]
    def vivos():
        out = set()
        for x in pads:
            try:
                q = subprocess.run(["pgrep", "-f", "--", x], capture_output=True, text=True, timeout=5).stdout
                out |= {int(v) for v in q.split() if v.isdigit() and int(v) != os.getpid()}
            except Exception:
                pass
        # v3.45: ao ligar, o Mac reabre sozinho o navegador que ficou aberto — sem nenhuma das opções acima.
        # É o que vem com o BPM Hunter (pasta ms-playwright), aberto "pelado": não serve pra nada, fecha também.
        try:
            for ln in subprocess.run(["ps", "-axww", "-o", "pid=,command="], capture_output=True, text=True, timeout=5).stdout.splitlines():
                mt = re.match(r"\s*(\d+)\s+(/.*/ms-playwright/chromium-\d+/.*\.app/Contents/MacOS/[^/]+?)\s*$", ln)
                if mt and " --" not in mt.group(2):
                    out.add(int(mt.group(1)))
        except Exception:
            pass
        return out
    def manda(sinal):
        for v in vivos():
            try:
                os.kill(v, sinal)
            except Exception:
                pass
    manda(15)
    t0 = time.time()
    while time.time() - t0 < seg:
        if not vivos():
            return
        time.sleep(0.3)
    manda(9)
    time.sleep(0.3)


def icone_dock(mostra):
    """v3.44: tira (ou põe de volta, na hora do login) o ícone do navegador escondido do Dock. Se o Mac não deixar, fica como está."""
    if FUNDO[0]:
        return False
    if sys.platform != "darwin" or not CHROME_APP[0]:
        return
    try:
        L = subprocess.run(["lsappinfo", "find", "bundlepath=" + CHROME_APP[0]], capture_output=True, text=True, timeout=3).stdout
        for asn in re.findall(r"ASN:0x[0-9a-fA-F]+-0x[0-9a-fA-F]+", L):
            subprocess.run(["lsappinfo", "setinfo", asn + ":", "ApplicationType=" + ("Foreground" if mostra else "UIElement")],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=3)
    except Exception:
        pass


FRENTE = [""]      # v3.42: o programa que você estava usando (nunca o navegador escondido)


def devolve_frente():
    """v3.42: se o navegador escondido passou na frente sem você pedir, esconde ele e devolve a tela de antes."""
    if FUNDO[0]:
        return False
    if not CHROME_APP[0] or time.time() - NAV_LOGIN[0] < 60:
        return
    f = app_da_frente()
    if not f:
        return
    if os.path.realpath(f) != os.path.realpath(CHROME_APP[0]):
        FRENTE[0] = f
        return
    nav_janela("minimized")
    volta = FRENTE[0] or (CHROME_USUARIO if os.path.exists(CHROME_USUARIO) else "")
    if volta:
        subprocess.Popen(["open", "-a", volta], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def espera_painel(seg=15):
    """v3.42: primeiro o painel do BPM Hunter na tela; só depois os sites (escondidos)."""
    t0 = time.time()
    while time.time() - t0 < seg and not FECHAR.is_set():
        if ULT_LOCAL[0] >= t0 - 1:
            time.sleep(1.5)
            break
        time.sleep(0.3)
    f = app_da_frente()
    if f:
        FRENTE[0] = f


def primeira_janela(b):
    """v3.42: cria a única janela já minimizada e atrás de tudo."""
    if b.contexts and b.contexts[0].pages:
        return
    try:
        c = b.new_browser_cdp_session()
        c.send("Target.createTarget", {"url": "about:blank", "newWindow": True, "background": True, "windowState": "minimized"})
        for _ in range(25):
            c.send("Target.getTargets")           # (deixa o Playwright perceber a guia nova)
            if b.contexts and b.contexts[0].pages:
                janela_de(b.contexts[0], b.contexts[0].pages[0], "minimized")
                break
            time.sleep(0.2)
        c.detach()
    except Exception:
        pass


def abrir_chrome_real(pw):
    """Abre um navegador como programa NORMAL (sem "controlado por software de teste")
    e só se conecta nele por depuração. 1º o seu Google Chrome; se ele for velho demais
    pra conversar (Mac antigo, Chrome sem atualização), o Chromium que veio com o
    BPM Hunter — também como programa normal. Devolve o contexto ou None."""
    import urllib.request
    url = "http://127.0.0.1:%d" % CHROME_PORTA
    def vivo():
        try:
            urllib.request.urlopen(url + "/json/version", timeout=1).read(); return True
        except Exception:
            return False
    def fechar_porta():
        # também o Chrome que ficou aberto de uma vez anterior (pid perdido)
        mata_navegador()
        if CHROME_PID[0]:
            try:
                os.kill(CHROME_PID[0], 15)
            except Exception:
                pass
        for _ in range(20):
            if not vivo():
                return
            time.sleep(0.5)
    def abrir(app, perfil):
        mt = re.search(r"^(.*?\.app)/", app)
        CHROME_APP[0] = mt.group(1) if mt else None
        args = ["--remote-debugging-port=%d" % CHROME_PORTA, "--user-data-dir=" + str(CASA / perfil),
                "--no-first-run", "--no-default-browser-check",
                # v3.16: escondido (minimizado) continua rodando na velocidade normal
                "--disable-renderer-backgrounding", "--disable-background-timer-throttling",
                "--disable-backgrounding-occluded-windows",
                "--hide-crash-restore-bubble", "--disable-session-crashed-bubble",
                "--no-startup-window"]        # v3.42: nasce SEM janela (a 1ª é criada já minimizada)
        if FUNDO[0]:
            try:
                v = re.search(r"(\d+)\.\d+", subprocess.run([app, "--version"], capture_output=True, text=True, timeout=15).stdout).group(1)
            except Exception:
                v = "130"
            so = "Macintosh; Intel Mac OS X 10_15_7" if sys.platform == "darwin" else "X11; Linux x86_64"
            args = args[:-1] + ["--headless=new", "--window-size=1440,1000", "--mute-audio", "--lang=pt-BR",
                                "--user-agent=Mozilla/5.0 (%s) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%s.0.0.0 Safari/537.36" % (so, v),
                                "about:blank"]
            pr = subprocess.Popen([app] + args + (["--no-sandbox"] if os.environ.get("BPM_TESTE") else []),
                                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            CHROME_PID[0] = pr.pid
        elif sys.platform == "darwin" and CHROME_APP[0] and not os.environ.get("BPM_TESTE"):
            # v3.12: abre ATRÁS (open -g), sem roubar a tela — a janela do Spotify/MuzJet fica quieta no fundo
            subprocess.Popen(["open", "-g", "-j", "-n", "-a", CHROME_APP[0], "--args"] + args,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            CHROME_PID[0] = None
        else:
            pr = subprocess.Popen([app] + args + (["--headless=new", "--no-sandbox"] if os.environ.get("BPM_TESTE") else []),
                                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            CHROME_PID[0] = pr.pid
        for _ in range(60):
            if vivo():
                return True
            time.sleep(0.5)
        return False
    def conectar(nome):
        b = pw.chromium.connect_over_cdp(url)
        if FUNDO[0]:
            log("🌐 Navegador do BPM Hunter aberto por dentro, sem janela.")
        else:
            primeira_janela(b)
            log("🌐 Usando %s (janela própria do BPM Hunter)." % nome)
        return b.contexts[0] if b.contexts else b.new_context()

    # 1) o seu Google Chrome
    # v3.12: o Google Chrome NÃO é mais usado (abria uma janela do Chrome com outra conta a cada recomeço
    # e no Mac do Vitor ele é antigo demais e caía no Chromium de qualquer jeito). Só com BPM_CHROME=1.
    app = next((a for a in CHROME_APPS if os.path.exists(a)), None) if os.environ.get("BPM_CHROME") else None
    if app and not getattr(abrir_chrome_real, "chrome_velho", False):
        if vivo() or abrir(app, "chrome-real"):
            try:
                return conectar("o seu Google Chrome")
            except Exception as e:
                log("   ⚠ O seu Google Chrome é antigo demais pra isso (%s). Vou usar o navegador do BPM Hunter." % str(e)[:80])
                abrir_chrome_real.chrome_velho = True
                fechar_porta()
    # 2) o Chromium do BPM Hunter, aberto como programa normal
    try:
        exe = pw.chromium.executable_path
    except Exception:
        exe = ""
    if exe and os.path.exists(exe):
        fechar_porta()
        if vivo() or abrir(exe, "chromium-real"):
            try:
                return conectar("o navegador do BPM Hunter")
            except Exception as e:
                log("   ⚠ Não consegui conectar no navegador do BPM Hunter: %s" % str(e)[:120])
                fechar_porta()
    return None


class Trabalho:
    def __init__(self, a, pasta):
        self.a, self.pasta = a, pasta
        self.ctx = self.sp = self.mj = None

    def carregar(self, quieto=False, cont=False):
        a = self.a
        if a.csv:
            lista = musicas_dos_csv(a.csv)
            muda(spotify="csv")
        else:
            muda(spotify="entrando", aviso="Clique em 🎧 Conectar Spotify (lá em cima) e entre na sua conta na janela do Chrome.")
            pg = next((x for x in self.ctx.pages if not ehpainel(x)), None) or nova_guia(self.ctx)
            if not self.sp.entrar(pg):
                muda(spotify="erro", aviso="Não consegui entrar no Spotify. Feche e abra de novo.")
                return
            muda(spotify="ok", aviso="", ocupado="Lendo suas playlists…")
            pls = self.sp.playlists()
            # v2.8: playlists coladas pelo link (as que ficam em pasta no Spotify não aparecem na lista)
            ja = {p["id"] for p in pls}
            for x in EST.get("extras") or []:
                if x.get("id") and x["id"] not in ja:
                    pls.append({"id": x["id"], "nome": x.get("nome") or "Playlist", "total": "?", "_extra": True})
            lista, vazias = [], []
            velhas = {x.get("id"): x for x in pls_ler()}
            progressivo = not EST["playlists"]     # 1ª vez: vai mostrando conforme lê
            pls.sort(key=lambda x: x["id"] in EST["ignorar"])      # v3.38: primeiro as que você deixou ligadas
            if not cont:
                self._lidas = {}
                self.sp._dir_ruim = 0
            lidas = getattr(self, "_lidas", None)
            if lidas is None:
                lidas = self._lidas = {}
            seg = 0
            for k, p in enumerate(pls, 1):
                if p["id"] in lidas and not p.get("_extra"):      # v3.38: voltou depois de fazer outra coisa: não relê
                    p["musicas"] = lidas[p["id"]]
                    lista.append(p)
                    continue
                self.mj_tick()
                muda(ocupado="Lendo playlists… %d de %d" % (k, len(pls)), prog={"feito": k, "total": len(pls), "atual": p["nome"]})
                vivo("pl", k - 1, len(pls), p["nome"])
                if PARAR.is_set():
                    log("⏸ Parei um pouco de ler as playlists pra fazer o que você pediu. Depois eu volto." if PAUSA.is_set()
                        else "⏹ Parei de ler as playlists. As que faltavam ficam como na última leitura.")
                    break
                if seg >= 4:      # v3.38: 4 seguidas sem música = o Spotify não está mostrando; não adianta insistir nas outras
                    log("⚠ O Spotify não está mostrando as músicas das playlists. Parei de ler pra não prender o resto (dá pra tentar de novo em Músicas do Mac › Reler playlists).")
                    muda(aviso="O Spotify não está mostrando as músicas das playlists agora. O resto funciona normal: Sets, hot cues e arrumar.")
                    vazias = []
                    break
                if economia_bloqueia("ler as playlists"):
                    break
                self.sp._tot = p.get("total") if str(p.get("total") or "").isdigit() else 0
                # v3.37: playlist que não mostra música prendia a leitura por mais de 1 min. Agora espera pouco e
                # as vazias ganham uma 2ª chance só no final.
                self.sp._esp = 12
                p["musicas"] = self.sp.musicas(p["id"])
                seg = 0 if p["musicas"] else seg + 1
                if p["musicas"]:
                    lidas[p["id"]] = p["musicas"]
                vm = (velhas.get(p["id"]) or {}).get("musicas")
                if not p["musicas"]:
                    if vm:
                        p["musicas"] = vm            # não respondeu agora: fica com a leitura de antes
                    elif vm is None:
                        vazias.append(p)             # nunca lida (lida e vazia antes = é vazia mesmo)
                if p.get("_extra"):
                    nm = self.sp.nome_pl(p["id"])
                    if nm and nm != p["nome"]:
                        p["nome"] = nm
                        for x in EST["extras"]:
                            if x["id"] == p["id"]:
                                x["nome"] = nm
                        cfg_gravar()
                log("   🎵 %s: %d músicas" % (p["nome"], len(p["musicas"])))
                lista.append(p)
                vivo("pl", k, pronta={"n": p["nome"], "t": ["%d música%s" % (len(p["musicas"]), "" if len(p["musicas"]) == 1 else "s")]})
                if progressivo and (k <= 3 or k % 4 == 0):
                    muda(playlists=montar_playlists(lista))
                    marcar_situacao(self.pasta)
            inteira = len(lista) == len(pls)
            for p in pls[len(lista):]:           # parou no meio: o resto vem da leitura de antes
                ms = lidas.get(p["id"]) or (velhas.get(p["id"]) or {}).get("musicas")
                lista.append(dict(p, musicas=ms or []))      # sem músicas ainda, mas aparece na lista (com a chavinha)
            self.sp._esp = 30
            for p in vazias:
                if PARAR.is_set() or economia_bloqueia("ler as playlists"):
                    break
                p["musicas"] = self.sp.musicas(p["id"])
                if p["musicas"]:
                    log("   🎵 %s: %d músicas" % (p["nome"], len(p["musicas"])))
            vivo_fim("pl")
            if inteira and any(p["musicas"] for p in lista):
                try:
                    PLS_ARQ.write_text(json.dumps({"ts": time.time(), "lista": [
                        {x: p.get(x) for x in ("id", "nome", "pasta", "musicas")} for p in lista]}, ensure_ascii=False), encoding="utf-8")
                except Exception:
                    pass
        if quieto and not lista and EST["playlists"]:
            muda(ocupado="", prog=None)
            log("⚠ O Spotify não respondeu agora; tento de novo na próxima.")
            return
        muda(playlists=montar_playlists(lista), ocupado="", prog=None)
        marcar_situacao(self.pasta)
        n = sum(len(p["musicas"]) for p in EST["playlists"])
        if not quieto:
            log("✔ %d playlists, %d músicas." % (len(EST["playlists"]), n))

    def mj_tick(self):
        """v2.2: confere o MuzJet sem parar o resto (lendo playlists, esperando comando)."""
        if FUNDO[0] and (QUER_JANELA[0] or MJ_FRENTE.is_set() or CONECTAR.is_set() or (RADAR_MOD is not None and RADAR_MOD.LOGIN_PED)):
            log("🪟 Abrindo a janela pra você entrar na conta…")
            raise TrocaModo("janela")
        if RADAR_MOD is not None:
            try:
                RADAR_MOD.login_tick(self)     # v3.35
            except Exception:
                pass
        if not self.mj:
            return
        nav_tick(self.mj)  # v3.16
        if MJ_FRENTE.is_set():
            MJ_FRENTE.clear()
            self.mj.mostrar()
        if EST["muzjet"] != "ok" and self.mj.logado():
            muda(muzjet="ok", aviso="")
            log("   ✔ MuzJet conectado.")

    def pode_esconder(self):
        """v3.46: já entrou em tudo e não está mexendo na janela? Passa a rodar sem janela."""
        if not self.mj or FUNDO[0] or FUNDO_NAO[0] or self.a.csv or type(self) is not Trabalho or EST["spotify"] != "ok" or not CMDS.empty():
            return False
        if time.time() - NAV_LOGIN[0] < 180 or (MJ_ESP[0] and not self.mj.logado()):
            return False
        if RADAR_MOD is not None and (RADAR_MOD.LOGIN_AB or RADAR_MOD.LOGIN_PED):
            return False
        if not self.mj.logado() and not EST["varr"].get("mjNao"):
            return False
        EST["varr"]["entrou"] = 1
        cfg_gravar()
        return True

    def entrar_muzjet(self):
        if EST["muzjet"] == "ok" or (self.mj and self.mj.logado()):
            muda(muzjet="ok")
            return True
        muda(muzjet="entrando", aviso="Entre na sua conta do MuzJet na janela do navegador (só na 1ª vez).")
        ok = self.mj.entrar()
        muda(muzjet="ok" if ok else "erro", aviso="" if ok else "Não consegui entrar no MuzJet.")
        return ok

    def fila(self, ids, auto=False):
        out, vistos, agora = [], set(), time.time()
        for pl in ordem_playlists(EST["playlists"]):
            if ids and pl["id"] not in ids:
                continue
            if not ids and pl["id"] in EST["ignorar"]:      # v3.41: chavinha desligada = não baixa, nem no "Baixar tudo"
                continue
            for m in pl["musicas"]:
                if m["st"] not in ("falta", "nao_achou", "erro"):
                    continue
                if auto and agora - NAO_ACHOU.get(chave(m), 0) < 86400:
                    continue
                out.append((pl, m))
        return out

    def baixar(self, ids, musica=None, auto=False):
        if musica:
            quer = set(musica) if isinstance(musica, list) else {musica}   # v3.17: várias (lançadas que faltam)
            fila, vis = [], set()
            for pl in EST["playlists"]:
                for m in pl["musicas"]:
                    if m["id"] in quer and chave(m) not in vis:
                        vis.add(chave(m))
                        fila.append((pl, m))
        else:
            fila = self.fila(ids, auto)
        if not fila:
            if not auto:
                log("Nada pra baixar aí — já tem tudo.")
            return
        if auto and self.mj and not self.mj.logado():      # v3.41: sozinho ele não puxa a janela do login pra sua frente
            log("💿 Pra baixar sozinho, entre no MuzJet 1x (clique em MuzJet lá em cima).")
            muda(muzjet="sair")
            return
        if not self.entrar_muzjet():
            return
        rel = self.pasta / ("relatorio-%s.csv" % time.strftime("%Y-%m-%d_%H%M"))
        tot = {"ok": 0, "copiada": 0, "nao_achou": 0, "erro": 0}
        with open(rel, "w", newline="", encoding="utf-8") as fr:
            w = csv.writer(fr)
            w.writerow(["playlist", "artista", "musica", "situacao", "detalhe"])
            for k, (pl, m) in enumerate(fila, 1):
                if PARAR.is_set() or (auto and not EST["auto"]):
                    log("⏹ Parado.")
                    break
                if economia_bloqueia("continuar baixando"):
                    break
                tique()
                muda(ocupado="Baixando %d de %d" % (k, len(fila)),
                     prog={"feito": k - 1, "total": len(fila), "atual": "%s — %s" % (m["artista"], m["titulo"])})
                vivo("baixa", k - 1, len(fila), "%s - %s" % (m["artista"], m["titulo"]))
                base = base_da(self.pasta, pl["nome"], m)
                base.parent.mkdir(parents=True, exist_ok=True)
                with TRAVA:
                    m["st"], m["det"] = "baixando", ""
                outra = acha_em_outra(self.pasta, base)
                todos_mac = [] if outra else acha_no_mac_todos(m)
                do_mac = todos_mac[0] if todos_mac else None
                if outra:
                    import shutil
                    shutil.copy2(outra, base.parent / outra.name)      # v3.39: fica com a versão (Edit, Remix…) no nome
                    sit, det = "copiada", "copiei de “%s”" % outra.parent.name
                elif do_mac:
                    org = do_mac.parent.name
                    for f2 in todos_mac:
                        mover_do_mac(f2, base, m, self.pasta)
                    bib_salvar()
                    outra = do_mac
                    sit, det = "copiada", "já tinha no Mac (movi de “%s”%s)" % (org, " · %d versões" % len(todos_mac) if len(todos_mac) > 1 else "")
                else:
                    try:
                        sit, det = self.mj.baixar(m, base)
                    except Exception as e:
                        sit, det = "erro", str(e)[:140]
                tot[sit] = tot.get(sit, 0) + 1
                if sit == "nao_achou":
                    NAO_ACHOU[chave(m)] = time.time()
                elif sit in ("ok", "copiada"):
                    NAO_ACHOU.pop(chave(m), None)
                    if sit == "ok" and SETS_MOD is not None:
                        try:
                            SETS_MOD.num_baixou()   # v3.19: 📊 números
                        except Exception:
                            pass
                w.writerow([pl["nome"], m["artista"], m["titulo"], sit, det])
                fr.flush()
                with TRAVA:
                    m["st"] = "tem" if sit in ("ok", "copiada") else sit
                    m["det"] = det
                    if m["st"] == "tem":
                        f = arquivo_de(base)
                        m["arq"] = f.name if f else ""
                        pl["tem"] = sum(1 for x in pl["musicas"] if x["st"] == "tem")
                sim = {"ok": "✔", "copiada": "✔", "nao_achou": "✖ não achei", "erro": "⚠"}.get(sit, sit)
                log("%s %s — %s  %s" % (sim, m["artista"], m["titulo"], det))
                vivo("baixa", k, len(fila), "", pronta={"n": "%s - %s" % (m["artista"], m["titulo"]), "t": [pl["nome"]], "x": sit not in ("ok", "copiada")})
                if not outra:
                    pausa()
        muda(ocupado="", prog=None)
        vivo_fim("baixa")
        cfg_gravar()
        log("🏁 %d baixadas · %d copiadas · %d não achei · %d erro" % (tot["ok"], tot["copiada"], tot["nao_achou"], tot["erro"]))

    def radar_baixar(self, iid):
        """v3.25: baixa uma música do 📡 Radar (pasta Música › BPM Hunter › Radar)."""
        x = RADAR_MOD.R["itens"].get(iid or "")
        if not x:
            return
        tit = x.get("titulo") or ""
        mix = x.get("mix") or ""
        if mix and not re.search(r"original", mix, re.I) and mix.lower() not in tit.lower():
            tit = "%s (%s)" % (tit, mix)
        m = {"id": "radar:" + iid, "titulo": tit, "artista": ", ".join(x.get("artistas") or []), "dur": 0}
        base = base_da(self.pasta, "Radar", m)
        base.parent.mkdir(parents=True, exist_ok=True)
        if arquivo_de(base):
            x["st"] = "baixado"
            return
        if not self.entrar_muzjet():
            return
        muda(ocupado="Baixando do Radar", prog={"feito": 0, "total": 1, "atual": "%s — %s" % (m["artista"], tit)})
        try:
            sit, det = self.mj.baixar(m, base)
        except Exception as e:
            sit, det = "erro", str(e)[:140]
        muda(ocupado="", prog=None)
        x["st"] = "baixado" if sit == "ok" else (x.get("st") or "")
        x["baixErr"] = "" if sit == "ok" else det
        RADAR_MOD.gravar()
        log("%s Radar: %s — %s  %s" % ("✔" if sit == "ok" else "✖", m["artista"], tit, det))

    def organizar(self, baixar_depois=True):
        """v2.3: procura no Mac, copia pras playlists com nome limpo e baixa o que falta."""
        muda(ocupado="Procurando suas músicas no Mac…", prog=None)
        log("🔎 Procurando as músicas que você já tem no Mac (Música, Downloads, Mesa, Documentos e HDs)…")
        log("   Se o Mac perguntar se o BPM Hunter pode ver essas pastas, clique em OK.")
        n = varrer_mac(self.pasta, lambda v: muda(ocupado="Procurando no Mac… %d músicas vistas" % v))
        log("   ✔ Achei %d músicas no Mac." % n)
        copiadas = 0
        for pl in ordem_playlists(EST["playlists"]):
            if PARAR.is_set():
                break
            achei = 0
            for m in pl["musicas"]:
                if m["st"] == "tem":
                    continue
                base = base_da(self.pasta, pl["nome"], m)
                fs = acha_no_mac_todos(m)
                if not fs:
                    continue
                final = None
                for f in fs:
                    try:
                        r = mover_do_mac(f, base, m, self.pasta)
                        final = final or r
                    except Exception as e:
                        log("   ⚠ não movi %s (%s)" % (f.name, e))
                if not final:
                    continue
                f = fs[0]
                with TRAVA:
                    m["st"], m["arq"], m["det"] = "tem", final.name, "já tinha no Mac (%s)" % f.name
                achei += 1
            with TRAVA:
                pl["tem"] = sum(1 for x in pl["musicas"] if x["st"] == "tem")
            copiadas += achei
            bib_salvar()
            if pl["total"]:
                log("📂 %s: %d de %d já estão na pasta%s · faltam %d" % (
                    pl["nome"], pl["tem"], pl["total"], (" (%d achadas no Mac agora)" % achei) if achei else "", pl["total"] - pl["tem"]))
        muda(ocupado="", prog=None)
        log("✔ Organizei: %d músicas movidas pras pastas das playlists em %s, com o nome limpo (Artista - Música, mantendo Extended/Remix). Sem cópias repetidas." % (copiadas, self.pasta))
        if baixar_depois and not PARAR.is_set():
            log("⬇ Agora vou baixar no MuzJet o que falta, começando pela Pesquisa 29…")
            self.baixar([])

    def varredura(self):
        varredura_mac(self.pasta)

    def _varredura_velha(self):
        muda(ocupado="Olhando as músicas do seu Mac…", prog=None)
        log("🔎 Olhando as músicas do Mac (Música, Downloads, Mesa, Documentos e HDs) — só olhando, não mexo em nada.")
        varrer_mac(self.pasta, lambda v: muda(ocupado="Olhando o Mac… %d músicas vistas" % v))
        rel = relatorio_mac(self.pasta)
        EST["varr"]["olhou"] = time.time()
        cfg_gravar()
        muda(ocupado="", varrRel=rel)
        log("📋 No Mac: %d músicas em %d pastas · %d com o nome pra arrumar · %d sem data de lançamento · %d sem gênero." % (
            rel["total"], rel["pastas"], rel["renomear"], rel["semData"], rel["semGenero"]))
        if SETS_MOD is not None:
            threading.Thread(target=SETS_MOD.ler_biblioteca, daemon=True).start()

    def autorizar(self, modo, continua=False):
        """v3.18: autorizou — 1º as que estão nas playlists do Spotify (se tiver), depois as outras."""
        # v3.34: "pend" = falta terminar. Fechou/atualizou no meio? Continua sozinho na próxima abertura.
        EST["varr"].update(ok=time.time(), modo=modo, pend=modo)
        cfg_gravar()
        muda(arr={"fase": "Começando…", "feito": 0, "total": 0, "ini": time.time()})
        if EST["playlists"] and modo == "juntar":
            self.organizar(baixar_depois=False)
        try:
            r = self.arrumar_outras(modo, continua)
            if not FECHAR.is_set():
                EST["varr"].pop("pend", None)
                EST["varr"]["fim"] = dict(r or {}, ts=time.time(), parou=PARAR.is_set())
                cfg_gravar()
        finally:
            muda(arr=None)
            vivo_fim("arr")
        muda(varrRel=relatorio_mac(self.pasta))

    def arrumar_outras(self, modo=None, continua=False):
        """v3.18: as músicas do Mac que NÃO estão em playlist do Spotify: procura no Beatport,
        renomeia (Artista - Música (Mix)), põe gênero/data/gravadora/BPM/tom e move pra
        Música › BPM Hunter › Do Mac (aí o 🎛 Sets mede e usa). Guarda de onde veio (↩ desfazer)."""
        import shutil
        modo = modo or EST["varr"].get("modo") or "lugar"   # lugar = renomeia na pasta de hoje · juntar = Música › BPM Hunter › Do Mac
        if not bib_carregar() or time.time() - BIB["ts"] > 3600:
            muda(ocupado="Procurando suas músicas no Mac…", prog=None)
            muda(arr={"fase": "Procurando suas músicas no Mac…", "feito": 0, "total": 0, "ini": time.time()})
            varrer_mac(self.pasta, lambda v: muda(ocupado="Procurando no Mac… %d músicas vistas" % v,
                                                  arr={"fase": "Procurando suas músicas no Mac… %d vistas" % v, "feito": 0, "total": 0, "ini": time.time()}))
        bpm = str(Path(self.pasta).resolve())
        sobra = [a for a in BIB["arqs"] if not str(Path(a["p"]).resolve()).startswith(bpm)
                 and os.path.exists(a["p"]) and not NAO_MEXER.search(a["p"])]
        ja = [a for a in sobra if a.get("ok") and (a.get("bp") or continua)]   # v3.34: não refaz as que já ficaram prontas
        if ja:
            log("   %d já estavam prontas — faço só as outras %d." % (len(ja), len(sobra) - len(ja)))
            sobra = [a for a in sobra if not (a.get("ok") and (a.get("bp") or continua))]
        if not sobra:
            log("✔ Todas as músicas do Mac já estão arrumadas.")
            muda(ocupado="", prog=None)
            return {"n": 0, "ok": 0, "bp": 0, "ja": len(ja)}
        try:
            cache = json.loads(BP_ARQ.read_text(encoding="utf-8"))
        except Exception:
            cache = {}
        try:
            reg = json.loads(ARRUMA_ARQ.read_text(encoding="utf-8"))
        except Exception:
            reg = {"rodadas": []}
        if continua and reg["rodadas"]:
            rodada = reg["rodadas"][-1]           # v3.34: é a mesma arrumação (o ↩ desfaz inteira)
        else:
            rodada = {"ts": time.time(), "mov": []}
            reg["rodadas"].append(rodada)
        juntar = modo == "juntar"
        if juntar:
            Path(self.pasta, PASTA_DO_MAC).mkdir(parents=True, exist_ok=True)
        log("🎧 Arrumando %d músicas do Mac (renomeio e procuro gênero, data e gravadora%s)…" % (
            len(sobra), " — vão pra Música › BPM Hunter › " + PASTA_DO_MAC if juntar else " — cada uma fica na pasta onde está"))
        n_bp = n_ok = falhas = 0
        t_ini = time.time()
        for i, a in enumerate(sobra, 1):
            if PARAR.is_set() or FECHAR.is_set():
                log("⏹ Parei. Clique de novo pra continuar de onde parou.")
                break
            if i % 20 == 0:                       # v3.34: guarda o andamento sempre (não só quando muda o nome)
                ARRUMA_ARQ.write_text(json.dumps(reg, ensure_ascii=False), encoding="utf-8")
                BP_ARQ.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")
                bib_salvar()
                mud_gravar()
            muda(ocupado="Arrumando as do Mac: %d de %d" % (i, len(sobra)), prog={"feito": i - 1, "total": len(sobra)},
                 arr={"fase": "Arrumando", "feito": i - 1, "total": len(sobra), "ini": t_ini, "ok": n_ok, "bp": n_bp,
                      "atual": Path(a["p"]).name, "bpOff": falhas >= 5})
            vivo("arr", i - 1, len(sobra), Path(a["p"]).name, ok=n_ok, bp=n_bp, bpOff=falhas >= 5)
            era = Path(a["p"]).name
            self.mj_tick() if self.mj else None
            antes = nomes_antes(a["p"])
            art, tit = artistas_de(a, antes), limpa_desc(a.get("t") or "")
            if not tit:
                tit = limpa_desc(Path(a["p"]).stem)
            busca = ("%s %s" % (art.split(",")[0], limpa_titulo(tit))).strip()
            info = None
            if busca:
                ck = "2|" + norm(busca)               # v3.41: as respostas vazias do Beatport não valem mais
                res = cache.get(ck)
                if res is None and falhas < 5:
                    try:
                        res = catalogo(busca)
                    except Exception:
                        res = None
                    if res is None:
                        falhas += 1
                        if falhas == 5:
                            log("⚠ Os catálogos de música não estão respondendo agora — sigo só limpando o nome (as de agora ficam pra próxima).")
                    else:
                        falhas = 0
                        cache[ck] = res
                    pausa(0.4, 0.8)
                melhor, nm = None, 0
                for r in res or []:
                    txt = "%s %s %s %s" % (" ".join(r["artistas"]), r["nome"], r["mix"], " ".join(r["remix"]))
                    n = nota(txt, tit, art or " ".join(r["artistas"]))
                    vf = set(w.lower() for w in VERSAO_RE.findall(tit + " " + Path(a["p"]).stem))
                    vb = set(w.lower() for w in VERSAO_RE.findall(r["mix"]))
                    fr = {"extended", "radio", "club", "original", "mix", "version"}
                    va = versao_do_arquivo(a, "", antes)
                    if (vf - fr and not (vf - fr) & vb) or (pv(va) - fr and not pv(va) - {"extended"} <= set(norm(txt).split())):
                        continue                  # v3.39: o arquivo é um Edit/Remix/Dub e o Beatport achou outra versão: não vale
                    if n > nm:
                        melhor, nm = r, n
                if melhor and nm >= 0.72:
                    info = completa(melhor)
            if info and art:
                art_n, tit_n = art, tit              # v3.41: o nome é o seu; do catálogo vêm só gênero, data e gravadora
                n_bp += 1
            elif info:
                art_n = ", ".join(info["artistas"])
                if len(art.split(",")) > len(info["artistas"]):
                    art_n = art
                mix = info["mix"].strip()
                tit_n = info["nome"] + (" (%s)" % mix if mix and mix.lower() != "original mix" else "")
                n_bp += 1
            else:
                art_n, tit_n = art, tit
            v = versao_do_arquivo(a, tit_n, antes)       # v3.39: Edit/Remix/Extended do arquivo nunca some
            if v:
                tit_n = "%s (%s)" % (tit_n, v)
            nome = nome_faixa(art_n, tit_n) or Path(a["p"]).stem
            destino = Path(self.pasta) / PASTA_DO_MAC if juntar else Path(a["p"]).parent
            ext = Path(a["p"]).suffix.lower()
            ext = ".aiff" if ext == ".aif" else ext
            final = destino / (nome + ext)
            final = nome_vago(final, a["p"])
            if str(final) == a["p"] or (final.exists() and os.path.samefile(final, a["p"])):
                t0 = tags5(a["p"])
                gravar_tags_bp(final, art_n, tit_n, info)   # nome já certo: só as etiquetas
                anota(a["p"], final, t0)
                a["ok"] = 1
                if info:
                    a["bp"] = 1
                    a["d"], a["g"] = a.get("d") or info.get("data") or "", a.get("g") or info.get("genero") or ""
                bib_marca(a)
                avisa_sets(final, final)
                n_ok += 1
                vivo("arr", i, ok=n_ok, bp=n_bp, pronta={"n": nome, "t": tags_vivo(info, a), "ok": bool(info)})
                continue
            try:
                shutil.move(a["p"], str(final))
            except Exception as e:
                log("   ⚠ não movi %s (%s)" % (Path(a["p"]).name, e))
                continue
            de, t0 = a["p"], tags5(final)
            rodada["mov"].append([de, str(final)])
            a["p"], a["ok"] = str(final), 1
            a["a"], a["t"] = art_n or a.get("a"), tit_n
            if info:
                a["bp"] = 1
                a["d"], a["g"] = a.get("d") or info.get("data") or "", a.get("g") or info.get("genero") or ""
            gravar_tags_bp(final, art_n, tit_n, info)
            anota(de, final, t0)
            bib_marca(a)
            avisa_sets(de, final)
            n_ok += 1
            vivo("arr", i, ok=n_ok, bp=n_bp, ren=len(rodada["mov"]), pronta={"o": era, "n": final.stem, "t": tags_vivo(info, a), "ok": bool(info)})
        ARRUMA_ARQ.write_text(json.dumps(reg, ensure_ascii=False), encoding="utf-8")
        BP_ARQ.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")
        bib_salvar()
        mud_gravar()
        muda(ocupado="", prog=None)
        log("✔ Arrumei %d músicas do Mac (%d com gênero, data ou gravadora achados na internet). %s O 🎛 Sets já mede e usa. ↩ Dá pra desfazer." % (
            n_ok, n_bp, ("Estão em Música › BPM Hunter › %s." % PASTA_DO_MAC) if juntar else "Cada uma ficou na pasta onde estava."))
        if SETS_MOD is not None:
            threading.Thread(target=SETS_MOD.ler_biblioteca, daemon=True).start()
        return {"n": len(sobra), "ok": n_ok, "bp": n_bp, "ja": len(ja)}

    def consertar(self):
        """v3.39: até a 3.38 a etiqueta ficava só com o 1º artista, e arrumar de novo tirava os outros do nome
        (e podia sumir com Edit/Remix). Volta tudo pelo nome que o arquivo tinha antes. O ↩ Desfazer continua valendo."""
        import shutil
        try:
            reg = json.loads(ARRUMA_ARQ.read_text(encoding="utf-8"))
        except Exception:
            reg = {"rodadas": []}
        par = {}                                   # arquivo de hoje → a linha do registro
        for rd in reg["rodadas"]:
            for x in rd.get("mov") or []:
                par[x[1]] = x
        bib_carregar()
        porp = {a["p"]: a for a in BIB["arqs"]}
        alvo = [p for p in dict.fromkeys(list(par) + [a["p"] for a in BIB["arqs"] if a.get("ok")])
                if os.path.exists(p) and not NAO_MEXER.search(p)]
        if alvo:
            garantir_mutagen()
        n_nome = n_tag = 0
        for i, p in enumerate(alvo, 1):
            if PARAR.is_set() or FECHAR.is_set():
                break
            if i % 25 == 1:
                muda(ocupado="Devolvendo os artistas e as versões: %d de %d" % (i, len(alvo)), prog={"feito": i - 1, "total": len(alvo), "atual": Path(p).name})
                tique()
            antes = nomes_antes(p)
            ta, tt = _tags(p)
            a = {"p": p, "a": ta or (porp.get(p) or {}).get("a") or "", "t": tt or (porp.get(p) or {}).get("t") or ""}
            art, tit = artistas_de(a, antes), limpa_desc(a["t"]) or limpa_desc(Path(p).stem)
            v = versao_do_arquivo(a, tit, antes)
            if v:
                tit = "%s (%s)" % (tit, v)
            if not art or (art == ta and tit == tt and nome_faixa(art, tit) == Path(p).stem):
                continue
            final, nome, ext, k = Path(p), nome_faixa(art, tit), Path(p).suffix, 2
            # só troca o nome se faltava artista ou versão nele
            falta = not (set(norm(art + " " + v).split()) <= set(norm(Path(p).stem).split()))
            t0 = tags5(p)
            if falta and nome != Path(p).stem:
                final = Path(p).parent / (nome + ext)
                final = nome_vago(final, p)
                try:
                    shutil.move(p, str(final))
                except Exception:
                    continue
                if p in par:
                    par[p][1] = str(final)
                else:
                    if not reg["rodadas"]:
                        reg["rodadas"].append({"ts": time.time(), "mov": []})
                    reg["rodadas"][-1]["mov"].append([p, str(final)])
                n_nome += 1
            if art != ta or tit != tt:
                gravar_tags(final, art, tit)
                n_tag += 1
            anota(p, final, t0)
            b = porp.get(p)
            if b:
                b.update(p=str(final), a=art, t=tit, x=norm("%s %s %s" % (art, tit, Path(final).stem)))
                bib_marca(b)
            avisa_sets(p, final)
            if falta:
                ARRUMA_ARQ.write_text(json.dumps(reg, ensure_ascii=False), encoding="utf-8")
        else:
            EST["varr"]["cons339"] = 1
            cfg_gravar()
        _bib_indice()
        bib_salvar()
        muda(ocupado="", prog=None)
        if n_nome or n_tag:
            log("✔ Artistas e versões de volta: %d etiquetas completadas e %d nomes de arquivo corrigidos." % (n_tag, n_nome))
        if BIB["arqs"]:
            muda(varrRel=relatorio_mac(self.pasta))
        if (n_nome or n_tag) and SETS_MOD is not None:
            threading.Thread(target=SETS_MOD.ler_biblioteca, daemon=True).start()

    def devolver_generos(self):
        """v3.43: na 3.41/3.42 o gênero que a música JÁ tinha foi trocado pelo da Deezer. Monta o relatório do que já
        foi mexido e devolve os gêneros que o Traktor / Apple Music ainda lembram."""
        bib_carregar()
        mud_ler()
        try:
            cache = json.loads(BP_ARQ.read_text(encoding="utf-8"))
        except Exception:
            cache = {}
        bp_gen = {}
        for k, L in cache.items():
            for x in (L or []) if k.startswith("2|") else []:
                if x.get("genero"):
                    bp_gen.setdefault(k[2:], set()).add(x["genero"])
        db = {}
        if SETS_MOD is not None:
            for f in list(SETS_MOD.DB.values()):
                db[f.get("p")] = f
        alvo = [a for a in BIB["arqs"] if a.get("ok") and os.path.exists(a["p"])]
        prog, n_dev, n_conf = None, 0, 0
        if alvo:
            garantir_mutagen()
        for i, a in enumerate(alvo, 1):
            if PARAR.is_set() or FECHAR.is_set():
                mud_gravar()
                break
            p = a["p"]
            if i % 25 == 1:
                muda(ocupado="Conferindo o que mudou: %d de %d" % (i, len(alvo)), prog={"feito": i - 1, "total": len(alvo), "atual": Path(p).name})
                tique()
            nm = nomes_antes(p)
            ini = (db.get(p) or {}).get("ini") or {}
            hoje = tags5(p)
            x = MUD.get(p) or {"de": str(Path(p).parent / (nm[0] + Path(p).suffix)) if nm else p, "antes": dict(hoje), "ts": time.time(), "velho": 1}
            if not a.get("bp") or not x.get("velho") or x.get("visto"):
                if x.get("velho") and nm:
                    x["dep"] = hoje
                    MUD.setdefault(p, x)
                continue
            busca = norm("%s %s" % (artistas_de(a, nm).split(",")[0], limpa_titulo(limpa_desc(a.get("t") or "") or limpa_desc(Path(p).stem))))
            meu = hoje["g"] and hoje["g"] in bp_gen.get(busca, ())        # este gênero fui eu que pus
            if ini.get("d") == 1:
                x["antes"]["d"] = ""
            if meu and ini.get("g") == 1:
                x["antes"]["g"] = ""
            elif meu:
                if prog is None:
                    prog = generos_dos_programas()
                g = next((prog[k] for k in [norm(Path(p).name)] + [norm(y + Path(p).suffix) for y in nm] if prog.get(k)), "")
                if g and g != hoje["g"]:
                    try:
                        from mutagen import File as MF
                        t = MF(p, easy=True)
                        t["genre"] = g
                        t.save()
                        a["g"] = g
                        bib_marca(a)
                        avisa_sets(p, p)
                        n_dev += 1
                    except Exception:
                        pass
                    x["antes"]["g"] = g
                elif g:
                    x["antes"]["g"] = g
                elif ini.get("g") == 0:
                    x["conf"] = 1            # tinha outro gênero e ninguém lembra qual
                    x["antes"]["g"] = "?"
                    n_conf += 1
            x["dep"], x["visto"] = tags5(p), 1
            if x["antes"] != x["dep"] or x["de"] != p:
                MUD[p] = x
        else:
            EST["varr"]["gen343"] = 1
            cfg_gravar()
        mud_gravar()
        bib_salvar()
        muda(ocupado="", prog=None)
        if n_dev:
            log("✔ Devolvi o gênero de antes em %d músicas (pelo que o Traktor/Apple Music guardou)." % n_dev)
        if n_conf:
            log("⚠ Em %d músicas eu troquei o gênero que já existia e não achei qual era. Estão em 📋 O que mudou › Conferir." % n_conf)
        if n_dev and SETS_MOD is not None:
            threading.Thread(target=SETS_MOD.ler_biblioteca, daemon=True).start()

    def desarrumar(self):
        """↩ Devolve os arquivos da última arrumação pro lugar e nome de antes."""
        import shutil
        try:
            reg = json.loads(ARRUMA_ARQ.read_text(encoding="utf-8"))
        except Exception:
            reg = {"rodadas": []}
        while reg["rodadas"] and not reg["rodadas"][-1].get("mov"):
            reg["rodadas"].pop()
        if not reg["rodadas"]:
            log("Nada pra desfazer.")
            return
        rd = reg["rodadas"].pop()
        n = 0
        for orig, novo in reversed(rd["mov"]):
            try:
                if os.path.exists(novo) and not os.path.exists(orig):
                    Path(orig).parent.mkdir(parents=True, exist_ok=True)
                    shutil.move(novo, orig)
                    x = mud_ler().pop(novo, None)
                    if x and x["antes"].get("a"):
                        gravar_tags(orig, x["antes"]["a"], x["antes"]["t"])
                    avisa_sets(novo, orig)
                    n += 1
            except Exception:
                pass
        ARRUMA_ARQ.write_text(json.dumps(reg, ensure_ascii=False), encoding="utf-8")
        BIB["ts"] = 0
        mud_gravar()
        log("↩ Desfiz: %d músicas voltaram pro lugar e o nome de antes (gênero, data e gravadora achados ficaram)." % n)
        if SETS_MOD is not None:
            threading.Thread(target=SETS_MOD.ler_biblioteca, daemon=True).start()

    def agendar(self):
        muda(proxima=time.time() + EST["intervalo"] * 60 if EST["auto"] else 0)

    def rodada_auto(self, cont=False):
        """Confere o Spotify e baixa sozinho o que entrou de novo."""
        log("🤖 Conferindo o Spotify…")
        try:
            antes = {(pl["id"], chave(m)) for pl in EST["playlists"] for m in pl["musicas"]}
            self.carregar(quieto=True, cont=cont)
            novas = [m for pl in EST["playlists"] for m in pl["musicas"] if (pl["id"], chave(m)) not in antes]
            if antes and novas:
                log("🆕 %d música(s) nova(s) nas playlists." % len(novas))
            if not PARAR.is_set():
                self.baixar([], auto=True)
        finally:
            muda(ultima=time.time())
            self.agendar()

    def rodar(self):
        cfg_ler()
        with sync_playwright() as pw:
            # v1.2: abre o SEU Google Chrome como um programa normal (sem nada de
            # "controlado por software de teste") e só se conecta nele. É isso que
            # faz o Spotify parar de pedir captcha sem fim.
            FUNDO[0] = ja_entrou() and not FUNDO_NAO[0] and not getattr(self, "com_janela", False) and not os.environ.get("BPM_CHROME")
            espera_painel()
            self.ctx = abrir_chrome_real(pw)
            if self.ctx is None and FUNDO[0]:
                FUNDO_NAO[0], FUNDO[0] = True, False
                self.ctx = abrir_chrome_real(pw)
            NAV_CTX[0] = self.ctx  # v3.16
            NAV_EST[0] = None
            NAV_INI[0] = time.time()
            if self.ctx is not None:
                for _ in range(2):         # as guias de antes podem demorar um pouco a voltar
                    time.sleep(0.7)
                    uma_janela_so(self.ctx)
                    devolve_frente()
                icone_dock(False)
            if self.ctx is None:
                opc = dict(headless=False, accept_downloads=True, no_viewport=True,
                           locale="pt-BR", ignore_default_args=["--enable-automation"],
                           args=["--disable-blink-features=AutomationControlled", "--start-maximized"])
                self.ctx = pw.chromium.launch_persistent_context(str(PERFIL), **opc)
                self.ctx.add_init_script(
                    "Object.defineProperty(navigator,'webdriver',{get:()=>undefined})")
                log("⚠ Não achei o Google Chrome instalado — usando o Chromium (pode pedir captcha).")
            # v1.6: o Chromium não tem o "Widevine" (conteúdo protegido) e o Spotify
            # web não abria ("A reprodução de conteúdo protegido não está ativa").
            # A gente só precisa LER as playlists, não tocar: finge que tem e o
            # Spotify abre normal.
            try:
                self.ctx.add_init_script(FAKE_DRM_JS)
            except Exception as e:
                log("⚠ Não consegui preparar o Spotify (%s)." % e)
            self.sp = Spotify(self.ctx)
            self.mj = MuzJet(self.ctx, DIAG)
            TICK[0] = self.mj_tick
            if not EST["playlists"] and not self.a.csv:      # v3.37: as playlists de antes aparecem na hora
                v = pls_ler()
                if v:
                    muda(playlists=montar_playlists([dict(x, pasta=x.get("pasta") or "") for x in v]))
                    marcar_situacao(self.pasta)
            try:
                muda(muzjet="entrando")
                self.mj.abrir_fundo()
                painel_frente(self.ctx)
                time.sleep(3)
                if self.mj.logado():
                    muda(muzjet="ok")
                    log("✔ MuzJet conectado.")
                else:
                    muda(muzjet="sair")
                    log("💿 MuzJet: entre na sua conta 1x (clique em MuzJet lá em cima). O navegador lembra depois.")
                if not EST["varr"].get("cons339") and (ARRUMA_ARQ.exists() or BIB_ARQ.exists()):
                    CMDS.put({"acao": "consertar"})   # v3.39: devolve os artistas/versões que sumiram
                if not EST["varr"].get("gen343") and BIB_ARQ.exists():
                    CMDS.put({"acao": "devolver_gen"})
                if not getattr(self, "trocou", False) or CONECTAR.is_set() or EST["spotify"] != "ok":
                    CMDS.put({"acao": "atualizar"})       # v3.38: tudo pela fila (dá pra mudar a ordem no painel)
                if not EST["varr"].get("olhou") and not EST["varr"].get("nao"):
                    # v3.18: 1ª vez = PERGUNTA antes de olhar o Mac (cada um organiza de um jeito)
                    log("🆕 1ª vez: posso olhar as músicas do seu Mac? Responda no quadro lá em cima.")
                elif bib_carregar() and EST["varr"].get("ok"):
                    muda(varrRel=relatorio_mac(self.pasta))
                elif bib_carregar():
                    muda(varrRel=relatorio_mac(self.pasta))
                if EST["varr"].get("pend"):       # v3.34: fechou no meio da arrumação = continua de onde parou
                    log("▶ Continuando a arrumação das músicas do Mac de onde parou.")
                    CMDS.put({"acao": "autorizar", "modo": EST["varr"]["pend"], "cont": True})
                if EST["auto"]:
                    log("🤖 Automático ligado: baixando o que falta e conferindo o Spotify a cada %d min." % EST["intervalo"])
                    CMDS.put({"acao": "baixa_auto"})
                self.laco()
            finally:
                try:
                    self.ctx.close()
                except Exception:
                    pass

    def laco(self):
        while True:
            try:
                c = CMDS.get(timeout=0.5)
            except queue.Empty:
                self.mj_tick()
                if self.pode_esconder():
                    raise TrocaModo("fundo")
                if economia_bloqueia():
                    continue
                if EST["auto"] and EST["proxima"] and time.time() >= EST["proxima"]:
                    CMDS.put({"acao": "agora"})
                elif RADAR_MOD is not None and not EST.get("ocupado") and EST["spotify"] not in ("", "entrando") and RADAR_MOD.vez():
                    PARAR.clear()
                    RADAR_MOD.rodar(self, PARAR)      # v3.25: 📡 Radar (a cada 4 h, quando estiver parado)
                continue
            ac = c.get("acao")
            CMDS.agora = ac
            PAUSA.clear()
            PARAR.clear()
            try:
                if ac == "sair":
                    return
                if ac in ("atualizar", "baixar", "baixa_auto", "radar", "agora", "radar_baixar") and economia_bloqueia({"atualizar": "ler as playlists", "radar": "olhar o Radar"}.get(ac, "baixar músicas")):
                    continue
                if ac == "atualizar":
                    self.carregar(cont=bool(c.get("cont")))
                elif ac == "baixa_auto":
                    if EST["auto"]:
                        self.baixar([], auto=True)
                        muda(ultima=time.time())
                        self.agendar()
                elif ac == "organizar":
                    PARAR.clear()
                    self.organizar()
                elif ac == "arrumar":
                    self.autorizar(c.get("modo") or EST["varr"].get("modo") or "lugar")   # v3.34: antes o quadro "Arrumando" ficava preso depois de acabar
                elif ac == "varr_nao":
                    EST["varr"]["nao"] = time.time()
                    cfg_gravar()
                    muda(varrRel=None)
                elif ac == "varredura":
                    self.varredura()
                elif ac == "autorizar":
                    self.autorizar(c.get("modo") or "lugar", continua=bool(c.get("cont")))
                elif ac == "consertar":
                    self.consertar()
                elif ac == "devolver_gen":
                    self.devolver_generos()
                elif ac == "desarrumar":
                    self.desarrumar()
                elif ac == "conferir":
                    marcar_situacao(self.pasta)
                    log("✔ Conferi a pasta de novo.")
                elif ac == "baixar":
                    self.baixar(c.get("ids") or [], c.get("musica") or c.get("musicas"))
                elif ac == "muzjet":
                    self.entrar_muzjet()
                elif ac == "radar" and RADAR_MOD is not None:
                    PARAR.clear()
                    RADAR_MOD.rodar(self, PARAR, "manual")
                elif ac == "radar_baixar" and RADAR_MOD is not None:
                    self.radar_baixar(c.get("id"))
                elif ac == "agora":
                    self.rodada_auto(cont=bool(c.get("cont")))
                elif ac == "auto":
                    muda(auto=bool(c.get("on")))
                    if c.get("intervalo"):
                        muda(intervalo=max(2, int(c["intervalo"])))
                    self.agendar()
                    cfg_gravar()
                    log("🤖 Automático %s." % ("LIGADO — confiro o Spotify a cada %d min" % EST["intervalo"] if EST["auto"] else "desligado"))
                elif ac == "ignorar":
                    with TRAVA:
                        ig = set(EST["ignorar"])
                        (ig.add if c.get("on") else ig.discard)(c.get("id"))
                        EST["ignorar"] = sorted(ig)
                    cfg_gravar()
            except TrocaModo:
                PAUSA.set()                       # o que estava fazendo volta pra fila e continua
                muda(ocupado="", prog=None)
                for x in ("arr", "baixa", "pl"):
                    vivo_fim(x)
                raise
            except Exception as e:
                log("⚠ %s" % e)
                muda(ocupado="", prog=None)
                for x in ("arr", "baixa", "pl"):
                    vivo_fim(x)
            finally:
                CMDS.agora = None
                if PAUSA.is_set() and ac in CONTINUA:     # v3.38: volta depois do que você pôs na frente
                    v = dict(c, cont=True)
                    if ac == "arrumar":
                        v["modo"] = c.get("modo") or EST["varr"].get("modo") or "lugar"
                        v["acao"] = "autorizar"
                    if v["acao"] == "autorizar":
                        EST["varr"]["pend"] = v.get("modo") or "lugar"
                        cfg_gravar()
                    CMDS.put(v, 1)


class Demo(Trabalho):
    """Só pra ver a interface, sem navegador nem downloads."""
    def rodar(self):
        ex = [
            ("Warm-up Sexta", [("Fred again..", "Delilah (pull me out of this)", 274), ("Peggy Gou", "(It Goes Like) Nanana", 217),
                               ("Disclosure", "Latch", 255), ("Kerri Chandler", "Rain", 418), ("Purple Disco Machine", "Hypnotized", 223),
                               ("Mochakk", "Jealous", 238), ("Dom Dolla", "Saving Up", 199)]),
            ("Peak Time", [("Fisher", "Losing It", 249), ("John Summit", "Where You Are", 236), ("Chris Lake", "Turn Off The Lights", 212),
                           ("Vintage Culture", "Free", 205), ("Solomun", "Home", 310)]),
            ("Clássicos 2000s", [("Daft Punk", "One More Time", 320), ("Stardust", "Music Sounds Better With You", 261),
                                 ("Eric Prydz", "Call On Me", 171), ("Benny Benassi", "Satisfaction", 285)]),
        ]
        lista = [{"id": "d%d" % i, "nome": n, "musicas": [{"titulo": t, "artista": a, "dur": d} for a, t, d in ms]} for i, (n, ms) in enumerate(ex)]
        muda(spotify="ok", playlists=montar_playlists(lista))
        rnd = random.Random(3)
        with TRAVA:
            for pl in EST["playlists"]:
                for m in pl["musicas"]:
                    m["st"] = "tem" if rnd.random() < 0.45 else "falta"
                    if m["st"] == "tem":
                        m["arq"] = "%s - %s.mp3" % (m["artista"], m["titulo"])
                pl["tem"] = sum(1 for m in pl["musicas"] if m["st"] == "tem")
        log("✔ Modo demonstração: %d playlists de exemplo." % len(lista))
        muda(auto=True, ultima=time.time() - 240)
        self.agendar()
        self.laco()

    def rodada_auto(self, cont=False):
        log("🤖 (demo) conferindo o Spotify…")
        muda(ultima=time.time())
        self.agendar()

    def entrar_muzjet(self):
        muda(muzjet="ok")
        return True

    def baixar(self, ids, musica=None, auto=False):
        fila = [(pl, m) for pl in EST["playlists"] for m in pl["musicas"] if m["id"] == musica] if musica else self.fila(ids, auto)
        PARAR.clear()
        self.entrar_muzjet()
        for k, (pl, m) in enumerate(fila, 1):
            if PARAR.is_set():
                break
            muda(ocupado="Baixando %d de %d" % (k, len(fila)), prog={"feito": k - 1, "total": len(fila), "atual": m["titulo"]})
            with TRAVA:
                m["st"] = "baixando"
            time.sleep(1.2)
            ok = random.random() < 0.8
            with TRAVA:
                m["st"] = "tem" if ok else "nao_achou"
                m["det"] = "" if ok else "melhor resultado: 41%"
                m["arq"] = "%s - %s.mp3" % (m["artista"], m["titulo"]) if ok else ""
                pl["tem"] = sum(1 for x in pl["musicas"] if x["st"] == "tem")
            log(("✔ " if ok else "✖ não achei ") + m["titulo"])
        muda(ocupado="", prog=None)


# ---------------------------------------------------------------- v2.6: celular (Tailscale) + atualizar de longe
REMOTO_ARQ = CASA / "remoto.json"
ATU_URL = "https://raw.githubusercontent.com/vitoregee-dotcom/dashV/main/ferramentas-pessoais/bpm-hunter"
# v3.22: com o repositório privado o endereço de cima deixa de responder; aí usa o site do PF
ATU_URL_SITE = "https://vitoregee-dotcom.github.io/dashV/ferramentas-pessoais/bpm-hunter"
REMOTO = {"pin": "", "nova": "", "ips": [], "conf": 0}


def remoto_pin():
    if REMOTO["pin"]:
        return REMOTO["pin"]
    try:
        REMOTO["pin"] = json.loads(REMOTO_ARQ.read_text(encoding="utf-8")).get("pin", "")
    except Exception:
        pass
    if not REMOTO["pin"]:
        import secrets
        REMOTO["pin"] = "%06d" % secrets.randbelow(10 ** 6)
        try:
            CASA.mkdir(parents=True, exist_ok=True)
            REMOTO_ARQ.write_text(json.dumps({"pin": REMOTO["pin"]}), encoding="utf-8")
        except Exception:
            pass
    return REMOTO["pin"]


def remoto_ips():
    """Endereços pra abrir no celular: o do Tailscale (100.x) e o da rede de casa."""
    ips = []
    for cmd in (["tailscale", "ip", "-4"], ["/Applications/Tailscale.app/Contents/MacOS/Tailscale", "ip", "-4"]):
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=4)
            for l in r.stdout.split():
                if l.startswith("100.") and l not in ips:
                    ips.append(("tailscale", l))
            if ips:
                break
        except Exception:
            pass
    nome = ""
    try:
        r = subprocess.run(["scutil", "--get", "LocalHostName"], capture_output=True, text=True, timeout=3)
        nome = r.stdout.strip()
    except Exception:
        pass
    try:
        import socket
        so = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        so.connect(("8.8.8.8", 80))
        ips.append(("casa", so.getsockname()[0]))
        so.close()
    except Exception:
        pass
    REMOTO["ips"] = [{"tipo": t, "ip": i} for t, i in ips]
    REMOTO["nome"] = nome


def ver_tupla(v):
    try:
        return tuple(int(x) for x in str(v).split("."))
    except Exception:
        return (0,)


def atu_base():
    """De onde baixar a versão nova: o GitHub, ou o site do PF se o GitHub não responder (repositório privado)."""
    import urllib.request
    try:
        urllib.request.urlopen(ATU_URL + "/abrir.command?t=%d" % time.time(), timeout=15).read(1)
        return ATU_URL
    except Exception:
        return ATU_URL_SITE


def remoto_vigia():
    """A cada 5 min: tem versão nova? Tailscale ligado? (v3.15: era 30 min, o botão verde demorava)"""
    while True:
        try:
            remoto_ips()
        except Exception:
            pass
        try:
            import urllib.request
            txt = urllib.request.urlopen(atu_base() + "/bpm_hunter.py?t=%d" % time.time(), timeout=15).read(4000).decode("utf-8", "ignore")
            mt = re.search(r'VERSAO = "([\d.]+)"', txt)
            REMOTO["nova"] = mt.group(1) if mt and ver_tupla(mt.group(1)) > ver_tupla(VERSAO) else ""
        except Exception:
            pass
        time.sleep(300)


def atualizar_app():
    """Baixa a versão nova e recomeça sozinho (dá pra fazer pelo celular)."""
    import urllib.request
    log("⬆ Atualizando o BPM Hunter…")
    base = atu_base()
    for f in ("bpm_hunter.py", "sets.py", "radar.py", "interface.html", "icone.png", "icone-p.png", "abrir.command"):
        try:
            dado = urllib.request.urlopen(base + "/" + f + "?t=%d" % time.time(), timeout=30).read()
            if f == "bpm_hunter.py":
                compile(dado, f, "exec")  # não troca por um arquivo quebrado
            tmp = AQUI / (f + ".novo")
            tmp.write_bytes(dado)
            os.replace(tmp, AQUI / f)
        except Exception as e:
            log("⚠ Não consegui baixar %s (%s) — continuo nesta versão." % (f, e))
            return False
    try:
        os.chmod(AQUI / "abrir.command", 0o755)
    except Exception:
        pass
    log("✔ Versão nova baixada. Recomeçando em 3 s…")

    def _rec():
        time.sleep(3)
        try:
            mata_navegador(3)
        except Exception:
            pass
        subprocess.Popen(["bash", str(AQUI / "abrir.command"), "--sem-abrir"], cwd=str(AQUI),
                         start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1)
        os._exit(0)
    threading.Thread(target=_rec, daemon=True).start()
    return True


# v2.9: o painel abre numa guia só. Se já tem uma guia do painel no Chrome, vai pra ela
# (e fecha as repetidas) em vez de abrir outra.
PAINEL_AS = r'''
on run argv
  set u to item 1 of argv
  tell application "Google Chrome"
    set achou to false
    repeat with w in windows
      set n to count of tabs of w
      repeat with i from n to 1 by -1
        set t to tab i of w
        if (URL of t) starts with u then
          if achou then
            close t
          else
            set achou to true
            set active tab index of w to i
            set index of w to 1
          end if
        end if
      end repeat
    end repeat
    if achou then
      activate
      return "ok"
    end if
  end tell
  return "nao"
end run
'''


def ehpainel(pg):
    try:
        return (pg.url or "").startswith("http://127.0.0.1:%d" % PORTA)
    except Exception:
        return False


SEM_ABRIR = [False]   # v3.19: recomeçou pela atualização = o painel que já estava aberto continua (não abre outro)


def painel_frente(ctx):
    """v3.3: o painel NÃO fica no navegador do BPM Hunter (só Spotify/MuzJet lá).
    Fecha guia do painel que tenha ficado lá e mostra o painel no SEU navegador."""
    try:
        for x in list(ctx.pages):
            if ehpainel(x) and len(ctx.pages) > 1:
                x.close()
    except Exception:
        pass
    if SEM_ABRIR[0]:
        return
    for _ in range(16):          # v3.19: espera o painel que já estava aberto se reconectar (não abre um 2º)
        if time.time() - ULT_LOCAL[0] < 5:
            return
        time.sleep(0.5)
    abrir_painel("http://127.0.0.1:%d/" % PORTA)


ULT_ABRIU = [0.0]
ULT_LOCAL = [0.0]  # v3.3: última vez que o painel aberto no seu navegador (neste Mac) perguntou o estado


ULT_VISTO = [0.0]  # v3.33: última vez que o painel deste Mac perguntou o estado ESTANDO à vista
JANELAS = {}       # v3.33: painéis abertos neste Mac (código de cada janela)
FECHA_J = []       # v3.33: janelas antigas que devem se fechar (o ícone abriu uma nova)
CHROME_USUARIO = "/Applications/Google Chrome.app"


def chrome_perfis():
    """v3.4: as contas (perfis) do Google Chrome deste Mac, pra escolher onde o painel abre."""
    try:
        ls = json.loads((Path.home() / "Library/Application Support/Google/Chrome/Local State").read_text(encoding="utf-8"))
        ic = (ls.get("profile") or {}).get("info_cache") or {}
        r = []
        for d, v in ic.items():
            r.append({"dir": d, "nome": v.get("name") or d, "email": v.get("user_name") or ""})
        r.sort(key=lambda x: (x["dir"] != "Default", x["nome"].lower()))
        return r
    except Exception:
        return []


def abrir_painel(url, esperar=0, forcar=False, icone=False):
    """v3.3: abre o painel no SEU navegador (o Chrome que você usa, com a sua conta),
    não no navegador do BPM Hunter. Se o painel já está aberto (perguntou o estado
    há poucos segundos), não abre guia repetida: só traz o seu navegador pra frente."""
    if sys.platform != "darwin":
        webbrowser.open(url)
        return
    try:
        tem_chrome = os.path.exists(CHROME_USUARIO)
        # v3.33: clique no ícone com o painel minimizado ou escondido atrás de outra janela só trazia o
        # Chrome pra frente ("não está abrindo"). Agora só vale "já está aberto" se ele está À VISTA;
        # escondido = abre um novo na frente e o antigo se fecha sozinho.
        aberto = ULT_VISTO[0] if icone else ULT_LOCAL[0]
        if not forcar and (time.time() - aberto < 4 or time.time() - ULT_ABRIU[0] < 8):
            if tem_chrome:
                subprocess.run(["open", "-a", CHROME_USUARIO], timeout=8)
            return
        ULT_ABRIU[0] = time.time()
        if icone:
            FECHA_J[:] = list(JANELAS)[-20:]
        pf = PERFIL[0]
        if tem_chrome and pf != "padrao":
            # v3.6: JANELA NOVA só do painel (não uma guia a mais na janela que já estava aberta),
            # na conta do Chrome que você escolheu
            ar = ["open", "-na", CHROME_USUARIO, "--args"] + (["--profile-directory=" + pf] if pf else []) + ["--app=" + url]  # v3.14: janela de PROGRAMA (sem abas nem barra de endereço), como um software
            subprocess.run(ar, timeout=8)
            # v3.13: a janela nova às vezes nascia ATRÁS das outras ("tive que ficar procurando") — traz o Chrome pra frente
            time.sleep(1.2)
            subprocess.run(["open", "-a", CHROME_USUARIO], timeout=8)
        else:
            subprocess.run(["open", url], timeout=8)
    except Exception:
        webbrowser.open(url)


# ---------------------------------------------------------------- interface (servidor local)
def passa_na_frente():
    """v3.38: o que você clica não espera as playlists: a leitura para, faz o que pediu e depois continua."""
    if CMDS.agora in ("atualizar", "agora"):
        PAUSA.set()
        PARAR.set()


class Web(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _resp(self, cod, corpo, tipo="application/json"):
        b = corpo if isinstance(corpo, bytes) else corpo.encode("utf-8")
        self.send_response(cod)
        self.send_header("Content-Type", tipo + "; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(b)

    def _local(self):
        return self.client_address[0] in ("127.0.0.1", "::1")

    def _pode(self):
        """v2.6: do próprio Mac sempre; do celular só com o PIN.
        v3.8: pelo Tailscale (100.64–127.x.x) também sem PIN — só os seus aparelhos entram por ele."""
        if self._local():
            return True
        try:
            a, b = [int(x) for x in self.client_address[0].split(".")[:2]]
            if a == 100 and 64 <= b <= 127:
                return True
        except Exception:
            pass
        pin = self.headers.get("X-Pin") or ""
        if not pin:  # v3.0: o tocador (<audio>) não manda cabeçalho — vai no endereço
            mt = re.search(r"[?&]pin=(\d+)", self.path)
            pin = mt.group(1) if mt else ""
        return bool(pin) and pin == remoto_pin()

    def do_GET(self):
        if self.path.split("?")[0] in ("/", "/index.html"):  # v3.7: o QR code manda /?pin=
            return self._resp(200, (AQUI / "interface.html").read_bytes(), "text/html")
        if self.path.startswith("/icone.png"):
            try:
                return self._resp(200, (AQUI / "icone.png").read_bytes(), "image/png")
            except Exception:
                return self._resp(404, "{}")
        if self.path.startswith("/api/mostrar"):
            # v2.9: o ícone do Dock pede pra mostrar o painel (sem abrir guia repetida)
            if self._local():
                threading.Thread(target=abrir_painel, args=("http://127.0.0.1:%d/" % PORTA,), kwargs={"icone": True}, daemon=True).start()
            return self._resp(200, "{}")
        if self.path.startswith("/api/audio") or self.path.startswith("/api/sets"):
            if not self._pode():
                return self._resp(401, '{"pin":true}')
            if SETS_MOD is None:
                return self._resp(500, '{"msg":"sets.py faltando"}')
            if self.path.startswith("/api/audio"):
                return self._audio()
            if self.path.startswith("/api/sets/faixas"):
                return self._resp(200, json.dumps(SETS_MOD.faixas_painel(), ensure_ascii=False))
            return self._resp(200, json.dumps(SETS_MOD.estado(), ensure_ascii=False))
        if self.path.startswith("/api/radar"):
            if not self._pode():
                return self._resp(401, '{"pin":true}')
            if RADAR_MOD is None:
                return self._resp(500, '{"msg":"radar.py faltando"}')
            return self._resp(200, json.dumps(RADAR_MOD.estado(), ensure_ascii=False))
        if self.path.startswith("/api/estado"):
            if self._local():
                ULT_LOCAL[0] = time.time()
                mj = re.search(r"[?&]j=(\w{1,20})", self.path)
                if mj:
                    JANELAS[mj.group(1)] = time.time()
                    while len(JANELAS) > 40:
                        JANELAS.pop(next(iter(JANELAS)), None)
                    if "v=1" in self.path and mj.group(1) not in FECHA_J:
                        ULT_VISTO[0] = time.time()
            if not self._pode():
                return self._resp(401, '{"pin":true}')
            with TRAVA:
                d = dict(EST)
            d["nova"] = REMOTO["nova"]
            d["fila"] = CMDS.lista()
            d["vivo"] = SETS_MOD.vivos() if SETS_MOD is not None else {}
            if self._local() and FECHA_J:
                d["fechaj"] = list(FECHA_J)
            try:      # v3.25: espaço livre no disco (pra previsão do tamanho)
                d["livre"] = shutil_disco(EST["pasta"])
                d["celular"] = rede_celular()
            except Exception:
                pass
            d["remoto"] = not self._local()
            if self._local():
                d["acesso"] = {"pin": remoto_pin(), "ips": REMOTO["ips"], "nome": REMOTO.get("nome", ""), "porta": PORTA}
                d["perfil"] = PERFIL[0]
                d["perfis"] = chrome_perfis()
            return self._resp(200, json.dumps(d, ensure_ascii=False))
        self._resp(404, "{}")

    def _audio(self):
        """v3.0: toca a música no painel (Mac ou iPad), com pulo pro meio (Range)."""
        from urllib.parse import urlparse, parse_qs
        fid = (parse_qs(urlparse(self.path).query).get("id") or [""])[0]
        p = SETS_MOD.caminho(fid)
        if not p or not os.path.exists(p):
            return self._resp(404, "{}")
        tam = os.path.getsize(p)
        ext = os.path.splitext(p)[1].lower()
        tipo = {".mp3": "audio/mpeg", ".m4a": "audio/mp4", ".wav": "audio/wav", ".flac": "audio/flac",
                ".aiff": "audio/aiff", ".aif": "audio/aiff"}.get(ext, "application/octet-stream")
        ini, fim = 0, tam - 1
        rg = self.headers.get("Range")
        mt = re.match(r"bytes=(\d*)-(\d*)", rg or "")
        if mt:
            if mt.group(1):
                ini = int(mt.group(1))
                if mt.group(2):
                    fim = min(tam - 1, int(mt.group(2)))
            elif mt.group(2):
                ini = max(0, tam - int(mt.group(2)))
        self.send_response(206 if mt else 200)
        self.send_header("Content-Type", tipo)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(fim - ini + 1))
        if mt:
            self.send_header("Content-Range", "bytes %d-%d/%d" % (ini, fim, tam))
        self.end_headers()
        try:
            with open(p, "rb") as f:
                f.seek(ini)
                falta = fim - ini + 1
                while falta > 0:
                    b = f.read(min(65536, falta))
                    if not b:
                        break
                    self.wfile.write(b)
                    falta -= len(b)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def _sets_cmd(self, ac, c):
        M = SETS_MOD
        if M is None:
            return {"ok": False, "msg": "sets.py faltando — atualize o BPM Hunter."}
        if ac == "set_montar":
            return M.montar(c.get("prm") or {})
        if ac == "set_trocar":
            f = M.trocar(c.get("prm") or {}, c.get("ids") or [], int(c.get("pos") or 0))
            return {"ok": bool(f), "faixa": f}
        if ac == "set_salvar":
            return {"ok": True, "id": M.salvar_set(c.get("nome"), c.get("ids") or [], c.get("prm"), c.get("sid"), c.get("auto"))}
        if ac == "set_auto":                           # v3.32: salva sozinho (quem esquece de salvar)
            return {"ok": True, "id": M.salvar_auto(c.get("nome"), c.get("ids") or [], c.get("prm"), c.get("auto"))}
        if ac == "set_abrir":
            r = M.abrir_set(c.get("sid"))
            return {"ok": bool(r), "set": r}
        if ac == "set_apagar":
            M.apagar_set(c.get("sid"))
            return {"ok": True}
        if ac == "set_exportar":
            arq = M.exportar(c.get("nome"), c.get("ids") or [])
            M.rekordbox_xml()
            log("💾 Set exportado: %s (no Rekordbox: Arquivo › Importar › Playlist)" % arq)
            if c.get("abrir") and self._local():
                subprocess.Popen(["open", "-R", arq] if sys.platform == "darwin" else ["xdg-open", os.path.dirname(arq)])
            return {"ok": True, "arq": arq}
        if ac == "set_cue":
            if c.get("parar"):
                M.CUE_PARAR.set()
            else:
                M.CUE_PEDIDO.set()
                log("🎯 Vou marcar os hot cues assim que der (só nas músicas que ainda não têm).")
            return {"ok": True}
        if ac == "set_numeros":
            return dict(M.numeros(), ok=True)
        if ac == "set_continuar":
            return M.continuar(c.get("prm") or {}, c.get("ids") or [], c.get("mins") or 30, c.get("onde") or "fim")
        if ac == "set_faltam":
            L = M.faltam_lancadas(c.get("dias") or 60)
            return {"ok": True, "lista": L[:80], "n": len(L)}
        if ac == "set_mexer":
            return {"ok": M.mexer(c)}
        if ac == "set_vocal":
            if c.get("parar"):
                M.VOCAL_PARAR.set()
            else:
                M.VOCAL_PEDIDO.set()
                log("🎤 Vou medir o vocal das músicas assim que der (na 1ª vez instala o separador de voz, ~1 GB).")
            return {"ok": True}
        if ac == "set_pendrives":
            return {"ok": True, "lista": M.pendrive_volumes()}
        if ac == "set_pendrive":
            return M.pendrive(c.get("nome"), c.get("ids") or [], c.get("vol"))
        if ac == "set_pista":
            return M.pista()
        if ac == "set_hist":
            threading.Thread(target=M.ler_historicos, daemon=True).start()
            return {"ok": True}
        if ac == "set_reler":
            threading.Thread(target=M.ler_biblioteca, daemon=True).start()
            return {"ok": True}
        return {"ok": False}

    def do_POST(self):
        if not self.path.startswith("/api/cmd"):
            return self._resp(404, "{}")
        if not self._pode():
            return self._resp(401, '{"pin":true}')
        n = int(self.headers.get("Content-Length") or 0)
        try:
            c = json.loads(self.rfile.read(n) or b"{}")
        except Exception:
            c = {}
        ac = c.get("acao")
        if ac and ac.startswith("set_"):
            try:
                r = self._sets_cmd(ac, c)
            except Exception as e:
                r = {"ok": False, "msg": str(e)}
            return self._resp(200, json.dumps(r, ensure_ascii=False))
        if ac and ac.startswith("radar_") and ac not in ("radar_agora", "radar_login", "radar_baixar"):
            r = {"ok": False}
            try:
                M = RADAR_MOD
                if ac == "radar_nota":
                    r = {"ok": M.nota_usuario(c.get("id"), c.get("st") or "")}
                elif ac == "radar_cfg":
                    for k in ("on", "horas", "notMin"):
                        if k in c:
                            M.R["cfg"][k] = c[k]
                    M.gravar()
                    r = {"ok": True}
                elif ac == "radar_notif":
                    if "on" in c:
                        M.R["notif"]["on"] = bool(c["on"])
                        M.gravar()
                    if c.get("teste"):
                        r = {"ok": M.notificar("📡 BPM Hunter", "Pronto! É aqui que vou te avisar quando sair coisa com a sua cara.")}
                    else:
                        r = {"ok": True}
                elif ac == "radar_seguir":
                    r = {"ok": M.seguir(c.get("nome"), c.get("tipo") or "art")}
            except Exception as e:
                r = {"ok": False, "msg": str(e)}
            return self._resp(200, json.dumps(r, ensure_ascii=False))
        if ac == "radar_agora":
            c = {"acao": "radar"}
            if EST.get("ocupado"):
                log("📡 O Radar roda assim que eu terminar o que estou fazendo (%s)." % EST["ocupado"])
        if ac in ("rep_ver", "rep_tirar", "rep_volta"):      # v3.46: 🧹 repetidas
            if CMDS.agora in ("arrumar", "autorizar", "organizar", "consertar", "desarrumar", "devolver_gen", "baixar", "baixa_auto"):
                return self._resp(200, json.dumps({"ok": False, "msg": "Estou mexendo nas músicas agora. Clique em Parar ou espere terminar e tente de novo."}))
            if not REP_TR.acquire(blocking=False):
                return self._resp(200, json.dumps({"ok": False, "msg": "Já estou procurando as repetidas. Espere um pouco."}))
            try:
                if ac == "rep_ver":
                    r_ = {"ok": True, "grupos": acha_repetidas(EST["pasta"]), "volta": REP_ARQ.exists() and len(REP_ARQ.read_text(encoding="utf-8")) > 5}
                elif ac == "rep_tirar":
                    n, e = tira_repetidas(c.get("ps") or [])
                    r_ = {"ok": True, "n": n, "erros": e}
                else:
                    r_ = {"ok": True, "n": volta_repetidas()}
            except Exception as e:
                r_ = {"ok": False, "msg": str(e)[:160]}
            finally:
                REP_TR.release()
            return self._resp(200, json.dumps(r_, ensure_ascii=False))
        if ac == "mudancas":                     # v3.43: 📋 O que mudou
            L = []
            for p, x in list(mud_ler().items()):
                L.append({"p": p if self._local() else "", "de": Path(x["de"]).name, "para": Path(p).name, "ts": x.get("ts"),
                          "a": x["antes"], "d": x.get("dep") or {}, "c": 1 if x.get("conf") else 0})
            L.sort(key=lambda x: -(x["ts"] or 0))
            return self._resp(200, json.dumps({"ok": True, "lista": L}, ensure_ascii=False))
        if ac == "mud_genero":                   # corrige o gênero na própria lista
            p, g = str(c.get("p") or ""), str(c.get("g") or "").strip()[:60]
            ok = False
            if p in mud_ler() and g and os.path.exists(p):
                try:
                    from mutagen import File as MF
                    t = MF(p, easy=True)
                    t["genre"] = g
                    t.save()
                    MUD[p]["dep"] = tags5(p)
                    MUD[p].pop("conf", None)
                    mud_gravar()
                    b = next((a for a in BIB["arqs"] if a["p"] == p), None)
                    if b:
                        b["g"] = g
                        bib_marca(b)
                        bib_salvar()
                    avisa_sets(p, p)
                    ok = True
                except Exception:
                    pass
            return self._resp(200, json.dumps({"ok": ok}))
        if ac == "parar":
            PAUSA.clear()
            PARAR.set()
        elif ac == "fila":          # v3.38: mudar a ordem / fazer agora / tirar
            CMDS.mexe(int(c.get("id") or 0), c.get("o") or "")
            if c.get("o") == "agora" and CMDS.agora in CONTINUA:
                PAUSA.set()
                PARAR.set()
        elif ac == "conectar":
            if EST["spotify"] in ("ok", "csv"):
                return self._resp(200, "{}")
            CONECTAR.set()
            trazer_chrome()
            if EST["spotify"] != "entrando":
                log("⏳ Ainda estou abrindo o navegador — assim que ele abrir, vai direto pra tela de login do Spotify.")
        elif ac == "radar_login" and RADAR_MOD is not None:
            RADAR_MOD.pedir_login(c.get("site") or "bp")      # v3.35: abre na hora, sem fila
        elif ac == "muzjet":
            # v2.2: só mostra a aba do MuzJet (quem confere o login é o mj_tick)
            MJ_FRENTE.set()
        elif ac == "auto":
            muda(auto=bool(c.get("on")))
            if c.get("intervalo"):
                muda(intervalo=max(2, int(c["intervalo"])))
            muda(proxima=time.time() + EST["intervalo"] * 60 if EST["auto"] else 0)
            cfg_gravar()
            log("🤖 Automático %s." % ("LIGADO — confiro o Spotify a cada %d min" % EST["intervalo"] if EST["auto"] else "desligado"))
        elif ac == "ignorar":
            with TRAVA:
                ig = set(EST["ignorar"])
                (ig.add if c.get("on") else ig.discard)(c.get("id"))
                EST["ignorar"] = sorted(ig)
            cfg_gravar()
        elif ac == "fechar":
            CMDS.put({"acao": "sair"})
            FECHAR.set()
            # v2.1: fecha de verdade mesmo se o trabalho estiver preso esperando um login
            def _sair():
                time.sleep(4)
                try:
                    mata_navegador(3)
                except Exception:
                    pass
                os._exit(0)
            threading.Thread(target=_sair, daemon=True).start()
        elif ac == "perfil":
            PERFIL[0] = str(c.get("dir") or "")
            cfg_gravar()
            if PERFIL[0]:
                log("🌐 O painel vai abrir sempre nessa conta do Chrome.")
                threading.Thread(target=abrir_painel, args=("http://127.0.0.1:%d/" % PORTA, 0, True), daemon=True).start()
            return self._resp(200, '{"ok":true}')
        elif ac == "addpl":
            m = re.search(r"playlist[/:]([A-Za-z0-9]{10,})", c.get("url") or "")
            if not m:
                return self._resp(200, '{"ok":false,"msg":"Não achei o link de uma playlist. No Spotify: ⋯ › Compartilhar › Copiar link da playlist."}')
            pid = m.group(1)
            with TRAVA:
                if not any(x.get("id") == pid for x in EST["extras"]):
                    EST["extras"].append({"id": pid, "nome": ""})
            cfg_gravar()
            log("➕ Playlist adicionada pelo link. Lendo do Spotify…")
            CMDS.put({"acao": "atualizar"})
        elif ac == "economia":        # v3.25: "Usar mesmo assim" / voltar a economizar
            muda(econForcar=bool(c.get("forcar")))
            log("📶 %s" % ("Ok — uso a internet do celular mesmo assim." if EST["econForcar"] else "Voltei a economizar os dados do celular."))
        elif ac == "varredura":       # v3.19: na hora, sem esperar a fila
            threading.Thread(target=varredura_mac, args=(EST["pasta"],), daemon=True).start()
        elif ac == "varr_nao":
            EST["varr"]["nao"] = time.time()
            cfg_gravar()
            muda(varrRel=None)
        elif ac in ("autorizar", "arrumar") and EST.get("ocupado"):
            log("⏳ Vou arrumar assim que terminar o que estou fazendo agora (%s)." % EST["ocupado"])
            muda(arr={"fila": 1, "antes": EST["ocupado"]})   # v3.20: o painel mostra que está na fila
            EST["varr"].update(ok=EST["varr"].get("ok") or time.time(), modo=c.get("modo") or EST["varr"].get("modo") or "lugar")
            EST["varr"]["pend"] = EST["varr"]["modo"]     # v3.34: se fechar antes de começar, não se perde
            cfg_gravar()
            CMDS.put(c)
            passa_na_frente()
        elif ac == "atualizar_app":
            if not atualizar_app():
                return self._resp(200, '{"ok":false}')
        elif ac == "pasta":
            alvo = EST["pasta"]
            if c.get("playlist"):
                alvo = str(Path(EST["pasta"]) / nome_arquivo(c["playlist"]))
            Path(alvo).mkdir(parents=True, exist_ok=True)
            subprocess.Popen(["open", alvo] if sys.platform == "darwin" else ["xdg-open", alvo])
        else:
            CMDS.put(c)
            if ac != "atualizar":
                passa_na_frente()
        self._resp(200, '{"ok":true}')


def main():
    global PORTA
    ap = argparse.ArgumentParser(description="BPM Hunter")
    ap.add_argument("--pasta", default=str(PASTA_PADRAO))
    ap.add_argument("--csv")
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--porta", type=int, default=PORTA)
    ap.add_argument("--sem-abrir", action="store_true")
    a = ap.parse_args()

    PORTA = a.porta  # v3.2: o painel no navegador usa a porta escolhida
    pasta = Path(a.pasta).expanduser()
    pasta.mkdir(parents=True, exist_ok=True)
    CASA.mkdir(parents=True, exist_ok=True)
    muda(pasta=str(pasta))

    # v2.6: escuta também na rede (Tailscale/Wi-Fi) — de fora só entra com o PIN
    try:
        srv = ThreadingHTTPServer(("0.0.0.0", a.porta), Web)
    except Exception:
        srv = ThreadingHTTPServer(("127.0.0.1", a.porta), Web)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    remoto_pin()
    threading.Thread(target=remoto_vigia, daemon=True).start()
    if SETS_MOD is not None:
        SETS_MOD.init(log, pasta)
    if RADAR_MOD is not None:
        def _painel_url():
            ts = [x["ip"] for x in REMOTO.get("ips") or [] if x.get("tipo") == "tailscale"]
            return "http://%s:%d/?radar=1" % (ts[0], PORTA) if ts else ""
        try:
            RADAR_MOD.init(log, SETS_MOD, _painel_url, lambda: EST["playlists"])
            RADAR_MOD.BLOQ[0] = economia_bloqueia
            RADAR_MOD.MOSTRAR[0] = trazer_chrome
            RADAR_MOD.TIQUE[0] = tique
            RADAR_MOD.NOVA[0] = nova_guia
        except Exception as e:
            print("Radar não iniciou:", e)
    url = "http://127.0.0.1:%d/" % a.porta
    print("🎛  BPM Hunter v%s — interface em %s" % (VERSAO, url))
    print("    Músicas em: %s" % pasta)
    print("    Pra fechar: Ctrl+C aqui.")
    SEM_ABRIR[0] = bool(a.sem_abrir)
    if not a.sem_abrir:
        abrir_painel(url)  # v3.3: no seu navegador
    # v3.2: no normal, o painel abre como 1ª guia do navegador do BPM Hunter (abrir_chrome_real)

    if a.demo:
        t = Demo(a, pasta)
    else:
        if not sync_playwright:
            print("Falta instalar. Rode primeiro o instalar.command.")
            sys.exit(1)
        t = Trabalho(a, pasta)
    # v1.4: se der qualquer erro (Chrome fechado, internet caiu…), o painel NÃO fecha:
    # mostra o erro e começa de novo sozinho.
    erros = 0
    try:
        while True:
            try:
                t.rodar()
                if FECHAR.is_set() or a.demo:
                    break
            except KeyboardInterrupt:
                break
            except TrocaModo as e:                # v3.46: mesmo trabalho, navegador com/sem janela
                if FECHAR.is_set():
                    break
                t = Trabalho(a, pasta)
                t.trocou, t.com_janela = True, str(e) == "janela"
                continue
            except Exception as e:
                erros += 1
                log("⚠ Deu um erro: %s" % e)
                try:
                    with open(CASA / "log.txt", "a", encoding="utf-8") as f:
                        f.write(traceback.format_exc() + "\n")
                except Exception:
                    pass
                espera = 5 if erros < 3 else 30
                muda(spotify="erro", ocupado="", prog=None,
                     aviso="⚠ Deu um erro (%s). Já estou começando de novo sozinho em %d s." % (str(e)[:120], espera))
            if FECHAR.is_set():
                break
            time.sleep(espera if erros else 2)
            while not CMDS.empty():
                try:
                    CMDS.get_nowait()
                except Exception:
                    break
            t = Trabalho(a, pasta)
    finally:
        srv.shutdown()


if __name__ == "__main__":
    main()
