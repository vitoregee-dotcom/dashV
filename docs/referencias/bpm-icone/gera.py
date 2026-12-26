import subprocess
G='<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="170" y1="200" x2="854" y2="824"><stop offset=".12" stop-color="#FF3B84"/><stop offset=".88" stop-color="#7C55FF"/></linearGradient>'
def ic(bars,w,ring=48,r=290,tick=48):
    c=512;s=f'<circle cx="512" cy="512" r="{r}" fill="none" stroke="url(#g)" stroke-width="{ring}"/>'
    a,b=c-r-62,c-r+72
    L=[(c,a,c,b),(c,1024-a,c,1024-b),(a,c,b,c),(1024-a,c,1024-b,c)]
    for x1,y1,x2,y2 in L: s+=f'<path d="M{x1} {y1}L{x2} {y2}" stroke="url(#g)" stroke-width="{tick}" stroke-linecap="round"/>'
    for x,h in bars: s+=f'<path d="M{x} {c-h}V{c+h}" stroke="url(#g)" stroke-width="{w}" stroke-linecap="round"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><defs>{G}</defs><rect x="60" y="60" width="904" height="904" rx="204" fill="#0D1014"/><g transform="translate(512 512) scale(.98) translate(-512 -512)">{s}</g></svg>'
A=ic([(384,34),(448,80),(512,128),(576,80),(640,34)],36)
B=ic([(424,44),(512,122),(600,44)],56,ring=58,tick=58)
open('icone-A.svg','w').write(A);open('icone-B.svg','w').write(B)
def im(f,s):return f'<img src="{f}" style="width:{s}px;height:{s}px">'
rows=''
for n,f,t in [('Original','original.webp','a que você mandou'),('A','icone-A.svg','5 barras, sem o halter'),('B','icone-B.svg','3 barras, traço mais grosso')]:
    rows+=f'<div class=c><h2>{n}</h2><p>{t}</p>{im(f,300)}<div class=d>{im(f,64)}{im(f,32)}{im(f,16)}</div></div>'
open('p.html','w').write('<!doctype html><meta charset=utf-8><style>body{margin:0;padding:30px;font-family:Arial;background:#eef1f5;color:#1c2940;width:1060px}.r{display:flex;gap:20px}.c{background:#fff;border-radius:14px;padding:20px;flex:1;text-align:center}h2{margin:0}p{margin:4px 0 14px;color:#7a8596}.d{display:flex;gap:18px;align-items:center;justify-content:center;background:#c9d3df;border-radius:14px;padding:12px;margin-top:16px}</style><div class=r>'+rows+'</div>')
