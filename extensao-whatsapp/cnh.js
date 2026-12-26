// 10.7 - A pedido do Vitor ("site da CNH… pegar as fotos dos itens q tem lá… para irmos jogando no PF e ir alimentando"):
// na página da peça do mycnhstore.com (…/<loja>/cn/<nome>/p/<código>) aparece o botão "📷 Mandar pro PF". Um clique: pega o código (endereço),
// a descrição (título) e a foto GRANDE — que só aparece quando abre o ampliar, então a extensão clica no ampliar sozinha se precisar —
// e manda pro PF (acao fotoSite), que põe a foto na ficha do produto com esse código.
(function () {
  'use strict';
  if (window.__pfCnhOk) return; window.__pfCnhOk = 1;
  function msg0(m) { return new Promise(function (res) { try { chrome.runtime.sendMessage(m, function (r) { void chrome.runtime.lastError; res(r || null); }); } catch (e) { res({ erro: 'recarregar' }); } }); }
  // 28.0 - A pedido do Vitor ("O PartsFlow não está aberto neste navegador" com o PF fechado): abre o PF numa guia atrás, espera ele ficar pronto e manda de novo sozinho
  async function msg(m) { var r = await msg0(m); if (!r || r.erro !== 'semPF' || m.t !== 'acao') return r;
    try { var av = document.createElement('div'); av.textContent = '⏳ Abrindo o Alt+Parts numa guia atrás… mando sozinho quando ele carregar'; av.style.cssText = 'position:fixed;left:50%;bottom:24px;transform:translateX(-50%);z-index:2147483647;background:#1c2940;color:#fff;border-radius:12px;padding:10px 16px;font:600 13px system-ui,sans-serif;box-shadow:0 8px 24px rgba(0,0,0,.25)'; document.body.appendChild(av); } catch (e) { }
    await msg0({ t: 'abrirPF' });
    for (var i = 0; i < 30; i++) { await new Promise(function (ok) { setTimeout(ok, 3000); }); var st = await msg0({ t: 'pfStatus' }); if (st && st.ok) { await new Promise(function (ok) { setTimeout(ok, 4000); }); r = await msg0(m); if (!r || r.erro !== 'semPF') break; } }
    try { av.remove(); } catch (e) { } return r; }
  function esp(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }
  function infoUrl() {
    var m = location.pathname.match(/\/([a-z]{2})\/([a-z]{2})\/([a-z0-9]+)\/[^/]+\/[^/]+\/p\/([^/?#]+)/i) || location.pathname.match(/\/p\/([^/?#]+)/i);
    if (!m) return null;
    return m.length > 2 ? { cod: decodeURIComponent(m[4]), loja: m[3] } : { cod: decodeURIComponent(m[1]), loja: '' };
  }
  function titulo() { var h = document.querySelector('h1'); return h ? h.textContent.replace(/\s+/g, ' ').trim() : ''; }
  function srcGrande(im) {
    var best = im.currentSrc || im.src, bw = 0;
    (im.srcset || '').split(',').forEach(function (p) { var q = p.trim().split(/\s+/); var w = parseInt(q[1]) || 0; if (q[0] && w > bw) { bw = w; best = q[0]; } });
    try { return new URL(best, location.href).href; } catch (e) { return best; }
  }
  function fotoNaTela() {
    var bom = null, ba = 0;
    Array.prototype.forEach.call(document.images, function (im) {
      if (!im.complete || im.closest('header') || im.closest('#pfcnh')) return;
      var r = im.getBoundingClientRect(), nw = im.naturalWidth || 0;
      if (nw < 300 || r.width < 120 || r.height < 120) return;
      if (/logo|icon|sprite|banner|placeholder|loading/i.test((im.src || '') + ' ' + (im.className || '') + ' ' + (im.alt || ''))) return;
      var a = nw * (im.naturalHeight || 0); if (a > ba) { ba = a; bom = im; }
    });
    return bom;
  }
  function botaoAmpliar() {
    var sels = ['[class*="expand" i]', '[class*="zoom" i]', '[class*="fullscreen" i]', '[class*="enlarge" i]', '[aria-label*="ampl" i]', '[aria-label*="expand" i]', '[aria-label*="zoom" i]', '[title*="ampl" i]'];
    for (var i = 0; i < sels.length; i++) {
      var l = document.querySelectorAll(sels[i]);
      for (var j = 0; j < l.length; j++) { var e = l[j], r = e.getBoundingClientRect(); if (r.width > 8 && r.width < 120 && r.top < innerHeight && r.bottom > 0 && !e.closest('#pfcnh')) return e.closest('button,a,[role="button"]') || e; }
    }
    // reserva: o ícone de setas no canto de cima-direita da área da foto (o 1º svg/ícone à direita do coração, na metade esquerda da tela)
    var cands = Array.prototype.filter.call(document.querySelectorAll('svg, i, img, span'), function (e) {
      var r = e.getBoundingClientRect(); return r.width >= 16 && r.width <= 60 && r.height <= 60 && r.top > 300 && r.top < 700 && r.left > innerWidth * 0.25 && r.left < innerWidth * 0.5 && !e.closest('#pfcnh');
    });
    cands.sort(function (a, b) { return b.getBoundingClientRect().left - a.getBoundingClientRect().left; });
    return cands[0] ? (cands[0].closest('button,a,[role="button"]') || cands[0]) : null;
  }
  async function pegarFoto() {
    var im = fotoNaTela(), abriu = false;
    if (!im) {
      var b = botaoAmpliar(); if (b) { abriu = true; b.click(); }
      for (var t = 0; t < 30 && !im; t++) { await esp(250); im = fotoNaTela(); }
    }
    if (!im) return null;
    var src = srcGrande(im), dados = '';
    try { var bl = await (await fetch(src, { credentials: 'include' })).blob(); if (/^image\//.test(bl.type)) dados = await new Promise(function (ok) { var r = new FileReader(); r.onload = function () { ok(r.result); }; r.onerror = function () { ok(''); }; r.readAsDataURL(bl); }); } catch (e) { }
    if (!dados) { try { var c = document.createElement('canvas'); c.width = im.naturalWidth; c.height = im.naturalHeight; c.getContext('2d').drawImage(im, 0, 0); dados = c.toDataURL('image/jpeg', 0.9); } catch (e) { } }
    if (abriu) { try { document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); var x = Array.prototype.find.call(document.querySelectorAll('button,[role="button"],span'), function (e) { return /^[×✕x]$/i.test((e.textContent || '').trim()) && e.getBoundingClientRect().width > 0; }); if (x) x.click(); } catch (e) { } }
    return { img: dados, url: dados ? '' : src };
  }
  var BOX = null;
  function caixa() {
    if (BOX && document.body.contains(BOX)) return BOX;
    BOX = document.createElement('div'); BOX.id = 'pfcnh';
    BOX.style.cssText = 'position:fixed;right:18px;bottom:18px;z-index:2147483600;background:#0F1F35;color:#fff;border-radius:12px;box-shadow:0 8px 28px rgba(0,0,0,.35);font:600 14px/1.35 Arial,sans-serif;padding:10px 12px;max-width:320px';
    document.body.appendChild(BOX); return BOX;
  }
  function bt(t, cor, fn) { var b = document.createElement('button'); b.textContent = t; b.style.cssText = 'margin:6px 6px 0 0;border:0;border-radius:8px;padding:8px 12px;font:700 13px Arial;cursor:pointer;background:' + (cor || '#E87722') + ';color:' + (cor === '#fff' ? '#1F4E79' : '#fff'); b.onclick = fn; return b; }
  function pinta(txt, botoes) { var B = caixa(); B.innerHTML = ''; var d = document.createElement('div'); d.innerHTML = txt; B.appendChild(d); (botoes || []).forEach(function (b) { B.appendChild(b); }); }
  function inicio() { var i = infoUrl(); if (!i) { if (BOX) BOX.remove(); BOX = null; return; } pinta('<span style="opacity:.8;font-size:12px">Alt+Parts · ' + i.cod + '</span>', [bt('📷 Mandar pro Alt+', null, mandar)]); }
  var indo = false;
  async function mandar(modo) {
    if (indo) return; var i = infoUrl(); if (!i) return; indo = true;
    try {
      var base = { cod: i.cod, loja: i.loja, desc: titulo(), pagina: location.href };
      if (typeof modo !== 'string') {
        pinta('⏳ Conferindo a ficha ' + i.cod + ' no Alt+…');
        var r = await msg({ t: 'acao', acao: 'fotoSite', arg: base });
        if (!r || r.erro) { erro(r); return; }
        if (!r.n) { indo = false; pinta('O código <b>' + i.cod + '</b> ainda não tem ficha no Alt+.', [bt('➕ Criar a ficha com a foto', null, function () { mandar('criar'); }), bt('Cancelar', '#fff', inicio)]); return; }
        if (r.comFoto) { indo = false; pinta('A ficha <b>' + i.cod + '</b> já tem foto.', [bt('➕ Acrescentar esta', null, function () { mandar('add'); }), bt('🔄 Trocar a 1ª', '#1F4E79', function () { mandar('trocar'); }), bt('Cancelar', '#fff', inicio)]); return; }
        modo = 'add';
      }
      pinta('⏳ Pegando a foto…');
      var f = await pegarFoto();
      if (!f || (!f.img && !f.url)) { pinta('⚠ Não achei a foto nesta página. Abra o ampliar da foto e clique de novo.', [bt('📷 Tentar de novo', null, mandar)]); return; }
      pinta('⏳ Mandando pro Alt+…');
      var r2 = await msg({ t: 'acao', acao: 'fotoSite', arg: Object.assign(base, f, { modo: modo }) });
      if (!r2 || r2.erro || !r2.ok) { erro(r2); return; }
      pinta('✔ ' + (r2.criou ? 'Ficha ' + i.cod + ' criada com a foto' : 'Foto na ficha ' + i.cod + (r2.n > 1 ? ' (' + r2.n + ' fichas)' : '')), [bt('📷 Mandar de novo', '#fff', mandar)]);
    } finally { indo = false; }
  }
  function erro(r) {
    var e = r && r.erro, t = e === 'semPF' ? 'O Alt+Parts não está aberto neste navegador — abra numa aba (e faça o login)' : e === 'pfF5' ? 'Dê F5 na aba do Alt+Parts' : e === 'recarregar' ? 'A extensão foi atualizada — dê F5 nesta página' : ((r && r.msg) || 'Não deu — confira se o Alt+Parts está aberto');
    pinta('⚠ ' + t, [bt('Tentar de novo', null, mandar)]);
  }
  // 21.0 - A pedido do Vitor ("botão da CNH no Alt+B igual ao da Perkins"): o Alt+B abre a loja com #pfcod=<código>. Aqui escreve o código na
  // caixa de pesquisa do site e, achando a peça com esse código na lista, entra nela — lá aparece o "📷 Mandar pro PF" de sempre.
  function N(s) { return String(s || '').toUpperCase().replace(/[^A-Z0-9]/g, '').replace(/^0+(?=.)/, ''); }
  function codPedido() {
    var m = location.hash.match(/pfcod=([^&]+)/); if (m) { var c = decodeURIComponent(m[1]); try { sessionStorage.setItem('pfcnh_cod', c); sessionStorage.removeItem('pfcnh_busquei'); sessionStorage.setItem('pfcnh_ts', String(Date.now())); } catch (e) { } return c; }
    try { var ts = +sessionStorage.getItem('pfcnh_ts') || 0; if (Date.now() - ts > 10 * 60000) return ''; return sessionStorage.getItem('pfcnh_cod') || ''; } catch (e) { return ''; }
  }
  function caixaBusca() {
    var l = document.querySelectorAll('input[type="search"], input[name="text"], input[name*="search" i], input[name="q"], input[id*="search" i], input[placeholder*="search" i], input[placeholder*="pesquis" i], input[placeholder*="buscar" i], input[placeholder*="peça" i], input[placeholder*="part" i], input[aria-label*="search" i], input[aria-label*="pesquis" i]');
    for (var i = 0; i < l.length; i++) { var r = l[i].getBoundingClientRect(); if (r.width > 40 && r.height > 10) return l[i]; }
    return l[0] || null;
  }
  async function pesquisar(cod) {
    var inp = null; for (var t = 0; t < 40 && !inp; t++) { inp = caixaBusca(); if (!inp) await esp(300); }
    if (!inp) return false;
    try { inp.focus(); var set = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set; set.call(inp, cod); inp.dispatchEvent(new Event('input', { bubbles: true })); inp.dispatchEvent(new Event('change', { bubbles: true })); } catch (e) { inp.value = cod; }
    await esp(300);
    ['keydown', 'keypress', 'keyup'].forEach(function (ty) { inp.dispatchEvent(new KeyboardEvent(ty, { key: 'Enter', code: 'Enter', keyCode: 13, which: 13, bubbles: true })); });
    await esp(500);
    var f = inp.closest('form'); if (f && !/search/i.test(location.pathname + location.search)) { try { if (f.requestSubmit) f.requestSubmit(); else f.submit(); } catch (e) { } }
    return true;
  }
  function linkDaPeca(cod) {
    var nc = N(cod), achou = null;
    Array.prototype.some.call(document.querySelectorAll('a[href*="/p/"]'), function (a) {
      if (a.closest('#pfcnh')) return false; var m = a.href.match(/\/p\/([^/?#]+)/i);
      if (m && N(decodeURIComponent(m[1])) === nc) { achou = a.href.split('#')[0]; return true; } return false;
    });
    return achou;
  }
  var procurando = false;
  async function procurar() {
    var cod = codPedido(); if (!cod || procurando || infoUrl()) return; procurando = true;
    try {
      pinta('🔎 Alt+Parts · procurando <b>' + cod + '</b> no site da CNH…', [bt('✕ Parar', '#fff', parar)]);
      var lk = null; for (var t = 0; t < 6 && !lk; t++) { lk = linkDaPeca(cod); if (!lk) await esp(500); }
      if (lk) { location.href = lk; return; }
      var ja = ''; try { ja = sessionStorage.getItem('pfcnh_busquei') || ''; } catch (e) { }
      if (ja !== cod) { try { sessionStorage.setItem('pfcnh_busquei', cod); } catch (e) { } if (await pesquisar(cod)) { for (var u = 0; u < 20 && !lk; u++) { await esp(600); lk = linkDaPeca(cod); } if (lk) { location.href = lk; return; } } }
      pinta('⚠ Não achei a peça <b>' + cod + '</b> sozinho. Escolha na lista do site (ou pesquise em outra loja: CASE / New Holland) — quando abrir a peça aparece o 📷 Mandar pro Alt+.', [bt('Fechar', '#fff', parar)]);
    } finally { procurando = false; }
  }
  function parar() { try { sessionStorage.removeItem('pfcnh_cod'); sessionStorage.removeItem('pfcnh_busquei'); } catch (e) { } if (BOX) BOX.remove(); BOX = null; }
  var ultUrl = '';
  setInterval(function () { if (location.href !== ultUrl) { ultUrl = location.href; if (!indo) { if (infoUrl()) { try { sessionStorage.removeItem('pfcnh_cod'); } catch (e) { } inicio(); } else if (codPedido()) procurar(); else inicio(); } } }, 800);
})();
