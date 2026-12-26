import os,sys
from marca import *
import marca
from fontTools.svgLib.path import parse_path
def une(*ds):
  sk=pathops.Path()
  for d in ds: parse_path(d,sk.getPen())
  sk.simplify(fix_winding=True);p=SVGPathPen(None,ntos=lambda v:('%.2f'%v).rstrip('0').rstrip('.') if '.' in '%.2f'%v else '%g'%v);sk.draw(p);return p.getCommands()
# ---------- simbolos
CZ=cruzeta(m=2,w=27,L=18.5,g=4,f=8,rc=6,ri=1,hole=5.5)
def S1(cn,co): return P(CZ,co)
A2='M9 93V32A26 26 0 0 1 35 6H38A26 26 0 0 1 64 32H48A10 10 0 0 0 38 22H35A10 10 0 0 0 25 32V93Z'; X2=plus(56,62,31,16)
def S2(cn,co): return P(une(A2,X2),cn) if cn==co else P(A2,cn)+P(X2,co)
A3='M30 4H54L64.400 35H52V51H35.400L21.400 92H0Z'; X3=plus(67,66,26,20)
def S3(cn,co): return P(A3+X3,cn) if cn==co else P(A3,cn)+P(X3,co)
# ---------- 16 px (grade de pixels, dentro da tecla)
K1='M6 3A1 1 0 0 1 7 2H9A1 1 0 0 1 10 3V5A1 1 0 0 0 11 6H13A1 1 0 0 1 14 7V9A1 1 0 0 1 13 10H11A1 1 0 0 0 10 11V13A1 1 0 0 1 9 14H7A1 1 0 0 1 6 13V11A1 1 0 0 0 5 10H3A1 1 0 0 1 2 9V7A1 1 0 0 1 3 6H5A1 1 0 0 0 6 5Z'
T1=lambda cn,co:P(K1,co)
T2=lambda cn,co:P('M3 14V5.500A3.500 3.500 0 0 1 6.500 2A3.500 3.500 0 0 1 10 5.500V6H8V5.500A1.500 1.500 0 0 0 5 5.500V14Z',cn)+P(plus(9,10,4,2),co)
T3=lambda cn,co:P('M5.700 2H9L10.300 6H8V8H6.500L4.500 14H1.700Z',cn)+P(plus(10.5,10.5,3.5,3),co)
# ---------- horizontais -> (conteudo, x0,y0,larg,alt)
def H1(cn,co,pal='Parts'):
  f=('funnel-display',700);cap=64;b=80;sz=71;d,_,x=texto('Alt',f,cap,0,b,-.01);gx=x+9
  c=P(d,cn)+f'<g transform="translate({gx-sz*2/96:.2f} {48-sz/2:g}) scale({sz/96:.5f})">{P(CZ,co)}</g>'
  d,_,x=texto(pal,f,cap,gx+sz*92/96+(6 if pal[0]=='V' else 10),b,-.01);return c+P(d,cn),x+.3
def HS(sim,sw,f,gap,cap,pl,pt,gl,gr,ox=0):
  def h(cn,co,pal='Parts'):
    b=48+cap/2;c=f'<g transform="translate({-ox} 0)">{sim(cn,co)}</g>' if ox else sim(cn,co);d,_,x=texto('Alt',f,cap,sw+gap,b,-.01);c+=P(d,cn);px=x+gl+pl
    c+=P(plus(round(px,2),b-cap/2,pl,pt),co);d,_,x=texto(pal,f,cap,px+pl+(gr-3 if pal[0]=='V' else gr),b,-.01);return c+P(d,cn),x+.3
  return h
H2=HS(S2,78,('lexend',600),26,56,16,10.5,7,9,9)
H3=HS(S3,93,('schibsted-grotesk',700),24,58,16,12,7,9)
CON={1:('Cruzeta','O + do nome é a cruzeta do cardan, vista de frente.',S1,H1,T1,'funnel-display'),
2:('Traço único','O A em arco, como uma tecla. A perna direita já é o +.',S2,H2,T2,'lexend'),
3:('Encaixe','Um A maciço com o + encaixado, como peça no lugar.',S3,H3,T3,'schibsted-grotesk')}
def ic(S,tam=None,k=66): # icone 96
  o=(96-k)/2;return f'<path fill="{N}" d="M22 0H74A22 22 0 0 1 96 22V74A22 22 0 0 1 74 96H22A22 22 0 0 1 0 74V22A22 22 0 0 1 22 0Z"/><g transform="translate({o:g} {o:g}) scale({k/96:.5f})">{S(W,O)}</g>'
