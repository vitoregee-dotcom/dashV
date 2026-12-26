import json
from marca import *
def sA(cn,co):
  return P('M61 2H84A10 10 0 0 1 94 12V39L85 33.6V11H55.6Z',cn)+P('M35 94H12A10 10 0 0 1 2 84V57L11 62.4V85H40.4Z',cn)+P(plus(48,48,32,16),co)
def br(r=15,w=11.5,e=1.5,c=61):
  i=r-w; E=96-e
  return f'M{c} {e}H{E-r}A{r} {r} 0 0 1 {E} {e+r}V{96-c}H{E-w}V{e+w+i}A{i} {i} 0 0 0 {E-w-i} {e+w}H{c}Z', f'M{96-c} {E}H{e+r}A{r} {r} 0 0 1 {e} {E-r}V{c}H{e+w}V{E-w-i}A{i} {i} 0 0 0 {e+w+i} {E-w}H{96-c}Z'
def sB(cn,co): a,b=br(); return P(a,cn)+P(b,cn)+P(plus(48,48,30,16),co)
def sC(cn,co):
  g=6.5;t=9;a=48+t+g;b=96-a
  return P(f'M{a+3} 3H79A14 14 0 0 1 93 17V{b-3}A3 3 0 0 1 90 {b}H{a+3}A3 3 0 0 1 {a} {b-3}V6A3 3 0 0 1 {a+3} 3Z',cn)+P(f'M{b-3} 93H17A14 14 0 0 1 3 79V{a+3}A3 3 0 0 1 6 {a}H{b-3}A3 3 0 0 1 {b} {a+3}V90A3 3 0 0 1 {b-3} 93Z',cn)+P(plus(48,48,45,18),co)
S=[('A','Fiel ao Gemini','O desenho dele, só alinhado e em vetor',sA),('B','Mais forte','Cantos mais grossos e retos, que não somem no pequeno',sB),('C','Teclas','Os cantos viram duas teclas cheias e o + ocupa tudo',sC)]
F=('funnel-display',700)
def ico(s,px,bg=N,c=W): return svg('0 0 144 144',f'<rect width="144" height="144" rx="33" fill="{bg}"/><g transform="translate(24 24)">{s(c,O)}</g>',f' width="{px}" height="{px}"')
def H(s,cn,pal='Parts',h=60): c,x=horS(s,96,cn,O,pal,F,gap=22); return svg(f'0 -2 {x+1:.1f} 100',c,f' height="{h}"')
h='''<style>@font-face{font-family:f;src:url(fontes/node_modules/@fontsource/lexend/files/lexend-latin-400-normal.woff2)}@font-face{font-family:f;font-weight:600;src:url(fontes/node_modules/@fontsource/lexend/files/lexend-latin-600-normal.woff2)}*{box-sizing:border-box}body{margin:0;width:1600px;background:#edf1f6;font:16px f;color:#13263F;padding:48px;display:flex;gap:24px}.c{flex:1;background:#fff;border-radius:14px;overflow:hidden}.t{padding:28px 28px 0;height:120px}.t b{font-size:23px;font-weight:600}.t div{color:#5b6b80;margin-top:6px;font-size:15px;line-height:1.35}.x{display:flex;align-items:center;justify-content:center}.r{gap:34px;height:150px;align-items:flex-end;padding-bottom:36px}.fm{flex-direction:column;gap:20px;align-items:flex-start;padding:30px 0 36px 110px;border-top:1px solid #e6ebf1}</style>'''
for k,n,d,s in S:
  h+=f'<div class=c><div class=t><b>{k}. {n}</b><div>{d}</div></div><div class=x style="height:280px">{svg("0 0 96 96",s(N,O)," width=180")}</div><div class=x style="height:130px;border-top:1px solid #e6ebf1">{H(s,N)}</div><div class=x style="height:130px;background:linear-gradient(135deg,#0d2137,#1F4E79 60%,#2e6fa3)">{H(s,W)}</div><div class="x r">{ico(s,88)}{ico(s,48)}{ico(s,32)}{ico(s,16)}</div><div class="x fm">{H(s,N,"Vendas",38)}{H(s,N,"Compras",38)}{H(s,N,"Sis",38)}</div></div>'
open('gem.html','w').write('<!doctype html><meta charset=utf8><body>'+h)
