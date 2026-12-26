// PartsFlow no WhatsApp — fundo (service worker).
// Guarda qual aba é o PF e qual é o WhatsApp Web, leva as perguntas do painel pro PF
// e manda a fila de mensagens uma por uma (abre a conversa, o whatsapp.js aperta enviar e confirma).
'use strict';
var PF_URLS = ['https://vitoregee-dotcom.github.io/*', 'https://*.vercel.app/*', 'http://localhost/*', 'http://127.0.0.1/*'];
var PAUSA_MIN = 4000, PAUSA_MAX = 9000; // pausa entre uma mensagem e outra (parecer envio normal)

function guardar(o) { return chrome.storage.local.set(o); }
function ler(k) { return chrome.storage.local.get(k); }

async function tabExiste(id) { if (!id) return false; try { await chrome.tabs.get(id); return true; } catch (e) { return false; } }

// acha a aba do PartsFlow (a última que se apresentou, senão pergunta pra cada aba possível)
// 3.1 - BUG ("Abra o PartsFlow" com a aba do PF aberta): a aba guardada podia estar com a ponte MORTA (extensão atualizada/recarregada
// depois que o PF abriu → o ponte.js antigo não responde mais) e o fundo devolvia "semPF" sem procurar de novo. Agora: confere com ping;
// aba do PF que não responde ganha o ponte.js de novo (chrome.scripting) e, se nem assim, avisa "dê F5 na aba do PF" (erro 'pfF5').
async function pingPF(id) { try { var r = await chrome.tabs.sendMessage(id, { t: 'ping' }); return !!(r && r.pf); } catch (e) { return false; } }
async function reinjetar(id) { try { await chrome.scripting.executeScript({ target: { tabId: id, allFrames: true }, files: ['ponte.js'] }); await new Promise(function (ok) { setTimeout(ok, 400); }); return await pingPF(id); } catch (e) { return false; } }
var _pfTemAba = false;
// 6.4 - endereço do PF (o último que se apresentou; padrão = GitHub Pages)
var PF_URL_PADRAO = 'https://vitoregee-dotcom.github.io/dashV/';
function pfUrlGuardar(u) { try { var x = new URL(u); if (!/^https?:/.test(x.protocol)) return; guardar({ pfUrl: x.origin + x.pathname }); } catch (e) { } }
async function abrirPFNaTela(tela) {
  var s = await ler(['pfUrl']), base = s.pfUrl || PF_URL_PADRAO, url = base + (base.indexOf('?') >= 0 ? '&' : '?') + 'pftela=' + encodeURIComponent(tela), t = null;
  // 7.0 - A pedido do Vitor ("pedi pra abrir o pedido, mas abriu em outra janela… não dá pra ser na mesma guia?"): se já existe uma aba do PF (mesmo sem responder),
  // ela é reaproveitada (vai pra tela pedida); senão a aba nova abre numa janela NORMAL do Chrome que já existe — nunca uma janela nova só pra ela.
  try { var tabs = await chrome.tabs.query({ url: PF_URLS }); if (tabs.length) { t = await chrome.tabs.update(tabs[0].id, { url: url, active: true }); await guardar({ pfTab: tabs[0].id }); } } catch (e) { t = null; }
  if (!t) {
    var wid = null; try { var ws = await chrome.windows.getAll({ windowTypes: ['normal'] }); var w = ws.find(function (x) { return x.focused; }) || ws[0]; if (w) wid = w.id; } catch (e) { }
    var op = { url: url, active: true }; if (wid != null) op.windowId = wid;
    t = await chrome.tabs.create(op);
  }
  try { await chrome.windows.update(t.windowId, { focused: true }); } catch (e) { }
}
// 24.8 - abre o PF: guia que já existe = vai pra ela; senão guia nova numa janela normal
// 25.4 - A pedido do Vitor ("coloca para abrir em segundo plano a guia. Não precisa ir para ela direto"): a guia nova abre ATRÁS (sem trocar de guia);
// se o PF já está aberto, nada muda (continua no WhatsApp).
async function abrirPF() {
  var tabs = []; try { tabs = await chrome.tabs.query({ url: PF_URLS }); } catch (e) { }
  if (tabs.length) return 'ja';
  var s = await ler(['pfUrl']), url = s.pfUrl || PF_URL_PADRAO, wid = null;
  try { var ws = await chrome.windows.getAll({ windowTypes: ['normal'] }); var w = ws.find(function (x) { return x.focused; }) || ws[0]; if (w) wid = w.id; } catch (e) { }
  var op = { url: url, active: false }; if (wid != null) op.windowId = wid;
  await chrome.tabs.create(op); return 'abriu';
}
async function abrirConfig(sec) {
  var url = chrome.runtime.getURL('config.html'), tabs = [];
  try { tabs = await chrome.tabs.query({ url: url + '*' }); } catch (e) { }
  if (tabs.length) { var t = await chrome.tabs.update(tabs[0].id, { active: true }); try { await chrome.windows.update(t.windowId, { focused: true }); } catch (e) { } if (sec) try { chrome.tabs.sendMessage(tabs[0].id, { t: 'cfgSec', sec: sec }); } catch (e) { } return; }
  await chrome.tabs.create({ url: url + (sec ? '#' + sec : ''), active: true });
}
async function acharPF() {
  _pfTemAba = false;
  var s = await ler(['pfTab']);
  if (await tabExiste(s.pfTab) && await pingPF(s.pfTab)) { try { pfUrlGuardar((await chrome.tabs.get(s.pfTab)).url); } catch (e) { } return s.pfTab; }
  var tabs = [];
  try { tabs = await chrome.tabs.query({ url: PF_URLS }); } catch (e) { }
  for (var i = 0; i < tabs.length; i++) { if (await pingPF(tabs[i].id)) { await guardar({ pfTab: tabs[i].id }); pfUrlGuardar(tabs[i].url); return tabs[i].id; } }
  for (var j = 0; j < tabs.length; j++) {
    if (!/partsflow|alt\+/i.test(tabs[j].title || '') && !/dashV/i.test(tabs[j].url || '')) continue;
    _pfTemAba = true;
    if (await reinjetar(tabs[j].id)) { await guardar({ pfTab: tabs[j].id }); return tabs[j].id; }
  }
  return null;
}

