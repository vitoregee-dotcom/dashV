#!/bin/bash
# v115.3450 - A pedido do Vitor: o site publica SÓ o que o PF usa. Documentos, prévias, scripts, SQL e cópias
# antigas ficam no repositório, mas não saem mais no github.io nem na Vercel.
# Usado pelos dois: .github/workflows/publicar-site.yml (GitHub Pages) e vercel.json (buildCommand).
# ARQUIVO OU PASTA NOVA NA RAIZ que o site precise abrir: acrescentar na lista abaixo, senão dá "não encontrado".
set -euo pipefail
cd "$(dirname "$0")/.."
SAIDA="${1:-_site}"
SITE=(
  index.html foto.html f.html c.html pastel.html ajuste.html logo-triex.png version.txt GN65674N_404D_22.pdf
  assets-visuais data demo extensao-whatsapp ferramentas-pessoais fotos-componentes-cardan
  fotos-produtos-sem-fundo icons portal
)
[ ! -e "$SAIDA" ] || { echo "ERRO: $SAIDA já existe."; exit 1; }
for x in "${SITE[@]}"; do [ -e "$x" ] || { echo "ERRO: falta $x"; exit 1; }; done
mkdir -p "$SAIDA"
cp -R "${SITE[@]}" "$SAIDA"/
touch "$SAIDA/.nojekyll"
echo "Site montado em $SAIDA: $(find "$SAIDA" -type f | wc -l) arquivos, $(du -sm "$SAIDA" | cut -f1) MB"