def ic16(T): return f'<path fill="{N}" d="M3.500 0H12.500A3.500 3.500 0 0 1 16 3.500V12.500A3.500 3.500 0 0 1 12.500 16H3.500A3.500 3.500 0 0 1 0 12.500V3.500A3.500 3.500 0 0 1 3.500 0Z"/>{T(W,O)}'
def hsvg(H,cn,co,h,pal='Parts',st=''):
  c,w=H(cn,co,pal);return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} 96" height="{h}" width="{h*w/96:.2f}" style="{st}">{c}</svg>'
def ssvg(S,cn,co,h): return f'<svg viewBox="0 0 96 96" width="{h}" height="{h}">{S(cn,co)}</svg>'
OUT='/home/user/dashV/docs/referencias/nome-alt/logo'
for n,(nm,ds,S,H,T,_) in CON.items():
  p=f'{OUT}/conceito-{n}';os.makedirs(p,exist_ok=True)
  def w(f,s): open(f'{p}/{f}.svg','w').write(s+'\n')
  w('simbolo',svg('0 0 96 96',S(N,O)));w('simbolo-escuro',svg('0 0 96 96',S(W,O)));w('simbolo-1-cor',svg('0 0 96 96',S(N,N)))
  for f,a,b in (('horizontal',N,O),('horizontal-escuro',W,O),('horizontal-1-cor',N,N)):
    c,x=H(a,b);w(f,svg(f'-1 0 {x+2:.2f} 96',c,f' role="img" aria-label="Alt+Parts"'))
  w('icone',svg('0 0 96 96',ic(S)));w('icone-16',svg('0 0 16 16',ic16(T)))
# ---------- pranchas
FB='/tmp/claude-0/s/158921704652/scratchpad/logo/fontes/node_modules/@fontsource/figtree/files/figtree-latin-%d-normal.woff2'
CSS=''.join(f'@font-face{{font-family:F;font-weight:{w};src:url("{FB%w}")}}' for w in(400,600))+f'''
*{{box-sizing:border-box;margin:0}}body{{width:1600px;background:#EEF1F5;font:400 17px F;color:#1c2940;padding:48px}}svg{{overflow:visible;display:block;flex:none}}
.top{{display:flex;align-items:baseline;gap:16px;margin-bottom:28px}}.top b{{font:600 30px F}}.top span{{color:#5b6778;font-size:19px}}
.g{{display:grid;grid-template-columns:repeat(12,1fr);gap:20px}}.c{{background:#fff;border-radius:14px;display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden}}
.l{{position:absolute;left:24px;top:20px;font-size:15px;color:#7a8596}}.d{{background:{N}}}.d .l{{color:#93a3b8}}
.az{{background:linear-gradient(135deg,#0d2137,#1F4E79 60%,#2e6fa3)}}.az .l{{color:#c3d2e2}}'''
def tam(S,T):
  cel=lambda s,t:f'<div style="text-align:center;color:#7a8596;font-size:15px"><div style="height:64px;display:flex;align-items:flex-end;justify-content:center">{s}</div><div style="margin-top:12px">{t}</div></div>'
  return '<div style="display:flex;gap:40px">'+cel(f'<svg width=64 height=64 viewBox="0 0 96 96">{ic(S)}</svg>','64')+cel(f'<svg width=32 height=32 viewBox="0 0 96 96">{ic(S,k=68)}</svg>','32')+cel(f'<svg width=16 height=16 viewBox="0 0 16 16">{ic16(T)}</svg>','16')+'</div>'
