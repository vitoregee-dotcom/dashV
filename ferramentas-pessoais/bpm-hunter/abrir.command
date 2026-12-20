#!/bin/bash
# BPM Hunter — clique duas vezes pra abrir. Na 1ª vez ele instala o que precisa (uns minutos).
cd "$(dirname "$0")"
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
U=https://vitoregee-dotcom.github.io/dashV/ferramentas-pessoais/bpm-hunter
for f in bpm_hunter.py interface.html; do
  curl -fsSL "$U/$f?t=$(date +%s)" -o "$f.novo" 2>/dev/null && mv "$f.novo" "$f" || rm -f "$f.novo"
done
pkill -f "bpm_hunter.py" 2>/dev/null; sleep 1
./.venv/bin/python bpm_hunter.py "$@"
