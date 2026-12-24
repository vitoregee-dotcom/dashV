#!/bin/bash
# v115.3437 - A pedido do Vitor (24/12/2026, "pode fazer o que achar melhor" sobre o limite de 100 deploys/dia do Vercel):
# "Ignored Build Step" do Vercel (vercel.json -> ignoreCommand). Sair 0 = PULA o build; qualquer outra saída = FAZ o build.
# Pula só quando o commit mexe APENAS no BPM Hunter (ferramentas-pessoais/bpm-hunter*), no CLAUDE.md ou no
# docs/pedidos/, e no index.html troca só o número da versão (v115.NNNN). Cada push no main gera 4 deploys
# (dash-v, dash-v-jfuz/testetriex, triex, triexpecas); o BPM Hunter se atualiza pelo raw.githubusercontent, não pelo Vercel.
# Qualquer dúvida ou erro (sem commit anterior, git falhou, commit vazio, arquivo fora da lista) = FAZ o build.
# Compara com o último deploy que deu certo (VERCEL_GIT_PREVIOUS_SHA); sem ele, com o commit anterior.
# Se essa base não estiver no clone raso do Vercel (profundidade 10), faz o build.
set -u
base="${VERCEL_GIT_PREVIOUS_SHA:-HEAD^}"
git cat-file -e "${base}^{commit}" 2>/dev/null || exit 1
mudou=$(git diff --name-only "$base" HEAD 2>/dev/null) || exit 1
[ -n "$mudou" ] || exit 1
while IFS= read -r f; do
  case "$f" in
    ferramentas-pessoais/bpm-hunter/*|ferramentas-pessoais/bpm-hunter.zip|CLAUDE.md|docs/pedidos/*) ;;
    index.html)
      d=$(git diff -U0 "$base" HEAD -- index.html 2>/dev/null) || exit 1
      sobra=$(printf '%s\n' "$d" | grep -E '^[+-]' | grep -vE '^(\+\+\+|---) ' \
              | sed -E 's/^[+-]//; s/v115\.[0-9]+//g' | sort | uniq -u)
      [ -z "$sobra" ] || exit 1
      ;;
    *) exit 1 ;;
  esac
done <<< "$mudou"
echo "Commit só do BPM Hunter (e versão/anotações): build pulado."
exit 0
