#!/bin/bash
# BPM Hunter — clique duas vezes pra abrir. Na 1ª vez ele instala o que precisa (uns minutos).
# v1.4: também cria o app "BPM Hunter" (Aplicativos + Mesa + Dock) — dali pra frente é só clicar nele.
cd "$(dirname "$0")"
U=https://raw.githubusercontent.com/vitoregee-dotcom/dashV/main/ferramentas-pessoais/bpm-hunter
# v3.22: com o repositório privado o endereço de cima deixa de responder; aí baixa do site do PF
curl -fsSL -m 6 "$U/abrir.command?t=$(date +%s)" -o /dev/null 2>/dev/null || U=https://vitoregee-dotcom.github.io/dashV/ferramentas-pessoais/bpm-hunter
# Atualiza este próprio arquivo (se mudou, recomeça com o novo)
if [ -z "$BPM_NOVO" ] && curl -fsSL -m 12 "$U/abrir.command?t=$(date +%s)" -o abrir.command.novo 2>/dev/null; then
  if ! cmp -s abrir.command.novo abrir.command; then mv abrir.command.novo abrir.command; chmod +x abrir.command; BPM_NOVO=1 exec bash abrir.command "$@"; fi
  rm -f abrir.command.novo
fi
# v3.1: o Mac não deixa o ícone do Dock abrir coisas da pasta Downloads/Mesa/Documentos ("Operation not permitted").
# Aberto pelo Terminal (que tem permissão), muda o BPM Hunter pra ~/.bpm-hunter/app — dali o ícone funciona.
DEST="$HOME/.bpm-hunter/app"
case "$(pwd)" in
  "$HOME/Downloads"*|"$HOME/Desktop"*|"$HOME/Documents"*)
    echo "📦 Mudando o BPM Hunter pra $DEST (o Mac bloqueia o ícone na pasta Downloads)…"
    mkdir -p "$DEST" && cp -R . "$DEST"/ && cd "$DEST" || { echo "⚠ Não consegui mudar de pasta."; read -p "ENTER pra fechar"; exit 1; }
    [ -x .venv/bin/python ] && ./.venv/bin/python -c "import playwright" 2>/dev/null || rm -f .venv/.ok
    echo "✔ Pronto. A pasta antiga (em Downloads) pode ser apagada depois."
    BPM_NOVO=1 exec bash "$DEST/abrir.command" "$@" ;;
esac
if ! command -v python3 >/dev/null 2>&1; then
  echo "Falta o Python. O Mac vai oferecer instalar as 'ferramentas de linha de comando' — aceite e abra de novo."
  xcode-select --install 2>/dev/null
  read -p "ENTER pra fechar"; exit 1
fi
if [ ! -x .venv/bin/python ] || [ ! -f .venv/.ok ]; then
  echo "🎛  Instalando o BPM Hunter (só na 1ª vez)…"
  python3 -m venv .venv && ./.venv/bin/pip install -q --upgrade pip && ./.venv/bin/pip install -q playwright mutagen \
    && ./.venv/bin/python -m playwright install chromium && touch .venv/.ok \
    || { echo "⚠ Não consegui instalar. Mande um print desta janela pro Claude."; read -p "ENTER pra fechar"; exit 1; }
fi
# Pega a versão mais nova sozinho (se não tiver internet, usa a que já está aqui)
# v3.33: todos ao mesmo tempo e com limite de tempo (internet lenta não segura mais a abertura)
for f in bpm_hunter.py sets.py radar.py interface.html icone.png icone-p.png; do
  ( curl -fsSL -m 12 "$U/$f?t=$(date +%s)" -o "$f.novo" 2>/dev/null && mv "$f.novo" "$f" || rm -f "$f.novo" ) &
done
wait

