// 20.4 - A pedido do Vitor (pasta "Produtos Sem Marca - 1500x1500" do OneDrive da Encopel: "qnd eu digitar a peça, no alt+b por exemplo, ele buscar
// para ver se tem fotos dele ai? E se tiver ja salvar e deixar na ficha" + "deixa só qnd eu pedir uma a uma… na medida que for precisando" + "isso
// desconsidera os zeros"): o Alt+B (do PF ou do WhatsApp) abre a pasta com #pfcod=<código>. Aqui, com o login da Microsoft do próprio Vitor, a extensão
// lista os arquivos da pasta, mostra as fotos daquela peça (00.245897.png, 00.245897 (2).png… = 245897, sem os zeros e o ponto da frente) e manda
// as escolhidas pro PF (acao fotoPasta), que põe na ficha. Nada é baixado sem ele pedir.
(function () {
  'use strict';
  if (window.__pfOdOk) return; window.__pfOdOk = 1;
  function msg0(m) { return new Promise(function (res) { try { chrome.runtime.sendMessage(m, function (r) { void chrome.runtime.lastError; res(r || null); }); } catch (e) { res({ erro: 'recarregar' }); } }); }
  // 28.0 - A pedido do Vitor ("O PartsFlow não está aberto neste navegador" com o PF fechado): abre o PF numa guia atrás, espera ele ficar pronto e manda de novo sozinho
  async function msg(m) { var r = await msg0(m); if (!r || r.erro !== 'semPF' || m.t !== 'acao') return r;
    try { var av = document.createElement('div'); av.textContent = '⏳ Abrindo o Alt+Parts numa guia atrás… mando sozinho quando ele carregar'; av.style.cssText = 'position:fixed;left:50%;bottom:24px;transform:translateX(-50%);z-index:2147483647;background:#1c2940;color:#fff;border-radius:12px;padding:10px 16px;font:600 13px system-ui,sans-serif;box-shadow:0 8px 24px rgba(0,0,0,.25)'; document.body.appendChild(av); } catch (e) { }
    await msg0({ t: 'abrirPF' });
    for (var i = 0; i < 30; i++) { await new Promise(function (ok) { setTimeout(ok, 3000); }); var st = await msg0({ t: 'pfStatus' }); if (st && st.ok) { await new Promise(function (ok) { setTimeout(ok, 4000); }); r = await msg0(m); if (!r || r.erro !== 'semPF') break; } }
    try { av.remove(); } catch (e) { } return r; }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function N(s) { return String(s || '').toUpperCase().replace(/[^A-Z0-9]/g, '').replace(/^0+(?=.)/, ''); }
  function baseNome(nm) { return String(nm || '').replace(/\.[a-z0-9]{2,5}$/i, '').replace(/\s*\(\d+\)\s*$/, '').trim(); }
  function codDaUrl() {
    var m = location.hash.match(/pfcod=([^&]+)/); if (m) { var c = decodeURIComponent(m[1]); try { sessionStorage.setItem('pfod_cod', c); } catch (e) { } return c; }
    try { return sessionStorage.getItem('pfod_cod') || ''; } catch (e) { return ''; }
  }
  function pasta() {
    var id = ''; try { id = new URLSearchParams(location.search).get('id') || ''; } catch (e) { }
    if (!id) { var p = decodeURIComponent(location.pathname); if (/\/Documents\//.test(p)) id = p.replace(/\/Forms\/.*$/, ''); }
    var m = id.match(/^(\/personal\/[^/]+)/); if (!m) return null;
    return { web: location.origin + m[1], path: id };
  }
  var LISTA = null;
  async function listar() {
    if (LISTA) return LISTA;
    var P = pasta(); if (!P) throw new Error('abra a pasta de fotos (o endereço não tem a pasta)');
    var ck = 'pfod_lista|' + P.path; try { var c = JSON.parse(sessionStorage.getItem(ck) || 'null'); if (c && Date.now() - c.t < 30 * 60000) return (LISTA = c.l); } catch (e) { }
    var url = P.web + "/_api/web/GetFolderByServerRelativePath(decodedurl='" + encodeURIComponent(P.path.replace(/'/g, "''")) + "')/Files?$select=Name,ServerRelativeUrl&$top=5000", L = [], st = 0;
    try {
      for (var g = 0; url && g < 20; g++) {
        var r = await fetch(url, { credentials: 'include', headers: { Accept: 'application/json;odata=nometadata' } });
        if (!r.ok) { st = r.status; throw new Error('x'); }
        var j = await r.json(); (j.value || []).forEach(function (f) { if (/\.(png|jpe?g|webp)$/i.test(f.Name)) L.push({ n: f.Name, u: f.ServerRelativeUrl }); });
        url = j['odata.nextLink'] || j['@odata.nextLink'] || '';
      }
    } catch (e) {
      // v115.3256 - A pedido do Vitor: pasta muito grande (+5 mil fotos) = a lista simples dá erro 500 → lê pela lista paginada do SharePoint
      // 28.6 - A pedido do Vitor ("não to crendo q vc não conseguiu baixar uma foto"): mais um jeito de ler a lista (API v2.0 do OneDrive, de 1.000 em 1.000, sem o limite de 5 mil)
      var e1 = '', e2 = '';
      L = await listarV2(P).catch(function (x) { e1 = String(x && x.message || x); return null; });
      if (!L || !L.length) L = await listarStream(P).catch(function (x) { e2 = String(x && x.message || x); return null; });
      if (!L) throw new Error('a Microsoft não deixou listar a pasta (' + (st || '?') + (e1 ? ' · ' + e1 : '') + (e2 ? ' · ' + e2 : '') + ')');
    }
    if (L.length) { try { sessionStorage.setItem(ck, JSON.stringify({ t: Date.now(), l: L })); } catch (e) { } }
    return (LISTA = L);
  }
  async function listarV2(P) {
    var i = P.path.indexOf('/Documents'); if (i < 0) throw new Error('v2 sem Documents');
    var rel = P.path.slice(i + '/Documents'.length), L = [];
    var url = P.web + '/_api/v2.0/drive/root:' + encodeURI(rel).replace(/#/g, '%23') + ':/children?$top=999&$select=name';
    for (var g = 0; url && g < 40; g++) {
      var r = await fetch(url, { credentials: 'include', headers: { Accept: 'application/json' } });
      if (!r.ok) throw new Error('v2 ' + r.status);
      var j = await r.json(); (j.value || []).forEach(function (f) { var n = f.name || ''; if (/\.(png|jpe?g|webp)$/i.test(n)) L.push({ n: n, u: P.path + '/' + n }); });
      url = j['@odata.nextLink'] || '';
    }
    return L;
  }
  async function digest(P) {
    var r = await fetch(P.web + '/_api/contextinfo', { method: 'POST', credentials: 'include', headers: { Accept: 'application/json;odata=nometadata' } });
    if (!r.ok) throw new Error('digest ' + r.status); var j = await r.json(); return j.FormDigestValue || (j.d && j.d.GetContextWebInformation && j.d.GetContextWebInformation.FormDigestValue) || '';
  }
  async function listarStream(P) { // RenderListDataAsStream: anda de 5 mil em 5 mil, não tem o limite da lista simples
    var dg = await digest(P), raiz = P.path.split('/').slice(0, 4).join('/'), L = [], extra = '';
    var base = P.web + "/_api/web/GetListUsingPath(DecodedUrl=@a1)/RenderListDataAsStream?@a1='" + encodeURIComponent(raiz.replace(/'/g, "''")) + "'";
    var vx = '<View><Query><OrderBy><FieldRef Name="ID"/></OrderBy></Query><ViewFields><FieldRef Name="FileLeafRef"/><FieldRef Name="FileRef"/></ViewFields><RowLimit Paged="TRUE">5000</RowLimit></View>';
    for (var g = 0; g < 30; g++) {
      var r = await fetch(base + extra, { method: 'POST', credentials: 'include', headers: { Accept: 'application/json;odata=nometadata', 'Content-Type': 'application/json;odata=nometadata', 'X-RequestDigest': dg }, body: JSON.stringify({ parameters: { RenderOptions: 2, FolderServerRelativeUrl: P.path, ViewXml: vx } }) });
      if (!r.ok) throw new Error('stream ' + r.status);
      var j = await r.json(); (j.Row || []).forEach(function (f) { var n = f.FileLeafRef || ''; if (/\.(png|jpe?g|webp)$/i.test(n)) L.push({ n: n, u: f.FileRef }); });
      if (!j.NextHref) break; extra = '&' + String(j.NextHref).replace(/^\?/, '');
    }
    return L;
  }
  async function porBusca(cod) { // reserva 2: pesquisa da Microsoft pelo código, dentro da pasta
    var P = pasta(); if (!P) return [];
    var q = cod + ' path:"' + location.origin + P.path + '"';
    var r = await fetch(P.web + "/_api/search/query?querytext='" + encodeURIComponent(q.replace(/'/g, "''")) + "'&rowlimit=200&selectproperties='Path,FileName'", { credentials: 'include', headers: { Accept: 'application/json;odata=nometadata' } });
    if (!r.ok) return [];
    var j = await r.json(), rows = (((j.PrimaryQueryResult || {}).RelevantResults || {}).Table || {}).Rows || [], L = [];
    rows.forEach(function (row) { var c = {}; (row.Cells || []).forEach(function (x) { c[x.Key] = x.Value; }); var n = c.FileName || String(c.Path || '').split('/').pop(); if (!/\.(png|jpe?g|webp)$/i.test(n || '')) return; try { L.push({ n: n, u: decodeURI(new URL(c.Path).pathname) }); } catch (e) { } });
    return L.filter(function (f) { return N(baseNome(f.n)) === cod; });
  }
  function daTela(cod) { // reserva: os nomes que a página mostra (sem a lista da Microsoft)
    var P = pasta(), vis = {}, L = [];
    var add = function (t) { t = String(t || '').trim(); if (!/^[\w .()\-]+\.(png|jpe?g|webp)$/i.test(t) || vis[t]) return; vis[t] = 1; if (P) L.push({ n: t, u: P.path + '/' + t }); };
    Array.prototype.forEach.call(document.querySelectorAll('[title],[aria-label]'), function (e) { if (e.closest && e.closest('#pfod')) return; add(e.getAttribute('title')); add(e.getAttribute('aria-label')); });
    var w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), n; while ((n = w.nextNode())) { var pe = n.parentElement; if (pe && pe.closest && pe.closest('#pfod')) continue; add(n.nodeValue); }
    return L.filter(function (f) { return N(baseNome(f.n)) === cod; });
  }
  // v115.3266 - A pedido do Vitor (125616 não achado com a foto na pasta): tenta o ARQUIVO direto pelo nome (125616.png, 125616 (2).png…)
  async function direto(cod) {
    var P = pasta(); if (!P) return [];
    var bases = [cod]; if (bases.indexOf(N(cod)) < 0) bases.push(N(cod));
    var tenta = function (nm) { var u = P.path + '/' + nm; return fetch(location.origin + encodeURI(u).replace(/#/g, '%23'), { method: 'HEAD', credentials: 'include' }).then(function (r) { return r.ok ? { n: nm, u: u } : null; }).catch(function () { return null; }); };
    var nomes = []; bases.forEach(function (b) { ['png', 'jpg', 'jpeg', 'webp', 'PNG', 'JPG'].forEach(function (x) { nomes.push(b + '.' + x); }); });
    var achou = (await Promise.all(nomes.map(tenta))).filter(Boolean); if (!achou.length) return [];
    var ext = achou[0].n.split('.').pop(), b0 = baseNome(achou[0].n), mais = [];
    for (var k = 2; k <= 10; k++) mais.push(b0 + ' (' + k + ').' + ext);
    var vis = {}; return achou.concat((await Promise.all(mais.map(tenta))).filter(Boolean)).filter(function (f) { var k = f.n.toUpperCase(); if (vis[k]) return false; vis[k] = 1; return true; });
  }
  function ordem(a, b) { var na = +(String(a.n).match(/\((\d+)\)/) || [0, 1])[1], nb = +(String(b.n).match(/\((\d+)\)/) || [0, 1])[1]; return na - nb; }
  async function blobDe(f) { var r = await fetch(location.origin + encodeURI(f.u).replace(/#/g, '%23'), { credentials: 'include' }); if (!r.ok) throw new Error('não consegui baixar ' + f.n); return r.blob(); }
  function jpeg(bl) {
    return new Promise(function (ok, no) {
      var u = URL.createObjectURL(bl), im = new Image();
      im.onload = function () { var k = Math.min(1, 1200 / Math.max(im.naturalWidth, im.naturalHeight)), c = document.createElement('canvas'); c.width = Math.round(im.naturalWidth * k); c.height = Math.round(im.naturalHeight * k);
        var x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); x.drawImage(im, 0, 0, c.width, c.height); URL.revokeObjectURL(u); ok(c.toDataURL('image/jpeg', 0.88)); };
      im.onerror = function () { URL.revokeObjectURL(u); no(new Error('imagem inválida')); }; im.src = u;
    });
  }
  // ---- caixa (padrão do card do Alt+B: branca, faixa escura, verde = ação principal)
  var BOX = null, S = { cod: '', fotos: [], sel: {}, info: null, trocar: false, indo: false };
  function caixa() {
    if (BOX && document.body.contains(BOX)) return BOX;
    if (!document.getElementById('pfod-css')) { var st = document.createElement('style'); st.id = 'pfod-css'; st.textContent =
      '#pfod{position:fixed;right:18px;bottom:18px;z-index:2147483600;width:360px;max-height:80vh;display:flex;flex-direction:column;background:#fff;color:#1a2332;border:1px solid #dfe5ec;border-radius:14px;box-shadow:0 10px 30px rgba(0,0,0,.18);font:13px/1.4 Arial,sans-serif;overflow:hidden}' +
      '#pfod .hd{background:#1c2940;color:#fff;padding:9px 12px;font-weight:700;display:flex;align-items:center;gap:8px}#pfod .hd span{margin-left:auto;cursor:pointer;opacity:.8;font-size:16px}' +
      '#pfod .q{display:flex;gap:6px;padding:10px 12px 6px}#pfod .q input{flex:1;border:1px solid #dfe5ec;background:#f5f7fa;border-radius:8px;padding:7px 9px;font:700 13px Arial}' +
      '#pfod button{border:1px solid #cfd8e3;background:#fff;color:#1F4E79;border-radius:8px;padding:7px 11px;font:700 12.5px Arial;cursor:pointer}#pfod button.v{background:#1e8a4c;border-color:#1e8a4c;color:#fff}#pfod button:disabled{opacity:.5;cursor:default}' +
      '#pfod .md{padding:4px 12px 10px;overflow:auto}#pfod .row{background:#f5f7fa;border-radius:8px;padding:7px 9px;margin:6px 0}#pfod .ok{color:#1e8a4c;font-weight:700}#pfod .warn{color:#c06a00;font-weight:700}#pfod .bad{color:#c0392b;font-weight:700}' +
      '#pfod .gr{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin-top:6px}#pfod .ft{display:block;position:relative;border:2px solid #dfe5ec;border-radius:10px;overflow:hidden;cursor:pointer;background:#fff}#pfod .ft.on{border-color:#1e8a4c}' +
      '#pfod .ft img{width:100%;aspect-ratio:1;object-fit:contain;display:block}#pfod .ft i{position:absolute;left:4px;top:4px;background:#1e8a4c;color:#fff;border-radius:6px;font:700 10px Arial;padding:1px 5px;font-style:normal}#pfod .ft b{display:block;font:10.5px Arial;color:#607080;padding:2px 4px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}' +
      '#pfod .bts{display:flex;gap:6px;padding:9px 12px;border-top:1px solid #eef2f6;background:#fff}#pfod .bts .v{flex:1}';
      document.head.appendChild(st); }
    BOX = document.createElement('div'); BOX.id = 'pfod'; document.body.appendChild(BOX);
    BOX.addEventListener('click', clique); BOX.addEventListener('keydown', function (e) { if (e.key === 'Enter' && e.target.classList.contains('pfod-in')) buscar(e.target.value); });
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
  var BGDU = async function (f) { return jpeg(f.bl || await blobDe(f)); };
  function pinta(meio, rodape) {
    var B = caixa();
    B.innerHTML = '<div class="hd">📂 Alt+Parts · fotos da peça<span data-a="x" title="Fechar">✕</span></div>' +
      '<div class="q"><input class="pfod-in" placeholder="Código da peça (ex.: 245897)" value="' + esc(S.cod) + '"><button data-a="buscar">🔎 Procurar</button></div>' +
      '<div class="md">' + (meio || '') + '</div>' + (rodape ? '<div class="bts">' + rodape + '</div>' : '');
    bgPinta(meio, rodape);
  }
  function telaFotos() {
    var i = S.info || {}, n = Object.keys(S.sel).filter(function (k) { return S.sel[k]; }).length;
    var cab = !i.achou ? '<div class="row"><span class="bad">⚠ Essa peça não está no estoque nem no cadastro do Alt+</span> — as fotos aparecem, mas não tem ficha pra pôr.</div>'
      : '<div class="row"><b>' + esc(i.cod) + '</b> · ' + esc(i.desc || '') + '<br>' + (i.soEstoque ? '<span class="warn">Ainda sem ficha — o Alt+ cria com a marca do estoque.</span>' : i.comFoto ? '<span class="warn">A ficha já tem foto.</span>' : '<span class="ok">A ficha está sem foto.</span>') + '</div>';
    var gr = '<div class="gr">' + S.fotos.map(function (f, k) { var ja = (i.ja || []).indexOf(f.n) >= 0;
      return '<label class="ft' + (S.sel[k] ? ' on' : '') + '" data-a="sel" data-k="' + k + '">' + (ja ? '<i>✔ já na ficha</i>' : '') + '<img src="' + (f.th || '') + '" alt=""><b title="' + esc(f.n) + '">' + esc(f.n) + '</b></label>'; }).join('') + '</div>';
    var troca = i.achou && i.comFoto ? '<label style="display:block;margin-top:8px;font-size:12px"><input type="checkbox" data-a="trocar"' + (S.trocar ? ' checked' : '') + '> Trocar a 1ª foto da ficha pela 1ª marcada (sem marcar = acrescenta)</label>' : '';
    pinta(cab + '<div style="font-size:12px;color:#607080">' + S.fotos.length + ' foto(s) dessa peça na pasta — clique pra marcar.</div>' + gr + troca,
      '<button data-a="x">Fechar</button><button class="v" data-a="enviar"' + (!i.achou || !n ? ' disabled' : '') + '>📷 Pôr ' + n + ' na ficha do Alt+</button>');
  }
  async function buscar(cod) {
    cod = String(cod || '').trim(); if (!cod || S.indo) return; S.cod = cod; S.fotos = []; S.sel = {}; S.info = null; S.trocar = false;
    var nc = N(cod); pinta('<div class="row">⏳ Procurando ' + esc(cod) + ' na pasta…</div>');
    var achadas = [], aviso = '';
    try { achadas = (await listar()).filter(function (f) { return N(baseNome(f.n)) === nc; }); }
    catch (e) { aviso = String(e.message || e); achadas = daTela(nc); }
    if (!achadas.length) { var pb = await porBusca(nc).catch(function () { return []; }); if (pb.length) { achadas = pb; aviso = ''; } }
    var diag = [];
    if (!achadas.length) { diag.push(aviso ? 'lista: ' + aviso : 'lista: ' + ((LISTA || []).length) + ' fotos lidas'); var dr = await direto(cod).catch(function () { return []; }); if (dr.length) achadas = dr; else diag.push('arquivo direto: não'); }
    if (!achadas.length) { var dt = daTela(nc); if (dt.length) achadas = dt; else diag.push('busca/tela: não'); }
    if (!achadas.length) aviso = diag.join(' · ');
    achadas.sort(ordem);
    if (!achadas.length) { pinta('<div class="row"><span class="warn">Não achei foto de ' + esc(cod) + ' nesta pasta.</span>' + (aviso ? '<br><span style="font-size:12px;color:#607080">(' + esc(aviso) + ')</span>' : '') + '</div>'); return; }
    var r = await msg({ t: 'acao', acao: 'fotoPasta', arg: { cod: cod } });
    if (!r || r.erro || r.ok === false) { erro(r); return; }
    S.info = r; S.fotos = achadas.map(function (f) { return { n: f.n, u: f.u }; });
    S.fotos.forEach(function (f, k) { S.sel[k] = (r.ja || []).indexOf(f.n) < 0; });
    telaFotos();
    for (var k = 0; k < S.fotos.length; k++) { try { var f = S.fotos[k]; f.bl = await blobDe(f); f.th = URL.createObjectURL(f.bl); } catch (e) { } if (S.cod === cod) telaFotos(); }
  }
  async function enviar() {
    if (S.indo || !S.info || !S.info.achou) return; var ks = Object.keys(S.sel).filter(function (k) { return S.sel[k]; }).map(Number); if (!ks.length) return;
    S.indo = true; var feitos = 0, falhas = [];
    try {
      for (var j = 0; j < ks.length; j++) { var f = S.fotos[ks[j]];
        pinta('<div class="row">⏳ Mandando ' + (j + 1) + ' de ' + ks.length + ' pro Alt+… (' + esc(f.n) + ')</div>');
        try { var bl = f.bl || await blobDe(f), du = await jpeg(bl);
          var r = await msg({ t: 'acao', acao: 'fotoPasta', arg: { cod: S.cod, img: du, nome: f.n, subst: S.trocar && j === 0 } });
          if (r && r.ok) feitos++; else { if (r && (r.erro === 'semPF' || r.erro === 'pfF5' || r.erro === 'recarregar')) { erro(r); return; } falhas.push(f.n + ': ' + ((r && r.msg) || 'não deu')); }
        } catch (e) { falhas.push(f.n + ': ' + (e.message || e)); }
      }
      var r2 = await msg({ t: 'acao', acao: 'fotoPasta', arg: { cod: S.cod } }); if (r2 && r2.ok) S.info = r2;
      pinta('<div class="row"><span class="ok">✔ ' + feitos + ' foto(s) na ficha ' + esc((S.info && S.info.cod) || S.cod) + '</span>' + (falhas.length ? '<br><span class="bad">⚠ ' + esc(falhas.join(' · ')) + '</span>' : '') + '</div><div style="font-size:12px;color:#607080">Já aparece no Alt+B, na cotação e no WhatsApp. Digite outro código acima pra procurar mais.</div>', '<button data-a="x">Fechar</button><button class="v" data-a="voltar">‹ Ver as fotos de novo</button>');
    } finally { S.indo = false; }
  }
  function erro(r) {
    var e = r && r.erro, t = e === 'semPF' ? 'O Alt+Parts não está aberto neste navegador — abra numa aba (e faça o login)' : e === 'pfF5' ? 'Dê F5 na aba do Alt+Parts' : e === 'recarregar' ? 'A extensão foi atualizada — dê F5 nesta página' : ((r && r.msg) || 'Não deu — confira se o Alt+Parts está aberto');
    pinta('<div class="row"><span class="bad">⚠ ' + esc(t) + '</span></div>', '<button class="v" data-a="buscar">Tentar de novo</button>');
  }
  function clique(e) {
    var el = e.target.closest('[data-a]'); if (!el) return; var a = el.getAttribute('data-a');
    if (a === 'x') { BOX.remove(); BOX = null; try { sessionStorage.removeItem('pfod_cod'); } catch (x) { } return; }
    if (a === 'buscar') { var q = BOX.querySelector('.pfod-in'); buscar(q ? q.value : S.cod); return; }
    if (a === 'sel') { e.preventDefault(); var k = +el.getAttribute('data-k'); S.sel[k] = !S.sel[k]; telaFotos(); return; }
    if (a === 'trocar') { S.trocar = el.checked; return; }
    if (a === 'enviar') { enviar(); return; }
    if (a === 'voltar') { telaFotos(); return; }
  }
  // 21.1 - A pedido do Vitor ("abre aqui na Encopel, mas não puxa a foto"): a Microsoft apaga o #pfcod quando a página carrega. O código agora também
  // vem guardado pela extensão (pfodPend, vale 3 min) e, em qualquer pasta do OneDrive, fica o botão "📂 Fotos pro PF" pra digitar o código na mão.
  function pend() { try { chrome.storage.local.get('pfodPend', function (r) { var p = r && r.pfodPend; if (p && p.cod && Date.now() - p.ts < 180000) { chrome.storage.local.remove('pfodPend'); try { sessionStorage.setItem('pfod_cod', p.cod); } catch (e) { } if (p.cod !== ultCod) { ultCod = p.cod; buscar(p.cod); } } }); } catch (e) { } }
  function lancador() {
    if ((BOX && document.body.contains(BOX)) || !pasta()) { var l0 = document.getElementById('pfod-l'); if (l0) l0.remove(); return; }
    if (document.getElementById('pfod-l')) return;
    var b = document.createElement('button'); b.id = 'pfod-l'; b.textContent = '📂 Fotos pro Alt+';
    b.title = 'Procurar as fotos de uma peça nesta pasta e pôr na ficha do Alt+Parts';
    b.style.cssText = 'position:fixed;right:18px;bottom:18px;z-index:2147483600;background:#1c2940;color:#fff;border:0;border-radius:12px;padding:10px 14px;font:700 13px Arial,sans-serif;box-shadow:0 6px 18px rgba(0,0,0,.25);cursor:pointer';
    b.onclick = function () { b.remove(); S.cod = ''; pinta('<div class="row">Digite o código da peça e clique em 🔎 Procurar.</div>'); var q = BOX.querySelector('.pfod-in'); if (q) q.focus(); };
    document.body.appendChild(b);
  }
  // 26.0 - 📷 Fotos de hoje (automático): guia escondida aberta pelo fundo.js com as peças da rodada. Acha as fotos pelo código (mesmos jeitos do 📂 Procurar),
  // manda cada uma pro PF (fhFoto = ficha do produto + card do cardan sem foto), marca a peça (fhMarcar) e pede pra fechar a guia (fhFim). Nada aparece na tela.
  var FH = null;
  async function fhAchar(cod) { var nc = N(cod), ach = [];
    try { ach = (await listar()).filter(function (f) { return N(baseNome(f.n)) === nc; }); } catch (e) { }
    if (!ach.length) ach = await porBusca(nc).catch(function () { return []; });
    if (!ach.length) ach = await direto(cod).catch(function () { return []; });
    ach.sort(ordem); return ach; }
  async function fhRodar() { if (!FH || !FH.itens) return;
    // v115.3398 - manda a lista de fotos da pasta pro PF (a fila passa a escolher só peça que está aqui e não tem foto)
    try { var LP = await listar(); if (LP && LP.length) { var u = {}; LP.forEach(function (f) { var k = N(baseNome(f.n)); if (k) u[k] = 1; }); await msg({ t: 'acao', acao: 'fhPasta', arg: { cods: Object.keys(u) } }); } else await msg({ t: 'acao', acao: 'fhPasta', arg: { erro: 'a lista da pasta veio vazia' } }); }
    catch (e) { try { await msg({ t: 'acao', acao: 'fhPasta', arg: { erro: String(e && e.message || e).slice(0, 200) } }); } catch (x) { } } // 28.6 - o PF fica sabendo por que não leu
    for (var i = 0; i < FH.itens.length; i++) { var it = FH.itens[i], cods = [it.cod].concat(it.alts || []), achou = [], codF = it.cod;
      for (var c = 0; c < cods.length && !achou.length; c++) { achou = await fhAchar(cods[c]); if (achou.length) codF = cods[c]; }
      if (!achou.length) { await msg({ t: 'acao', acao: 'fhMarcar', arg: { cod: it.cod, st: 'nao' } }); continue; }
      var n = 0, err = '';
      for (var k = 0; k < achou.length && k < 6; k++) { try { var du = await jpeg(await blobDe(achou[k])); var r = await msg({ t: 'acao', acao: 'fhFoto', arg: { cod: it.cod, img: du, nome: achou[k].n, fam: it.fam } }); if (r && r.ok) n++; else err = (r && (r.msg || r.erro)) || 'não deu'; } catch (e) { err = String(e.message || e); }
        await new Promise(function (ok) { setTimeout(ok, 1500 + Math.random() * 2500); }); }
      await msg({ t: 'acao', acao: 'fhMarcar', arg: { cod: it.cod, st: n ? 'ok' : 'erro', n: n, msg: n ? '' : err } });
      await new Promise(function (ok) { setTimeout(ok, 4000 + Math.random() * 6000); }); }
    try { chrome.runtime.sendMessage({ t: 'fhFim' }, function () { void chrome.runtime.lastError; }); } catch (e) { } }
  try { chrome.runtime.sendMessage({ t: 'fhSou' }, function (r) { void chrome.runtime.lastError; if (r && r.job) { FH = r.job; setTimeout(function () { if (pasta()) fhRodar(); else setTimeout(fhRodar, 6000); }, 4000); } }); } catch (e) { }
  var ultCod = null; // cada código que chega pelo Alt+B abre 1 vez (fechar não reabre; outro código abre de novo)
  function vigiar() { if (!document.body) return; var c = codDaUrl(); if (c && c !== ultCod) { ultCod = c; buscar(c); } else if (!c) pend(); lancador(); }
  setInterval(vigiar, 1000); setTimeout(vigiar, 1500);
})();