async function acharWA() {
  var tabs = await chrome.tabs.query({ url: 'https://web.whatsapp.com/*' });
  if (tabs.length) return tabs[0].id;
  var t = await chrome.tabs.create({ url: 'https://web.whatsapp.com/', active: true });
  return t.id;
}

function urlConversa(tel, texto) {
  return 'https://web.whatsapp.com/send?phone=' + encodeURIComponent(tel) + '&text=' + encodeURIComponent(texto || '');
}

async function avisarPF(lote) {
  if (!lote || !lote.origem) return;
  try { await chrome.tabs.sendMessage(lote.origem, { t: 'progresso', lote: lote }); } catch (e) { }
}

async function enviarItem() {
  var s = await ler(['lote']); var L = s.lote;
  if (!L || L.fim || L.parado) return;
  var i = L.itens.findIndex(function (x) { return !x.st; });
  if (i < 0) { L.fim = Date.now(); await guardar({ lote: L, atual: null }); await avisarPF(L); return; }
  var it = L.itens[i];
  it.st = 'enviando'; L.i = i;
  var wa = await acharWA(); L.waTab = wa;
  await guardar({ lote: L, atual: { id: L.id + '|' + i, lote: L.id, i: i, tel: it.tel, texto: it.texto, inicio: Date.now() } });
  await avisarPF(L);
  chrome.alarms.create('pfVigia', { delayInMinutes: 1.5 });
  await chrome.tabs.update(wa, { url: urlConversa(it.tel, /^\[\[SAUD:/.test(it.texto || '') ? '' : it.texto) /* 6.3 - saudação decidida na conversa */, active: true });
}

async function resultado(m) {
  var s = await ler(['lote', 'atual']); var L = s.lote, A = s.atual;
  if (!L || !A || A.id !== m.id) return;
  chrome.alarms.clear('pfVigia');
  var it = L.itens[A.i]; if (!it) return;
  it.st = m.ok ? 'ok' : 'erro'; it.erro = m.erro || ''; it.em = Date.now();
  if (m.parar) { L.parado = 'WhatsApp Web não está conectado'; L.itens.forEach(function (x) { if (!x.st) { x.st = 'erro'; x.erro = L.parado; } }); }
  await guardar({ lote: L, atual: null });
  await avisarPF(L);
  if (L.parado) { L.fim = Date.now(); await guardar({ lote: L }); await avisarPF(L); return; }
  // 2.6 - disparo em massa: L.pausa (segundos, vem do limite por hora). Espera longa vai por alarme (o fundo dorme depois de ~30 s).
  var ms = PAUSA_MIN + Math.random() * (PAUSA_MAX - PAUSA_MIN);
  if (L.pausa) ms = Math.max(ms, L.pausa * 1000 * (0.85 + Math.random() * 0.3));
  if (ms > 25000) chrome.alarms.create('pfProx', { when: Date.now() + ms }); else setTimeout(enviarItem, ms);
}

// 26.0 - A pedido do Vitor ("📷 Fotos de hoje… já vai fazer automático sem eu precisar fazer nada" + "da minha casa"): a cada 15 min pergunta ao PF se é hora de
// baixar umas fotos da pasta da Encopel (o PF decide quantas, pelo ritmo do dia); se for, abre a pasta numa guia ESCONDIDA e o onedrive.js faz o resto e avisa aqui pra fechar.
try { chrome.alarms.create('pfFh', { periodInMinutes: 15, delayInMinutes: 2 }); } catch (e) { }
async function fhTick() {
  try {
    var s = await chrome.storage.session.get('fhJob'), j = s && s.fhJob;
    if (j && j.tab) { var vivo = null; try { vivo = await chrome.tabs.get(j.tab); } catch (e) { } if (vivo && Date.now() - j.ts < 12 * 60000) return; if (vivo) try { await chrome.tabs.remove(j.tab); } catch (e) { } await chrome.storage.session.remove('fhJob'); }
    var id = await acharPF(); if (!id) return;
    var r = null; try { r = await chrome.tabs.sendMessage(id, { t: 'acao', acao: 'fhProximas' }); } catch (e) { return; }
    if (!r || !r.url || !r.itens || (!r.itens.length && !r.soLista)) return; // 28.6 - soLista = só ler a lista da pasta
    var w = null; try { var ws = await chrome.windows.getAll({ windowTypes: ['normal'] }); w = ws.length ? ws[0].id : null; } catch (e) { }
    var tab = await chrome.tabs.create(Object.assign({ url: r.url, active: false }, w ? { windowId: w } : {}));
    await chrome.storage.session.set({ fhJob: { tab: tab.id, itens: r.itens, ts: Date.now() } });
  } catch (e) { }
}
chrome.alarms.onAlarm.addListener(async function (a) {
  if (a.name === 'pfFh') { fhTick(); return; }
  if (a.name === 'pfProx') { enviarItem(); return; }
  if (a.name !== 'pfVigia') return;
  var s = await ler(['atual']);
  if (s.atual) resultado({ id: s.atual.id, ok: false, erro: 'O WhatsApp demorou demais pra abrir a conversa' });
});

// 21.8 - guias de busca de foto em segundo plano: tabId -> {origem (aba do WhatsApp), cod, site} (guardado na sessão: o fundo pode dormir no meio)
var BGJ = {}, _bgOk = false;
function bgCarregar(cb) { if (_bgOk) { cb(); return; } try { chrome.storage.session.get('bgj', function (r) { BGJ = Object.assign((r && r.bgj) || {}, BGJ); _bgOk = true; cb(); }); } catch (e) { _bgOk = true; cb(); } }
function bgGuardar() { try { chrome.storage.session.set({ bgj: BGJ }); } catch (e) { } }
chrome.tabs.onRemoved.addListener(function (id) { bgCarregar(function () { var j = BGJ[id]; if (!j) return; delete BGJ[id]; bgGuardar(); chrome.tabs.sendMessage(j.origem, { t: 'fotoBg', ev: 'bgFechou', tab: id }, function () { void chrome.runtime.lastError; }); }); });
chrome.runtime.onMessage.addListener(function (m, sender, send) {
  // 4.53 - espera feita aqui (o Chrome quase para os relógios da aba do WhatsApp quando ela está em outra tela/aba)
  if (m.t === 'dormir') { setTimeout(function () { try { send({ ok: 1 }); } catch (e) { } }, Math.min(+m.ms || 0, 20000)); return true; }
  // 3.2 - aviso de "conectado ao PF" no painel: o whatsapp.js pergunta de tempos em tempos
  if (m.t === 'pfStatus') { (async function () { var id = await acharPF(); send({ ok: !!id, temAba: _pfTemAba }); })(); return true; }
  if (m.t === 'souPF') { if (sender.tab) { guardar({ pfTab: sender.tab.id }); pfUrlGuardar(sender.tab.url); } send({ ok: 1 }); return; }
  // 6.4 - ⚙️ página de configurações em aba própria (abre ou volta pra ela)
  // 21.8 - A pedido do Vitor ("dá pra abrir a guia e fazer a busca da foto sem sair da guia do WhatsApp? … o aviso aparecer na janela que estou" + "um loading"):
  // busca de foto em SEGUNDO PLANO — a guia abre escondida (active:false), a página da Encopel/Perkins avisa aqui o andamento e as fotos, e isso vai pro WhatsApp
  if (m.t === 'fhSou') { chrome.storage.session.get('fhJob', function (s) { var j = s && s.fhJob; send({ job: (j && sender.tab && j.tab === sender.tab.id) ? j : null }); }); return true; } // 26.0
  if (m.t === 'fhFim') { chrome.storage.session.get('fhJob', function (s) { var j = s && s.fhJob; if (j && sender.tab && j.tab === sender.tab.id) { chrome.storage.session.remove('fhJob'); chrome.tabs.remove(j.tab, function () { void chrome.runtime.lastError; }); } send({ ok: 1 }); }); return true; }
  if (m.t === 'bgSou') { bgCarregar(function () { var j = sender.tab && BGJ[sender.tab.id]; send({ job: j || null }); }); return true; }
  if (m.t === 'bgEst' || m.t === 'bgFotos' || m.t === 'bgFim') { bgCarregar(function () { var tid = sender.tab && sender.tab.id, j = BGJ[tid]; if (!j) { send({ ok: 0 }); return; }
      var o = Object.assign({}, m, { t: 'fotoBg', ev: m.t, tab: tid, site: j.site, cod: j.cod }); chrome.tabs.sendMessage(j.origem, o, function () { void chrome.runtime.lastError; });
      if (m.t === 'bgFim' && m.ok) { delete BGJ[tid]; bgGuardar(); chrome.tabs.remove(tid, function () { void chrome.runtime.lastError; }); }
      send({ ok: 1 }); }); return true; }
  if (m.t === 'bgEnviar') { chrome.tabs.sendMessage(m.tab, { t: 'bgEnviar', sel: m.sel || [], trocar: !!m.trocar }, function () { void chrome.runtime.lastError; }); send({ ok: 1 }); return; }
  if (m.t === 'bgAbrir') { bgCarregar(function () { delete BGJ[m.tab]; bgGuardar(); chrome.tabs.update(m.tab, { active: true }, function (t) { void chrome.runtime.lastError; if (t) chrome.windows.update(t.windowId, { focused: true }, function () { void chrome.runtime.lastError; }); }); send({ ok: 1 }); }); return true; }
  if (m.t === 'bgFechar') { bgCarregar(function () { if (BGJ[m.tab]) { delete BGJ[m.tab]; bgGuardar(); chrome.tabs.remove(m.tab, function () { void chrome.runtime.lastError; }); } send({ ok: 1 }); }); return true; }
  if (m.t === 'abrirUrl' && m.bg && sender.tab && /^https:\/\/(encopelgtxe-my\.sharepoint\.com|shop\.perkins\.com)\//.test(String(m.url || ''))) {
    var pcb = String(m.url).match(/pfcod=([^&]+)/), cb = pcb ? decodeURIComponent(pcb[1]) : '', site = /perkins/.test(m.url) ? 'perkins' : 'encopel';
    if (site === 'encopel' && cb) chrome.storage.local.set({ pfodPend: { cod: cb, ts: Date.now() } });
    chrome.tabs.create({ url: m.url, active: false, windowId: sender.tab.windowId }, function (t) { bgCarregar(function () { BGJ[t.id] = { origem: sender.tab.id, cod: cb, site: site, ts: Date.now() }; bgGuardar(); send({ ok: 1, tab: t.id }); }); });
    return true; }
  if (m.t === 'abrirUrl' && /^https:\/\/encopelgtxe-my\.sharepoint\.com\//.test(String(m.url || ''))) { var pc = String(m.url).match(/pfcod=([^&]+)/); if (pc) chrome.storage.local.set({ pfodPend: { cod: decodeURIComponent(pc[1]), ts: Date.now() } }); /* 21.1 - a Microsoft apaga o #pfcod ao abrir: o código fica guardado aqui */ chrome.tabs.create({ url: m.url }); send({ ok: 1 }); return; } // 20.4 - pasta de fotos da Encopel
  if (m.t === 'abrirUrl' && /^https:\/\/www\.mycnhstore\.com\//.test(String(m.url || ''))) { chrome.tabs.create({ url: m.url }); send({ ok: 1 }); return; } // 21.0 - fotos do site da CNH
  if (m.t === 'abrirUrl' && /^https:\/\/shop\.perkins\.com\//.test(String(m.url || ''))) { chrome.tabs.create({ url: m.url }); send({ ok: 1 }); return; } // 20.9 - fotos do site da Perkins
  if (m.t === 'baixarImg' && /^https:\/\/([a-z0-9-]+\.)*(perkins|cat)\.com\//i.test(String(m.url || ''))) { // 20.9 - foto do site da Perkins que a página não deixa baixar
    fetch(m.url).then(function (r) { return r.ok ? r.blob() : null; }).then(function (bl) { if (!bl || !/^image\//.test(bl.type)) { send({ erro: 1 }); return; } var fr = new FileReader(); fr.onload = function () { send({ data: fr.result }); }; fr.onerror = function () { send({ erro: 1 }); }; fr.readAsDataURL(bl); }).catch(function () { send({ erro: 1 }); });
    return true; }
  if (m.t === 'abrirPF') { abrirPF().then(function (r) { send({ ok: 1, r: r }); }, function () { send({ ok: 0 }); }); return true; } // 24.8
  if (m.t === 'abrirConfig') { abrirConfig(m.sec); send({ ok: 1 }); return; }
  if (m.t === 'lote') {
    (async function () {
      var s = await ler(['lote']);
      if (s.lote && !s.lote.fim && !s.lote.parado && Date.now() - (s.lote.criado || 0) < 30 * 60000) {
        // já tem uma fila andando: junta as mensagens novas no fim
        s.lote.itens = s.lote.itens.concat((m.itens || []).map(function (x) { return { tel: x.tel, texto: x.texto, ref: x.ref, nome: x.nome || '', lote: m.id }; }));
        await guardar({ lote: s.lote }); return;
      }
      var L = { id: m.id, titulo: m.titulo || '', pausa: +m.pausaSeg || 0, origem: sender.tab ? sender.tab.id : null, criado: Date.now(), itens: (m.itens || []).map(function (x) { return { tel: x.tel, texto: x.texto, ref: x.ref, nome: x.nome || '', lote: m.id }; }) };
      await guardar({ lote: L, atual: null });
      enviarItem();
    })();
    send({ ok: 1 }); return;
  }
  if (m.t === 'parar') {
    (async function () { var s = await ler(['lote']); if (s.lote) { s.lote.parado = 'Parado por você'; s.lote.itens.forEach(function (x) { if (!x.st || x.st === 'enviando') { x.st = 'erro'; x.erro = 'não mandado (parou)'; } }); s.lote.fim = Date.now(); await guardar({ lote: s.lote, atual: null }); avisarPF(s.lote); } })();
    send({ ok: 1 }); return;
  }
  if (m.t === 'resultado') { resultado(m); send({ ok: 1 }); return; }
  // 1.8 - Status do WhatsApp: guarda a imagem e leva pro WhatsApp Web (o whatsapp.js coloca no Status e para antes de publicar)
  if (m.t === 'status') {
    self._pfStQ = (self._pfStQ || Promise.resolve()).then(async function () { /* 19.0 - uma gravação por vez (várias chegam juntas) */
      var sf = await ler(['statusFila']), fila = (sf.statusFila || []).filter(function (x) { return x && Date.now() - x.ts < 10 * 60000; }); /* 19.0 - fila: várias imagens de uma vez */
      fila.push({ img: m.img, legenda: m.legenda || '', nome: m.nome || 'status.jpg', auto: !!m.auto, ts: Date.now() }); await guardar({ statusFila: fila });
      var tabs = await chrome.tabs.query({ url: 'https://web.whatsapp.com/*' }), id;
      if (tabs.length && m.auto) { /* 8.3 - publicar sozinho: não puxa a janela pra frente */ }
      else if (tabs.length) { id = tabs[0].id; try { var t = await chrome.tabs.update(id, { active: true }); await chrome.windows.update(t.windowId, { focused: true }); } catch (e) { } }
      else { var t2 = await chrome.tabs.create({ url: 'https://web.whatsapp.com/', active: !m.auto }); id = t2.id; }
    }).catch(function () { });
    send({ ok: 1 }); return;
  }
  if (m.t === 'quem' || m.t === 'acao') {
    (async function () {
      var id = await acharPF();
      if (!id) {
        // 6.4 - A pedido do Vitor: com o PF fechado, os atalhos da coluna (📦 Meus pedidos, Cotações…) abrem o PF numa aba nova já na tela
        if (m.t === 'acao' && m.acao === 'irTela' && m.focar) { /* 7.0 - aba do PF que não responde também é reaproveitada (vai pra tela pedida) */ var tl = typeof m.arg === 'object' ? (m.arg && m.arg.tela) : m.arg; if (tl) { await abrirPFNaTela(String(tl)); send({ ok: 1, abriu: 1 }); return; } }
        send({ erro: _pfTemAba ? 'pfF5' : 'semPF' }); return;
      }
      if (m.t === 'acao' && m.focar) { try { var t = await chrome.tabs.update(id, { active: true }); await chrome.windows.update(t.windowId, { focused: true }); } catch (e) { } }
      try { send(await chrome.tabs.sendMessage(id, m)); } catch (e) { await guardar({ pfTab: null }); send({ erro: 'pfF5' }); }
    })();
    return true;
  }
});

chrome.action.onClicked.addListener(async function () {
  var id = await acharWA();
  try { var t = await chrome.tabs.update(id, { active: true }); await chrome.windows.update(t.windowId, { focused: true }); } catch (e) { }
});

// 4.47 - A pedido do Vitor ("com a extensão é possível incluir função em qualquer lugar? botão direito também?" → "gostei de todas, pode colocar"):
// grupo "🧩 PartsFlow" no menu do botão direito do Chrome, só no WhatsApp Web. O whatsapp.js avisa onde foi o clique (mensagem, conversa da lista,
// texto selecionado, imagem) e aqui só aparecem as opções daquele lugar. O clique volta pro whatsapp.js, que faz a ação.
function cmCriar() {
  try {
    chrome.contextMenus.removeAll(function () {
      var D = ['https://web.whatsapp.com/*'];
      var mk = function (o) { o.documentUrlPatterns = D; try { chrome.contextMenus.create(o, function () { void chrome.runtime.lastError; }); } catch (e) { } };
      mk({ id: 'pf', title: '🧩 Alt+Parts', contexts: ['selection', 'image', 'page', 'link'] });
      // 11.7 - ordem: o mais usado primeiro (cotar), depois o resto
      mk({ id: 'msg_cotar', parentId: 'pf', title: '📄 Cotar esta mensagem', contexts: ['page', 'link'] });
      mk({ id: 'sel_ver', parentId: 'pf', title: '🔎 Ver no sistema  (Alt+B)', contexts: ['selection'] });
      mk({ id: 'sel_mc', parentId: 'pf', title: '🔗 Monta com', contexts: ['selection'] }); // 4.92
      mk({ id: 'sel_cot', parentId: 'pf', title: '➕ Pôr na cotação de hoje', contexts: ['selection'] });
      mk({ id: 'sel_pc', parentId: 'pf', title: '💲 Preço do concorrente', contexts: ['selection'] }); // 4.93
      mk({ id: 'sel_cotar', parentId: 'pf', title: '📄 Cotar só esse', contexts: ['selection'] });
      mk({ id: 'sel_avise', parentId: 'pf', title: '🔔 Avise-me desse código', contexts: ['selection'] }); // 4.78
      mk({ id: 'sel_leitor', parentId: 'pf', title: '📝 Mandar pro Leitor de Peças', contexts: ['selection'] }); // 4.85
      mk({ id: 'msg_leitor', parentId: 'pf', title: '📝 Mandar pro Leitor de Peças', contexts: ['page', 'link'] });
      mk({ id: 'sel_jb', parentId: 'pf', title: '📋 Copiar pro JBoss (regras do Leitor)', contexts: ['selection'] }); // 9.7
      mk({ id: 'msg_jb', parentId: 'pf', title: '📋 Copiar pro JBoss (regras do Leitor)', contexts: ['page', 'link', 'image'] }); // 9.7
      mk({ id: 'msg_mc', parentId: 'pf', title: '🔗 Monta com (códigos da mensagem)', contexts: ['page', 'link'] }); // 4.92
      mk({ id: 'sel_curta', parentId: 'pf', title: '🏷️ Resposta curta (NEGATIVO, ZEROU…)', contexts: ['selection'] });
      mk({ id: 'msg_avise', parentId: 'pf', title: '🔔 Avise-me (códigos da mensagem)', contexts: ['page', 'link'] });
      mk({ id: 'msg_curta', parentId: 'pf', title: '🏷️ Resposta curta (NEGATIVO, ZEROU…)', contexts: ['page', 'link'] });
      mk({ id: 'img_ia', parentId: 'pf', title: '🤖 Ler com IA e cotar', contexts: ['image'] });
      mk({ id: 'img_iamin', parentId: 'pf', title: '⬇ Ler com IA e criar a cotação minimizada', contexts: ['image'] }); // 5.6
      mk({ id: 'img_ped', parentId: 'pf', title: '🧾 Ler como pedido de compra', contexts: ['image'] }); // 8.0
      mk({ id: 'img_fp', parentId: 'pf', title: '💰 Lançar preço do fornecedor', contexts: ['image'] }); // 17.4
      mk({ id: 'img_mapa', parentId: 'pf', title: '📥 Lançar no mapa (resposta do fornecedor)', contexts: ['image'] });
      mk({ id: 'img_ff', parentId: 'pf', title: '📷 Pôr as fotos na ficha da peça', contexts: ['image'] }); // 22.0
      mk({ id: 'img_plaqp', parentId: 'pf', title: '🔎 Ler a plaqueta e ver as peças', contexts: ['image'] }); // 13.1
      mk({ id: 'img_plaq', parentId: 'pf', title: '🏷️ Mandar a plaqueta pra Máquinas', contexts: ['image'] }); // 4.91
      mk({ id: 'img_pc', parentId: 'pf', title: '💲 Cotação do concorrente (ler com IA)', contexts: ['image'] }); // 4.93
      // 15.2 - A pedido do Vitor ("aparece funções diferentes do que qnd não tô com a imagem aberta"): com a foto aberta, as mesmas do menu da mensagem
      mk({ id: 'img_mapanim', parentId: 'pf', title: '🗂️ Mandar pro mapa os que não são imediato', contexts: ['image'] });
      mk({ id: 'img_avise', parentId: 'pf', title: '🔔 Avise-me os que não são imediato', contexts: ['image'] });
      mk({ id: 'img_leitor', parentId: 'pf', title: '📝 Mandar pro Leitor de Peças', contexts: ['image'] });
      mk({ id: 'msg_pc', parentId: 'pf', title: '💲 Preço do concorrente', contexts: ['page', 'link'] }); // 4.93
      mk({ id: 'msg_lemb', parentId: 'pf', title: '⏰ Criar lembrete', contexts: ['page', 'link'] });
      mk({ id: 'msg_rr', parentId: 'pf', title: '💾 Salvar como resposta rápida', contexts: ['page', 'link'] });
      mk({ id: 'msg_nota', parentId: 'pf', title: '📝 Anotar na ficha do cliente', contexts: ['page', 'link'] });
      mk({ id: 'msg_mapa', parentId: 'pf', title: '📥 Lançar no mapa (resposta do fornecedor)', contexts: ['page', 'link', 'selection'] }); // 4.63 - também com texto selecionado
      mk({ id: 'cv_ver', parentId: 'pf', title: '📄 Ver os itens sem abrir', contexts: ['page', 'link'] }); // 11.7
      mk({ id: 'cv_pend', parentId: 'pf', title: '⏳ Pendência com esse contato (marcar / tirar)', contexts: ['page', 'link'] }); // 6.2
      mk({ id: 'cv_ped', parentId: 'pf', title: '📦 Pedido pra enviar (marcar / tirar)', contexts: ['page', 'link'] }); // 4.91
      mk({ id: 'cv_ficha', parentId: 'pf', title: 'Abrir o CRM do cliente', contexts: ['page', 'link'] });
      mk({ id: 'cv_mat', parentId: 'pf', title: '📎 O que já mandei pra ele', contexts: ['page', 'link'] }); // 6.8
      mk({ id: 'cv_grupo', parentId: 'pf', title: '🏷️ Trocar grupo / tipo', contexts: ['page', 'link'] });
      mk({ id: 'cv_int', parentId: 'pf', title: '🎩 Grau de intimidade', contexts: ['page', 'link'] });
      mk({ id: 'cv_int_formal', parentId: 'cv_int', title: '🎩 Formal', contexts: ['page', 'link'] });
      mk({ id: 'cv_int_normal', parentId: 'cv_int', title: '🙂 Normal', contexts: ['page', 'link'] });
      mk({ id: 'cv_int_proximo', parentId: 'cv_int', title: '🤝 Próximo', contexts: ['page', 'link'] });
      mk({ id: 'cv_nunca', parentId: 'pf', title: '🔕 Mensagem automática pra esse: liga/desliga', contexts: ['page', 'link'] });
    });
  } catch (e) { }
}
chrome.runtime.onInstalled.addListener(cmCriar);
chrome.runtime.onStartup.addListener(cmCriar);
function cmVis(id, v) { try { chrome.contextMenus.update(id, { visible: !!v }, function () { void chrome.runtime.lastError; }); } catch (e) { } }
chrome.runtime.onMessage.addListener(function (m, sender, send) {
  if (!m || m.t !== 'cmCtx') return;
  var msgT = m.tipo === 'msg', conv = m.tipo === 'conv';
  cmVis('pf', m.sel || m.img || msgT || conv);
  ['msg_cotar', 'msg_lemb', 'msg_rr', 'msg_nota', 'msg_avise', 'msg_curta', 'msg_leitor', 'msg_mc', 'msg_pc'].forEach(function (id) { cmVis(id, msgT); });
  cmVis('msg_mapa', msgT); // 4.63 - A pedido do Vitor ("não aparece"): aparece em toda mensagem; sem fornecedor/mapa o clique explica o que falta
  ['cv_ver', 'cv_ficha', 'cv_mat', 'cv_grupo', 'cv_int', 'cv_nunca', 'cv_ped', 'cv_pend'].forEach(function (id) { cmVis(id, conv); });
  send({ ok: 1 });
});
chrome.contextMenus.onClicked.addListener(function (info, tab) {
  if (!tab || !tab.id) return;
  try { chrome.tabs.sendMessage(tab.id, { t: 'cmClick', id: info.menuItemId, sel: info.selectionText || '', src: info.srcUrl || '' }, function () { void chrome.runtime.lastError; }); } catch (e) { }
});
// 27.7 - A pedido do Vitor ("uma maneira de eu baixar a nova versão da extensão, só pela extensão mesmo"): a extensão confere a lista de arquivos publicada
// (arquivos.json, junto do PF no GitHub Pages), baixa cada arquivo por cima na pasta Downloads/partsflow-whatsapp (a pasta que a janela do PF manda carregar)
// e se recarrega. Se a extensão estiver carregada de OUTRA pasta, depois de recarregar a versão não muda → o WhatsApp mostra como resolver (1 vez só).
var UPD_BASE = 'https://vitoregee-dotcom.github.io/dashV/extensao-whatsapp/';
function updMaior(a, b) { a = String(a || '').split('.').map(Number); b = String(b || '').split('.').map(Number); for (var i = 0; i < Math.max(a.length, b.length); i++) { var x = a[i] || 0, y = b[i] || 0; if (x !== y) return x > y; } return false; }
async function updInfo() { var r = await fetch(UPD_BASE + 'arquivos.json?v=' + Date.now(), { cache: 'no-store' }); if (!r.ok) throw new Error('não consegui ler a lista (' + r.status + ')'); return r.json(); }
function updEsperar(id) { return new Promise(function (res, rej) { var n = 0; (function vez() { chrome.downloads.search({ id: id }, function (l) { var d = l && l[0]; if (d && d.state === 'complete') return res(d); if (!d || d.state === 'interrupted') return rej(new Error((d && d.error) || 'download parou')); if (++n > 240) return rej(new Error('demorou demais')); setTimeout(vez, 250); }); })(); }); }
async function updBaixar() {
  var info = await updInfo(), L = info.arquivos || [], feitos = 0, pasta = '';
  if (!L.length) throw new Error('lista vazia');
  for (var i = 0; i < L.length; i += 4) {
    await Promise.all(L.slice(i, i + 4).map(async function (p) {
      var id = await chrome.downloads.download({ url: UPD_BASE + p + '?v=' + encodeURIComponent(info.versao), filename: 'partsflow-whatsapp/' + p, conflictAction: 'overwrite', saveAs: false });
      var d = await updEsperar(id); if (!pasta && /manifest\.json$/.test(p)) pasta = String(d.filename || '').replace(/[\\/]manifest\.json$/, '');
      try { chrome.downloads.erase({ id: id }); } catch (e) { } feitos++;
    }));
  }
  await chrome.storage.local.set({ updEsperado: info.versao, updPasta: pasta, updEm: Date.now(), updErro: '' });
  return { n: feitos, versao: info.versao, pasta: pasta };
}
chrome.runtime.onMessage.addListener(function (m, sender, send) {
  if (!m) return;
  if (m.t === 'updChecar') { updInfo().then(function (i) { var at = chrome.runtime.getManifest().version; send({ ok: 1, atual: at, nova: i.versao, tem: updMaior(i.versao, at) }); }, function (e) { send({ ok: 0, erro: String(e && e.message || e) }); }); return true; }
  if (m.t === 'updBaixar') { updBaixar().then(function (r) { send({ ok: 1, n: r.n, versao: r.versao, pasta: r.pasta }); setTimeout(function () { chrome.runtime.reload(); }, 1200); }, function (e) { send({ ok: 0, erro: String(e && e.message || e) }); }); return true; }
  if (m.t === 'abrirExtPagina') { chrome.tabs.create({ url: 'chrome://extensions/?id=' + chrome.runtime.id }); send({ ok: 1 }); return; }
  if (m.t === 'updLimpar') { chrome.storage.local.set({ updErro: '', updEsperado: '' }); send({ ok: 1 }); return; }
});
chrome.runtime.onInstalled.addListener(function () {
  chrome.storage.local.get(['updEsperado', 'updEm', 'updPasta'], function (s) {
    if (!s || !s.updEsperado || Date.now() - (s.updEm || 0) > 10 * 60000) return;
    var at = chrome.runtime.getManifest().version;
    if (at === s.updEsperado) chrome.storage.local.set({ updEsperado: '', updErro: '', updOk: at });
    else chrome.storage.local.set({ updErro: 'pasta', updErroVer: s.updEsperado, updEsperado: '' });
    chrome.tabs.query({ url: 'https://web.whatsapp.com/*' }, function (ts) { (ts || []).forEach(function (t) { chrome.tabs.reload(t.id); }); });
  });
});
