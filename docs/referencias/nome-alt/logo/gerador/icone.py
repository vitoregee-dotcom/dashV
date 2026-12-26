import base64
A='M37 18.5H54.6L61.9 40.4H52.7V52.4H40.7L31.4 82H15.4Z'
P='M56.2 43.9h14.4v11.9h11.9v14.4H70.6V82H56.2V70.2H44.2V55.8h12z'
ic=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="22" fill="#13263F"/><g transform="translate(1.1 -.2)"><path d="{A}" fill="#fff"/><path d="{P}" fill="#F07A1A"/></g></svg>'
D='/home/user/dashV/docs/referencias/nome-alt/logo/'
open(D+'icone-a-mais.svg','w').write(ic)
f=base64.b64encode(open('node_modules/@fontsource/montserrat/files/montserrat-latin-700-normal.woff2','rb').read()).decode()
p=open(D+'gemini/parts-6.txt').read()
import json
alt='<text x="0" y="120" font-family="Mo" font-weight="700" font-size="164" fill="INK" textLength="240">Alt</text><path d="M270 21h26v34h34v26h-34v34h-26v-34h-34v-26h34z" fill="#F07A1A"/>'
json.dump({'ic':ic,'font':f,'logo':f'<svg viewBox="-4 0 346 236" width="210">{alt.replace("INK","#13263F")}<path transform="translate(64 140) scale(2.75)" fill="#F07A1A" d="{p}"/></svg>'},open('d.json','w'))
