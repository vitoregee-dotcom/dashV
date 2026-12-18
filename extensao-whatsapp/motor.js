// 4.58 - A pedido do Vitor ("no Watidy ele fazia algumas coisas em segundo plano… vamos fazer: mensagem automática e puxar os números pro PF"):
// MOTOR "por dentro" do WhatsApp Web. Roda no mundo da página (MAIN) junto com a biblioteca pública WA-JS (wppconnect-wa.js, Apache-2.0),
// que expõe as funções internas do WhatsApp em window.WPP. Assim dá pra ler contatos/conversas/mensagens e mandar mensagem SEM abrir a
// conversa na tela. O whatsapp.js (extensão) conversa com este arquivo por window.postMessage {__pfMotor:'req'|'res'}.
// Se o WhatsApp mudar por dentro e a biblioteca quebrar, o motor responde "naoPronto" e a extensão volta pro jeito antigo (clicando na tela).
(function () {
  if (window.__pfMotorOk) return; window.__pfMotorOk = true;
  function W() { return window.WPP; }
  function pronto() { try { return !!(W() && (W().isFullReady || W().isReady)); } catch (e) { return false; } }
  function ser(w) { if (!w) return ''; if (typeof w === 'string') return w; return w._serialized || (w.toString ? String(w.toString()) : ''); }
  function soNum(s) { return String(s || '').split('@')[0].replace(/\D/g, ''); }
  async function telDe(id) {
    var s = ser(id);
    if (/@c\.us$/.test(s)) return soNum(s);
    if (/@lid$/.test(s)) { try { var e = await W().contact.getPnLidEntry(s); if (e && e.phoneNumber) return soNum(e.phoneNumber.id || ser(e.phoneNumber)); } catch (x) { } }
    return '';
  }
  function txtDe(m) { var t = m.type || ''; if (t === 'chat') return m.body || ''; return m.caption || ''; }
  var A = {
    ping: async function () { return { pronto: pronto(), ver: (W() && W().version) || '' }; },
    // contatos salvos no celular, com o número (inclusive os novos "@lid", que o WhatsApp Web não mostra na tela)
    contatos: async function () {
      var l = await W().contact.list({ onlyMyContacts: true }), out = [];
      for (var i = 0; i < l.length; i++) {
        var c = l[i], id = ser(c.id); if (!id || /@g\.us|@broadcast|@newsletter/.test(id)) continue;
        var nome = c.name || c.formattedName || ''; if (!nome) continue;
        out.push({ nome: nome, tel: await telDe(c.id), id: id });
      }
      return { l: out };
    },
    // conversas de pessoa (sem grupo) com não lidas, hora da última mensagem e nome como aparece na lista
    chats: async function () {
      var l = await W().chat.list({ onlyUsers: true, onlyWithUnreadMessage: true }), out = [];
      for (var i = 0; i < l.length; i++) {
        var c = l[i], id = ser(c.id); if (!id || /@g\.us|@broadcast|@newsletter/.test(id)) continue;
        var nome = c.formattedTitle || c.name || (c.contact && (c.contact.name || c.contact.pushname)) || '';
        out.push({ id: id, nome: nome, unread: c.unreadCount || 0, t: (c.t || 0) * 1000, tel: await telDe(c.id) });
      }
      return { l: out };
    },
    msgs: async function (a) {
      var l = await W().chat.getMessages(a.id, { count: a.n || 20 });
      return { l: (l || []).map(function (m) { return { eu: !!(m.id && m.id.fromMe), t: (m.t || 0) * 1000, txt: txtDe(m), tipo: m.type || '', id: ser(m.id), fw: !!(m.isForwarded || m.forwardingScore), arq: m.filename || '', mime: m.mimetype || '' }; }) }; // 9.2 - id/encaminhada/arquivo pro 🤖 assistente
    },
    enviar: async function (a) {
      try { await W().chat.markIsComposing(a.id, Math.min(6000, 900 + String(a.texto || '').length * 45)); } catch (x) { } // "digitando…" como gente
      await new Promise(function (r) { setTimeout(r, Math.min(6000, 900 + String(a.texto || '').length * 45)); });
      var r = await W().chat.sendTextMessage(a.id, a.texto, { createChat: false });
      return { ok: true, id: r && ser(r.id) };
    },
    // 4.74 - A pedido do Vitor ("não consegui mandar o PDF pra já ler e fazer a cotação no PF"): baixa o arquivo (PDF/foto) de uma
    // mensagem da conversa aberta, sem abrir nada na tela. Acha pelo nome do arquivo; sem nome, o último documento.
    midia: async function (a) {
      if (a.id) { try { var bi = await W().chat.downloadMedia(a.id); if (bi) { var di = await new Promise(function (ok) { var fr = new FileReader(); fr.onload = function () { ok(fr.result); }; fr.onerror = function () { ok(null); }; fr.readAsDataURL(bi); }); if (di) return { data: di, mime: bi.type || '', nome: '' }; } } catch (x) { } return { erro: 'naoBaixou' }; } // 7.7 - foto original pelo id da mensagem
      var ch = W().chat.getActiveChat(); if (!ch) return { erro: 'semConversa' };
      var l = await W().chat.getMessages(ser(ch.id), { count: 80 }), nm = String(a.nome || '').toLowerCase().trim();
      if (a.ultima) { var mu = (l || []).filter(function (x) { return /document|image/.test(x.type || ''); }).pop(); if (!mu) return { erro: 'naoAchou' }; // 14.3 - última foto/PDF da conversa
        var bu = await W().chat.downloadMedia(ser(mu.id)); if (!bu) return { erro: 'naoBaixou' };
        var du = await new Promise(function (ok) { var fr = new FileReader(); fr.onload = function () { ok(fr.result); }; fr.onerror = function () { ok(null); }; fr.readAsDataURL(bu); });
        return du ? { data: du, mime: mu.mimetype || bu.type || '', nome: mu.filename || '' } : { erro: 'naoBaixou' }; }
      var docs = (l || []).filter(function (m) { return /document|image/.test(m.type || ''); }), m = null;
      if (nm) m = docs.slice().reverse().find(function (x) { var f = String(x.filename || x.caption || '').toLowerCase().trim(); return f && (f.indexOf(nm) >= 0 || nm.indexOf(f) >= 0); });
      if (!m) m = docs.filter(function (x) { return x.type === 'document'; }).pop();
      if (!m) return { erro: 'naoAchou' };
      var bl = await W().chat.downloadMedia(ser(m.id)); if (!bl) return { erro: 'naoBaixou' };
      var data = await new Promise(function (ok) { var fr = new FileReader(); fr.onload = function () { ok(fr.result); }; fr.onerror = function () { ok(null); }; fr.readAsDataURL(bl); });
      return data ? { data: data, mime: m.mimetype || bl.type || '', nome: m.filename || '' } : { erro: 'naoBaixou' };
    },
    // 22.0 - A pedido do Vitor ("botão direito na foto/álbum → mandar as fotos pra ficha da peça"): as fotos do MESMO álbum da mensagem clicada
    // (mesmo remetente, seguidas, até 2 min entre uma e outra) — devolve os ids pra baixar a original de cada uma.
    album: async function (a) {
      var ch = W().chat.getActiveChat(); if (!ch) return { erro: 'semConversa' };
      var l = await W().chat.getMessages(ser(ch.id), { count: 120 }) || [], ix = -1;
      for (var i = 0; i < l.length; i++) if (ser(l[i].id) === a.id) { ix = i; break; }
      if (ix < 0) return { erro: 'naoAchou' };
      var m0 = l[ix], eu0 = !!(m0.id && m0.id.fromMe), ok = function (m) { return m && /image/.test(m.type || '') && (!!(m.id && m.id.fromMe)) === eu0; };
      if (!ok(m0)) return { l: [] };
      var ini = ix, fim = ix;
      while (ini > 0 && ok(l[ini - 1]) && Math.abs((l[ini].t || 0) - (l[ini - 1].t || 0)) <= 120) ini--;
      while (fim < l.length - 1 && ok(l[fim + 1]) && Math.abs((l[fim + 1].t || 0) - (l[fim].t || 0)) <= 120) fim++;
      var out = []; for (var k = ini; k <= fim && out.length < 12; k++) out.push({ id: ser(l[k].id), leg: l[k].caption || '' });
      return { l: out };
    },
    // 4.78 - 📎 mandar um arquivo (portfólio, catálogo…) na conversa aberta, direto
    enviarArq: async function (a) {
      var ch = W().chat.getActiveChat(); if (!ch) return { erro: 'semConversa' };
      var tp = /^image\//.test(a.mime || '') ? 'image' : 'document';
      await W().chat.sendFileMessage(ser(ch.id), a.data, { type: tp, filename: a.nome || 'arquivo', caption: a.legenda || '', createChat: false });
      return { ok: true };
    },
    // 9.2 - 🤖 assistente: manda um arquivo (PDF da cotação) numa conversa pelo id, sem abrir
    enviarArqPara: async function (a) {
      var tp = /^image\//.test(a.mime || '') ? 'image' : 'document';
      await W().chat.sendFileMessage(a.id, a.data, { type: tp, filename: a.nome || 'arquivo.pdf', caption: a.legenda || '', createChat: true });
      return { ok: true };
    },
    // 6.9 - ⏱️ tempo de atendimento: conversas de pessoa com mensagem nova desde `desde` (ms)
    recentes: async function (a) {
      var l = await W().chat.list({ onlyUsers: true }), out = [], d = (a.desde || 0) / 1000, F = Array.isArray(a.filtro) && a.filtro.length ? a.filtro : null;
      var nz = function (t) { return String(t || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9 ]+/g, ' ').replace(/\s+/g, ' ').trim(); };
      for (var i = 0; i < l.length; i++) { var c = l[i], id = ser(c.id); if (!id || /@g\.us|@broadcast|@newsletter/.test(id)) continue; if ((c.t || 0) < d) continue;
        var nm = c.formattedTitle || c.name || (c.contact && (c.contact.name || c.contact.pushname)) || '';
        if (F) { var n = nz(nm); if (!F.some(function (ws) { return ws.every(function (w) { return n.indexOf(w) >= 0; }); })) continue; } // 20.7 - teste pelo nome
        out.push({ id: id, nome: nm, t: (c.t || 0) * 1000, tel: await telDe(c.id) }); }
      return { l: out };
    },
    // 11.7 - 📄 ver os itens sem abrir: acha a conversa pelo nome que aparece na lista (sem abrir nem marcar como lida)
    idPorNome: async function (a) {
      var nm = String(a.nome || '').trim().toLowerCase(); if (!nm) return { erro: 'semNome' };
      var l = await W().chat.list({}), achou = null;
      for (var i = 0; i < l.length; i++) { var c = l[i], t = String(c.formattedTitle || c.name || (c.contact && (c.contact.name || c.contact.pushname)) || '').trim().toLowerCase(); if (t && t === nm) { achou = c; break; } }
      if (!achou) { var an = function (x) { return String(x || '').toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g, ''); }, na = an(nm); if (na.length >= 4) for (var j = 0; j < l.length; j++) { var c2 = l[j], t2 = an(c2.formattedTitle || c2.name || (c2.contact && (c2.contact.name || c2.contact.pushname))); if (t2 && t2 === na) { achou = c2; break; } } } // 12.5 - sem acento/pontuação
      return achou ? { id: ser(achou.id) } : { erro: 'naoAchou' };
    },
    // 12.3 - A pedido do Vitor ("ainda não salvou no whats conforme eu preenchi"): salva/renomeia o contato pelo próprio WhatsApp (sem clicar na tela),
    // vale também pra conversa sem número (@lid). Nome = 1ª palavra, Sobrenome = o resto (o código fica no fim). Sincroniza com o celular.
    // 23.1 - id da conversa aberta agora (o 👤 Salvar contato guarda ao abrir, pra salvar na conversa certa mesmo se trocar de conversa)
    ativoId: async function () { var ch = W().chat.getActiveChat(); if (!ch) return { erro: 'semConversa' }; var pn = ''; try { var ct = ch.contact || (W().contact && W().contact.get ? await W().contact.get(ser(ch.id)) : null); pn = (ct && (ct.pushname || ct.verifiedName || ct.notifyName)) || ''; } catch (e) { } return { id: ser(ch.id), pushname: String(pn || '').trim() }; }, // 24.6 - nome que a pessoa pôs no próprio WhatsApp (~Roberto Moura)
    salvarContato: async function (a) {
      var id = a.id; if (!id) { var ch = W().chat.getActiveChat(); if (!ch) return { erro: 'semConversa' }; id = ser(ch.id); }
      var n = String(a.nome || '').trim().replace(/\s+/g, ' '); if (!n) return { erro: 'semNome' };
      var p = n.split(' '), fn = p.shift(), ln = p.join(' ');
      await W().contact.save(id, fn, { lastName: ln, syncAddressBook: true });
      return { ok: true, id: id };
    },
    // 18.8 - A pedido do Vitor ("pq isso. resolva" — o WhatsApp mudou o ＋ do Status e a extensão não achava): posta o Status por dentro, sem clicar na tela
    statusImg: async function (a) {
      if (!W().status || !W().status.sendImageStatus) return { erro: 'semFuncao' };
      await W().status.sendImageStatus(a.data, { caption: a.legenda || '' });
      return { ok: true };
    },
    // 26.6 - 🎯 Modo foco: ligações que chegaram (o WhatsApp avisa pelo evento call.incoming_call); a extensão pergunta as de depois de 'desde'
    chamadas: async function (a) { var d = +(a && a.desde) || 0; return { l: CALLS.filter(function (c) { return c.t > d; }) }; },
    abrir: async function (a) { await W().chat.openChatBottom(a.id); return { ok: true }; }, // 4.69 - abrir conversa pela lista do filtro
    naoLida: async function (a) { await W().chat.markIsUnread(a.id); return { ok: true }; },
    // todas as conversas de pessoa, com quantas listas/etiquetas cada uma tem (pra pôr na lista "Cliente PF" só quem não tem nenhuma)
    chatsTodos: async function () {
      var l = await W().chat.list({ onlyUsers: true }), out = [];
      for (var i = 0; i < l.length; i++) { var c = l[i], id = ser(c.id); if (!id || /@g\.us|@broadcast|@newsletter/.test(id)) continue;
        out.push({ id: id, nome: c.formattedTitle || c.name || (c.contact && (c.contact.name || c.contact.pushname)) || '', listas: (c.labels || []).length, unread: c.unreadCount || 0 }); }
      return { l: out };
    },
    // lista (etiqueta do WhatsApp Business) pelo nome; cria se não existir
    labelGarantir: async function (a) {
      var nm = String(a.nome || '').trim().toLowerCase();
      var acha = async function () { var all = await W().labels.getAllLabels(); return (all || []).find(function (x) { return String(x.name || '').trim().toLowerCase() === nm; }); };
      var x = await acha(); if (!x) { await W().labels.addNewLabel(a.nome); x = await acha(); }
      return x ? { id: String(x.id) } : { erro: 'naoCriou' };
    },
    labelAdd: async function (a) { await W().labels.addOrRemoveLabels(a.ids, [{ labelId: a.labelId, type: 'add' }]); return { ok: true }; }
  };
  var CALLS = [];
  var callTmr = setInterval(function () {
    try { if (!pronto() || !W().on) return; clearInterval(callTmr);
      W().on('call.incoming_call', async function (c) { try { var id = ser(c && (c.peerJid || c.from || c.id)); if (!id || /@g\.us/.test(id)) return; var nome = ''; try { var ch = await W().chat.get(id); nome = (ch && (ch.formattedTitle || ch.name)) || ''; } catch (x) { }
        CALLS.push({ id: id, nome: nome, t: Date.now(), video: !!(c && c.isVideo), tel: await telDe(id) }); CALLS = CALLS.slice(-50); } catch (x) { } });
    } catch (x) { }
  }, 3000);
  window.addEventListener('message', async function (e) {
    var d = e.data; if (e.source !== window || !d || d.__pfMotor !== 'req') return;
    var r;
    try { if (d.op !== 'ping' && !pronto()) r = { erro: 'naoPronto' }; else if (!A[d.op]) r = { erro: 'semOp' }; else r = await A[d.op](d.arg || {}); }
    catch (x) { r = { erro: String((x && x.message) || x) }; }
    window.postMessage({ __pfMotor: 'res', id: d.id, r: r }, '*');
  });
})();
