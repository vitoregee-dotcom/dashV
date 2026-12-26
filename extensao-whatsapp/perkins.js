// 20.9 - A pedido do Vitor (prints do shop.perkins.com: "a gente consegue pegar fotos de itens PERKINS. no mesmo esquema daquele da encopel… puxar a foto
// qnd eu quiser" → opção B + "entra só na Perkins"): o Alt+B (do PF ou do WhatsApp) abre o site com #pfcod=<código>. Aqui a extensão pesquisa o código
// na busca do site, entra no produto quando só vem 1, mostra as fotos da peça e manda as escolhidas pro PF (acao fotoPerkins), que põe SÓ na ficha
// Perkins daquele código. Também dá pra abrir qualquer produto do site e clicar em "📷 Fotos pro PF". Nada é baixado sem ele pedir.
(function () {
  'use strict';
  if (window.__pfPkOk) return; window.__pfPkOk = 1;
  function msg0(m) { return new Promise(function (res) { try { chrome.runtime.sendMessage(m, function (r) { void chrome.runtime.lastError; res(r || null); }); } catch (e) { res({ erro: 'recarregar' }); } }); }
  // 28.0 - A pedido do Vitor ("O PartsFlow não está aberto neste navegador" com o PF fechado): abre o PF numa guia atrás, espera ele ficar pronto e manda de novo sozinho
  async function msg(m) { var r = await msg0(m); if (!r || r.erro !== 'semPF' || m.t !== 'acao') return r;
    try { var av = document.createElement('div'); av.textContent = '⏳ Abrindo o Alt+Parts numa guia atrás… mando sozinho quando ele carregar'; av.style.cssText = 'position:fixed;left:50%;bottom:24px;transform:translateX(-50%);z-index:2147483647;background:#1c2940;color:#fff;border-radius:12px;padding:10px 16px;font:600 13px system-ui,sans-serif;box-shadow:0 8px 24px rgba(0,0,0,.25)'; document.body.appendChild(av); } catch (e) { }
    await msg0({ t: 'abrirPF' });
    for (var i = 0; i < 30; i++) { await new Promise(function (ok) { setTimeout(ok, 3000); }); var st = await msg0({ t: 'pfStatus' }); if (st && st.ok) { await new Promise(function (ok) { setTimeout(ok, 4000); }); r = await msg0(m); if (!r || r.erro !== 'semPF') break; } }
    try { av.remove(); } catch (e) { } return r; }
  function esp(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function N(s) { return String(s || '').toUpperCase().replace(/[^A-Z0-9]/g, '').replace(/^0+(?=.)/, ''); }
  function codPedido() {
    var m = location.hash.match(/pfcod=([^&]+)/); if (m) { var c = decodeURIComponent(m[1]); try { sessionStorage.setItem('pfpk_cod', c); sessionStorage.removeItem('pfpk_busquei'); } catch (e) { } return c; }
    try { return sessionStorage.getItem('pfpk_cod') || ''; } catch (e) { return ''; }
  }
  function ehProduto() { return /\/product\//i.test(location.pathname); }
  function titulo() { var h = document.querySelector('h1'); return h ? h.textContent.replace(/\s+/g, ' ').trim() : ''; }
  function skuDaPagina() { // v115.3257 - A pedido do Vitor ("fotos Perkins · search"): o código tem que ter número — "Part number search" do menu virava o código
    var u = location.pathname.match(/\/product\/(?:perkins-)?([a-z0-9]*\d[a-z0-9]*)/i); if (u) return u[1].toUpperCase();
    var t = (document.querySelector('main') || document.body || {}).innerText || '', re = /\b(?:SKU|Part\s*(?:No\.?|Number)|N[ºo°]\.?\s*da\s*pe[çc]a)\s*:?\s*([A-Z0-9][A-Z0-9\-\/.]{3,24})/ig, m;
    while ((m = re.exec(t))) { if (/\d/.test(m[1])) return m[1].toUpperCase(); }
    return '';
  }
  // ---- busca: escreve o código na caixa de pesquisa do site (o endereço da busca não é fixo, a caixa sempre existe)
  function caixaBusca() {
    var l = document.querySelectorAll('input[type="search"], input[name*="search" i], input[name="q"], input[placeholder*="search" i], input[placeholder*="pesquis" i], input[placeholder*="buscar" i], input[aria-label*="search" i]');
    for (var i = 0; i < l.length; i++) { var r = l[i].getBoundingClientRect(); if (r.width > 40 && r.height > 10) return l[i]; }
    return l[0] || null;
  }
  async function pesquisar(cod) {
    var inp = null; for (var t = 0; t < 30 && !inp; t++) { inp = caixaBusca(); if (!inp) await esp(300); }
    if (!inp) return false;
    try { inp.focus(); var set = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set; set.call(inp, cod); inp.dispatchEvent(new Event('input', { bubbles: true })); inp.dispatchEvent(new Event('change', { bubbles: true })); } catch (e) { inp.value = cod; }
    await esp(250);
    ['keydown', 'keypress', 'keyup'].forEach(function (ty) { inp.dispatchEvent(new KeyboardEvent(ty, { key: 'Enter', code: 'Enter', keyCode: 13, which: 13, bubbles: true })); });
    await esp(400);
    var f = inp.closest('form'); if (f && !/\/search/i.test(location.pathname)) { try { if (f.requestSubmit) f.requestSubmit(); else f.submit(); } catch (e) { } }
    var bt = f && f.querySelector('button[type="submit"], button[aria-label*="search" i]'); if (bt) try { bt.click(); } catch (e) { }
    return true;
  }
  function linksProduto(cod) {
    var nc = N(cod), vis = {}, L = [];
    Array.prototype.forEach.call(document.querySelectorAll('a[href*="/product/"]'), function (a) {
      if (a.closest('#pfpk')) return; var h = a.href.split('#')[0]; if (vis[h]) return;
      var txt = (a.textContent || '') + ' ' + h; if (N(txt).indexOf(nc) < 0) return; vis[h] = 1;
      L.push({ href: h, nome: (a.textContent || '').replace(/\s+/g, ' ').trim() || h.split('/product/')[1] });
    });
    return L;
  }
  // ---- fotos do produto: a maior foto + as da galeria em volta dela (as miniaturas viram a versão grande)
  function srcGrande(im) {
    var best = im.currentSrc || im.src, bw = 0;
    (im.srcset || im.getAttribute('data-srcset') || '').split(',').forEach(function (p) { var q = p.trim().split(/\s+/); var w = parseInt(q[1]) || 0; if (q[0] && w > bw) { bw = w; best = q[0]; } });
    var z = im.getAttribute('data-zoom-image') || im.getAttribute('data-large') || im.getAttribute('data-full'); if (z) best = z;
    try { return new URL(best, location.href).href; } catch (e) { return best; }
  }
  function ruim(im) { return im.closest('header,footer,nav,#pfpk') || /logo|icon|sprite|banner|placeholder|loading|flag|payment|badge/i.test((im.src || '') + ' ' + (im.className || '') + ' ' + (im.alt || '')); }
  function fotosDaPagina(cod) {
    var imgs = Array.prototype.filter.call(document.images, function (im) { return im.complete && !ruim(im) && (im.naturalWidth || 0) >= 60; });
    var grande = null, ga = 0; imgs.forEach(function (im) { var r = im.getBoundingClientRect(), a = r.width * r.height; if (a > ga && r.width >= 150) { ga = a; grande = im; } });
    var sel = [];
    if (grande) {
      sel.push(grande); var box = grande.parentElement;
      for (var i = 0; i < 7 && box; i++) { var dentro = imgs.filter(function (im) { return box.contains(im); }); if (dentro.length >= 2) { sel = dentro; } if (dentro.length > 12) break; box = box.parentElement; }
    }
    var nc = N(cod); imgs.forEach(function (im) { if (nc && N(im.alt).indexOf(nc) >= 0 && sel.indexOf(im) < 0) sel.push(im); });
    var vis = {}, F = [];
    sel.forEach(function (im) { var u = srcGrande(im), ch = u.split('?')[0]; if (vis[ch]) return; vis[ch] = 1; F.push({ u: u, th: im.currentSrc || im.src, n: ch.split('/').pop() || u }); });
    return F.slice(0, 10);
  }
  async function dataDe(f) {
    try { var r = await fetch(f.u, { credentials: 'include' }); if (r.ok) { var bl = await r.blob(); if (/^image\//.test(bl.type)) return await jpeg(URL.createObjectURL(bl)); } } catch (e) { }
    try { var r2 = await msg({ t: 'baixarImg', url: f.u }); if (r2 && r2.data) return await jpeg(r2.data); } catch (e) { }
    return '';
  }
  function jpeg(src) {
    return new Promise(function (ok) {
      var im = new Image(); im.crossOrigin = 'anonymous';
      im.onload = function () { try { var k = Math.min(1, 1200 / Math.max(im.naturalWidth, im.naturalHeight)), c = document.createElement('canvas'); c.width = Math.round(im.naturalWidth * k); c.height = Math.round(im.naturalHeight * k);
        var x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); x.drawImage(im, 0, 0, c.width, c.height); ok(c.toDataURL('image/jpeg', 0.88)); } catch (e) { ok(''); } };
      im.onerror = function () { ok(''); }; im.src = src;
    });
  }
  // ---- caixa (padrão do card do Alt+B: branca, faixa escura, verde = ação principal)
  var BOX = null, S = { cod: '', fotos: [], sel: {}, info: null, trocar: false, indo: false };
  function caixa() {
    if (BOX && document.body.contains(BOX)) return BOX;
    if (!document.getElementById('pfpk-css')) { var st = document.createElement('style'); st.id = 'pfpk-css'; st.textContent =
      '#pfpk{position:fixed;right:18px;bottom:18px;z-index:2147483600;width:360px;max-height:80vh;display:flex;flex-direction:column;background:#fff;color:#1a2332;border:1px solid #dfe5ec;border-radius:14px;box-shadow:0 10px 30px rgba(0,0,0,.18);font:13px/1.4 Arial,sans-serif;overflow:hidden;text-align:left}' +
      '#pfpk .hd{background:#1c2940;color:#fff;padding:9px 12px;font-weight:700;display:flex;align-items:center;gap:8px}#pfpk .hd span{margin-left:auto;cursor:pointer;opacity:.8;font-size:16px}' +
      '#pfpk button{border:1px solid #cfd8e3;background:#fff;color:#1F4E79;border-radius:8px;padding:7px 11px;font:700 12.5px Arial;cursor:pointer}#pfpk button.v{background:#1e8a4c;border-color:#1e8a4c;color:#fff}#pfpk button:disabled{opacity:.5;cursor:default}' +
      '#pfpk .md{padding:8px 12px 10px;overflow:auto}#pfpk .row{background:#f5f7fa;border-radius:8px;padding:7px 9px;margin:6px 0}#pfpk .ok{color:#1e8a4c;font-weight:700}#pfpk .warn{color:#c06a00;font-weight:700}#pfpk .bad{color:#c0392b;font-weight:700}' +
      '#pfpk a.lk{display:block;background:#f5f7fa;border-radius:8px;padding:7px 9px;margin:5px 0;color:#1F4E79;font-weight:700;text-decoration:none}' +
      '#pfpk .gr{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin-top:6px}#pfpk .ft{display:block;position:relative;border:2px solid #dfe5ec;border-radius:10px;overflow:hidden;cursor:pointer;background:#fff}#pfpk .ft.on{border-color:#1e8a4c}' +
      '#pfpk .ft img{width:100%;aspect-ratio:1;object-fit:contain;display:block}#pfpk .ft i{position:absolute;left:4px;top:4px;background:#1e8a4c;color:#fff;border-radius:6px;font:700 10px Arial;padding:1px 5px;font-style:normal}' +
      '#pfpk .bts{display:flex;gap:6px;padding:9px 12px;border-top:1px solid #eef2f6;background:#fff}#pfpk .bts .v{flex:1}';
      document.head.appendChild(st); }
    BOX = document.createElement('div'); BOX.id = 'pfpk'; document.body.appendChild(BOX); BOX.addEventListener('click', clique);
    return BOX;
  }

  // 21.8 - busca em SEGUNDO PLANO (guia escondida aberta pelo WhatsApp): o andamento, as fotos e o fim vão pro WhatsApp; "Pôr na ficha" volta pra cá
  var BG = null, bgT = null, bgUlt = '';
  try { chrome.runtime.sendMessage({ t: 'bgSou' }, function (r) { void chrome.runtime.lastError; if (r && r.job) BG = r.job; }); } catch (e) { }
  function bgSend(m) { try { chrome.runtime.sendMessage(m, function () { void chrome.runtime.lastError; }); } catch (e) { } }
  function bgTxt(h) { var d = document.createElement('div'); d.innerHTML = String(h || '').replace(/<br\s*\/?>|<\/div>/gi, ' $&'); /* 25.9 - texto das partes não grudado */ return d.textContent.replace(/\s+/g, ' ').trim(); }
  function bgPinta(meio, rod) { if (!BG) return;
    if (/data-a="enviar"/.test(String(rod || ''))) { clearTimeout(bgT); bgT = setTimeout(bgFotos, 1500); return; }
    var t = bgTxt(meio); if (!t || t === bgUlt) return; bgUlt = t;
    if (/⏳|abrindo|pesquisando|procurando/i.test(t)) bgSend({ t: 'bgEst', txt: t }); else { clearTimeout(bgT); bgSend({ t: 'bgFim', txt: t, ok: /^✔ \d+ foto/.test(t) }); } }
  async function bgFotos() { var fs = []; for (var k = 0; k < S.fotos.length; k++) { var f = S.fotos[k]; if (!f.du) { try { f.du = await BGDU(f); } catch (e) { f.du = ''; } } fs.push({ n: f.n, du: f.du || '', sel: !!S.sel[k] }); }
    bgSend({ t: 'bgFotos', fotos: fs, info: S.info, cod: S.cod }); }
  try { chrome.runtime.onMessage.addListener(function (m) { if (!m || m.t !== 'bgEnviar' || !BG) return; S.sel = {}; (m.sel || []).forEach(function (k) { S.sel[k] = true; }); S.trocar = !!m.trocar; bgUlt = ''; enviar(); }); } catch (e) { }
  var BGDU = function (f) { return dataDe(f); };
  function pinta(meio, rodape) {
    var B = caixa();
    B.innerHTML = '<div class="hd">🔎 Alt+Parts · fotos Perkins' + (S.cod ? ' · ' + esc(S.cod) : '') + '<span data-a="x" title="Fechar">✕</span></div><div class="md">' + (meio || '') + '</div>' + (rodape ? '<div class="bts">' + rodape + '</div>' : '');
    bgPinta(meio, rodape);
  }
  function fechar() { if (BOX) BOX.remove(); BOX = null; try { sessionStorage.removeItem('pfpk_cod'); sessionStorage.removeItem('pfpk_busquei'); } catch (e) { } }
  function telaFotos() {
    var i = S.info || {}, n = Object.keys(S.sel).filter(function (k) { return S.sel[k]; }).length;
    var cab = !i.achou ? '<div class="row"><span class="bad">⚠ Esse código não tem ficha Perkins no Alt+ nem peça Perkins no estoque</span>' + ((i.outras || []).length ? ' — só em ' + esc(i.outras.join(', ')) + ' (outra marca não recebe foto da Perkins).' : '.') + '</div>'
      : '<div class="row"><b>' + esc(i.cod) + '</b> · ' + esc(i.desc || '') + '<br>' + (i.soEstoque ? '<span class="warn">Ainda sem ficha — o Alt+ cria com a marca Perkins do estoque.</span>' : i.comFoto ? '<span class="warn">A ficha Perkins já tem foto.</span>' : '<span class="ok">A ficha Perkins está sem foto.</span>') + '</div>';
    var gr = '<div class="gr">' + S.fotos.map(function (f, k) { var ja = (i.ja || []).indexOf(f.n) >= 0;
      return '<label class="ft' + (S.sel[k] ? ' on' : '') + '" data-a="sel" data-k="' + k + '">' + (ja ? '<i>✔ já na ficha</i>' : '') + '<img src="' + esc(f.th || f.u) + '" alt=""></label>'; }).join('') + '</div>';
    var troca = i.achou && i.comFoto ? '<label style="display:block;margin-top:8px;font-size:12px"><input type="checkbox" data-a="trocar"' + (S.trocar ? ' checked' : '') + '> Trocar a 1ª foto da ficha pela 1ª marcada (sem marcar = acrescenta)</label>' : '';
    pinta(cab + '<div style="font-size:12px;color:#607080">' + S.fotos.length + ' foto(s) neste produto — clique pra marcar.</div>' + gr + troca,
      '<button data-a="x">Fechar</button><button class="v" data-a="enviar"' + (!i.achou || !n ? ' disabled' : '') + '>📷 Pôr ' + n + ' na ficha Perkins</button>');
  }
  async function mostrarFotos(cod) {
    S.cod = cod; S.fotos = []; S.sel = {}; S.info = null; S.trocar = false;
    pinta('<div class="row">⏳ Procurando as fotos de ' + esc(cod) + '…</div>');
    var F = []; for (var t = 0; t < 20 && !F.length; t++) { F = fotosDaPagina(cod); if (!F.length) await esp(400); }
    if (!F.length) { pinta('<div class="row"><span class="warn">Não achei foto neste produto.</span></div>', '<button data-a="x">Fechar</button><button class="v" data-a="recarregar">Procurar de novo</button>'); return; }
    var r = await msg({ t: 'acao', acao: 'fotoPerkins', arg: { cod: cod } });
    if (!r || r.erro || r.ok === false) { erro(r); return; }
    S.info = r; S.fotos = F; S.fotos.forEach(function (f, k) { S.sel[k] = (r.ja || []).indexOf(f.n) < 0 && k < 4; });
    telaFotos();
  }
  async function enviar() {
    if (S.indo || !S.info || !S.info.achou) return; var ks = Object.keys(S.sel).filter(function (k) { return S.sel[k]; }).map(Number); if (!ks.length) return;
    S.indo = true; var feitos = 0, falhas = [];
    try {
      for (var j = 0; j < ks.length; j++) { var f = S.fotos[ks[j]];
        pinta('<div class="row">⏳ Mandando ' + (j + 1) + ' de ' + ks.length + ' pro Alt+…</div>');
        try { var du = await dataDe(f);
          var r = await msg({ t: 'acao', acao: 'fotoPerkins', arg: { cod: S.cod, img: du, url: du ? '' : f.u, nome: f.n, desc: titulo(), pagina: location.href.split('#')[0], subst: S.trocar && j === 0 } });
          if (r && r.ok) feitos++; else { if (r && (r.erro === 'semPF' || r.erro === 'pfF5' || r.erro === 'recarregar')) { erro(r); return; } falhas.push(f.n + ': ' + ((r && r.msg) || 'não deu')); }
        } catch (e) { falhas.push(f.n + ': ' + (e.message || e)); }
      }
      var r2 = await msg({ t: 'acao', acao: 'fotoPerkins', arg: { cod: S.cod } }); if (r2 && r2.ok) S.info = r2;
      pinta('<div class="row"><span class="ok">✔ ' + feitos + ' foto(s) na ficha Perkins ' + esc((S.info && S.info.cod) || S.cod) + '</span>' + (falhas.length ? '<br><span class="bad">⚠ ' + esc(falhas.join(' · ')) + '</span>' : '') + '</div><div style="font-size:12px;color:#607080">Já aparece no Alt+B, na cotação e no WhatsApp.</div>', '<button data-a="x">Fechar</button><button class="v" data-a="voltar">‹ Ver as fotos de novo</button>');
    } finally { S.indo = false; }
  }
  function erro(r) {
    var e = r && r.erro, t = e === 'semPF' ? 'O Alt+Parts não está aberto neste navegador — abra numa aba (e faça o login)' : e === 'pfF5' ? 'Dê F5 na aba do Alt+Parts' : e === 'recarregar' ? 'A extensão foi atualizada — dê F5 nesta página' : ((r && r.msg) || 'Não deu — confira se o Alt+Parts está aberto');
    pinta('<div class="row"><span class="bad">⚠ ' + esc(t) + '</span></div>', '<button class="v" data-a="recarregar">Tentar de novo</button>');
  }
  function clique(e) {
    var el = e.target.closest('[data-a]'); if (!el) return; var a = el.getAttribute('data-a');
    if (a === 'x') { fechar(); return; }
    if (a === 'sel') { e.preventDefault(); var k = +el.getAttribute('data-k'); S.sel[k] = !S.sel[k]; telaFotos(); return; }
    if (a === 'trocar') { S.trocar = el.checked; return; }
    if (a === 'enviar') { enviar(); return; }
    if (a === 'voltar') { telaFotos(); return; }
    if (a === 'recarregar') { ult = ''; vigiar(); return; }
    if (a === 'aqui') { mostrarFotos(skuDaPagina() || S.cod); return; }
  }
  // ---- o que fazer em cada página
  var ult = '', andando = false;
  async function vigiar() {
    if (!document.body || andando || S.indo) return; var chave = location.href.split('#')[0] + '|' + codPedido(); if (chave === ult) return; ult = chave; andando = true;
    try {
      var cod = codPedido();
      if (ehProduto()) {
        var sku = skuDaPagina();
        if (cod && sku && N(sku) !== N(cod)) { S.cod = cod; pinta('<div class="row"><span class="warn">Este produto é o ' + esc(sku) + ', não o ' + esc(cod) + '.</span></div>', '<button data-a="x">Fechar</button><button class="v" data-a="aqui">Usar as fotos do ' + esc(sku) + '</button>'); return; }
        if (cod) { await mostrarFotos(cod); return; }
        S.cod = sku; pinta('<div class="row">Quer as fotos deste produto (' + esc(sku || titulo()) + ') no Alt+?</div>', '<button data-a="x">Fechar</button><button class="v" data-a="aqui">📷 Fotos pro Alt+</button>'); return;
      }
      if (!cod) { if (BOX) BOX.remove(); BOX = null; return; }
      S.cod = cod;
      var L = []; for (var t = 0; t < 12 && !L.length; t++) { L = linksProduto(cod); if (!L.length) await esp(500); }
      if (L.length === 1) { pinta('<div class="row">✔ Achei — abrindo o produto…</div>'); location.href = L[0].href; return; }
      if (L.length > 1) { pinta('<div class="row">Achei ' + L.length + ' produtos com ' + esc(cod) + ' — escolha:</div>' + L.slice(0, 8).map(function (x) { return '<a class="lk" href="' + esc(x.href) + '">' + esc(x.nome) + '</a>'; }).join(''), '<button data-a="x">Fechar</button>'); return; }
      var ja = false; try { ja = sessionStorage.getItem('pfpk_busquei') === cod; } catch (e) { }
      if (!ja) { try { sessionStorage.setItem('pfpk_busquei', cod); } catch (e) { } pinta('<div class="row">⏳ Pesquisando ' + esc(cod) + ' no site da Perkins…</div>');
        if (await pesquisar(cod)) { await esp(2500); ult = ''; return; } }
      pinta('<div class="row"><span class="warn">Não achei ' + esc(cod) + ' no site.</span><br><span style="font-size:12px;color:#607080">Pesquise na caixa do site e abra o produto — as fotos aparecem aqui.</span></div>', '<button data-a="x">Fechar</button>');
    } finally { andando = false; }
  }
  setInterval(vigiar, 1200); setTimeout(vigiar, 1500);
})();
