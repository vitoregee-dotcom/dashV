import sys,numpy as np,potrace
from PIL import Image
from scipy import ndimage as N
D='/home/user/dashV/docs/referencias/nome-alt/logo/gemini/'
im=Image.open(D+'original-4.webp').convert('RGB');print(im.size)
R={'2':(625,195,815,285),'4':(580,583,785,684),'6':(565,972,805,1062)}
P={}
for k,b in R.items():
    c=im.crop(b);c=c.resize((c.width*8,c.height*8),Image.LANCZOS)
    a=np.asarray(c).astype(float)
    # laranja: R alto, B baixo
    m=N.gaussian_filter(a[...,0]-a[...,2],5)>75
    l,n=N.label(m);sz=N.sum(m,l,range(1,n+1));
    keep=np.zeros_like(m)
    for i in range(1,n+1):
        ys,xs=np.where(l==i)
        if sz[i-1]>1500 and not(k=='2' and ys.min()==0 and ys.max()<120):keep|=l==i
    ys,xs=np.where(keep);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();print(k,n,x0,x1,y0,y1)
    s=100/(x1-x0);d=''
    f=lambda p:f'{(p.x-x0)*s:.2f} {(p.y-y0)*s:.2f}'
    for cu in potrace.Bitmap(~keep).trace(turdsize=300,alphamax=1.25,opttolerance=1.2):
        d+='M'+f(cu.start_point)
        for g in cu.segments:
            d+=('L'+f(g.c)+'L'+f(g.end_point)) if g.is_corner else 'C'+f(g.c1)+' '+f(g.c2)+' '+f(g.end_point)
        d+='Z'
    P[k]=(d,(y1-y0)*s)
# posição: x, y, escala (largura/100)
pos={'2':(118,140,2.2),'4':(80,140,2.5),'6':(64,140,2.75)}
B='file:///tmp/claude-0/s/158921704652/scratchpad/alt2/node_modules/@fontsource/'
css=f"@font-face{{font-family:Mo;src:url({B}montserrat/files/montserrat-latin-700-normal.woff2);font-weight:700}}"
O='#F07A1A'
def logo(k,ink,w):
    x,y,e=pos[k];h=y+P[k][1]*e
    return f'<svg viewBox="-6 0 350 {h+4:.0f}" width="{w}"><text x="0" y="120" font-family="Mo" font-weight="700" font-size="164" fill="{ink}" textLength="240">Alt</text><path d="M270 21h26v34h34v26h-34v34h-26v-34h-34v-26h34z" fill="{O}"/><path transform="translate({x} {y}) scale({e})" fill="{O}" fill-rule="evenodd" d="{P[k][0]}"/></svg>'
h=''
for k,t in [('6','o corte do t vira risco'),('4','sublinhado'),('2','pincel grosso')]:
    sm=lambda i:''.join(f'<div>{logo(k,i,w)}</div>' for w in(110,70,44))
    h+=f'<div class=c><b>{k}</b> <span>{t}</span><div class=w>{logo(k,"#13263F",280)}</div><div class="w e">{logo(k,"#fff",200)}</div><div class=s>{sm("#13263F")}</div><div class="s e">{sm("#fff")}</div></div>'
    open(D+f'parts-{k}.txt','w').write(P[k][0])
open('p.html','w').write('<!doctype html><meta charset=utf-8><style>'+css+'body{margin:0;padding:28px;width:1080px;background:#eef1f5;font-family:Arial;color:#1c2940}.g{display:grid;grid-template-columns:1fr 1fr 1fr;gap:18px}.c{background:#fff;border-radius:14px;padding:18px}b{font-size:22px}span{color:#7a8596}.w{text-align:center;padding:16px 0;min-height:130px}.s{display:flex;gap:22px;align-items:center;justify-content:center;padding:12px;margin-top:10px;border:1px solid #eef1f5;border-radius:10px}.e{background:#13263F;border-radius:10px;margin-top:10px}</style><div class=g>'+h+'</div>')
