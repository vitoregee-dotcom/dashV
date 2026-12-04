import re,sys
src=open('/home/user/dashV/index.html',encoding='utf-8').read().split('\n')
def linha(pref):
    for i,l in enumerate(src):
        if l.startswith(pref):return i
    raise SystemExit('nao achei '+pref)
sb=src[linha('const SB_URL=')]+'\n'+src[linha('const SB_KEY=')]
a=linha('var PF_CONH_FUNCOES=');b=linha('function pfConhObrigadoHtml(')
conh='\n'.join(src[a:b+1])
i=linha('async function pfFormClienteBuscarPorCodigo(')
j=i
while not src[j].startswith('}'):j+=1
busca='\n'.join(src[i:j+1])
html='''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex,nofollow">
<title>Perguntinhas rápidas</title>
<meta property="og:title" content="Perguntinhas rápidas">
<meta property="og:description" content="Leva menos de 1 minuto. Toque para responder.">
<meta property="og:type" content="website">
<meta name="description" content="Leva menos de 1 minuto. Toque para responder.">
<meta name="theme-color" content="#1F4E79">
<style>html,body{margin:0;background:#e9edf2;font-family:-apple-system,Segoe UI,Roboto,sans-serif}#pfFCarr{position:fixed;inset:0;display:flex;align-items:center;justify-content:center;font:600 15px -apple-system,Segoe UI,Roboto,sans-serif;color:#1F4E79}</style>
</head><body><div id="pfFCarr">Carregando formulário…</div>
<script>/* v115.3082 - A pedido do Vitor ("ainda to passando vergonha" — Brasif continuou em "Carregando formulário…"): vigia em JavaScript antigo (roda até em navegador velho
   e quando o resto da página não consegue rodar) + aviso de rede bloqueada (empresa com firewall que barra o servidor do formulário). */
var PF_F_REDE='<div style="text-align:center;padding:24px;max-width:340px;font-weight:400;color:#33475b"><div style="font-size:34px;margin-bottom:8px">📶</div><div style="font-weight:800;color:#1F4E79;font-size:16px">Não consegui abrir o formulário</div><div style="font-size:14px;margin-top:8px;line-height:1.45">A rede da sua empresa pode estar bloqueando.<br>Tente pelo <b>celular no 4G</b> (desligue o Wi-Fi) ou em outro navegador.</div><a href="" style="display:inline-block;margin-top:14px;color:#fff;background:#1e8a4c;padding:10px 18px;border-radius:10px;text-decoration:none;font-weight:700">Tentar de novo</a></div>';
setTimeout(function(){var c=document.getElementById('pfFCarr');if(c&&/Carregando/.test(c.innerHTML))c.innerHTML=PF_F_REDE;},12000);
if(window.fetch){var _pfFf=window.fetch;window.fetch=function(){return _pfFf.apply(window,arguments)['catch'](function(e){window._pfFRedeErr=1;throw e;});};}
</script>
<script>
// v115.3074 - A pedido do Vitor ("o cliente disse que não carrega" — link 📨 Conhecer abrindo no celular): o link ?f= abria o PartsFlow INTEIRO (10 MB) só pra
// mostrar o formulário — no celular com 4G ficava parado em "Carregando formulário…". Esta página é leve (só o formulário Conhecer você melhor).
// Gerada a partir do index.html por scripts/gerar_f.py — mexeu no formulário Conhecer no index, rodar o script de novo.
// Outros tipos de link (garantia, pesquisa, cadastro) continuam abrindo no index.html (?f=…&full=1).
'''+sb+'''
function pfEscHtml(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
'''+busca+'''
'''+conh+'''
function pfFInvalido(){var c=document.getElementById('pfFCarr');if(c&&window._pfFRedeErr){c.innerHTML=PF_F_REDE;return;}if(c)c.innerHTML='<div style="text-align:center;padding:24px"><div style="font-size:36px;margin-bottom:10px">🔗</div><div style="font-weight:700">Link inválido ou expirado</div><div style="font-size:13px;color:#607080;margin-top:4px;font-weight:400">Pede um link novo pra quem te mandou.</div></div>';}
(async function(){var cod=new URLSearchParams(location.search).get('f');if(!cod){pfFInvalido();return;}
  var to=new Promise(function(r){setTimeout(function(){r('__to');},20000);});
  var p=await Promise.race([pfFormClienteBuscarPorCodigo(cod),to]);
  if(p==='__to'){var c=document.getElementById('pfFCarr');if(c)c.innerHTML=PF_F_REDE;return;}
  if(!p){pfFInvalido();return;}
  if(p.tipo==='conhecer'){var c2=document.getElementById('pfFCarr');if(c2)c2.remove();pfConhFormRender(p);return;}
  location.replace('index.html?f='+encodeURIComponent(cod)+'&full=1');})();
</script></body></html>
'''
open('/home/user/dashV/f.html','w',encoding='utf-8').write(html)
print('ok',len(html))