def login(H):
  cp='height:40px;border:1px solid #dde3ea;background:#f6f8fa;border-radius:10px;padding:0 14px;display:flex;align-items:center;color:#7a8596;font-size:15px;margin-top:12px'
  return f'''<div style="width:350px;background:#fff;border-radius:14px;padding:36px 32px 32px"><div style="display:flex;justify-content:center;margin-bottom:26px">{hsvg(H,N,O,50 if H is not H1 else 56)}</div>
<div style="{cp}">E-mail</div><div style="{cp}">Senha</div><div style="height:40px;border-radius:10px;background:#1e8a4c;color:#fff;font-weight:600;display:flex;align-items:center;justify-content:center;margin-top:16px;font-size:16px">Entrar</div></div>'''
def tela(H):
  ln=''.join(f'<div style="height:44px;border-radius:10px;background:#f6f8fa;margin-top:10px;display:flex;align-items:center;gap:16px;padding:0 16px"><i style="width:{a}px;height:8px;border-radius:4px;background:#c9d2dd"></i><i style="width:{b}px;height:8px;border-radius:4px;background:#e1e6ec"></i><i style="margin-left:auto;width:64px;height:20px;border-radius:6px;background:#e6f4ec"></i></div>' for a,b in((120,210),(150,160),(96,240),(134,190),(110,230),(142,170)))
  return f'''<div style="width:100%;align-self:stretch;display:flex;flex-direction:column"><div style="height:60px;background:linear-gradient(135deg,#0d2137,#1F4E79 60%,#2e6fa3);display:flex;align-items:center;padding:0 24px;gap:28px;color:#dbe5f0;font-size:16px">{hsvg(H,W,O,30 if H is not H1 else 34)}<span style="margin-left:16px;color:#fff;font-weight:600">Vendas</span><span>Compras</span><span>Catálogos</span><span style="margin-left:auto;width:220px;height:32px;border-radius:10px;background:#fff;color:#7a8596;display:flex;align-items:center;padding:0 12px;font-size:14px">Buscar peça</span></div><div style="padding:14px 24px 24px">{ln}</div></div>'''
def card(c,sp,h,lab='',cl=''): return f'<div class="c {cl}" style="grid-column:span {sp};height:{h}px">'+(f'<div class=l>{lab}</div>' if lab else '')+c+'</div>'
for n,(nm,ds,S,H,T,_) in CON.items():
  e=1.12 if n==1 else 1
  b=card(ssvg(S,N,O,230),4,440,'Símbolo')+card(hsvg(H,N,O,150*e),8,440,'Logo')
  b+=card(hsvg(H,W,O,80*e),4,210,'Fundo escuro','d')+card(hsvg(H,W,O,80*e),4,210,'Degradê do sistema','az')+card(hsvg(H,'#000','#000',80*e),4,210,'Uma cor')
  b+=card(f'<svg width=150 height=150 viewBox="0 0 96 96">{ic(S)}</svg>',3,270,'Ícone do app')+card(tam(S,T),4,270,'Tamanho real')
  b+=card('<div style="display:grid;gap:18px;justify-items:start;margin-top:26px">'+''.join(hsvg(H,N,O,44*e,p) for p in('Vendas','Compras','Sis'))+'</div>',5,270,'Família')
  b+=card(tela(H),7,430)+card(login(H),5,430,'','az')
  open(f'p{n}.html','w').write(f'<meta charset=utf8><style>{CSS}</style><div class=top><b>{n}. {nm}</b><span>{ds}</span></div><div class=g>{b}</div>')
b=''
for n,(nm,ds,S,H,T,_) in CON.items():
  e=1.12 if n==1 else 1
  b+=f'''<div style="background:#fff;border-radius:14px;overflow:hidden"><div style="padding:24px 28px 0"><b style="font:600 24px F">{n}. {nm}</b><div style="color:#5b6778;margin-top:6px;height:48px">{ds}</div></div>
<div style="height:250px;display:flex;align-items:center;justify-content:center">{ssvg(S,N,O,160)}</div><div style="height:150px;display:flex;align-items:center;justify-content:center;border-top:1px solid #eef1f5">{hsvg(H,N,O,74*e)}</div>
<div class=az style="height:150px;display:flex;align-items:center;justify-content:center">{hsvg(H,W,O,74*e)}</div><div style="height:180px;display:flex;align-items:center;justify-content:center">{tam(S,T)}</div></div>'''
open('comp.html','w').write(f'<meta charset=utf8><style>{CSS}</style><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:20px">{b}</div>')
