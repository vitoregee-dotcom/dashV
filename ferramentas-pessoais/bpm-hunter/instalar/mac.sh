#!/bin/bash
# BPM Hunter — instalação com um comando só (página instalar/). Roda no Terminal do Mac.
bpm_instala() {
  echo; echo "  🎛  BPM HUNTER — instalando"; echo
  if [ "$(uname)" != "Darwin" ]; then echo "O BPM Hunter roda só no Mac. Abra este link num Mac."; return 1; fi
  local U=https://raw.githubusercontent.com/vitoregee-dotcom/dashV/main/ferramentas-pessoais/bpm-hunter
  curl -fsSL -m 15 "$U/abrir.command" -o /dev/null 2>/dev/null || U=https://vitoregee-dotcom.github.io/dashV/ferramentas-pessoais/bpm-hunter

  # 1) ferramentas da Apple (trazem o Python). O python3 "de fábrica" só funciona depois delas.
  if ! xcode-select -p >/dev/null 2>&1; then
    echo "1/3  O Mac vai abrir uma janelinha da Apple: clique em INSTALAR e aceite."
    echo "     (são as ferramentas gratuitas da Apple; leva uns 5 a 15 minutos)"
    xcode-select --install >/dev/null 2>&1
    echo -n "     Esperando terminar — pode deixar esta janela aberta "
    local n=0
    until xcode-select -p >/dev/null 2>&1; do
      sleep 5; echo -n "."; n=$((n+1))
      if [ $n -ge 720 ]; then echo; echo "Demorou demais. Termine a instalação da Apple e cole o comando de novo."; return 1; fi
    done
    echo " ✔"
  else
    echo "1/3  Ferramentas da Apple ✔"
  fi
  if ! python3 -c "import venv" >/dev/null 2>&1; then
    echo "⚠ O Python do Mac não respondeu. Reinicie o Mac e cole o comando de novo."; return 1
  fi

  # 2) os arquivos do BPM Hunter
  echo "2/3  Baixando o BPM Hunter…"
  local D="$HOME/.bpm-hunter/app" f
  mkdir -p "$D" && cd "$D" || { echo "⚠ Não consegui criar a pasta."; return 1; }
  for f in abrir.command bpm_hunter.py sets.py radar.py interface.html icone.png icone-p.png; do
    if curl -fsSL "$U/$f?t=$(date +%s)" -o "$f.novo"; then mv "$f.novo" "$f"
    else rm -f "$f.novo"; echo "⚠ Não consegui baixar ($f). Confira a internet e cole o comando de novo."; return 1; fi
  done
  chmod +x abrir.command

  # 3) instala o resto, põe no Dock e abre
  echo "3/3  Preparando (uns 3 a 5 minutos)…"
  if BPM_NOVO=1 bash abrir.command </dev/null; then
    echo; echo "  ✔ PRONTO! O BPM Hunter abriu no navegador e o ícone está no Dock."
    echo "  Pode fechar esta janela. Se o Mac perguntar sobre conexões, clique em PERMITIR (é o que liga o celular)."; echo
  else
    echo; echo "⚠ Parou no meio. Cole o comando de novo; se repetir, mande uma foto desta janela pra quem te passou o link."; return 1
  fi
}
bpm_instala