# App: abre o BPM Hunter sem Terminal (roda escondido e abre o painel). Fica em ~/Aplicativos, na Mesa e no Dock.
D="$(pwd)"; APP="$HOME/Applications/BPM Hunter.app"
[ -d "$HOME/Desktop/BPM Hunter.app" ] && [ ! -L "$HOME/Desktop/BPM Hunter.app" ] && rm -rf "$HOME/Desktop/BPM Hunter.app"
mkdir -p "$APP/Contents/MacOS" "$APP/Contents/Resources" "$HOME/.bpm-hunter"
cat > "$APP/Contents/Info.plist" <<PL
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>CFBundleName</key><string>BPM Hunter</string>
<key>CFBundleIdentifier</key><string>local.bpmhunter</string>
<key>CFBundleExecutable</key><string>bpmhunter</string>
<key>CFBundlePackageType</key><string>APPL</string>
<key>CFBundleIconFile</key><string>icone</string>
<key>LSUIElement</key><true/>
</dict></plist>
PL
cat > "$APP/Contents/MacOS/bpmhunter" <<SH
#!/bin/bash
{ # (o bloco inteiro é lido antes de rodar: este arquivo é refeito enquanto abre)
# Já aberto? só mostra o painel.
if curl -s -m 8 http://127.0.0.1:8765/api/estado >/dev/null 2>&1; then curl -sf -m 5 http://127.0.0.1:8765/api/mostrar >/dev/null 2>&1 || open http://127.0.0.1:8765/; exit 0; fi
cd "$D"
if [ ! -f .venv/.ok ]; then open -a Terminal "$D/abrir.command"; exit 0; fi
# v3.5: roda pelo launchd (fora do app). Antes o app ficava "aberto" pra sempre e,
# depois de fechar a guia, clicar no Dock não fazia nada (o Mac só "ativava" o app).
echo "\$(date '+%d/%m %H:%M') ▶ aberto pelo ícone" >> "\$HOME/.bpm-hunter/log.txt"
PL="\$HOME/Library/LaunchAgents/local.bpmhunter.run.plist"
launchctl bootout gui/\$(id -u)/local.bpmhunter.run 2>/dev/null
# v3.33: logo depois de desligar o Mac às vezes recusa a partida por 1 ou 2 segundos: tenta de novo
OK=0
for i in 1 2 3 4 5; do
  launchctl bootstrap gui/\$(id -u) "\$PL" 2>/dev/null && { OK=1; break; }
  sleep 1
done
if [ \$OK = 1 ]; then
  for i in \$(seq 1 60); do
    sleep 1; curl -s -m 2 http://127.0.0.1:8765/api/estado >/dev/null 2>&1 && exit 0
  done
fi
# Não subiu de jeito nenhum: abre pelo Terminal, que mostra o que aconteceu (antes ficava quieto)
echo "\$(date '+%d/%m %H:%M') ⚠ não subiu pelo ícone — abrindo pelo Terminal" >> "\$HOME/.bpm-hunter/log.txt"
open -a Terminal "$D/abrir.command"
exit 0
}
SH
chmod +x "$APP/Contents/MacOS/bpmhunter"
# v3.5: tarefa do launchd que roda o BPM Hunter (o app só dá a partida e fecha)
mkdir -p "$HOME/Library/LaunchAgents"
cat > "$HOME/Library/LaunchAgents/local.bpmhunter.run.plist" <<LA
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>Label</key><string>local.bpmhunter.run</string>
<key>ProgramArguments</key><array><string>/bin/bash</string><string>$D/abrir.command</string><string>--escondido</string></array>
<key>WorkingDirectory</key><string>$D</string>
<key>RunAtLoad</key><true/>
<key>KeepAlive</key><false/>
<key>AbandonProcessGroup</key><true/>
<key>StandardOutPath</key><string>$HOME/.bpm-hunter/log.txt</string>
<key>StandardErrorPath</key><string>$HOME/.bpm-hunter/log.txt</string>
<key>EnvironmentVariables</key><dict><key>PATH</key><string>/usr/local/bin:/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin</string></dict>
</dict></plist>
LA
# Desenho do ícone (v3.28: equalizador; icone-p.png = versão mais simples pros tamanhos pequenos)
if [ -f icone.png ] && command -v iconutil >/dev/null 2>&1; then
  P=icone.png; [ -f icone-p.png ] && P=icone-p.png
  T="$(mktemp -d)/icone.iconset"; mkdir -p "$T"
  for z in 16 32 128 256 512; do
    A=icone.png; [ $z -le 32 ] && A="$P"
    sips -z $z $z "$A" --out "$T/icon_${z}x${z}.png" >/dev/null 2>&1
    sips -z $((z*2)) $((z*2)) "$A" --out "$T/icon_${z}x${z}@2x.png" >/dev/null 2>&1
  done
  iconutil -c icns "$T" -o "$APP/Contents/Resources/icone.icns" 2>/dev/null && touch "$APP"
  # Desenho mudou? O Dock guarda o antigo: pede pra ele desenhar de novo (1x)
  HI="$(cat icone.png "$P" | shasum | cut -c1-40)"
  if [ "$HI" != "$(cat "$HOME/.bpm-hunter/icone.txt" 2>/dev/null)" ]; then
    /System/Library/Frameworks/CoreServices.framework/Frameworks/LaunchServices.framework/Support/lsregister -f "$APP" >/dev/null 2>&1
    killall Dock 2>/dev/null
    echo "$HI" > "$HOME/.bpm-hunter/icone.txt"
  fi
fi
ln -sfn "$APP" "$HOME/Desktop/BPM Hunter.app"
# Põe no Dock (só uma vez)
if ! defaults read com.apple.dock persistent-apps 2>/dev/null | grep -q "BPM%20Hunter.app"; then
  defaults write com.apple.dock persistent-apps -array-add "<dict><key>tile-data</key><dict><key>file-data</key><dict><key>_CFURLString</key><string>file://${APP// /%20}/</string><key>_CFURLStringType</key><integer>15</integer></dict></dict></dict>"
  killall Dock 2>/dev/null
fi

# v2.6: o Mac não dorme enquanto o BPM Hunter está aberto (pra usar pelo celular fora de casa)
CAF=""; command -v caffeinate >/dev/null 2>&1 && CAF="caffeinate -ims"
ESC=0; [ "$1" = "--escondido" ] && { ESC=1; shift; }
# v3.5: aberto pelo ícone antigo (dentro do app)? passa pro launchd, pro Dock voltar a funcionar
if [ $ESC = 1 ] && [ "$XPC_SERVICE_NAME" != "local.bpmhunter.run" ] && [ -f "$HOME/Library/LaunchAgents/local.bpmhunter.run.plist" ] && [ -z "$BPM_SEM_LD" ]; then
  launchctl bootout gui/$(id -u)/local.bpmhunter.run 2>/dev/null
  launchctl bootstrap gui/$(id -u) "$HOME/Library/LaunchAgents/local.bpmhunter.run.plist" 2>/dev/null && exit 0
fi
pkill -f "bpm_hunter.py" 2>/dev/null; sleep 1
if [ $ESC = 0 ]; then
  # Abriu pelo Terminal: roda escondido também (pode fechar o Terminal) e mostra o painel
  nohup $CAF ./.venv/bin/python bpm_hunter.py "$@" >> "$HOME/.bpm-hunter/log.txt" 2>&1 &
  echo "✔ BPM Hunter aberto. Pode fechar esta janela. Da próxima vez, use o ícone do BPM Hunter no Dock."
  sleep 2; exit 0
fi
exec $CAF ./.venv/bin/python bpm_hunter.py "$@"
