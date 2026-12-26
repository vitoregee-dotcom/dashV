import uharfbuzz as hb, io
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
N='#13263F';O='#F07A1A';W='#FFFFFF'
_c={}
def fonte(n,w):
  k=(n,w)
  if k not in _c:
    f=TTFont(f'/tmp/claude-0/s/158921704652/scratchpad/logo/fontes/node_modules/@fontsource/{n}/files/{n}-latin-{w}-normal.woff2');f.flavor=None
    b=io.BytesIO();f.save(b);_c[k]=(f,hb.Font(hb.Face(b.getvalue())))
  return _c[k]
import pathops
def texto(s,font,cap,x,base,track=0,kern={}):
  """devolve (path, x0 tinta, x1 tinta)"""
  f,h=fonte(*font);b=hb.Buffer();b.add_str(s);b.guess_segment_properties();hb.shape(h,b,{'kern':True,'liga':False})
  gs=f.getGlyphSet();bp=BoundsPen(gs);gs[f.getBestCmap()[ord('H')]].draw(bp);k=cap/bp.bounds[3]
  px=x;sk=pathops.Path();x0=None;x1=x
  for i,(inf,pos) in enumerate(zip(b.glyph_infos,b.glyph_positions)):
    g=f.getGlyphOrder()[inf.codepoint];bp=BoundsPen(gs);gs[g].draw(bp)
    if x0 is None and bp.bounds: x0=bp.bounds[0]*k; px=x-x0; x0=x   # alinha pela tinta
    gs[g].draw(TransformPen(sk.getPen(glyphSet=gs),(k,0,0,-k,px+pos.x_offset*k,base)))
    if bp.bounds:x1=px+bp.bounds[2]*k
    px+=pos.x_advance*k+track*cap+kern.get(s[i:i+2],0)*cap
  sk.simplify(fix_winding=True,keep_starting_points=False)
  p=SVGPathPen(None,ntos=lambda v:('%.2f'%v).rstrip('0').rstrip('.') if '.' in '%.2f'%v else '%g'%v);sk.draw(p)
  return p.getCommands(),x0,sk.bounds[2]
P=lambda d,c:f'<path fill="{c}" fill-rule="evenodd" d="{d}"/>'
def plus(x,y,l,t): a=t/2;return f'M{x-a:g} {y-l:g}H{x+a:g}V{y-a:g}H{x+l:g}V{y+a:g}H{x+a:g}V{y+l:g}H{x-a:g}V{y+a:g}H{x-l:g}V{y-a:g}H{x-a:g}Z'
# ---- 1 cruzeta: grade 96, eixo 48, braco 28, copo 18, folga 4
def rot(pts,r):
  for _ in range(r): pts=[(96-y,x) for x,y in pts]
  return pts
def cruzeta(m=2,w=28,L=18,g=4,f=8,rc=6,ri=1,hole=5.5):
  a=48-w/2;b=48+w/2;s=m+L+g;e=96-s;F=lambda v:f'{v:g}'
  d=f'M{F(a)} {F(s)}H{F(b)}V{F(a-f)}A{f} {f} 0 0 0 {F(b+f)} {F(a)}H{F(e)}V{F(b)}H{F(b+f)}A{f} {f} 0 0 0 {F(b)} {F(b+f)}V{F(e)}H{F(a)}V{F(b+f)}A{f} {f} 0 0 0 {F(a-f)} {F(b)}H{F(s)}V{F(a)}H{F(a-f)}A{f} {f} 0 0 0 {F(a)} {F(a-f)}Z'
  if hole: d+=f'M{F(48-hole)} 48a{hole} {hole} 0 1 0 {F(2*hole)} 0a{hole} {hole} 0 1 0 {F(-2*hole)} 0Z'
  for r in range(4):
    p=rot([(a,m+L-ri),(a,m+rc),(a+rc,m),(b-rc,m),(b,m+rc),(b,m+L-ri),(b-ri,m+L),(a+ri,m+L)],r);q=[f'{x:g} {y:g}' for x,y in p]
    d+=f'M{q[0]}L{q[1]}A{rc} {rc} 0 0 1 {q[2]}L{q[3]}A{rc} {rc} 0 0 1 {q[4]}L{q[5]}A{ri} {ri} 0 0 1 {q[6]}L{q[7]}A{ri} {ri} 0 0 1 {q[0]}Z'
  return d
C1=cruzeta()
# ---- 2 arco: traco 16, + simetrico de braco 30 centrado em (62,62)
def s2(cn,co): return P('M3 92V32A26 26 0 0 1 29 6H44A26 26 0 0 1 70 32H54A10 10 0 0 0 44 22H29A10 10 0 0 0 19 32V54H32V70H19V92Z',cn)+P(plus(62,62,30,16),co)
# ---- 3a option
def s3(cn,co): return P('M2 22H29.500A9 9 0 0 1 37.700 27.300L56 68H94V84H50.800A9 9 0 0 1 42.600 78.700L24.300 38H2Z',cn)+P(plus(72,30,22,16),co)
# ---- 3b A macico
def s3b(cn,co): return P('M31 4H53L65.500 38H55V54H39V74H27.500L22 92H1Z',cn)+P(plus(68,67,26,16),co)
svg=lambda vb,c,w='':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{w}>{c}</svg>'
# ---- palavras: base y=72, altura da maiuscula 64 => maiuscula 8..72 ; retorna (conteudo,larg)
def hor1(cn,co,pal='Parts',font=('funnel-display',700),k=None):
  cap=64;d,_,x=texto('Alt',font,cap,0,80,-.012);sz=70;gx=x+7
  c=P(d,cn)+f'<g transform="translate({gx-sz*2/96:.2f} {48-sz/2:g}) scale({sz/96:.5f})">{P(C1,co)}</g>'
  d,_,x=texto(pal,font,cap,gx+sz*92/96+9,80,-.012);return c+P(d,cn),x
def horS(sim,simw,cn,co,pal,font,gap=24,cap=56,simh=96,base=None,pl=15,pt=11):
  base=base or 48+cap/2
  c=sim(cn,co);d,_,x=texto('Alt',font,cap,simw+gap,base,-.012);c+=P(d,cn)
  px=x+7+pl;c+=P(plus(px,base-cap/2+1,pl,pt),co)
  d,_,x=texto(pal,font,cap,px+pl+7.500,base,-.012);return c+P(d,cn),x
hor2=lambda cn,co,pal='Parts':horS(s2,92,cn,co,pal,('lexend',600))
hor3=lambda cn,co,pal='Parts':horS(s3,94,cn,co,pal,('instrument-sans',700))
hor3b=lambda cn,co,pal='Parts':horS(s3b,94,cn,co,pal,('schibsted-grotesk',700))
