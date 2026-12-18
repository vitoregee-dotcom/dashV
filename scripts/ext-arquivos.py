# v115.3397 - lista dos arquivos da extensão pro "⬆ Atualizar agora" (a extensão baixa cada um por cima). Rodar antes de publicar a extensão.
import json, os
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'extensao-whatsapp')
fora = {'simulador.html', 'arquivos.json', 'partsflow-whatsapp.zip'}
L = []
for r, ds, fs in os.walk(base):
    for f in fs:
        rel = os.path.relpath(os.path.join(r, f), base).replace(os.sep, '/')
        if rel in fora or f.endswith('.zip') or f.startswith('sim_'): continue
        L.append(rel)
L.sort()
ver = json.load(open(os.path.join(base, 'manifest.json')))['version']
json.dump({'versao': ver, 'arquivos': L}, open(os.path.join(base, 'arquivos.json'), 'w'), ensure_ascii=False, indent=1)
print(ver, len(L), 'arquivos')
