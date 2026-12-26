import os
B='file://'+os.getcwd()+'/node_modules/@fontsource/'
def ff(n,p,w):return f"@font-face{{font-family:{n};src:url({B}{p});font-weight:{w}}}"
css=ff('Mo','montserrat/files/montserrat-latin-700-normal.woff2',700)+ff('Mo','montserrat/files/montserrat-latin-800-normal.woff2',800)+ff('Pm','permanent-marker/files/permanent-marker-latin-400-normal.woff2',400)+ff('Ks','kaushan-script/files/kaushan-script-latin-400-normal.woff2',400)+ff('Md','mr-dafoe/files/mr-dafoe-latin-400-normal.woff2',400)
def T(x,y,s,t,f,w,fill,L=None,rot=0):
    l=f' textLength="{L}" lengthAdjust="spacing"' if L else ''
    r=f' transform="rotate({rot} {x} {y})"' if rot else ''
    return f'<text x="{x}" y="{y}" font-family="{f}" font-weight="{w}" font-size="{s}" fill="{fill}"{l}{r}>{t}</text>'
def logo(k,ink):
    O='#F07A1A'
    s=T(0,120,164,'Alt','Mo',700,ink,240)+f'<path d="M270 21h26v34h34v26h-34v34h-26v-34h-34v-26h34z" fill="{O}"/>'
    if k==1:s+=T(-4,190,66,'PARTS','Mo',700,O,336)
    if k==2:s+=T(-7,209,97,'PARTS','Mo',800,O,339)
    if k==3:s+=T(52,206,78,'PARTS','Pm',400,O,None,-4)
    if k==4:s+=T(92,222,108,'Parts','Ks',400,O,None,-6)
    return f'<svg viewBox="-14 -12 374 252" width="374">{s}</svg>'
h=''
for k,n,t in [(1,'1','letra de forma, espaçada'),(2,'2','letra de forma, cheia na largura'),(3,'3','letra de forma escrita à mão'),(4,'4','letra de mão, tipo assinatura')]:
    h+=f'<div class=c><b>{n}</b> <span>{t}</span><div class=w>{logo(k,"#13263F")}</div><div class="w e">{logo(k,"#fff")}</div></div>'
open('p.html','w').write('<!doctype html><meta charset=utf-8><style>'+css+'body{margin:0;padding:28px;width:1000px;background:#eef1f5;font-family:Arial;color:#1c2940}.g{display:grid;grid-template-columns:1fr 1fr;gap:20px}.c{background:#fff;border-radius:14px;padding:18px}b{font-size:22px}span{color:#7a8596}.w{text-align:center;padding:14px 0 6px}.e{background:#13263F;border-radius:10px;margin-top:10px}.e svg{width:210px}svg{overflow:visible}</style><div class=g>'+h+'</div>')
