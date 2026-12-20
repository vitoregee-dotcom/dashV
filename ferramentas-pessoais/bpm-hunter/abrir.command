#!/bin/bash
# BPM Hunter — clique duas vezes pra abrir. Na 1ª vez ele instala o que precisa (uns minutos).
# v1.4: também cria o ícone "BPM Hunter" na sua Mesa (Desktop) — dali pra frente é só dois cliques nele.
cd "$(dirname "$0")"
U=https://vitoregee-dotcom.github.io/dashV/ferramentas-pessoais/bpm-hunter
# Atualiza este próprio arquivo (se mudou, recomeça com o novo)
if [ -z "$BPM_NOVO" ] && curl -fsSL "$U/abrir.command?t=$(date +%s)" -o abrir.command.novo 2>/dev/null; then
  if ! cmp -s abrir.command.novo abrir.command; then mv abrir.command.novo abrir.command; chmod +x abrir.command; BPM_NOVO=1 exec bash abrir.command "$@"; fi
  rm -f abrir.command.novo
fi
if ! command -v python3 >/dev/null 2>&1; then
  echo "Falta o Python. O Mac vai oferecer instalar as 'ferramentas de linha de comando' — aceite e abra de novo."
  xcode-select --install 2>/dev/null
  read -p "ENTER pra fechar"; exit 1
fi
if [ ! -x .venv/bin/python ] || [ ! -f .venv/.ok ]; then
  echo "🎛  Instalando o BPM Hunter (só na 1ª vez)…"
  python3 -m venv .venv && ./.venv/bin/pip install -q --upgrade pip && ./.venv/bin/pip install -q playwright \
    && ./.venv/bin/python -m playwright install chromium && touch .venv/.ok \
    || { echo "⚠ Não consegui instalar. Mande um print desta janela pro Claude."; read -p "ENTER pra fechar"; exit 1; }
fi
# Pega a versão mais nova sozinho (se não tiver internet, usa a que já está aqui)
for f in bpm_hunter.py interface.html; do
  curl -fsSL "$U/$f?t=$(date +%s)" -o "$f.novo" 2>/dev/null && mv "$f.novo" "$f" || rm -f "$f.novo"
done

# Ícone na Mesa: um app que abre o BPM Hunter sem Terminal (roda escondido e abre o painel)
D="$(pwd)"; APP="$HOME/Desktop/BPM Hunter.app"
mkdir -p "$APP/Contents/MacOS" "$HOME/.bpm-hunter"
cat > "$APP/Contents/Info.plist" <<PL
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>CFBundleName</key><string>BPM Hunter</string>
<key>CFBundleIdentifier</key><string>local.bpmhunter</string>
<key>CFBundleExecutable</key><string>bpmhunter</string>
<key>CFBundlePackageType</key><string>APPL</string>
<key>LSUIElement</key><true/>
</dict></plist>
PL
cat > "$APP/Contents/MacOS/bpmhunter" <<SH
#!/bin/bash
# Já aberto? só mostra o painel.
if curl -s -m 2 http://127.0.0.1:8765/api/estado >/dev/null 2>&1; then open http://127.0.0.1:8765/; exit 0; fi
cd "$D"
if [ ! -f .venv/.ok ]; then open -a Terminal "$D/abrir.command"; exit 0; fi
nohup bash "$D/abrir.command" --escondido >> "\$HOME/.bpm-hunter/log.txt" 2>&1 &
SH
chmod +x "$APP/Contents/MacOS/bpmhunter"

ESC=0; [ "$1" = "--escondido" ] && { ESC=1; shift; }
pkill -f "bpm_hunter.py" 2>/dev/null; sleep 1
if [ $ESC = 0 ]; then
  # Abriu pelo Terminal: roda escondido também (pode fechar o Terminal) e mostra o painel
  nohup ./.venv/bin/python bpm_hunter.py "$@" >> "$HOME/.bpm-hunter/log.txt" 2>&1 &
  echo "✔ BPM Hunter aberto. Pode fechar esta janela. Da próxima vez, use o ícone 'BPM Hunter' na Mesa."
  sleep 2; exit 0
fi
exec ./.venv/bin/python bpm_hunter.py "$@"
