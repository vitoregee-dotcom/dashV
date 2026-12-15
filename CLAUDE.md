# PartsFlow (dashV) — notas para o Claude

- **Idioma**: responder sempre em português. Usuário: Vitor (dono do sistema).
- **App**: tudo em `index.html` (arquivo único, ~94 mil linhas — ver "📊 Tamanho do projeto"). Publicado na Vercel a partir da `main`.

## 📊 Tamanho do projeto (atualizado toda segunda pela tarefa agendada "Resumo semanal do projeto")
- Pedido do Vitor (28/10/2026): "deixa lá esse registro e coloca pra atualizar uma vez na semana, dando um resumo".
  Como medir: `git fetch --unshallow` (o clone vem raso), `git log origin/main` (1º commit, nº de commits, dias com commit, por mês),
  `wc -l index.html`, e `git ls-files | grep -E '\.(html|js|py|sql|ts)$' | xargs wc -l` pro código todo. Acrescentar uma linha no histórico (não apagar as antigas).
- Começo: **27/05/2026** (1º commit).
- Histórico semanal:
  | Data | index.html (linhas) | Código todo (linhas) | Arquivos | Commits | Dias trabalhados | Versão | Resumo da semana |
  |---|---|---|---|---|---|---|---|
  | 28/10/2026 | 93.761 | ~195 mil | 2.887 | 3.252 | 127 | v115.2437 | 78 commits (v115.2361→2437): busca sem acento, robô laranja, mapa do sistema + tour, cargos, catálogos (ZF, Dana, observações, lista, zoom), nomes padrão, cliques, Máquinas mais organizada, notícias de volta |

## Fluxo de trabalho combinado
- **📋 REGISTRAR CADA PEDIDO** (Vitor, 01/12/2026: "o tanto de coisa que peço no dia, quero ter isso como parâmetro, registrado"): todo pedido (novo, correção ou prévia) vira uma linha em
  `docs/pedidos/AAAA-MM.md` (data · pedido · tipo · versão) no mesmo commit. O gráfico 📅 Pedidos por dia do 📈 O tamanho do PF conta as versões por dia (`porDia` do `scripts/pf-numeros.py`).
- Trabalhar na branch da sessão, abrir PR e **fazer o merge (squash) na `main` sem perguntar** — o Vitor autorizou.
- **Toda mudança sobe a versão** (`v115.NNNN`, aparece em 2 lugares no `index.html`: selo do login e do logo)
  e **sempre informar "a versão mudou de X para Y"**.
- Comentários no código seguem o padrão `// v115.NNNN - A pedido do Vitor: ...` explicando o porquê.
- Quando ele pedir "como ficaria?", mostrar captura/prévia antes de publicar.
- **Coisa nova** (funcionalidade/tela nova): primeiro SUGERIR opções (com prévia quando der) e ele decide; só publicar depois do ok.
  **Correção** de bug pode fazer e publicar direto.

- **Botão de print/arquivo = SEMPRE o padrão** (pedido do Vitor, 02/10/2026): `pfBtnColarPrintHtml(h,onclick)` (📋 Colar print,
  `.pfBtn pfBtnEscuro`) + `pfBtnCarregarArquivoHtml(h,inputId,accept,onchange)` (⬆ Carregar arquivo, `pfBtnVermelho`), lado a lado,
  com o Ctrl+V continuando a funcionar. Nada de "clique aqui e cole" em texto/link.

- **🎨 REGRA Nº 1 — TUDO NO PADRÃO VISUAL, SEMPRE, SEM ELE PEDIR** (Vitor, 01/12/2026: "anotou aí pra padronizar tudo quando eu pedir algo?" + "tem que ser
  profissional" + "não quero passar vergonha quando tiver que apresentar o sistema"). Toda coisa nova OU mexida — no PF e na extensão — sai no padrão do card do
  Alt+B da extensão (`pfUiCss()`: `.pfUiCard` branco, cantos 14, sombra leve · `.pfUiHd` faixa escura · `.pfUiRow` linha cinza clara · VERDE = positivo/confirmado ·
  LARANJA = conferir · VERMELHO = problema · campos cinza clarinho, selecionado verde · no máximo 2 botões presos embaixo, o resto no clique/menu).
  **Botões, campos e pílulas da MESMA linha: mesma altura (32 px) e mesmos cantos (border-radius 10; só o de dentro de um seletor segmentado usa 7).** Nada de 28/30/14/15 misturados (Vitor, 11/12/2026: "vc faz os raios diferentes"). Nada de botão
  gigante colorido, emoji solto no lugar de ícone, texto saindo do card, cores misturadas, alturas diferentes na mesma linha, tela que só funciona larga.
  ANTES de publicar: tirar captura (Playwright) e conferir alinhamento, tamanho e se está igual às telas vizinhas — se ficou "amador", arrumar antes de mandar.
  **Checklist do padrão (Vitor, 14/12/2026: "precisamos seguir um mesmo padrão em tudo no sistema. não dá pra cada tela ser de um jeito e cores")** — vale pro PF E pra extensão:
  1) SEM roxo e sem cor solta: faixa de cima escura `#1c2940` (texto branco), fundo branco, linhas/cartões cinza `#f6f8fa`, borda `#dde3ea`/`#eef1f5`, texto `#1c2940`, apagado `#7a8596`;
  verde `#1e8a4c` (fundo `#e6f4ec`) = escolhido/positivo/ação principal, laranja `#a65f08` (fundo `#fdf1e2`) = conferir/sem saldo, vermelho `#d93b3b` = problema; link `#1F5FA8`.
  2) LETRA: só a 1ª maiúscula em título, rótulo, filtro e botão ("Eixo traseiro", "Selecionar tudo") — TUDO MAIÚSCULO só em código, marca/máquina (CASE W20E) e descrição que vem do cadastro;
  nome de grupo/componente que vem em maiúscula do banco passa por `pfSerieNomeBonito` na tela. Rótulo de seção pequeno (11 px, cinza) pode ser maiúsculo.
  3) Filtros com muitas opções = lista na COLUNA DA ESQUERDA ou select, nunca dezenas de etiquetas coloridas; contagem do lado em cinza; escolhido = fundo verde clarinho.
  4) Caixinha de marcar = checkbox nativo com `accent-color:#1e8a4c` (check de verdade), nunca quadrado pintado.
  5) Modelo pronto pra copiar: busca Série/modelo da cotação (`pfSerieCssGarantir`, classes `.pfSr*`) e o card do Alt+B da extensão (`#pfwa-ab .ab-mq/.ab-cr`).
  **Telas ainda fora do padrão (varredura de 14/12, uma por vez com prévia):** Condição de pgto, Transferência, Ajuste de saldo, Card de promoção, Tempo das cotações, Mapa de frete, Guia Perkins, Códigos Spicer, regras do Ofereça também, Minhas chaves, Dados de demonstração, Preço do concorrente, link de garantia, Central de atalhos, Treinamento, Arrumar descrições; extensão: Configurações/Ajuda do painel, Mandar pro mapa, Copiar pro JBoss, listas do Alt+B, Ler a plaqueta, Foto pra ficha. PDF/impresso pro cliente fica como está (o roxo saiu na v115.3292 — fica só como cor de categoria: gráficos, Órbita, grupos, Kanban, óleos).
  Mexeu numa tela antiga que está fora do padrão = aproveitar e trazer pro padrão (avisando o que mudou).
- **🙈 NUNCA mandar o NOSSO CÓDIGO pro cliente** (Vitor, 10/12/2026: "esse código aqui a gente prefere nunca mandar, quando for algo pra envio pro cliente. Seja ficha técnica ou qualquer outra coisa que seja criado depois"):
  tudo que sai pro cliente (WhatsApp, link, PDF, foto, nome de arquivo, texto copiado) vai SEM o código interno da peça (ex.: RR60131) — fica só modelo/marca/descrição. Vale pra coisa nova também.
- **⭐ PRINCÍPIO "MAIS USADOS PRIMEIRO"** (Vitor, 02/12/2026: "e se a primeira aba fosse os mais utilizados e fosse mudando de acordo com o uso. Guarde esse princípio"): todo menu/lista de
  ações com muitas opções (PF e extensão) abre numa aba/bloco "⭐ Mais usados" que se ordena sozinho pelos cliques DAQUELE usuário (últimos 30 dias); as outras abas/grupos ficam FIXAS
  (a função sempre no mesmo lugar). Sem uso ainda = lista padrão. Contador de uso por usuário (não compartilhado). 1º lugar: menu do botão direito do WhatsApp (abas, prévia aprovada).
- **✅ PADRÃO DO SISTEMA — conferir ANTES de criar qualquer tela/janela/botão** (pedido do Vitor, 07/10/2026: "tudo que for
  criado ser padrão com o sistema"). Copiar de uma janela que já existe (ex.: `ccNovoItem`, `pfFreteModalRender`) e conferir:
  - **Fechar**: ✕ = `pfXGlossyHtml(22..24)` (quadrado vermelho) num `<button>` sem fundo — nunca "✕"/"×" em texto.
  - **Esc fecha** a janela (só a de cima; se tiver outra embaixo, ela fica) — listener `keydown` em captura com
    `stopImmediatePropagation`, removido ao fechar. Formulário com coisa digitada: confirmar antes de perder.
  - **Fundo** fecha só se o clique COMEÇOU no fundo (`onmousedown` guarda, `onclick` confere) — arrastar seleção não fecha.
  - **Cabeçalho escuro** (`pfCorpHead`/`pfCorpTitulo`/`pfCorpSub` ou `var(--pf-painel-bg,#1c2940)` + texto branco), rodapé com os
    botões preso embaixo e só o meio rolando; altura máxima termina ACIMA do dock (`pfAiDockClearance`).
  - **Botões** = `.pfBtn` + `pfBtnVerde` (confirmar/gravar), `pfBtnClaro` (cancelar/fechar), `pfBtnAzul`, `pfBtnVermelho`, `pfBtnEscuro`.
  - **Print/arquivo** = `pfBtnColarPrintHtml` + `pfBtnCarregarArquivoHtml` lado a lado + Ctrl+V (ver abaixo).
  - **WhatsApp** = `pfWhatsAbrir`. **Cor fixa** em texto dentro de cartão de fundo fixo (o painel escuro herda branco).
  - **z-index**: janela aberta por cima de outra precisa ser MAIOR que a de baixo (card do Alt+B = 99999).
  - Telas com menu de cards: "← Voltar" (`pfVoltarHomeBtnHtml`) e Esc voltando. Janelas já ficam arrastáveis sozinhas (v115.2221).
  - Etiqueta/dado novo de uma peça: mostrar também no card do Alt+B (`pfItemCardAbrir`) quando fizer sentido.
  - **Tudo que avisa/notifica vai pra BARRA DE NOTIFICAÇÕES** (pedido do Vitor, 07/10/2026: "é pra isso que ela serve"): log
    compartilhado só-acrescenta (`pfXxxEventos` com id/data, entra no sync e nos logKeys) + chave em `PF_AVISOS_LOG_KEYS`,
    `PF_AVISOS_CONFIG_DEFAULT`, labels, `iconePorEtapa`, `pfIconeComBadge` no rail e painel em `pfAvisosAbrirPainel` (modelo: `rma`, `catalogo`).
- **📚 TODA FUNCIONALIDADE NOVA ENTRA NO "O QUE O SISTEMA FAZ"** (pedido do Vitor, 16/10/2026: "tudo que for criado novo vc vai colocando lá,
  pois tem tanta coisa que eu nem sei que tem"): Ferramentas → 📚 O que o sistema faz (`ferrFuncoes`, v115.2329). Ao criar coisa nova,
  acrescentar uma linha em `PF_FUNCOES` {a: área de `PF_FUNC_AREAS`, i, n: nome, o: o que é, p: pra que serve, w: onde fica/atalho,
  v: número da versão, ir: 'tela:x'|'vendas:aba'|'cad:grupo'|'at:Título do card'|'ferr:Título do card'|'js:código', d:1 = só o Vitor}.
  Melhoria grande numa existente: atualizar o texto e o `v` (entra em 🆕 Novidades). Linguagem de usuário, sem bastidores.
  v115.2330: **resumida × detalhada** — todos veem o/p/w; o Vitor (e quem ele liberar em `pfFuncLiberados` {emails,ts}, compartilhada) vê
  também `x` "🔧 Por dentro" (pode ter bastidores) e 💡 Ideias pro futuro (`PF_FUNC_IDEIAS`: ideia/pendência combinada → linha lá; feita →
  sai de lá e vai pro PF_FUNCOES). Detalhes e ranking em `PF_FUNC_DET[nome]` {r: posição no 🏆 Diferenciais, rr: por que é difícil outro
  sistema ter, x}. 📋 Copiar em cada card e "Copiar esta lista" (`pfFuncTexto`, no modo da tela). Coisa nova que é diferencial → dar um r.
- **🎯 Objetivo do Vitor (16/10/2026): "esse sistema precisa ser o MELHOR sistema de autopeças que existe."** Pensar sempre no que deixa
  o vendedor/comprador mais rápido e no que outro sistema não tem; sugerir ideias novas (e guardar no `PF_FUNC_IDEIAS`).
- **🖥️ Modo monitor do trabalho** (v115.2177, refeito): botão 🖥️ na barra (`pfBtnMonitor`) / **Option+T (Alt+T)** (v115.2178; Alt+M = Mapa de Compras) → `pfMonitorToggle` vai pra
  `?pfmonitor=1`; um `<script>` no COMEÇO do `<head>` troca a página por uma moldura com o app num `<iframe>` 1920×1080 de verdade
  (`?pfmonframe=1`, `window._pfEmMonitor`) encolhido com `transform: scale` (media queries e vw/vh certos — o zoom no `<html>` da
  v115.2176 deixava o layout de "tela pequena" no Mac). O app só roda dentro do iframe; "✕ Sair" no topo / Option+T voltam pra URL normal.

## Testar antes de publicar
- **Comandos sem pedir permissão** (Vitor, 05/11/2026: "pq toda hora fica me perguntando isso?"): NUNCA montar script com heredoc (`cat > x <<EOF` / `python3 - <<EOF`)
  quando o texto tem chaves `{}` com aspas — o app trava e pede permissão. Escrever o script com a ferramenta Write no scratchpad e rodar só `node arquivo.js` / `python3 arquivo.py`.
- Sintaxe: extrair os `<script>` inline e rodar `new Function(bloco)` em cada um.
- Navegador: Playwright (Chromium em /opt/pw-browsers) com `python3 -m http.server`;
  abortar requisições externas (`page.route(/^https?:\/\/(?!localhost)/, r=>r.abort())`),
  senão o carregamento trava nos CDNs bloqueados. `sbUser` é `let` global (atribuir direto, não via window).

## 🗂️ Cards agrupados (v115.2848)
- Vitor: "estamos criando muitos cards. precisamos reduzir alguns" → "faça". `PF_CARD_GRUPOS` {ferramentas, vendas}: [ícone, nome, sub, cor, [títulos dos cards]] →
  `pfCardGruposAplicar(grid,area)` (fim do `ferrRender` e do `vendasMenuRender`) esconde os cards do grupo (continuam no DOM: atalhos, alfinete, Alt+S e `ferr:` do PF_FUNCOES
  seguem) e põe 1 card de grupo no lugar → `pfCardGrupoAbrir` (janela `pfCgJan`) → `pfCardGrupoIr` clica no card original. Grupo com só 1 visível (permissão) não junta.
  Ferramentas: 🧾 Fiscal, 📦 Estoque, 💬 WhatsApp (+ Disparo, que saiu de Vendas), ⌨️ Atalhos, 🎨 Imagens e promoção, 📚 Ajuda e treinamento, ⚙️ Administração.
  Vendas: 📈 Acompanhamento (Quadro de vendas, Vendas perdidas, Ofertas e retorno). **Card novo do mesmo assunto → pôr o título no grupo certo do PF_CARD_GRUPOS.**
  Data Sheets saíram de Ferramentas (v115.2847) → botão "📄 Data Sheets (N)" no cabeçalho do 📖 Guia Perkins (v115.2849, "vão ter mais… não deixar de cara no guia") → `pfDsListaAbrir` com busca (`window._pfDsQ`). O bloco `pfDsPerkinsHtml` ficou sem uso.
- **v115.2850 grupos editáveis "como no iOS" + botão direito no card** (Vitor: "arrasta os cards para fora ou para dentro de um grupo… botão direito no card: mudar ícone, fixar na barra,
  esconder para outros"): config compartilhada **`pfCardGruposCfg_v1`** {areas:{area:[[ic,nome,sub,cor,[títulos]]]}, fora:{area:[títulos tirados]}, ts} (3 listas da sync + rótulo); sem config da área =
  `PF_CARD_GRUPOS` (`pfCgGrupos`; card novo do PF_CARD_GRUPOS entra no grupo de mesmo nome se não está no `fora`). `pfCardGruposAplicar` desfaz e refaz (pode chamar de novo) e agora roda também em
  Compras e Área Técnica (título pelo `_pfAjudaMeta` quando o card não tem data-title). `pfArrastavelAplicar` virou DELEGADO (listeners 1x no grid, `_pfArrOk`) e Vendas ganhou o arrastar.
  Só o dono/admin (`pfCgPode` = pfIconIsAdmin): soltar no MEIO de card de grupo = entra (`pfCgPor`); no meio de outro card = grupo novo (`pfCgEditarGrupo(area,null,[a,b])`); na borda = ordem.
  Janela do grupo: arrastar pra fora/faixa = sai (`pfCgTirar`), soltar em outro = ordem; ✏️ nome/ícone/cor, 🗑 desfazer (`pfCgDesfazer`). Grupo com < 2 some sozinho. Card de grupo mostra mini-ícones.
  **Botão direito** (listener em captura no window, antes do seletor de ícone antigo e do emoji): card = `pfCardMenuDoCard` (📌 fixar/tirar da barra — todos; 🖼️ mudar ícone, 🎨 trocar emoji — admin;
  🙈 esconder / 🚧 em construção — só vitoregee; 📂 pôr num grupo › / ↩ tirar do grupo — admin; ❓ para que serve), card de grupo = `pfCardMenuDoGrupo`. Menu = `pfCardMenuMostrar(x,y,itens,título)`.
  Shift + botão direito = menu normal. iPad: segurar o dedo abre o mesmo menu (contextmenu sintético).
  v115.2851 ("não tá legal o card com o ícone mais os ícones de dentro" + "o Me Avise sumiu" — tinha caído sem querer no 📦 Estoque): card de grupo só com o ícone dele (sem mini-ícones);
  juntar só depois de SEGURAR 0,6 s no meio do card (`container._pfMeioDesde`, contorno tracejado enquanto espera, cheio quando vai juntar); soltar rápido = só muda a ordem.

## Peças do sistema mexidas recentemente (set/2026)
- Tema: `pfTemaCalcularVariaveis` — cores principais, "Painel escuro" (`--pf-painel-*`), Partes do sistema,
  Cores fixas (`--pf-fx-*`, com a cor original de fallback; e-mail/impressão/PDF ficam fora de propósito) e paletas.
- Tamanho da letra: `pfFonteAplicar(nivel)` (tema `fonteNivel`, 0–8, padrão 3) gera o `<style id="pfFonteEscala">`
  que sobe os `font-size` inline pequenos (9–14px) dentro de `#pfMain` e dos modais; níveis altos somam `zoom` nas views.
- Ferramentas: `pfFerrAplicarPadrao` deixa o cabeçalho escuro em qualquer ferramenta (layout "B");
  botão padrão 3D = classe `.pfBtn` (+ `pfBtnVermelho/Escuro/Verde/Azul/Claro`).
- v115.2845 LENTIDÃO ("veja pq o pf esta com lentidao"): o pull COMPLETO (1º da sessão e a cada 15 min) baixava tudo de novo (34 MB só nas linhas do
  vitoregee). Agora pergunta antes só `chave,updated_at` (próprias, compartilhadas e logs) e baixa os dados só do que mudou ou do que não existe/está vazio
  no navegador (`pfSyncTemLocal`). Versões em `pf_sync_ver_v1` (`pfSyncVerLer`/`pfSyncVerGravar`: 'u:'/'s:'/'l:' + chave; log = assinatura user@updated_at);
  `pfSyncBuscarChaves` busca em lotes de 40. Modo demonstração = baixa tudo como antes. No banco (Supabase, 22/11): índice `user_sync (chave, updated_at desc)`
  e políticas RLS com `(select auth.uid())`/`(select pf_eh_*())`. Ainda pesado: blobs grandes regravados inteiros a cada mudança (cad_produtos_v1 ~6 MB).
- v115.2852 LENTIDÃO (travadas de 6 s a cada 60 s, chegando a 64 s): `pfMpAutoFechar`/`pfMpExt` (coluna 📦 da extensão, a cada 60 s) chamavam `pfCrmChaveDe` por pedido (~1.300) e cada um rodava o `pcMontarDados` inteiro. Agora `pcMontarDados` guarda o resultado (`_pcMemo`) até `window._pfDadosRev` mudar (incrementado em setItem/pfRawSetItem/pfSafeSetItem) ou 5 s, devolve cópia da lista; `pfCrmChaveDe` usa o índice `pcMontarDadosIdx`. O original é `pcMontarDadosReal`.
  Junto: ícone do grupo de cards = banco de ícones (`pfCgIcEscolher`, `pfCgIcHtml` mostra img ou emoji antigo).
- v115.2854 **lista de Cotações estilo C4** (prévias `docs/referencias/lista-cotacoes/`, Vitor: "a C4, mas com o total da C5" + "e o total de cotação?" + selo verde abre o pedido): `vendasAtualizarLista` — faixa "📊 TOTAL DA LISTA" no topo do tbody (cotações, valor, viraram pedido; segue os filtros), cotações separadas por DIA (`_agrupaDia` só sem ordenação ou ordenado por nº/data) com total do dia, zebra pelo índice dentro do dia (`_zi`; linha que virou pedido não muda mais a cor), linhas de coluna tracejadas, saldo com bolinha colorida, linha azul de TOTAL no fim (quando todas aparecem) e o selo ✅ da DT. PED. abre o pedido (`pvAbrirEdicao`, `_pvPorCot[num].ids`).
- v115.2857 ("todas as cotações foram feitas por mim… devem estar com meu nome" + "deixar azul a tabela, igual a prévia"): coluna VENDEDOR da lista de Cotações = `vendasVendedorDe(c)` (vendedorInterno escrito à mão > atendenteNome > nome do atendenteEmail; filtro e ordenação também); `pfCotAtendenteAntigasArrumar` (1x no navegador do Vitor, flag `pf_cot_atend_2857`) põe Vitor Lima nas cotações reais de antes de 01/10/2026 sem quem criou (21 no banco), com tsMod. Cabeçalho da tabela azul `#1F4E79` (filtros claros por cima).
  v115.2863 ("ctza q está azul?" — linhas cinza na tela dele): a cor das linhas salva no 🎨 ANTES de 22/11/2026 (`vendas_row_cores` ts < 1795383000000; a dele era branco/#c9c9c9 de set/2026) é ignorada — vale a da prévia (#fff/#EEF3F8, também o padrão do 🎨); escolher de novo no 🎨 volta a valer.
- v115.2864 ("pq esses ícones cortados? exclui do banco"): saíram do `PF_ICON_PACK` e do disco 34 ícones recortados errado da folha (087, 172–179, 192, 203, 263–294 menos os inteiros) — nenhum estava em uso (conferido no banco). Banco agora com 330.
- v115.2865 ("repetido pode excluir"): saíram do `PF_ICON_PACK` 78 ícones com o MESMO desenho de outro (fica o 1º da lista ou o que o código usa); arquivos apagados, menos os 6 escolhidos no `pfIconOverrides` (043 132 166 197 247 345, continuam no disco). Banco com 252. 375×377 e 315×321 parecem iguais mas não são (ficam).
- v115.2866 **🗂️ Setores na barra + mudar card de setor** (prévia `docs/referencias/organizar-sistema/` → "quero ter os setores e o que eu achar que pode sair do Ferramentas, eu mudo" + "e a forma de
  arrastar?" + "o Ferramentas eu não quero excluir"): dock ganhou `navFinanceiro` (💰 → `pfSetorAbrir('financeiro')`, tela `#pfSetor` z 58 com Contas a Receber + Contas a Pagar/Fluxo pra `pfGeAcessoFin`
  + o que for mudado pra lá) e `navGestao` (📊 → `pfGeAbrir`, só `pfGeAcesso`); Logística = "Estoque e Logística" no title. **Mudar card de setor** (só `pfCgPode`): arrastar o card até o ícone do setor na
  barra (`window._pfCardArr` no dragstart do `pfArrastavelAplicar`, drop em captura no `#pfNav`, `PF_SETOR_NAV`) ou botão direito → 📦 Mover pra outro setor (`pfCardSetorMenuItens`). Config compartilhada
  **`pfCardSetor_v1`** {mov:{título:{de,para,html,id}},ts} (3 listas da sync + rótulo) + padrão `PF_CARD_SETOR_PADRAO` (Contas a Receber vendas→financeiro). `pfCardSetorAplicar` (começo do
  `pfCardGruposAplicar`) esconde no setor de origem e põe a cópia do visual (`html`) no destino; clique = `pfCardSetorIr` (abre pelo setor de origem, `pfAtalhoAbrir`). Setores que recebem card:
  `PF_SETORES_CARD` (vendas, compras, financeiro, área técnica, ferramentas) — Logística/Cadastros não têm grade de cards. Ferramentas ficou igual.
- Sync: `pfSyncPull` é incremental (marca d'água de `updated_at`); `cad_produtos_v1` tem merge próprio
  (`pfMergeProdutosArr`, colapsa por código+marca e **descarta item sem código** — em set/2026 um fantasma
  sem código dobrava a cada sync e chegou a 1,2 milhão; qualquer merge novo precisa colapsar TUDO, nada pode
  passar "direto" sem chave).
- Chaves do IndexedDB (`PF_IDB_KEYS`) não são comprimidas (a compressão LZString na thread principal travava 20s).
  v115.2249 (aviso "armazenamento cheio" voltando): cotações (`partsflow_cotacoes_v1`), pedidos de venda, `pfContasReceber_v1` e
  `imp_preview_cache_v1` também moram no IndexedDB. Ler/gravar/apagar SÓ por `pfSafeGetItem`/`pfSafeSetItem`/`pfSafeRemoveItem` (nunca
  `localStorage.getItem` direto nessas chaves — volta vazio).
- Diagnóstico de lentidão real: tabela `user_sync`, chave `perf_diagnostico_v1` (Supabase).
  v115.2238: além de longtask/gap, grava `quadro_lento` (API long-animation-frame, quadros ≥120 ms, máx 1/2 s): `scripts[]` com
  fn (função), inv (quem chamou: clique/timer/observer), pos (posição no index.html daquela versão) e layout (ms de layout forçado).

## Cor dos ícones da barra (v115.2120)
- `pfIconeCor` {geral, por{atalhoId}} (compartilhada); Tema → 🎨 Cor dos ícones da barra e ⋮ → 🎨 Cor deste ícone.
  `pfIconesAplicarCor` recolore na exibição (MutationObserver em `#pfSidebar`) só ícone de bolinha azul-marinho
  (detectado pelos pixels, `pfIconeRecolorir`); os coloridos ficam. Ícones 297–327 foram refeitos sem sombra (v115.2119).

## Contas a Receber + Dados de demonstração (v115.2123)
- Vendas → aba 💰 Contas a Receber (`pvRenderReceber`), títulos em `pfContasReceber_v1` (compartilhado), etiqueta 🔴 vencido na cotação (`crResumoCliente`).
  Pedidos reais NÃO geram título sozinhos (financeiro real está no ERP).
- Ferramentas → 🎭 Dados de demonstração (`ferrDadosDemo`, só dono): grava clientes/pedidos/títulos com `demo:true` + `demoLote`;
  + cotações (num 900001+, não mexe na numeração real) e vendedores MINEIRO/Carlos Candis/Vitor (`PF_DEMO_VENDEDORES`) — v115.2124;
  v115.2153: "Clientes fictícios" (padrão 150, `pfDemoClientesLista(n)`: os 30 fixos + ramo×nome×cidade de `PF_DEMO_RAMOS`/
  `PF_DEMO_NOMES`/`PF_DEMO_CIDADES`, permutação sem repetir) e pedidos padrão 600 (até 2000); atalho "📺 Abrir as TVs do estoque" (demo/estoque-tv.html);
  apagar registra o lote em `pfDemoLotesApagados` (pvLoad/crLoad filtram — a sync só junta listas) e clientes em `cad_clientes_deletados`.
- v115.2246 (Vitor: "encha de cotações que mostrem todas as funções… não atendidas 100%, com mais de 5 itens, preços anteriores cotados
  e vendidos; encha de notificações não visualizadas"): pedidos com 2–5 itens (30% com 6–10); preço-base fixo por peça (`custoDe`);
  cada cliente que comprou ganha 1–3 cotações ABERTAS recentes com 6–12 itens (metade peças que já comprou, preço ±, ~35% saldo 0).
  Histórico de preço da demo SEM gravar no banco: `pfDemoHistorico(ref)` monta das cotações/pedidos demo e o `pfBuscarHistoricoPreco`
  junta. Notificações não lidas: `pfDemoNotificacoes` (Solicitados 5, Comprados 6, Faturados 6, Chegaram 8, Catálogo 3, data dos
  últimos 10 min, `demo`/`demoLote`); `pfDemoLimparLogs` (no `pfAvisosAtualizar` e no Apagar) tira as de lote apagado. Captura em
  `docs/referencias/demo-cotacao-cheia.png`.
  v115.2248: as cotações do lote são NUMERADAS PELA DATA (as abertas recentes ficam no topo) e as "extras" também têm 2–10 itens com ~30% sem saldo.

## 🎭 Modo demonstração pros outros (v115.2254 — "todos menos eu" + "esconder", escolhas do Vitor)
- Flag compartilhada `pfModoDemo` {ligado,ts}; liga/desliga SÓ o vitoregee@gmail.com em Ferramentas → 🎭 Dados de demonstração
  (`pfModoDemoBlocoHtml`/`pfModoDemoSet`: ao ligar apaga TODOS os lotes antigos e gera um novo com `pfDemoGerar({auto:true})`, sem
  clientes reais). Selo vermelho "🎭 Demonstração LIGADA pros outros" no topo da tela do Vitor (`pfModoDemoVigiar`, 10 s).
- Filtro na LEITURA: `Storage.prototype.getItem` e `pfRawGetItem` passam por `pfModoDemoFiltrarRaw` quando `pfModoDemoAtivo()` (logado,
  não é o Vitor, flag ligada): `PF_MODO_DEMO_SO` = só itens `demo:true` (cotações, pedidos, títulos, clientes, avisos, CRM);
  `PF_MODO_DEMO_NADA` = vazio (solicitações, compras, RMA, Avise-me, pendências, mapas, rascunho...). Dados reais ficam gravados;
  `pfSyncPush` não sobe essas chaves com o modo ligado. Troca de estado recarrega a página dos outros (desligar = pull completo).
  Chave nova com dado real/sensível → acrescentar numa das duas listas. Estoque/planilha (Dashboard) continua real.
- v115.2256 BUG GRAVE da 2254 (tela vazia, Sair não funcionava): o override do getItem rodava ANTES do `let sbUser` (mesmo <script>,
  linha ~25898) → ReferenceError da zona morta do let → o resto do bloco morria. `pfModoDemoAtivo` agora só olha o sbUser depois de
  `window._pfSbUserPronto` (setado logo após o let) e tudo em try/catch. **Código que roda cedo NUNCA pode encostar em `sbUser` sem isso.**
- v115.2280 BUG ("mandei um item pela cotação pro Avise-me e não foi" — Carlos com o modo ligado): chave "nada" lia sempre vazio e a
  gravação por cima deixava a cópia LOCAL do real só com o item novo. Agora, com o modo ativo, gravar numa chave "nada" (localStorage.setItem
  e `pfRawSetItem`) vai pra **sombra** `pfDemoSombra__<chave>` (`pfModoDemoSombraGravar`: só os itens que não existem no real — o que a sync
  escreve não entra) e a leitura mostra a sombra. Real intocado; `pfModoDemoSombrasLimpar` ao carregar com o modo desligado.
- v115.2281 ("quero a tela do Carlos com todos os cards com conteúdo" → "fictícios em tudo"): as chaves "nada" mostram uma BASE
  fictícia compartilhada `pfDemoDados_v1` {lote,ts,por:{chave:[...]},mapasEstado} (sync, mais novo vence; NUNCA entra nas listas reais),
  gerada por `pfDemoGerarListas` dentro do `pfDemoGerar` (Avise-me, Solicitações de compra, RMA, Lembretes, Pendências, Mapas + `mapa_estado_*`,
  Concorrentes, Pesquisas envios/respostas, Pedidos pelo catálogo {lista}, Solicitação de NF); `pfDemoApagarListas` no Apagar. Leitura
  `pfModoDemoVisao` = base − sombra.del + sombra.add (sombra {lote,add,del} deste navegador; lote novo zera a sombra). No modo ativo NÃO rodam
  `maVerificarMudancasAutomaticas` (e-mail do Avise-me) nem `pfLembretesVerificarDisparo`. Fora: Solicitação de Fotos (tabela do banco) e
  marcas solicitado/trânsito do Dashboard (vêm do banco). Chave nova escondida no modo → gerar fictício em `pfDemoGerarListas`.
- v115.2282 ("vou testar foto lá, precisa funcionar"): Solicitação de Fotos é REAL no modo demonstração — `sfListar` mostra só os pedidos de
  quem está logado e a base de `pfFotosEventos` (`pfDemoBase`) = eventos reais com `solicitanteEmail` = o usuário (aviso "📷 foto recebida").
- v115.2288 BUG ("não deve aparecer os clientes reais aqui na demonstração"): a lista embaixo do "Buscar cliente..." da cotação era o
  AUTOPREENCHIMENTO DO NAVEGADOR (Chrome lembra o que foi digitado, com nomes reais) — a busca do PF já filtrava. Agora todo campo de texto
  sem `autocomplete` ganha `autocomplete="off"` ao clicar/entrar (listener global antes do v115.2136; e-mail/senha do login ficam) e, no modo
  ativo, clicar no campo vazio lista os clientes FICTÍCIOS (`vendasBuscarCliente('')` no onfocus).
- v115.2291 ("não aparecer nome de marcas como BG Vedações e Vedamotors… dashboard… produtos… coloca ORIGINAL IMPORTADO em ambos"): pra quem
  está no modo, `pfModoDemoMarcasLigar` (MutationObserver no body + passada nos campos a cada 2 s) troca NA TELA o nome da marca (texto, value,
  title, placeholder; acento/singular/traço tolerados, `pfModoDemoMarcasRegex`) por "ORIGINAL IMPORTADO". Dados reais intactos. Lista em
  `pfModoDemo.marcas` [[real,troca]] (padrão `PF_MODO_DEMO_MARCAS_PADRAO`), editável pelo Vitor no bloco do modo demonstração (`pfModoDemoMarcasSalvar`).
  Não pega: gráfico em canvas e Excel exportado.
  v115.2292 BUG (Alt+B mostrava "VEDAMOTOR´S"): o regex aceita ´ ' ’ ` entre as letras e S final opcional (VEDAMOTOR).
- v115.2303 BUG (vitor.lima no note do gerente com listas vazias): a base `pfDemoDados_v1` NÃO estava no servidor. `pfDemoDadosGarantir`
  (chamada no `pfModoDemoVisao`, 1 tentativa/5 s, 1x por lote): no modo ativo, sem base (ou vazia/lote apagado) e com os clientes fictícios já
  baixados, o aparelho monta a base com o lote mais novo dos clientes (`pfDemoGerarListas`) e sobe pro servidor.
- v115.2304 ("se outro usuário criar algo na demonstração, quero que apareça e fique salvo… eles vão testar e quero saber o que foi feito"):
  · chaves "só demo" (cotações, pedidos, clientes, títulos, CRM) SOBEM no modo ativo com a lista COMPLETA do navegador (reais intocados +
    demo:true criados ali; `_pfDemoPush` no `pfSyncPush`, raw sem o filtro da tela).
  · chaves "nada" que a pessoa preenche na tela (`PF_DEMO_COMPARTILHA`: Avise-me, Solic. de compra, RMA, Solic. NF, Pesquisas enviadas,
    Mapas, Concorrentes, Lembretes) gravam na BASE COMPARTILHADA (`pfModoDemoBaseGravar` → `pfDemoDados_v1.por[chave]`, lápide em `.del[chave]`);
    as outras (trânsito, compras, respostas de pesquisa, pendências…) continuam na sombra local. Junta de aparelhos `pfDemoDadosJuntar`
    (push e pull; mesmo lote = união por item, mais novo vence, lápide vale). Sombras antigas → base (`pfDemoSombrasMigrar`).
  · Gravação da sync = `window._pfPullGravando` (no forEach do pull, na fila genérica e no regravar do push): não marca demo nem registra;
    no pull, chave "nada" NÃO é gravada com o modo ativo. Travas: >15 itens novos sem demo:true numa gravação = lista real (não marca).
  · Item mexido ganha `demoPor`/`demoEm` (comparação ignora o carimbo, `pfDemoSemCarimbo`); registro **`pfDemoAtividade_v1`** (logKeys, por
    conta, máx 2000; `pfDemoAtivAdd`: entrou/abriu tela/criou/alterou/apagou, mesma pessoa+item em 30 min = 1 linha) — telas via `pfNavigate`,
    `ferrAbrirTab`, `pfAtAbrir`, abas de Vendas (`pfDemoAtivTela`). Vitor vê em 🎭 Dados de demonstração → "📜 O que fizeram na demonstração"
    (`pfDemoAtivAbrir`: resumo por pessoa, filtros, ⬇ Excel) e no 🎭 da barra de notificações (`demo` em PF_AVISOS_*, só ele).
  · Refazer/desligar = lote novo: o que fizeram some da tela, o registro fica.
  · v115.2307 ("avisos ainda estão cada para o seu usuário?"): lembrete na demonstração é POR USUÁRIO (`PF_DEMO_POR_USUARIO`, `pfDemoSoMeus`):
    cada um vê os de exemplo (sem `demoPor`) + os dele; apagar/mudar um de exemplo vale só pra ele (lápide "u:<email>|chave", mudar = cópia dele).
  · v115.2311 ("esses lembretes não são do Carlos"): LEMBRETE SAIU DA DEMONSTRAÇÃO — é pessoal, cada um vê os SEUS de verdade e eles tocam
    (fora de PF_MODO_DEMO_NADA/PF_DEMO_COMPARTILHA; `PF_DEMO_POR_USUARIO`=[] — mecanismo da 2307 guardado; `por.pfLembretes` da base não é mais lido).
  · v115.2305: o registro só abre pro vitoregee@gmail.com (`pfDemoAtivAbrir` confere `pfEhVitorGmail`; o 🎭 some da tela de configurar avisos dos outros).
- v115.2326 ("consigo ligar só pra mim pra ver a mesma versão que os outros veem?"): botão "👁 Ver como os outros" no bloco do modo demonstração
  (só com o modo ligado) → chave LOCAL `pfModoDemoVerComoOutros`='1' (`pfModoDemoVerComoOutros`/`pfModoDemoVerSet`, recarrega; desligar faz pull completo)
  → `pfModoDemoAtivo` vale também pro Vitor nesse navegador. Selo do topo fica LARANJA "👁 Você está vendo como os outros — clique pra voltar".
  Desligar o modo apaga a chave. `pfDemoAtivAdd` ignora o Vitor (não entra no registro). Coisas só-do-dono (👁 ocultar card etc.) continuam aparecendo.
  v115.2327 ("não está aqui"): o botão também fica DENTRO do selo vermelho do topo (pílula branca "👁 Ver como os outros").
- Notícias: cópia PRÓPRIA de usuário de `pfNoticias*` é ignorada no pull (Carlos tinha uma de 10/09 que passava na frente).

## 🧠 Perfil do cliente (v115.2331; prévias em `docs/referencias/perfil-cliente/`, capturas em `.../feito/`)
- Vitor: "o sistema entender o cliente… avisar quando fora do comum" → "traçar um perfil no geral: cotação × compra, família que parou, linha"
  → "opção mês, trimestre, ano · faz tudo". `pfPerfilCalc(c,per)` (c = item do `pcMontarDados`; cache `pfPerfilDe`, 60 s): AGORA (último
  mês/tri/ano rolando, `PF_PERFIL_PER`) × NORMAL DELE (média dos 12 meses / 4 tri / ano anterior): ritmo (mediana dos intervalos, 24 meses),
  valor, nº pedidos, ticket, cotações e % que fecha; tabelas Famílias (grupo do cadastro do produto `pfPerfilFamIdx`, senão
  `pfClassificarGrupoSubgrupo` pela descrição; "Outros" não avisa) / Linhas (`idLinha`, sem GENÉRICO) / Marcas — status normal/▼ caiu/⛔ parou/▲ subiu/🆕 começou.
  "Parou" independe do período: 4+ compras e 7%+ do valor em 18 meses, sem comprar há > max(75, 3× o intervalo dela) e 2+ pedidos depois.
  Alertas `R.alertas` (ruins) e `R.bons`; no máx. 2 "parou"/1 "caiu"/1 "começou" por tipo; `R.resumo` em texto.
- Onde: bloco 🧠 em cima da linha do tempo da ficha do CRM (`pfPerfilBlocoHtml`, chips Mês|Trimestre|Ano → `pfPerfilPerSet`, localStorage
  `pf_perfil_per`); linha "🧠 Perfil" na caixa de avisos da cotação (`pfPerfilDoCliente`, sem repetir o "demorando/inativo"); Órbita ✨ Destacar →
  🧠 Fora do comum (`x.perfilN`, `PF_ORB_SELO.perfil`) + linhas no balão; ☀️ Meu dia (clientes pra ligar); barra de notificações `perfil`
  (log só-acrescenta `pfPerfilEventos`, `pfPerfilEventosGerar`: a cada 6 h por aparelho, 90 s depois de abrir, máx. 40 por rodada, id = cliente|tipo|ref|mês,
  pula cliente demo e o modo demonstração; vendedor vê só a carteira `pfPerfilEvMeu`, gestor tudo; painel `pfPerfilPainelHtml` → ficha).
- Config compartilhada `pfPerfilCfg` {per, fator (sumido = dias > fator × max(mediana, p80) dos intervalos, padrão 2), minDias 30, avisos{}} — ⚙️ no bloco
  (gestor/admin, `pfPerfilCfgAbrir`). Regra/aviso novo → `PF_PERFIL_AVISOS` + `pfPerfilCalc` + texto no `PF_FUNC_DET['Perfil do cliente']`.

## 🔎 Buscas sem acento / Ç / espaço (v115.2363 — "isso em todo o sistema, faça uma varredura")
- Helpers globais no 1º `<script>` grande: `pfBuscaN` (sem acento, Ç→C, maiúscula), `pfBuscaAN` (só letras+números), `pfBuscaBate(texto,termo)`
  (contém, ou sem espaço/traço quando o termo tem 3+), `pfBuscaPalavras` (todas as palavras, qualquer ordem). **Busca nova = usar esses.**
- Varridas: Dashboard (`applyFilt`, cache `window._pfBuscaNItens`), cadastros (produtos/fornecedores/clientes + colunas), Aplicações, Série/modelo da
  cotação, lista de Cotações (+ destaque), Mapa de Compras, Solicitações, Avise-me, Fotos, Promoção, Cardan (filtros da família), Retentores, notificações,
  Pesquisas, Mapa Comercial, Tabela das fichas, histórico de cotações etc. Fora de propósito: busca de CÓDIGO exato na planilha grande (desempenho) e
  comparações internas de dados.

## 🤖 Mascote do assistente = robozinho LARANJA (v115.2364)
- Vitor: "melhorar a cara de tudo que se referir ao assistente… usar sempre esses" (folha com 13 poses). Arquivos `assets-visuais/icones/robo-laranja-<pose>.png`
  (`PF_ROBO_POSES`), `pfRoboHtml(pose,px,css)` / `pfRoboSrc(pose)`. Botão flutuante e janela do Tira-dúvidas (`pfAiRobotSvg` agora = robô), Assistente
  PartsFlow (cabeçalho, carregando = notebook, tela vazia = acenando), Assistente de Vendas (card, botão, avatar, "Regras em vigor", aviso da cotação = apontando),
  aba Regras IA, item Assistente IA da barra. Ícone branco antigo escolhido à mão vira laranja na exibição (`pfRoboLaranja` no `pfIconOverrideGet`).
  Coisa nova de assistente/IA → usar `pfRoboHtml` (nada de 🤖). v115.2365 ("pode trocar também"): os "Lendo…/Processando…/Gerando…" da IA = robô notebook, "Preencher com IA" = chave inglesa, botões
  Ler/Marcar/Gerar com IA = apontando (status que era textContent virou innerHTML). Ficaram emoji só textos de ajuda/alertas.

## 🗺️ Mapa do sistema + ❓ Tour da tela (v115.2369; prévia `docs/referencias/mapa-telas/`, capturas em `.../feito/`)
- Vitor: "vamos precisar mapa para as telas, explicando as funções. eu nem sei pra que serve tudo" → "faz as duas"; "só o adm deve saber os detalhes".
- **Mapa** (`pfMapaSisAbrir`/`pfMapaSisDesenhar`, ⋯ do dock → 🗺️; v115.2371: também card em Ferramentas, botão no 📚 O que o sistema faz e Alt+S): `pfFuncLista()` por área (`PF_FUNC_AREAS`), busca `pfBuscaPalavras`, "abrir ›" = `pfFuncIr`;
  🔒 "sem acesso" quando o cargo não libera (`pfMapaPodeVer`: ir → chave de permissão, `PF_MAPA_PERM_FERR` título da ferramenta → `ferr_*`); "🔧 Por dentro"
  (`PF_FUNC_DET[n].x`) só pra admin (`pfEhAdminTela`). Ferramenta nova com permissão → linha no `PF_MAPA_PERM_FERR`.
- **Tour** (`pfTourAbrir(id)`, `PF_TOURS` {titulo,sub,raiz,passos[{sel|txt, sobe, card, t, d, x(só admin)}]}): `pfTourAlvo` acha o elemento pelo seletor ou pelo
  TEXTO que começa a parte (o mais de dentro) e sobe `sobe` níveis / até o cartão (`card`); buraco iluminado + números em cada parte + painel com a lista
  (← → Esc; o painel pula pra esquerda se cobrir a parte). Botão `pfTourBtnHtml(id,claro)`: Ficha do CRM, Meu dia, Máquinas. Mudou o texto/título de uma
  parte dessas telas → conferir o `txt` do passo. Tela nova → tour novo no `PF_TOURS` + botão.
  v115.2372 ("e cotação não tem tour?"): `PF_TOURS.cotacao` (21 passos, raiz `#vendasModal`), botão "▶ Tour" na barra azul ao lado do "?" e
  "▶ Fazer o tour na cotação" na explicação numerada; pelo mapa abre a cotação mais recente com itens. Passo novo: `th:'TÍTULO'` = coluna inteira
  (`pfTourRect`), `re:` = texto por regex; parte sem tamanho (vazia) = "não está aparecendo". Mudou a barra/cabeçalho da cotação → conferir os passos.

## Cliente inativo / novo → o que precisa pra vender (v115.2126)
- Cotação: 90+ dias sem comprar = "⛔ inativo" (`PF_INATIVO_DIAS`), sem histórico = "🆕 primeira compra"; clique → `pfInatAbrir(modo)`
  (reanalise / novo_prazo / novo_vista), lista montada do PRÓPRIO atalho de texto (`pfCadCampoDoRotulo` mapeia rótulo→campo do cadastro).
- Link por cliente: `formulario_links` ganhou cliente_ref/prefill/tipo/expira_em(15d)/aceita_arquivos; anon NÃO lê prefill (só via rpc `pf_form_prefill`);
  anexos no bucket PRIVADO `cadastro-clientes/<codigo>/...` (anon só insere com link válido). Resposta → `cad.respostaCadastro` + `cad.documentos`
  (`pfFormClienteChecarSubmissoes`), etiqueta "📥 resposta do cliente"; conferir/gravar `pfInatConferir`/`pfInatGravar`; abrir doc = URL assinada `pfCadDocAbrir`.
- v115.2143: "💬 Mandar o que falta" / "📋 Copiar o que falta" (`pfInatTexto` monta SÓ os campos vazios + perguntas de opção +
  arquivos que faltam; `pfInatCopiarFalta`). **Todo envio por WhatsApp passa por `pfWhatsAbrir(tel,texto)`**: computador =
  WhatsApp Web numa aba nomeada `pfWhatsWeb` (reaproveitada, não abre guia nova) ou `whatsapp://` (app instalado), escolha
  `pf_whats_modo` (`pfWhatsModoSelectHtml`); celular/iPad = wa.me. Envio novo pelo WhatsApp: usar esse helper.
- v115.2230 BUG "🧾 Preencher atalho com ficha do cliente" (`ferrAtalhosTextoAbrirPreencher`): Ctrl+V de IMAGEM na janela sempre lia
  como FICHA NOVA e apagava o preenchimento. Agora, com resultado na tela, imagem colada = resposta do cliente
  (`ferrAtalhosTextoPreencherRespostaArquivo`: IA completa só o que falta; botões padrão Colar print/Carregar arquivo na caixa
  de resposta); ficha nova por cima pede confirmação; `ferrPreencherMostrarResultado` mantém os dados do pedido de crédito.
- v115.2527 BUG ("valor está sem casa decimal quando copio o texto" + "Condição de pgto: 1"): no pedido de crédito do texto copiado o valor sai sempre
  "R$ 540,00" (`ferrPreencherCredValorNum` → `ferrPreencherCredMoeda`; "4.850" sem vírgula = 4850), condição só com prazo em número vira "28 dias"/"28/56 dias"
  (`ferrPreencherCredCondTxt`) e número que não é prazo (1–6, `ferrPreencherCredCondSuspeita`) faz o Copiar perguntar antes. Não achei de onde veio o "1"
  (nenhuma cotação gravada tem condição "1").

## Área Técnica (Componentes Cardan, `componentes_cardan_v1`)
- Famílias em `CC_FAMILIAS` (+ `CC_NOME_SINGULAR`); item = `{codigo, linha, descricao, veiculos[], montaCom[], conversoes[],
  equivalentesExtra[{marca,codigo,tipo}], especificacoes[{nome,valor}], fotos[], medidas por letra}`.
- "📋 Colar print de aplicação" (`ccColarPrintAplicacao`) junta aplicação/equivalentes/foto num item existente e nos relacionados;
  "➕ Cadastrar item" (`ccNovoItem`) cria item novo por print ou à mão. Aplicação exibida por `ccAplicacaoOrganizadaHtml`.
  - v115.2619 (Vitor: "já muda pra ele ler o que tiver e juntar a info" + "e se eu quiser incluir à mão um código que ficou de fora?"): o Colar print de aplicação
    também lê **medidas/características** (a IA devolve `especificacoes:[{nome,valor}]`+`medidas:{}`; prévia 📏, só o que falta) → grava em `rec.especificacoes` (dedupe por
    nome) + preenche os campos de letra VAZIOS via `ccMedidasDasEspecs` e, pro print da Spicer que nomeia a especificação só com a letra ("A","B"), mapeia a letra pura direto
    pelo `ccCamposAtivos(fam)`. E a seção "Equivalentes e conversões" ganhou **"➕ Adicionar à mão"** (marca + código + tipo) → `ccPrintAplAddEqManual` (`window._ccPrintAplManual`,
    classe `.ccPaEM`), somado ao `eqSel` no `ccPrintAplSalvar`. Prévia `docs/referencias/cardan-print-info/feito.png`.
- **Spicer é a principal** (fabrica pras montadoras; REI/Sorocard/Stahl/LNG são paralelos): código, descrição e foto da Spicer
  mandam no card (`ccPrioSpicer`, `ccAplicarSpicerNoGrupo`); a descrição de outro catálogo vai pra `descricaoCatalogo`.
  Catálogo LNG 2015 (cardan) em `data/lng-cardan-2015.json` + família `acessorios`.
- Desenho técnico (v115.2112): `item.desenho` (webp/png com fundo transparente, ~15 KB) + `desenhoLogo`; colar em
  `ccColarDesenho` (limpeza `pfDesenhoLimparCanvas`: tira cinza claro GROSSO = marca d'água, mantém linha fina = cota; borracha),
  miniatura no card `ccDesenhoMiniHtml`, ampliar com zoom `ccDesenhoVer`, "🤖 Ler medidas com IA" opcional `ccDesenhoLerMedidasIA`
  (preenche os campos da família, que entram na busca por medidas). Irmãos (substitui/similar) compartilham via `pfDesenhoDe`.
  v115.2229 BUG: o logo PartsFlow clarinho atrás do desenho (`PF_DES_LOGO_BG`) cortava o "w" → viewBox 350 + `textLength` fixo.
- 3D montado pelas medidas (v115.2116, sem IA): `ccPeca3DMedidas`/`ccPeca3DAbrir` (three.js r128 via `pfMapaComercial3DGarantirLib`),
  por enquanto só `ponteiras` (E,C,F,B,A,D,numDentes; o que faltar vira proporção e avisa); cotas em canvas por cima, 📷 baixa PNG.
  **Só aparece no card com `item.modelo3d`** (v115.2118): o Vitor marca pelo "🧊 Montar 3D" no desenho ampliado (`ccPeca3DMarcar`); logo PF no canto.
- **Ponteira fixa × deslizante** (v115.2138): fixa = tem ROSCA (medida G) e é presa por porca; deslizante = corre dentro
  da luva, sem rosca (pescoço conta como deslizante). Em 01/10/2026 só 53 de 256 diziam o tipo na descrição. Tipo por GRUPO
  (`ccPontChave` = substitui||similar||codigo, igual ao agrupamento dos cards): marcado à mão `it.tipoPonteira` > descrição >
  G preenchida (fixa) > dedução Stahl com medidas e sem G (deslizante). Filtro "Tipo" na busca (`ccPontFiltroHtml`,
  `_ccFiltro.tipoPont` fixa/deslizante/sem) e etiqueta no card (`ccPontBadgeHtml`); admin clica e marca (`ccPontDefinir`
  grava em todo o grupo). Desde v115.2139 o código Spicer do grupo também decide (entre a G e a dedução Stahl):
  "-53-" = fixa, "-40-" = deslizante (etiqueta "pelo código Spicer -53-").
  v115.2202: etiqueta pequena 🔩 Fixa / ↔️ Deslizante / ❔ também nas linhas da BUSCA GERAL (código, veículo, monta com) — `ccPontMiniHtml(fam,rec)`.
  v115.2203 ("pode colocar na descrição mesmo"): `ccPontDescAplicar` (1x por sessão no `ccRender` e ao marcar à mão) ESCREVE o tipo na
  descrição — "PONTEIRA FIXA …"/"PONTEIRA DESLIZANTE …" (`ccPontDescCom`; sem "ponteira" = prefixo "PONTEIRA FIXA - "); só tipo certo
  (manual/descrição/G/código Spicer — a dedução Stahl p=0 NÃO); marcado à mão troca a palavra oposta; original em `descSemTipo`.
  v115.2204 (Vitor: "só assim"): a descrição vira EXATAMENTE "PONTEIRA FIXA" ou "PONTEIRA DESLIZANTE" (nada mais; antiga em `descSemTipo`).
- **Códigos Spicer** (v115.2139, pedido do Vitor "deixe guardado no PF essas regras"): `pfSpicerDecifrar(cod)` —
  formato 1 SÉRIE-TIPO-NÚMERO (`PF_SPICER_SERIES` 2/3/4/6/6.5/8/90/140/170/250; tipo do meio `PF_SPICER_TIPO_MEIO`:
  1 flange companheiro, 2 flange de orelha, 3 luva, 4 terminal, 26/28 garfo, 40 ponteira deslizante, 53 ponteira fixa,
  55 luva pesada, 70/74/86 acessório); formato 2 TIPO-NÚMERO (`PF_SPICER_TIPO_FRENTE` 01 flange, 02 garfo, 03 luva,
  04 terminal, 53/54 ponteira, 55/82 pontuva); cruzeta 5-153X / SPL-250-1X; mancal 47-9xx-X / 210xxx-1X. Sufixo
  (X/KX/XS/C) NÃO decifrado. Tela "📖 Códigos Spicer" (`pfSpicerAbrir`, botão na busca geral dos Componentes Cardan +
  faixa "📖 Lendo o código" `pfSpicerDicaHtml` nos resultados): decifrador, regras, conferência ao vivo com o cadastro
  (`pfSpicerConferir`), outras peças da mesma série e anotações compartilhadas (`pfSpicerCodNotas`, só admin edita).
  Regra nova descoberta → acrescentar nas tabelas E no texto da tela.
- **Nomes das medidas por fabricante** (v115.2184, `CC_MED_SIN`): a mesma peça vem com nome de medida diferente em cada
  catálogo — a tabela diz qual campo é qual (Flange de acoplamento: A = Ø retentor [Sorocard "Ø Retentor" / REI "Ø A"],
  B = comprimento [REI "C (mm)"], D = furos "4 x 15,5" [REI "Qtd. Furos" + "Ø Furo"], E = furação [Sorocard "Ø Entre Furo"],
  F = Ø disco [Sorocard "Ø Disco" / REI "Ø B"], NOVOS G = Ø estria e H = nº de dentes ["22-E" = 22 + piloto ESTRIADA]).
  Vai no pedido à IA do "➕ Cadastrar item" (`ccMedSinTexto`) e, depois da IA, `ccMedidasDasEspecs(fam, especificacoes)` coloca
  cada valor no campo pelo NOME da especificação (manda sobre a IA). Família nova / fabricante novo → acrescentar em `CC_MED_SIN`.
  v115.2185: selo no card de cada família (`ccMedSinSeloHtml`): ✅ fabricantes mapeados (`CC_MED_SIN_FABS`, ao mapear
  família/fabricante novo ATUALIZAR essa lista também) ou ⚪ "falta mapear" — o Vitor usa pra saber o que mandar.
  v115.2186: no ➕ Cadastrar item o nome de cada medida fica EM CIMA do campo (`ccNovoMedidasHtml`); flange: "4 furos (M14)" escrito
  na observação/aplicação vira D = "4 x M14".
- **LNG × SPICER — NÃO CONFUNDIR** (v115.2189; a regra da v115.2186/2187 "SIMILAR NN-NNN da Sorocard = Spicer" estava ERRADA —
  41-594 e 35-406 são LNG, estão em `data/lng-cardan-2015.json`). Padrão tirado das 1.211 peças LNG + códigos Dana citados nelas:
  LNG = 2 partes com prefixo 41/35/28/46/90 (41-594) — LNG NUNCA tem 3 partes; 6 dígitos 1/2/3/5/8xxxxx costuma ser LNG.
  SPICER/DANA = 3+ partes (6.5-40-191, 2-70-59, 90-70-394), 0[1-4]-xxx, 5-153X, 40-/53-/54-/82-/48-/95-.
  AMBÍGUOS (nos dois): 26-, 55-, 94-, 98- e 6 dígitos → só o cadastro decide. O "SIMILAR" da Sorocard e o "Substitui nº 41594"
  da REI costumam ser LNG. `ccMarcaPeloCodigo(cod)` (cadastro primeiro — `ccCodIdxMarcas`, sem traço: 41594 = 41-594 —, depois
  o formato) → `ccEqMarcaPeloCodigo(lista)` na prévia/gravação do Cadastrar item e no Colar print de aplicação; peça com
  equivalente LNG que já tem cadastro entra no card da LNG (`rec.similar`); `ccCorrigirMarcaLng` (1x por sessão) desfaz o
  "SPICER" errado das peças gravadas. Tela 📖 Códigos Spicer: código LNG = aviso vermelho "NÃO é Spicer" + quadro "Não
  confundir com LNG". Pedido à IA também explica a diferença.
- v115.2189 BUG: o filtro DENTRO da família (texto) agora também procura nos equivalentes/conversões e sem traço (S622 = S-622),
  igual à busca geral — antes clicar num resultado da busca geral achado por equivalente abria a família "sem nenhum item".
- **🔗 É a mesma peça** (v115.2188, link no rodapé do card, `ccMesmaPecaAbrir`): o Vitor acha 2 cadastros que são a mesma peça
  (ex.: Sorocard SA-27 = LNG 35-406) e junta: `ccMesmaPecaPlano` escolhe a chave final (a do grupo que TEM Spicer = cadastro
  Spicer ou peça que cita a chave como SPICER; `ccPareceSpicerCod` é solto demais, não usar) e passa o `similar`/`substitui` de
  todo o outro grupo pra ela; 2 Spicer diferentes = não junta. Antes fica em `o.juntado` → "↩ Separar" (`ccMesmaPecaSeparar`).
- v115.2267: janela 🚜 Aplicações da cotação (busca Série/Modelo) tem "🚜 Conferir no Aplicações" (`vendasSerieConferirAplic`): minimiza a
  cotação e abre a aba Aplicações — Modelos & Séries filtrada pelo texto digitado (`_cadAplicTermo`).
- Cotação: busca Série/Modelo também acha componentes cardan pelo veículo (`vendasCcBuscarPorVeiculo`) + Monta com.
  v115.2247 BUG (travou 14 s no Mac na frente de cliente): `vendasCcCodigoCotacao` procurava cada código cardan (irmãos/conversões) com
  `vendasBuscarItem` e cada código que não existe caía nas equivalências de ROLAMENTO (varrem a planilha toda, ~80 ms cada × ~180 por tecla).
  Agora `vendasBuscarItem(cod,{semEquiv,silencioso})` + cache de 20 s por peça. Não usar vendasBuscarItem completo dentro de loop de lista.
- v115.2205 BUG busca geral: buscando um CÓDIGO (1 palavra com número e traço/ponto/letra+número, ex.: 5-263X), aplicação que só CITA o
  código ("AGRALE APLIC. CRUZETA 5-263X/…" — LNG) saía em "🚚 Veículo"; agora vai pro "🔗 Monta com" (`apl2mc` no `ccBuscaGeralExecutar`).

- v115.2228 **detalhes na busca geral** (Vitor: "opção de exibir detalhes, ex. número de estrias/dentes"; escolheu B + C da prévia
  `docs/referencias/busca-detalhes/`, "mostrando monta com" e "eu escolher o que quero ver"): selo amarelo "⚙ N dentes" sempre nas linhas
  (`ccBgSeloDentesHtml`) + botão "📐 Detalhes" (`ccBgDetAlternar`, localStorage `pf_cc_bg_det`) que vira TABELA (`ccBgDetTabela`) com
  caixinhas "MOSTRAR" (`ccBgDetCaixasHtml`, `pf_cc_bg_cols`; padrão foto, descrição, monta com, dentes): Foto/Descrição/Monta com/
  Aplicação (`CC_BG_EXTRAS`) + medidas das famílias que apareceram (`ccBgColsDisp`, coluna = NOME da medida sem a letra; "Dentes /
  estrias" junta via `ccCampoEstrias`). Valor = 1º preenchido do grupo, Spicer primeiro (`ccBgValor`; "·" = a família não tem a medida).
- v115.2306 (print da busca geral: "ponteira fixa ou deslizante… como descrição mesmo" + "dentes, muda para estria em todo sistema"): o selo da
  família na busca geral mostra "PONTEIRA FIXA"/"PONTEIRA DESLIZANTE" (`ccPontRotulo`; a etiquetinha 🔩/↔️ saiu, só o ❔ sem tipo fica; descrição igual
  ao selo não repete). Na TELA "dentes" virou "estrias" (selo ⚙ N estrias, coluna Estrias, labels Nº de estrias, 3D); o campo continua `numDentes`.
- v115.2301 ("em flanges é bom exibir a quantidade de furos"): selo azul "🔩 N furos" nas linhas da busca geral (ao lado do ⚙ dentes) pra
  famílias flange* — `ccBgFurosInfo`/`ccBgSeloFurosHtml`: campo cujo nome começa com "Furos" (acoplamento D "4 x 15,5", orelha E), só inteiro
  1–24 no começo do valor (Ø sozinho "12,5" não vira quantidade), Spicer primeiro no grupo; valor inteiro no title.
  v115.2316 BUG (print "5-153X", Flange de Orelha sem selo): no LNG a quantidade vem na OBSERVAÇÃO ("4 FUROS DISCO 90MM…" → especificacoes
  "Obs. (LNG)"); campo Furos vazio → procura "N FUROS" nas especificações (ou spec com "fur" no nome e só número), descrição e observação do grupo.
- v115.2317 ("por que usamos esse roxo e não as cores do sistema?" → opção A): na busca geral dos Componentes Cardan, chips/etiquetas/cabeçalho de Código e
  🔗 Monta com no AZUL do sistema `#1F4E79` (era roxo `#7B2D8B` / verde-água `#0D7377`); 🚚 Veículo continua verde. Decifrador Spicer não mudou.
- v115.2318 **medidas por tipo na busca geral** ("cada tipo de peça tem as medidas principais… aplicação tem muitas" → prévia `docs/referencias/busca-medidas/`,
  "deixa as duas. só que fixo a B"): `CC_BG_PRINC` = medidas principais por família (`@furos` `ccBgFurosInfo`, `@estrias` `ccCampoEstrias`, `@tipo` ponteira),
  valor `ccBgPrincValor` (Spicer primeiro). **B (abre SEMPRE)** = tabela separada por tipo de peça com as colunas dele + APLIC. (nº, lista no title)
  (`ccBgDetPorTipo`; "MOSTRAR TAMBÉM" Foto/Descrição/Monta com/Todas as medidas em `pf_cc_bg_cols2`). "📋 Ver em lista" → **A** = etiquetas embaixo
  do código (`ccBgEtiquetasHtml`, substitui os selos ⚙/🔩/📏 antigos) + "🚚 N aplicações"; a troca vale só até recarregar. Família nova → linha no CC_BG_PRINC.
- v115.2319 ("coloca algo que quando eu clicar copia o código da peça, pra colar na internet ou catálogo de fabricante"): 📋 do lado do código
  em todas as linhas da busca geral (lista e tabela) — `ccBgCopiarHtml(cod)`/`ccBgCopiar` (clipboard ou `pfCopiarFallback`, "✓ copiado", não abre a peça).
- v115.2320 ("colocou o ícone que mandei? o da câmera"): o "📷 +" da miniatura vazia (colar foto) usa o ícone da câmera do Vitor `PF_SF_IC_CAM` (pack 095).
- v115.2321 (tabela da busca geral, prévia `docs/referencias/busca-tabela/`, "vamo no A"): listra LARANJA bem clarinha `#FFF6EC` (no tr, hover `#FDE7CF`);
  "monta com X" igual em todas vai 1x pro título; marca embaixo do código (`ccBgMarcaCod`: linha do cadastro > `ccMarcaPeloCodigo`); clicar no título ordena
  (`ccBgOrdenar`, `window._ccBgOrd` {fam,k,dir}, vazio no fim); números `ccBgFmtNum` (84.9/73,00 → 84,9/73) + "(mm)" (`ccBgEhMm`); sem medida = fim e cinza;
  FOTO sempre (saiu do MOSTRAR TAMBÉM); copiar pequeno `ccBgCopiarHtml(cod,true)`. **Cor de texto em td da busca: pôr num <span> (o tema passa por cima da cor do td).**
- v115.2322 BUG ("copiei o código e foi com espaço"): o copiar da busca geral (`ccBgCopiar`) tira TODOS os espaços (6-3-2651 KX → 6-3-2651KX).
- v115.2323 ("sobre foto: se não tiver foto já cola; se tiver pergunta se quer substituir"): miniatura COM foto na busca geral também tem
  data-ccfoto-* + `data-ccfoto-tem="1"` → Ctrl+V com o mouse em cima, arrastar ou a câmera do canto (`ccFotoRapidaClique`) passam por
  `ccFotoRapidaAplicar` (com foto = `pfConfirm` "Substituir" → `ccFotoRapidaGravar(...,subst)` troca a 1ª foto); clique na foto continua ampliando.
  BUG junto ("cadê a órbita?" vazia): `window._pfOrbVazia` → `pfOrbitaWatch` tenta de novo a cada 8 s em vez de 2 min.
- v115.2325 ("se coloquei ST 35, mostrar o ST-35 na lista também, pra não ficar na dúvida"): na busca geral (tabela e lista), peça achada por OUTRO
  código (conversão/equivalente/similar) mostra "🔎 achado por ST-35 SOROCARD" embaixo do código (`ccBgAchouInfo`/`ccBgAchouHtml`, usa `r.achou` + marca da
  conversão `linha` / equivalente `marca` / cadastro `linha`).
- v115.2302 ("nas cruzetas, na busca, já exibir medida do copo e de ponta a ponta… do lado do código"): `ccBgCruzMedHtml(fam,itens)` põe
  "📏 Ø copo B · ponta a ponta A" logo DEPOIS do código nas linhas de cruzeta da busca geral (Código e Monta com); sem as duas, nada.
- v115.2309 ("precisa ser fácil colar o print da foto aqui, sem abrir o item"): na busca geral / Monta com / Detalhes, a miniatura VAZIA vira
  "📷 +" (`ccMiniFotoHtml(fotos,px,alvo)` com alvo {fam,itens}; `ccFotoRapidaAlvo` = Spicer primeiro): clique cola a imagem copiada (sem imagem →
  escolhe arquivo, `ccFotoRapidaClique`), mouse em cima + Ctrl+V (listener de paste em captura) ou arrastar (`ccFotoRapidaSoltar`) →
  `ccFotoRapidaGravar` (480 px, ccSave, redesenha a busca).
- v115.2210 BUG "➕ Cadastrar item"/"📋 Colar print de aplicação": o pedido à IA não tinha "monta_com" (ela punha "MONTA COM
  2045005 / C020 / 52MM" DENTRO da aplicação) e as estrias ficavam só nas especificações. Agora: `monta_com` no JSON das duas
  leituras + `ccMontaComDaIA(j)` (junta e TIRA de dentro das aplicações; `ccMontaComDoTexto` separa por "/" e larga medida
  solta "52mm"), campo "Monta com" no Cadastrar item (→ `rec.montaCom`) e bloco 🔗 Monta com na prévia do Colar print;
  `ccEstriasDaIA(fam,j)`/`ccCampoEstrias(fam)` ("Estrias: 26-E", "26 estrias", "Nº de dentes" → numDentes; flanges = H).
  Conjuntos Montados ganhou o campo `numDentes`. `ccCorrigirMontaComEstrias` (1x por sessão no ccRender) arruma os já gravados.
- v115.2222 BUG: o catálogo LNG 2015 pôs a página "DIVERSAS" (pág. 33) inteira em Acessórios, inclusive 39 TERMINAIS ("TERMINAL BOMBA"
  501036–501040/41-636 e "TERMINAL JUNTA BASCULANTE" 28-0xx). `ccCorrigirTerminaisAcessorios` (1x por sessão no ccRender) passa item de
  Acessórios com descrição "TERMINAL…" pra Terminais; `data/lng-cardan-2015.json` corrigido. Ainda em Acessórios e talvez não sejam:
  7 "FLANGE (CONICA) JUNTA UNIVERSAL" 28-095…28-181 (perguntar ao Vitor).
- v115.2225 **📥 Atualização Spicer** (Vitor: "é uma atualização que a Spicer manda no catálogo dela às vezes. deixe algo pra
  atualizar o PF também... criar outros grupos. Mancais e coifas"): família nova **`coifas`** (Coifas, extraFiltro série cardan).
  Faixa vermelha no menu dos Componentes Cardan (só admin, `ccSpicerAtuBotaoHtml`) → `ccSpicerAtuAbrir`: folhetos JÁ LIDOS em
  `PF_CC_SPICER_ATU` (`data/spicer-atualizacoes/<id>.json` + PDF; gravado = `importacoes['spicer_'+id]`) ou folheto novo por
  📋 Colar print / ⬆ Carregar arquivo (PDF → pdf.js 1568 px por página) → IA `ccSpicerAtuIA` (tabela COD. SPICER | DESCRIÇÃO |
  APLICAÇÕES | SÉRIE CARDAN | MEDIDA INTERNA ROLAM. | COD. OEM | COD. REI). `ccSpicerAtuNorm` → família `ccSpicerAtuFamilia`
  (MANCAL/COIFA/CRUZETA pela descrição > `pfSpicerDecifrar` > IA; trocável na prévia). Prévia `ccSpicerAtuRender` (🆕 novo /
  ♻️ atualiza: o que entra, `ccSpicerAtuDiff` / ✔ já igual). Gravar `ccSpicerAtuGravar`: existente (`ccSpicerAtuAchar`, Spicer
  primeiro) ganha só o que falta (aplicações, OEM = ORIGINAL, REI = EQUIVALENTE, modelos de cardan → Monta com, "Série cardan",
  "Medida interna do rolamento", D/serie vazios); novo = linha SPICER, D = medida (mancais), serie; REI citada com card próprio
  → a Spicer vira a principal (`ccRechavearGrupoSpicer`), mas se o card da REI já tem Spicer (R-1090 = 10001864 e 10004428) a nova
  fica ao lado. Folheto de out/2026: 10 mancais + 2 coifas (`2026-10-mancais-coifas`). Folheto novo lido pela IA dá pra virar
  arquivo pronto (json no mesmo formato + linha no `PF_CC_SPICER_ATU`).
- v115.2225 **kit no Alt+B** (Vitor: "onde vejo o que tem dentro de um kit... fora da cotação? com Alt+B?"): `pfItemCardKitHtml`
  põe no card do Alt+B as mesmas etiquetas da cotação (📦 kit com N peças / 🧰 vem no JG …) → `pfAlimKitVer` (agora z 100005,
  por cima do card).
  v115.2226: a lista do kit fecha no Esc (só ela; o card do Alt+B fica) e tem o ✕ padrão (`pfXGlossyHtml`).
  v115.2227: a caixinha de busca do Alt+B (`pfItemCardBuscaAbrir`) ficou maior (400 px) com letra maior (campo 17 px, ajuda 13,5 px).
- **Aplicações — Modelos & Séries** (v115.2162) saiu de Cadastros (aba escondida) e abre pela Área Técnica (`atAplicAbrir`,
  desenha em `#atAplicBody`, flag `window._aplicNaAT`). Funções da tela pegam o container por `cadAplicEl()` e
  `cadGoTab('aplicacoes')` redesenha lá; `atAplicAjustar` faz Importar Catálogo/prévia irem pra Cadastros (assistente mora lá).
  Esc: a busca por "← Voltar" ignora espaços e inclui `areaTecnicaBody`.
  v115.2166: a sync só redesenha os cards da Área Técnica se o menu (`#areaTecnicaGrid`) estiver na tela — antes
  Aplicações/Guia Perkins (abrem no `areaTecnicaBody` sem trocar o currentView) voltavam sozinhos pros cards.
  v115.2167: **Esc volta SEMPRE** (pedido do Vitor): menu da Área Técnica ganhou "← Voltar" (tela inicial); no handler global
  do Esc, o passo 1 (fechar janela fixa z≥9990) ignora `#pfAiBotaoWrap` (botão do assistente de IA — o Esc APAGAVA ele e não
  voltava, ex.: Rolamentos) e `data-pf-esc-ignora`; fallback: `area_tecnica*` → `ftVoltarCards`, menu → `pfIrParaHome`.
  v115.2168: Esc nos menus de cards — Dashboard/Mapa/Solicitações/Pedido de Compra → cards de Compras; Compras/Ferramentas/
  Cadastros/Logística → tela inicial (`pfIrParaHome`); campo com texto em foco: o 1º Esc só tira o foco.
  v115.2169: "← Voltar" (`pfVoltarHomeBtnHtml`) nos menus de Compras/Ferramentas/Cadastros/Logística/Área Técnica; Esc passo 2
  só clica em Voltar VISÍVEL; Cadastros com grupo aberto → `cadVoltarGrupos`.
- v115.2269 BUG ("eu tinha colocado os 2 eixos W20 e a transmissão"): a regra "série = 1 motor só" (`pfAplicJuntarSemModelo`) juntava
  QUALQUER marca — o eixo traseiro DANA 176/414 (W20) e o dianteiro 176/413 (W20E) têm a mesma série 260009 e viraram um só. Agora só
  junta marca de motor (`PF_APLIC_MARCA_MOTOR`); `pfAplicSepararDana260009` (1x por navegador) devolveu o 176/414 (fonte: tabela
  `backup_aplicacoes_20260924` do Supabase). `pfAplicMarcarW20Trans501`: transmissão DANA 28.000 13.HR28443-501 = CASE W20 (pedido dele).
- v115.2270 ("e se eu quiser colocar que essa mesma série também vai em outra máquina, ou alterar W20 pra W20E"): o ✏️ Editar grupo
  (`cadEditarGrupoAplicacao`) ganhou "🚜 Máquinas onde vai" (`pfAplicMaquinasDoGrupo` monta "CASE W20, CASE W20E"; `pfAplicMaquinasParse`
  → marcaVeiculo + veiculo, mesma marca em todas = marcaVeiculo comum). BUG junto: o componente juntado ("TRANSMISSÃO, TRASNMISSÃO…")
  era gravado em todos os itens ao salvar — agora só muda se foi editado; salvar põe `ts` novo e chama `pfSyncPush`.
- v115.2272 BUG ("cadê transmissão e eixo quando digitei W20"): a busca Série/Modelo da cotação (`aplicBuscar`) também procura na MÁQUINA
  (`veiculo` e `marcaVeiculo`+veiculo, "CASE W20"); a linha mostra componente · modelo · série · 🚜 máquina.
- v115.2275 (print "W20E": "tem que ser separado: transmissão, eixo dianteiro, eixo traseiro, componentes cardan e diversos"): a lista da
  busca Série/Modelo agrupa pelo COMPONENTE (`vendasSerieGrupoAplic`: equip + modelo → TRANSMISSÃO / EIXO DIANTEIRO / EIXO TRASEIRO / EIXO /
  MOTOR / COMPONENTES CARDAN / DIVERSOS, ordem fixa `VENDAS_SERIE_GRUPOS_ORDEM`), com os mesmos botões de filtro em cima.
  v115.2276: grupo FILTROS (descrição começando com FILTRO/ELEMENTO/REFIL/CARTUCHO, venha de qualquer componente).
  v115.2277 BUG ("cadê eixo dianteiro e traseiro?"): a lista era cortada nas 300 primeiras ANTES de agrupar (transmissão da W20 tem 300+);
  agora agrupa tudo e o limite é POR GRUPO (120 + "▾ Mostrar as outras N", `_vendasSerieGrupoTodos`); linha montada só se aparece.
- v115.2297 ("cada componente, vamos separar o que for de vedação"; escolheu A + C): na busca Série/Modelo, dentro de cada componente a VEDAÇÃO
  vem primeiro (sub-blocos 🛡 Vedação / ⚙️ Demais peças, cada um com "selecionar" → `vendasSerieSelGrupo(fam,marcar,'ved'|'outras')`) e o chip
  "🛡 Só vedação" (`window._vendasSerieSoVed`) deixa só elas. Vedação = `vendasSerieEhVedacao(desc)` / `VENDAS_VEDACAO_RE` (retentor, o-ring, anel de
  vedação/vedador/segmento/borracha, junta, gaxeta, vedador/vedante, selo, kit vedação/reparo, arruela de cobre/vedação, bucha de vedação; fora:
  anel trava/elástico, arruela comum, coifa, junta universal/homocinética). Palavra nova → acrescentar no regex.
- v115.2298 ("quando tiver mais de uma série, diga quantas e mostre quais" + "um percentual do tanto que são iguais"): faixa "📋 N séries nessa
  busca" (série · componente modelo (peças); clicar = só ela, `window._vendasSerieSerieFiltro`), etiqueta "N séries" no cabeçalho do componente e
  "🔁 Peças iguais entre as séries" (`vendasSerieSemelhancaHtml`: pares do MESMO componente, % = códigos em comum ÷ códigos diferentes das duas;
  verde ≥70, laranja ≥40, vermelho).
- v115.2299 **🔁 em quantos modelos a peça vai** (Vitor: "saber em quantos modelos de componentes aquela peça vai... o quanto ela é
  intercambiável"; escolheu A + B da prévia `docs/referencias/intercambio/`): `pfIntercIdx` (cache 30 s) junta a lista de Aplicações + as
  `aplicacoes` das fichas (mesmo código em marcas diferentes, sem traço = `pfAlimNorm`); modelo = marca|modelo|série (sem modelo e sem série
  não conta), grupo pelo `vendasSerieGrupoAplic`, máquinas = veiculo (+marcaVeiculo). Nível `pfIntercNivel`: verde 5+, laranja 2–4, cinza 1.
  A = `pfIntercBlocoHtml(cod)` na ficha do produto (em cima das aplicações) e no card do Alt+B (`compacto`); modelo clicável →
  `pfIntercAbrirSerie` (Aplicações filtrada). B = botão "🔁 Peças mais intercambiáveis" em Aplicações → `pfIntercRankingAbrir` (filtros
  componente/🛡 vedação/saldo/marca/busca em `window._pfIntercF`, ⬇️ Excel `pfIntercExcel`). "JUNTA DUPLA" saiu da vedação.
- v115.2310 **🚜 Peças por máquina** (Vitor: "grupo dos filtros das máquinas… na cotação colocar a máquina e já aparecer todos" + "marcar grupos:
  material rodante, pinos e buchas, FPS" + "simples pra inserir" + "colar print / planilha"; prévias aprovadas em `docs/referencias/filtros-por-tipo/`):
  card na Área Técnica → `pmAbrir` (lista de máquinas, abas por grupo, blocos por tipo com saldo/equivalentes das conversões do cadastro,
  "+ digite o código" `pmAddRapido`, 🗑 `pmTirar`, Tipo/Motor da máquina `pmMaqCampo`) + "➕ Colocar peças" `pmInserirAbrir` (3 passos: máquina
  (datalist, "+ série/chassi"), cola texto `pmLerTexto` / 📋 Colar print ou Ctrl+V (IA `pmInsIA`) / ⬆ arquivo: imagem/PDF → IA, Excel/CSV →
  `pmLinhasDaPlanilha` / 📑 copiar de outra máquina; confere com select grupo›tipo; o que mudar à mão vai pro `aprendido` por código).
  Grupos/tipos `PF_PM_GRUPOS_PADRAO` (filtros, fps, rodante, pinos) por PALAVRAS da descrição (`pmClassificar`; grupo = 1º que bate, tipo = o
  ÚLTIMO da lista que bate), editáveis pelo gestor em ✏️ Grupos e tipos (`pmGruposEditar`).
  v115.2528 ("já vai para o grupo de filtros?" — 149167A1 com descrição cortada "ELEMENTO"): `pmClassificar` põe descrição que COMEÇA com ELEMENTO
  em Filtros (menos bomba/injetor/aquecedor/resistência/vedação/mola).
  v115.2529 ("o certo é gravar todos né? até o que não tenho cadastro"): o `pmInsGravar` grava TODAS — peça sem grupo (sem cadastro/descrição cortada)
  vai pro grupo que mais aparece na lista, tipo Outros (pfConfirm lista os códigos; `l.auto` igual = não entra no aprendido); botão "Gravar N peças" = a lista inteira. Config compartilhada `pfPecasMaq_v1`
  {grupos?, aprendido, maquinas}. Peças gravadas em APLIC_KEY (`pmGravarPecas`: equip = nome do grupo, marca/modelo/série + marcaVeiculo/veiculo
  da máquina, pmGrupo/pmTipo/pmMaq). Cotação: `vendasSerieGrupoAplic` usa o pmGrupo; grupo com tipos vira blocos por tipo com "selecionar"
  (`vendasSerieSelGrupo(f,marcar,'ft:'+tipo)`); grupos novos no `VENDAS_SERIE_GRUPOS_ORDEM`.
- v115.2312 **🚜 Máquinas** (Vitor: "será que não fica muita coisa parecida?" + "puxar todas as máquinas que usam a transmissão X"; prévias aprovadas em
  `docs/referencias/maquinas-unificar/`): Ficha Técnica + Peças por máquina viraram o card **Máquinas** (`maqAbrir`, `maqRender`, tela `#maqTela`); o card
  Alimentar saiu (botão "📥 Alimentar pelo catálogo" dentro de Aplicações, ícone 🧩). Atalhos antigos do dock redirecionam (`pfAtalhoRegistrar` dos 3 slugs).
  Máquina = marca|modelo (`maqChave`, alias CAT→CATERPILLAR em `MAQ_MARCA_ALIAS`) juntando fichas (`ftLoad`), máquinas do pm (`pmMaquinas`) e as máquinas
  gravadas nas séries (veiculo/marcaVeiculo, `maqVeicTokens` — só token com número). Índice `maqIndice()` (cache 5 s, `maqIdxLimpar`): `M` máquinas, `G` séries
  de componente (aplicações sem pmMaq, chave modelo|||série, `g.grupo` = componente mais comum). Ligação máquina↔série: marcada na série (`comps[gk].serie`) ou
  ficha técnica que cita o componente (`acharSerie`: série/modelo+série/modelo único em alfanumérico, ou série ≥5 contida) → `vaiEm`. Lista: busca por nome/
  ficha/código de peça (pm + séries ligadas), Tipo/Marca, chips ⚠️ sem ficha / sem peças / componente sem série; rascunho da ficha. Página: abas Tudo /
  Componentes (`maqCompHtml`: "N peças ›" → `pfIntercAbrirSerie(maqTermoSerie)`, "+ ligar série" `maqLigarAbrir`, ✕ `maqDesligar`) / Peças de manutenção
  (= `pmMaqHtml`; `pmAbrir` agora cai em `maqDoPm`) / Ficha técnica (`maqFichaHtml`, ✏️ `ftAbrirForm`, 🖨️ plaqueta). `ftRender` = `maqRender` (form vivo
  preservado); a tabela antiga = "📋 Tabela das fichas" (`ftRenderTabela`, `_maqTabela`). Ligar/tirar grava em TODA a série (`maqSerieMaquinasSet`: aplicações +
  cópia nas fichas de produto, igual ao ✏️ Editar grupo). "🚜 Vai em" no card da série em Aplicações (`maqVaiEmHtml`, "+ marcar máquina" `maqMarcarNaSerie`,
  máquina nova digitada) e na busca Série/Modelo da cotação (`vendasSerieVaiEmHtml`).
  v115.2313 ("mais de uma série a mesma máquina… exibir a série já no card", print do CAT SIS 416F = LWT/KSF/PHD): `x.series` = campo Série/chassi
  das fichas (separado por , ; / ou " e ") + séries do Peças por máquina → etiquetas amarelas `maqSeriesHtml` no card (até 4 + "+N") e na página; a
  busca já acha pela série. BUG junto: ficha com a marca dentro do modelo ("CASE 695") virava "CASE CASE 695" — o `maq()` tira a marca do começo.
  v115.2314 **peça "no lugar de"** (Vitor: "filtro de ar só tem primário e secundário… às vezes usa o Advance"; escolheu a opção A): `pmAlt` = código da
  principal na aplicação da peça de máquina. Colocar peças: select "⇄ peça normal / ↳ no lugar de X" embaixo da descrição (`pmInsAltHtml`/`pmInsAlt`, pega grupo/tipo
  da principal; `pmGravarPecas` só mexe no pmAlt se a linha trouxe `alt`); página: ⇄ em cada linha (`pmAltEscolher` → `pmAltGravar`), alternativa embaixo da
  principal com "↳ ou" (`pmOrdenarAlt`); cotação: linha "↳ ou, no lugar de X" logo depois da principal (`e.alt`, `e._o`) e fora do selecionar/selecionar grupo/todos.
  v115.2315 ("quando eu digitar aqui em inglês, preciso que já traduza" — prints do CAT SIS): no formulário da ficha (`ftTraduzLigar`, no `ftRenderForm`),
  colar/digitar no MODELO "320C FM Excavator Excavator TBR" separa modelo / categoria traduzida (`FT_TIPOS_EN`, o mais longo primeiro; `ftModeloEn`) /
  série (prefixo do fim); e a linha de configuração "320C Forest Machines TBR00001-UP (MACHINE) POWERED BY 3066 Engine" (`ftConfigEn`) dá série TBR,
  motor 3066 (fabricante CATERPILLAR se a marca é CAT), FLORESTAL na categoria, sem trocar o modelo já preenchido ("320C FM", `mo.dataset.ult`).
  Categoria digitada em inglês vira português no change. Aviso verde "🌐 … →" embaixo do modelo.
  v115.2336 ("coloca esse campo para ir preenchendo" + "a série precisa poder colocar mais de uma"): na ficha, Marca/Modelo/Categoria com sugestão
  enquanto digita (datalist `ftDlMarca`/`ftDlModelo`/`ftDlCategoria`, `ftSugestoesLigar`: marcas das fichas + Máquinas + `PF_FT_MARCAS`; modelos da marca digitada,
  com alias CAT→CATERPILLAR; categorias usadas + `FT_TIPOS_EN`). Série = etiquetas (`ftSeriesFormHtml`/`ftSeriesLigar`: Enter/vírgula/sair acrescenta, ✕ tira,
  colar "LWT, KSF / PHD" separa) gravando no MESMO `serie.v` separado por ", " (hidden `#ftF_serie`; checa a cada 0,7 s o que a IA/rascunho/tradução escreveu).
  v115.2337 ("o mesmo eixo traseiro também é usado em 416F2, 420, 420F2… criar card desses modelos copiando desse, ao invés de preencher tudo de novo"):
  "📑 Copiar pra outros modelos" no cabeçalho da página da máquina (`maqCopiarAbrir`/`maqCopiarGravar`): modelos novos em etiquetas (mesma marca; "CATERPILLAR
  420F2" tira a marca), marca o que vai junto — cada componente ligado (`maqSerieMaquinasSet` acrescenta "MARCA MODELO" na série) e a ficha técnica (cópia da
  1ª ficha SEM série/ano/fotos, `copiadoDe`). Modelo que já tem ficha não é sobrescrito (só ganha as ligações). Peças de manutenção não copiam (já existe o
  "📑 copiar de outra máquina" do Colocar peças). Captura `docs/referencias/maquina-copiar.png`.
  v115.2338 ("o que pode ir junto é categoria, fabricante também e os componentes"): a ficha INTEIRA não vai mais — opções 🏷️ Categoria, 🏭 Fabricantes
  (motorFab/transFab/eixoDianFab/eixoTrasFab) e cada componente (série ligada `g:` e/ou componente só da ficha `f:` → modelo+fabricante+part number, sem série).
  v115.2340 ("editei a série mas não salvou… o caminho pra inserir a série está muito difícil"): na PÁGINA da máquina as séries são etiquetas com ✕ + caixinha
  "+ série" (Enter ou sair do campo) que grava NA HORA na 1ª ficha (`maqSeriesEditHtml`/`maqSerieAdd`/`maqSerieTirar`/`maqSerieSet`; sem ficha cria uma mínima);
  série do Peças por máquina aparece sem ✕. No formulário, o `ftSalvarForm` também pega o que ficou digitado no "+ série" sem Enter.
  v115.2341 **séries por componente** (Vitor: "alguma coisa muda quando muda a série" → opção A: 1 card por modelo, cada componente diz em quais séries vale):
  `pfMaqSerieComp_v1` {por:{chaveMaq:{compKey:[séries]}},ts} (compartilhada; compKey = gk ou 'f:'+GRUPO; sem marca = todas). Clicar na etiqueta da série filtra
  os componentes (`maqSerieFiltrar`, `_maq.serieSel`); "vale pra todas as séries ✎ / só série X" em cada componente (`maqCompSeriesAbrir`/`maqCompSeriesGravar`,
  só aparece com 2+ séries). Cotação: `aplicBuscar` + `maqGksPorSerieDigitada(termo)` — digitar a série da máquina (LL9T) traz as peças dos componentes que valem pra ela.
  **BUG GRAVE junto ("assim que salvei a série, sumiu")**: `pfMergeSyncValue` junta listas por id e na mesma id vence `tsMod||ts||data` maior — ficha não tinha
  nenhum (0≥0 → o SERVIDOR velho vencia e a edição de ficha existente voltava atrás). `ftSave` agora põe `tsMod` em toda ficha que mudou.
  **REGRA: lista sincronizada com item editável SEM ts → o item editado precisa ganhar `tsMod=Date.now()`, senão a edição se perde na sync.**
  v115.2359 BUG ("por que tem 2 eixos de cada?" — CASE 621D com 2 fichas): `maqCompLinhas`/`nComp` repetiam o componente que as 2 fichas citam; agora
  componente da ficha = 1 por grupo + modelo (`maqAN(txt)`).
  v115.2360 ("como eu tiro essa transmissão sem série?" — CASE W20E: ficha "HR28.000 4M" + série ligada 28.000 12.1HR28421-503): componente da ficha
  SEM série some quando a máquina já tem série ligada do MESMO tipo; o texto da ficha vai embaixo da série ("ficha: …", `l.fichaTxt`); nComp/semSerie também.
  v115.2361 ("2 modelos de visualização: cards e lista" + "marcar os que têm componente confirmado"; prévia `docs/referencias/maquinas-lista/`): botão
  "▦ Cards | ☰ Lista" no cabeçalho (`maqModo`/`maqModoSet`, localStorage `pf_maq_modo`); `maqConfInfo(x,I)` = linhas do `maqCompLinhas` com/sem gk →
  ✓ confirmado (todas com série ligada, card com contorno verde) / ◐ parcial / ⚠ só pela ficha (`maqConfSeloHtml`, `maqConfLinhasHtml` no card);
  chips "✓ Confirmadas"/"◐ Parcial" (`_maq.f` conf/parc). Lista = `maqListaTabelaHtml` (por marca, colunas `MAQ_LISTA_COLS`, ordena no título `maqListaOrdenar`).
- v115.2362 (print "MT-B3" sem resultado: "desconsiderar espaços"): a busca de Aplicações (`cadRenderAplicacoes`) e a Série/Modelo da cotação (`aplicBuscar`)
  comparam também só letras+números (`MT-B3` acha `MT-B 3065`, `mtb3065` também; modelo+série juntos).
- v115.2268 ("voltar está indo pro lugar errado... volta pra cá, pra ver as outras listas"): o ← Voltar de Aplicações (`atAplicVoltar`) com busca/filtro
  (ex.: vindo do "Conferir no Aplicações" da cotação) ou série aberta volta primeiro pra LISTA COMPLETA; da lista completa vai pro menu da Área Técnica.
- **Ficha Técnica de Equipamentos** (v115.2174): formulário (`ftRenderForm`) só fecha pelo fundo se o clique COMEÇOU no fundo
  (arrastar seleção e soltar fora fechava e perdia tudo); **rascunho** `pfFtRascunho_v1` (`ftRascunhoSalvar/Ler/Ligar/Apagar`, por id ou
  'novo', inclui fotos de plaqueta se couber) volta sozinho ao reabrir + faixa "♻️ Continuar preenchendo" na lista; Cancelar com
  alteração pede confirmação (`ftCancelarForm`); Esc com o formulário aberto fecha SÓ o formulário. Janela termina acima do dock
  (padding = `pfAiDockClearance`) com Cancelar/Salvar presos no rodapé. Lista mostra Ano/Série embaixo do modelo (busca acha).

## 🚜 Frota do cliente máquina por máquina (v115.2324; prévia `docs/referencias/frota-cliente/`, Vitor: "Tudo!")
- Cadastro do cliente → 🚜 Frota: `frotaBlocoHtml` (📋 Colar print `frotaColar` / ⬆ Carregar arquivo `frotaArquivo` + Ctrl+V com a Frota aberta e fora de
  campo: imagem → IA `frotaIA` via `_anthropicReadDoc`; Excel/CSV ou linhas copiadas do Excel → `frotaLinhasDeRows`, cabeçalho CÓDIGO/MARCA/MODELO/EQUIPAMENTO
  ou, sem cabeçalho, nessa ordem). Conferência `frotaConfAbrir`/`frotaConfRender`/`frotaConfGravar` (tipo do PF por `frotaTipoAuto` = `FROTA_TIPO_REGRAS`,
  trocável; "EM MÁQUINAS" por `frotaMaqDe` = maqChave exato ou modelo-prefixo da mesma marca: D6D-PS → D6D). Grava `cad.frotaLista`
  [{cod,marca,modelo,equip,tipo,ano,serie}] (mesmo código = atualiza; ✏️ Conferir = troca a lista) direto no cliente aberto (`frotaPersistir`,
  `window._cadFrotaIdx`) e os contadores `cad.frota` dos tipos da lista passam a ser a contagem dela (`frotaAplicarContadores`). Tipo novo
  "Pick-up / Utilitário" em FROTA_EQUIPAMENTOS RODOVIÁRIO. Regra nova de tipo → linha no `FROTA_TIPO_REGRAS` (a 1ª que bate vale).
- Cotação: aviso 🚜 "Frota (N)" no `vendasAvisosCliente` (`frotaCotacaoHtml`: contagem por tipo + chips por máquina, linha amarela/agrícola primeiro);
  clique no chip → `frotaBuscarNaCotacao` (preenche o "Série / modelo" e busca).
- 🚜 Máquinas: "👥 Clientes com essa máquina" no cabeçalho da página (`maqClientesHtml`, índice `frotaIdxClientes` 10 s) → ficha do CRM.

## Rolamentos — Descobridor de Equivalência
- v115.2522 **🔧 Quero com…** (Vitor: "NJ313 comum… se eu quiser com variação, gaiola de bronze ou latão" → opção A da prévia `docs/referencias/rolamento-variacoes/`):
  botão no card (`rolVarBtnHtml`, nos 2 tipos de card) → painel `rolVarPainelHtml` (estado `window._rolVar` {ref,g,f,a,v}, `rolVarSet`). Só rolos cilíndricos N/NU/NJ/NUP
  e rígido de esferas 6xxx/16xxx (`rolVarBase`); códigos por marca em `rolVarCodigos` (SKF EC+J/P/M + /C3; FAG -E-JP3/-TVP2/-M1 + -C3; NSK E+W/T/M + C3; NTN = ❔ conferir
  na gaiola; esferas 2Z/2RS1, 2Z/2RSR, ZZ/DDU, ZZ/LLU, poliamida TN9/TVH, latão M). Saldo = código EXATO da planilha (`rolVarSaldo`, índice `vendasBuscaIndiceGet`; Qualquer = começo);
  "📦 Já cadastrados com <base>" = tudo do estoque que começa com o código-base (`rolVarExistentes`). 📋 copiar; ➕ só com a cotação aberta. Tipo novo / sufixo confirmado → mexer no `rolVarCodigos`.
  v115.2523 ("procure na internet em fontes confiáveis"): sufixos conferidos — Schaeffler (TVP2 poliamida, M1 latão, JP3 aço só sob encomenda → aviso `nota`),
  NSK (cilíndrico EW aço/ET poliamida/EM latão; esfera M latão, T1X poliamida), NTN (FAQ: G1 latão e T2 poliamida no cilíndrico; esfera L1 latão — antes estava G1, errado).
  Só a NTN cilíndrica com gaiola de AÇO continua "❔ conferir".
  v115.2524 ("e SKF, Timken?"): linha TIMKEN — cilíndrico EMA latão (furo 65–400) / EJ aço (65–150) / poliamida sem fonte (nota); esferas 6206-2RS-C3 / -ZZ-C3, gaiola
  latão/poliamida sem fonte (nota). SKF latão em tamanho maior avisa ECML/ECMA.
  v115.2525 ("não tem mais variações? não precisa explicar? como trava"): cada opção de `ROL_VAR_OPC` = [valor, rótulo, explicação] (title + linha "ℹ" embaixo);
  esferas ganharam vedação de 1 lado (Z / RS1·RSR·DU·LU·-RS) e TRAVA (`t`: N ranhura / NR ranhura + anel; SKF 6209-2RS1NR, NSK DDUNR, NTN LLUNR, Timken -2RS-NR, FAG = ❔).
  BUG junto: código igual em várias marcas (6209) somava o saldo de todas — `rolVarSaldo(c,pref,marca)` filtra pela marca (`ROL_VAR_MARCA_RE`), "não cadastrado nessa marca".
  v115.2526 ("tenho que ficar falando todas? você não podia pesquisar tudo?"): pesquisa de uma vez — folga C2 + PRECISÃO P6/P5 (`p`, `rolVarTail`: SKF /P63, FAG -P63,
  NTN/NSK C3P6) no cilíndrico e nas esferas; tipos novos no `rolVarBase`: `rol` autocompensador de rolos (gaiola aço E/E1/EA/EJ × latão CA/MB/CAM/EM, furo K + bucha
  `rolVarBucha` H3xx/H23xx/H30xx…, folga), `aut` autocompensador de esferas (poliamida TN9/TVH, furo K, bucha H2xx), `ang` contato angular (gaiola P/J/M, universal
  BECBP/-UO). Sufixo sem fonte = ❔ conferir. Ainda fora: cônicos (numeração própria), axiais, agulhas.
- Medidas por série+furo em `PF_ROL_DIM_TABLE` (`rolDetectarSerieBore` → `rolBuscarDimensoes`; Spicer por código exato `PF_ROL_DIM_SPICER`).
  v115.2251 BUG ("não era pra ter detalhes esse rolamento?" — 32308 sem medida): faltavam as séries cônicas **323** e **320** (32008X);
  acrescentadas na tabela, no detector e nas listas de série cônica (diagrama CL7C/DF; X/B não é gaiola). Série nova = tabela + regex + listas.

## 🛢️ Lubrificantes (v115.2234; tabela Carraro traduzida em `data/lubrificantes-carraro.json` + `docs/referencias/lubrificantes-carraro/`)
- Área Técnica → card 🛢️ Lubrificantes (`ferrLubrificantes(aba)`): **🔎 Qual óleo usar** (Vitor: "coloque o modelo e o sistema diga qual óleo")
  + **📋 Tabela Carraro** (`pfLubTabelaHtml`). Óleos em `PF_LUB_CARRARO` (ids u80w/80w90/85w140/c220s/c220m/10w40/15w40t/15w40, cods 5/20/200 L).
- Busca (`pfLubLista`): Ficha Técnica (modelo/linha/transmissão/eixos/motor) + Catálogos de peças (`pfLubCatAchar`: título/marca/modelo/ref.).
  `pfLubSugerir(ficha)` por compartimento (motor/trans/eixoD/eixoT/final): regra pela categoria (❔ provável) — retro: dianteiro 80W-90,
  traseiro Universal 80W; carregadeira: eixos Universal; trator: cárter comum UTTO; hidrostática = ⚠️ fora da tabela; Caterpillar = aviso TO-4;
  escavadeira = comando final 80W-90 — < catálogo da peça (`pfLubCatAnalisar`: disco de freio/embreagem/conversor = banho de óleo →
  Universal 80W, 🔎 pelo catálogo) < marcado à mão pelo gestor (`pfLubDefinir`, compartilhada `pfLubModelos_v1` {por:{fichaId:{k:{oleo}}}}, ✅).
  Regra de ouro: freio/embreagem em banho de óleo → Universal 80W; sem → 80W-90; motor → 15W-40 TurboLub. Desenho das embalagens: o Vitor NÃO quis.
- "💡 Ofereça também": `pfLubOfertaProds(regra, cotação)` põe o óleo Carraro na frente (eixo com freio/fricção na cotação → Universal, senão
  80W-90/85W-140; transmissão → Universal; reforma de motor → 15W-40 TurboLub; só se o código estiver no cadastro). Alt+B: `pfLubCardHtml`.
- v115.2235 ("salva aquele PDF... mandar direto pro cliente, direto do PF"): `data/lubrificantes-carraro.pdf` (gerado do `tabela.html`, sem nada
  interno, com a regra prática) + botões 📄 PDF da tabela / 📋 Copiar link / 💬 Mandar pro cliente (`pfLubMandar(fichaId?)` → `pfWhatsAbrir` com os
  óleos da máquina por parte + link do PDF). Mudou a tabela → regerar o PDF (Playwright `page.pdf` do tabela.html).
- v115.2236 BUG ("TLB1 4WD" não achava nada — não está na Ficha Técnica nem tinha catálogo carregado): `PF_LUB_CONHECIDOS` = componentes pelo
  NOME (Carraro TLB/refs 426045 e 371186, ZF WG/Ergopower, Dana/Clark HR/TE/R32000, power shuttle/powershift/conversor → Universal 80W;
  hidrostática → fora; eixo Carraro NN.NN / ZF MT-L / Dana 16D/19D/21D → Universal com freio, 80W-90 sem) — `pfLubConhecido`, entra quando
  nenhum catálogo bate. Obs.: `pfLubN` troca pontuação por espaço (20.22 = "20 22") — regex precisa aceitar espaço.

## Catálogos de peças em PDF
- **Guia Perkins** (v115.2114): `PF_GUIA_PERKINS` (grupo inglês x componentes, tabela MD Power pág. 68/69) + linhas extras
  `pfGuiaGruposExtra` (compartilhada); Área Técnica → 📖 Guia Perkins (`ferrGuiaPerkins`, saiu de Ferramentas na v115.2160) e dica sozinha no campo de código da cotação (`vendasGuiaPerkinsDica`).
- v115.2195 **Guia Perkins + catálogo 404D-22** ("incrementar o guia, com tradução e o grupo onde encontro a peça"; sem tela nova):
  `GN65674N_404D_22.pdf` (raiz do site) → `data/catalogos/perkins-404d-22.json` (85 seções/706 peças: [item, Part No., ref, qtd, inglês,
  português]; extraído com pymupdf pelas colunas x; traduções do `pfCatEnvTraduz` + correções à mão). `pfPk404Carregar` (fetch 1x),
  `PF_GUIA_404D_LIGA` (grupo do guia → seções), `pfPk404DoGrupo` (linha "📘 404D-22: … 📄 pág." em cada grupo), `pfPk404Buscar`
  (palavras em pt/en/seção ou código com 4+ dígitos) → tabela "Peças no catálogo 404D-22" no `ferrGuiaPerkinsLista`; ref "F X" = só no
  kit X, "E" = tem alternativa; 📄 `pfPk404Abrir(p)` abre o PDF `#page=` (desenho = pág. da lista − 1). Catálogo de outro motor Perkins:
  extrair igual e generalizar (hoje é 1 motor só).
  v115.2196 (Vitor: "o guia NÃO é de um motor — é pra saber em que GRUPO acho a peça no catálogo ELETRÔNICO da Perkins, que é em
  inglês"): tela sem página/código/PDF. O json do 404D-22 só serve de fonte "peça → grupo": `pfPk404DoGrupo` = nomes dos grupos do
  catálogo eletrônico (inglês + pt, 📋 copiar) em cada linha do guia; `pfPk404Buscar` junta por nome em inglês → tabela Peça (pt) |
  Em inglês 📋 | Grupo onde fica 📋. Busca só pt/en (sem código).
  v115.2197: o Vitor usa o catálogo ELETRÔNICO **SPI²** (spi2-new.perkins.com) — grupos de cima: Block, Exchange Long Engine, Long
  Engine, Engine Kits, Cylinder Head, Engine Control, Fuel Injection Equipment, Cold Start, Fan, Cooling, Lubrication, Low Pressure Fuel,
  Back End Group, Starter motor, Exhaust Manifold, Alternator, Engine Lifting, Auxiliary Drive, Instrumentation (pack A6AH, B6AH…).
  `PF_PK_SPI2` = seção do livro → grupo SPI² ([grupo, certo]; false = dedução → "❔ provável"), `PF_PK_SPI2_PT` tradução,
  `pfPkSpi2Html` mostra o grupo SPI² em destaque (📋) + "dentro: <seções do livro>". Print novo do SPI² → corrigir `PF_PK_SPI2`.
  v115.2198 (prints do Block e Fan): Block = Connecting Rods / Crankshaft & Bearings / Cylinder Block / Pistons & Rings; Fan = só Fan
  Drive. `PF_PK_SPI2` virou [grupo, plate, certo] (grupo null = "ainda não confirmado", hoje: Timing Case, Camshaft & Gears, Rear End Oil
  Seal, Front End Drive Input, Miscellaneous, Air Filter, Feed Pipes — NÃO são Block); `pfPkSpi2Sub(seção, inglês)` escolhe a plate do
  Block pela peça; mostra "Block › Pistons & Rings".
  v115.2199: Lubrication = Oil Filter / Oil Leak-Off Pipes / Rotor / Sump (bomba de óleo → Rotor provável; bocal e radiador de óleo fora).
  v115.2200: Cylinder Head = Cylinder Head Assembly / Rocker Shaft Assembly (tampa de válvulas e bocal fora → não confirmados); Low Pressure Fuel tem Lift Pump. Back End Group confere (carcaça, backplate, volante).
  v115.2201: Engine Control = Camshaft & Gears / Stop Solenoid Control / Timing Case (distribuição e comando confirmados aqui). Obs.: os prints do SPI² são do HP66975N, o PDF é do GN65674N (404D-22) — nomes das plates batem com as seções do livro, mas a pasta de cima só o SPI² mostra.
- **📥 Alimentar aplicações pelo catálogo** (v115.2161, `pfAlimAbrir`; Área Técnica + botão no Guia Perkins): marca/série
  (modelo opcional) guardadas em `pfAlimAplicCtx` enquanto navega; cola a TABELA (texto, formato Perkins Symbol|Item|Parts No.|
  Qty.|Latest Part No.|Description — `pfAlimLerTexto`, sem IA, tradução por `PF_CATPDF_DIC`/traduções salvas; NLA desmarcado;
  Latest ≠ Parts No. = vale o novo) e/ou o PRINT/PDF (`pfAlimImagem`/`pfAlimPdf`; recorte do desenho arrastando; sem texto, a IA
  lê a tabela `pfAlimIA`). Grava aplicação {marca, serie, modelo, equip = grupo, qtd} na ficha e na lista `APLIC_KEY` (dedupe
  série+marca+código+equip); desenho sobe em `ferramentas-arquivos/catalogo-desenhos/<marca>/<serie>/` e fica em
  `pfAplicDesenhos_v1` (compartilhada, chave marca|série|grupo; 🖼 na linha de aplicação da ficha, `pfAplicDesenhoVer`).
  Peça sem ficha = ficha nova com `doCatalogo` → etiqueta "⚠️ conferir" na cotação enquanto não tiver NCM.
  v115.2163: descrição passa pelas "Substituições de Descrição" (`substAplicar`, as mesmas da importação) e o 💾 da linha
  cria regra nova (`pfAlimSalvarRegra`, reaplica nas linhas não editadas). A série cai na tela Aplicações (1 card por série;
  título mostra até 4 grupos + "+N grupo(s)").
  v115.2170: upload do desenho por `pfStorageSubir` (Storage dá 400 com login expirado/regra: renova o login, tenta de novo e
  cai pra `pendencias/…`); se falhar, as aplicações JÁ ficam gravadas, a tabela limpa e aparece "🔄 Tentar subir o desenho de
  novo" (mantém o print). NLA com Latest ≠ Parts No. NÃO é fora de linha (o NLA é do código antigo).
  v115.2171: `pfAplicJuntarSemModelo` (ao abrir Aplicações e ao gravar): aplicação SEM modelo de série que tem 1 só modelo
  (mesma marca) ganha esse modelo → 1 card por série; selo "🖼 N desenho(s)" no card (`pfAplicDesenhosDaSerie`).
  v115.2172 **série = 1 motor só** (Vitor): `pfAplicJuntarSemModelo(fixo)` passa TODA a série pro modelo mais usado (ou pro
  `fixo` = modelo digitado agora no Alimentar); `pfAplicModeloDaSerie` preenche o modelo no Alimentar ao digitar/abrir a série.
  v115.2173: desenho sobe em **PNG** (o bucket NÃO aceita WEBP; >1,2 MB vai JPEG). Desenho depois: o campo Grupo do Alimentar
  sugere os grupos da série (datalist) e lista os "🖼 Sem desenho" clicáveis; no card de Aplicações o selo vira "🖼 x/y desenho(s)"
  → `pfAplicDesenhosDaSerie` mostra os grupos sem desenho com "➕ Subir desenho" (`pfAlimAbrirCom(marca,serie,grupo,modelo)`).
- v115.2213 **bronzina sobremedida no Alimentar** (print SPI² "CRANKSHAFT KIT"): item entre parênteses "(3)" = alternativa do item 3;
  na bronzina muda a MEDIDA — item sem parênteses = STD, os "(N) … - U/S" em ordem = 0,25MM / 0,50MM / 0,75MM (/1,00MM;
  `PF_ALIM_US_ORDEM`, `pfAlimMedidaUS`; medida escrita na descrição manda) → fim da descrição ("JOGO DE BRONZINA DE MANCAL 0,25MM").
  `pfAlimTraduz` tira o " - U/S" quando não acha a frase inteira. Pedido à IA do print manda copiar o item COM os parênteses.
  v115.2214: a medida fica FORA da regra de descrição — `pfAlimDescCom(L)` = `substAplicar(descBase)` (sem medida) + `L.medida`;
  o 💾 grava só o nome ("JOGO DE BRONZINA DE MANCAL" → "JG DE BRONZINA DE MANCAL", vale pra STD/0,25/0,50/0,75 e biela igual);
  `pfAlimRegrasMedidaLimpar` (1x) tira a medida que regra de BRONZINA antiga tinha no "para".
  v115.2215: o 💾 abre janela própria (`pfAlimSalvarRegra` → `pfAlimRegraGravar`) no lugar do confirm OK/Cancelar: campos
  Trocar/Por já com SÓ as palavras que mudaram (`pfAlimRegraDiff`: "JOGO" → "JG") e escolha "em qualquer descrição" × "só exata".
  v115.2216: a alternativa (N) com a MESMA descrição também é medida quando a peça é bronzina ou JUNTA DO CABEÇOTE
  (`PF_ALIM_MED_PECAS`; print "Cylinder Head Assembly": 22 3681E051 = STD, (22) T409652 = 0,25MM). Arruela de encosto (5)/(6)
  ainda NÃO (esperando o Vitor confirmar).
- v115.2217 **lista de KIT no Alimentar** (pedido do Vitor: jogo de juntas superior/inferior; prévia em `docs/referencias/kit-juntas/`):
  faixa "📦 Esta lista é um KIT" (`pfAlimKitFaixaHtml`, estado `window._pfAlim.kit`, `pfAlimKitSync`/`pfAlimKitCampo`) com código e
  descrição do kit — vêm do Grupo "KIT DE JUNTAS - SUPERIOR (T403222)" (`pfAlimKitDoGrupo`: código entre parênteses; JUNTA/GASKET +
  SUPERIOR/TOP ou INFERIOR/BOTTOM → "JOGO DE JUNTAS SUPERIOR/INFERIOR" passado pelo `substAplicar`); a lista do catálogo NÃO tem o
  código do kit → o Vitor digita quando o grupo não tiver. Gravar (`pfAlimKitGravar`): ficha do kit `ehKit` + `composicaoKit`
  (mesmos campos do cadastro de produto; descrição da peça = a da ficha) + aplicação da série; cada peça ganha `kitsQueContem`
  [{codigo,desc,qtd}]. Cotação (`vendasEtiquetasHtml` → `pfAlimKitEtqHtml`): "🧰 vem no JG … · saldo" (laranja forte = sem avulso e
  kit com saldo) e "📦 kit com N peças" → `pfAlimKitVer(cod)` (lista com qtd no kit e saldo avulso).
- v115.2279 **medidas e kit do LIVRO em PDF (404D-22)** (Vitor: "aplicar a regra do Alimentar nesse catálogo… bronzinas, junta do
  cabeçote e jg de juntas" → "JUNTA DO CABEÇOTE 1,3MM"): no livro a alternativa REPETE o nº do item (sem parênteses) e a medida vem na
  coluna Notes (json `x[2]`: "J (-) 0.25MM", "U/S 0.25", "J 1.3MM" = espessura da junta, "+0.25MM" pistão/anéis O/S; notas de biela/pistão
  acrescentadas no json). `pfPk404Medidas` (bronzina sem nota com irmã medida = STD) → `pfPk404Arrumar` (ao abrir Aplicações, idempotente):
  descrição + medida nas aplicações da série GN65674N e nas fichas `doCatalogo` (ficha da empresa não muda) e monta `PF_PK404_KITS`
  (T432205 jogo de juntas completo, 31 peças) via `pfAlimKitGravar`. Kits de retífica T402612/T402806/U5MK0854 ainda NÃO (Vitor decide).
  Alimentar: a IA devolve `nota` (coluna Notes) e `pfAlimMedidaUS` usa a nota + entende nº repetido como alternativa.
- **Eixos Carraro 20.43 guardados pra testar** (09/10/2026): `data/catalogos/eixos/` — refs 145243, 141791, 374986 (20.43UP), 572216 (20.43UP),
  formato Carraro com texto; ver `LEIAME.md` da pasta. Ainda NÃO importados no sistema.
- **Catálogos já lidos** (sem IA): `data/catalogos/<id>.json` (+ o PDF) listados em `PF_CAT_PRONTOS`; Cadastros → Importar Produtos → "📚 Catálogos já lidos" abre a prévia normal (`pfCatProntoAbrir`) e cada peça leva todos os motores em `aplicacoesCatalogo` (qtd por motor). Cummins motores 2019 = 861 peças.
- No próprio sistema: Ferramentas → **📘 Catálogo PDF → Excel** (`ferrCatalogoPdf`, pdf.js no navegador,
  leitura por coluna, dicionário embutido + traduções salvas em `catpdf_traducoes_v1`).
- Fora do sistema (formato novo, ajustes): `scripts/catalogo-pdf/LEIAME.md` (Python). Ao adicionar termos ao
  `traducoes.py`, levar também pro dicionário `PF_CATPDF_DIC` do `index.html`.

## Perfil da revenda / parceiros (v115.2111)
- Cliente Revenda: `revPerfil` ('concessionaria'|'independente'), `concMarcas[]` (marca de máquina), `distribMarcas[]`
  (marcas da Triex que ele também distribui = **parceiro 🤝**, usado na 🚨 emergência da cotação), `margemPropria`, `estrategia`.
  Helpers `pfRevInfo`, `pfRevMargemDoCliente`, `pfRevFaixaCotacaoHtml`, bloco do cadastro `cadRevBlocoHtml`/`cadRevColetar`.
- Margem por perfil: `pfVendasMargemPerfis` (compartilhada; Assistente de Vendas → Geral). Ordem: regra do Assistente > margem própria > perfil > geral.
- v115.2233 **preço da cotação = conta da Calculadora de Margem** (Vitor: "a margem tem que ser de acordo com o custo do item... o
  cálculo do card de margem... manda bala"): `vendasCalcVenda` chama `calcMargemLiq` (crédito ICMS da compra pelo fornecedor
  `PF_VENDAS_FORN_UF`='SP' 18%, PIS/COFINS sobre o valor cheio, ICMS de venda pela UF do cliente, DIFAL se o cadastro é consumo);
  margem padrão 21% (30% gravado vira 21% 1x, flag `pfMargemPadrao21`). Conta antiga em `vendasCalcVendaAntiga` (sem uso).
  Custo 100, SP, 21% = R$ 140,58 (igual ao card). PENDENTE: o Vitor quer margem POR PRODUTO / faixa de custo + margem fixa só em
  alguns clientes — esperando ele mandar a lista de faixas.
- Órbita: filtro `window._pfOrbRev` e marcação da concessionária escolhível (`pfOrbConcEstilo`: C anel / B selo / D sigla).

## Órbita 3D (v115.2127)
- Botão "🪐 3D"/"◐ 2D" no cabeçalho da Órbita (`pfOrb3DLigado`, localStorage `pfOrb3D`); mesmos dados/filtros da 2D (`pfOrbDados`).
  `pfOrb3DIniciar` → `pfOrb3DMontar` (three.js r128, sprites de planeta em canvas `pfOrb3DTexPlaneta`, anel `RingGeometry` sempre inclinado
  pra câmera), `pfOrb3DQuadro` (loop), `pfOrb3DEnquadrar` (distância que cabe no quadro), `pfOrb3DParar` (libera o WebGL — chamar antes de refazer).
- Estilos (`pfOrb3DEstilo`, localStorage `pfOrb3DEstilo`): A = planeta desenho + anel realista, B = tudo desenho, C = tudo realista.
  Anel dourado = top 10, azul = potencial, halo vermelho = comprava bem e parou; quem compra/cota pouco fica transparente (até 30%, `x.opac`); botão direito/segurar = menu ⭐ importante / 🌫️ pouco importante / automático (`pfOrbImportancia`, compartilhada). Concessionária no 3D = plaquinha azul-marinho "🏛 SIGLA" em cima do planeta (`pfOrb3DTexPlaca`, v115.2128), parceiro = plaquinha verde 🤝. Balão do cliente = `pfOrbTipHtml` (compartilhado com a 2D).
- v115.2141/2142: legenda "Como ler a órbita" = `pfOrbLegendaHtml()` (blocos posição/anéis/movimento + "Usar", ✕; clique fora fecha);
  balão do cliente `pfOrbTipHtml` no formato "B" (rótulo × valor, etiqueta da situação, bloco Tendência, alerta em caixa);
  ⛶ Ampliar (`pfOrbAmpliar`, `_pfOrbAmpliada`): o `#pfOrbitaWrap` vai pro `<body>` em tela cheia (volta pro lugar ao fechar;
  Esc/fundo/✕ Fechar) e `pfOrbAjustarAltura` usa a altura toda (sem o teto de 380px). Vale pra 2D e 3D.
- v115.2149 **anéis por motivo** (`pfOrbMotivos`, chamada no `pfOrbDados`): 🟡 valor alto (top R$ 12m) · 🟢 frequência (top nº pedidos)
  · 🟣 ticket médio (top R$/pedido, mín. pedidos) · 🔵 potencial — `x.motivos` (ordenados pela posição relativa) e `x.aneis` (os 2
  mais fortes; anel de 2 cores = metade de cada; no 3D `pfOrb3DMatAnel` usa uv.y = ângulo). Comportamento SEM marca no planeta:
  ❤️ `x.pref` (fecha ≥70% das cotações 12m, mín. 5, ou marcado), 💎 `x.naoNeg` (só marcado), 🐜 `x.form` formiguinha (≥8 cotações
  em 90 dias + até R$ 10 mil no trimestre ou ticket nos 25% menores, sem motivo; contorno fino cinza). Selo ❤️/💎/🐜 só aparece
  no ✨ Destacar (`_pfOrbDest`, `pfOrbPassa`, `pfOrbDestSelectHtml`). Gestor: ⚙️ `pfOrbCfgAbrir` (compartilhada `pfOrbCfg`,
  padrão `PF_ORB_CFG_PADRAO`, inclui quais anéis aparecem). Marcas à mão no botão direito (2D e 3D, `pfOrbMenuAbrir`,
  compartilhada `pfOrbMarcas` {por:{k:{pref,naoNeg,form}}}). Tamanho do planeta = `pfOrbTamValor` (12 meses, diferença mais forte).
- v115.2154: com muitos clientes na mesma faixa, eles se dividem em "pistas" de raio (`pfOrbPistas`/`pfOrbPistaDesl`, a de 30
  dias empurrada pra fora) e no 3D a órbita fica mais grossa (y3); o quadro cresce com a quantidade (`window._pfOrbN`, até +220 px).
  v115.2155: com 12+ na faixa, espalha pela largura toda da faixa em ordem embaralhada fixa (`pfOrbRaioGrupo`, `PF_ORB_FAIXAS`).
  v115.2157: todos giram JUNTOS (`PF_ORB_VEL`, antes Kepler: os de dentro alcançavam e encostavam) e `pfOrbAfastar` separa
  os que se encostam antes de começar (tamanho do planeta + anel, cada um preso na faixa `pfOrbFaixaLim`), 2D e 3D.
  v115.2156 (3D): enquanto ninguém gira, a câmera olha mais de cima quanto mais alto o quadro (`pfOrb3DPhAuto`, `cam.mexeu`;
  ↺ volta pro automático) — na tela ampliada o disco usa a altura. Dá pra testar o 3D aqui: servir `three@0.128.0` do npm no
  lugar do cdnjs e lançar o Chromium com `--use-angle=swiftshader --enable-unsafe-swiftshader`.
- v115.2164: 🔵 potencial também = "📈 crescendo agora" (`x.cresce`: últimos 90 dias ≥ 1,5× a média trimestral dos 9 meses
  anteriores e ≥ R$ 2 mil; não vale pra cliente novo); entra numa lista própria de até `topPot`, texto do motivo mostra R$ e ×.
- v115.2165 **📊 Resumo da carteira** (`pfOrbResumoCalc(lista)`, respeita os filtros de cima): faixa de 1 linha embaixo do
  cabeçalho (`pfOrbResumoFaixaHtml`; clique filtra via `pfOrbResumoClique` → `_pfOrbTipo`/`_pfOrbRev`/`_pfOrbDest`) + botão
  "📊 Resumo" (`window._pfOrbResumo`) abre `pfOrbResumoPainelHtml` (Carteira/Perfis/Dinheiro/Comportamento + Por vendedor).
  Vendedor (`pfOrbResumoVendNome`: filtro de vendedor, ou o próprio quando não é gestor). 🖨️ `pfOrbResumoImprimir` / 📄
  `pfOrbResumoPdf` (html2pdf) usam `pfOrbResumoDocHtml` (quadros + por vendedor + maiores, pararam, potencial).
- v115.2175 Resumo: "Parados" virou **Inativos (+90 dias)** + "↳ ainda cotando" (`x.cotando` = sit 'r' e cotação nos últimos 90 dias;
  filtro `_pfOrbFiltro='cotando'`; na órbita = pontinho âmbar discreto no canto do planeta, 2D e 3D `pfOrb3DTexCotando` — o Vitor
  pediu pra NÃO usar 🔥, guardar o ícone pra outra coisa). "⚪ Fora da órbita" = já compraram, +1 ano sem comprar e sem cotar há 6
  meses (`window._pfOrbFora`, montado no `pfOrbDados`). "📋 Ver inativos e perfis" (`pfOrbInatAbrir`/`pfOrbInatRender`, perfil por
  `pfOrbPerfilK`) e tabela no relatório. "❓ Explicar" (`window._pfOrbExplicar`, desligado por padrão) mostra "pra que serve" e uma
  frase por número. 💎 Não negocia = parceiro/cliente que NÃO faz negócio com a gente (não é "não pechincha").
- v115.2179 **cabeçalho enxuto** (prévia A, `docs/referencias/orbita-cabecalho/`): título "🪐 Órbita" + contadores só com ícone
  (🔴 inativos, ↳ cotando) + botões ícone 🔍 📊 ⛶ 3D ?. Os seletores (rastro, grupo, tipo, revenda, conc., cor, vendedor, estilo 3D,
  destacar, ⚙️) moram no popover "🔍 Filtros" (`window._pfOrbFiltrosAberto`, `pfOrbFiltrosAlternar`/`pfOrbFiltrosLimpar`, `_fHtml`
  montado no `pfOrbitaRender`; número = filtros ligados `_fN`; clique fora fecha). Faixa do resumo curta (sem perfis → 📊 Resumo),
  com "⚠️ R$/ano em risco" (saiu do cabeçalho).
- v115.2219 **🏷️ placa da marca em cima do planeta** (Vitor: "coloque esses vai. e o tamanho, de acordo com a proporção que o planeta
  tiver"; antes, v115.2218, eram satélites girando — ele achou feio): imagens dele em `icons/orbita-marcas/placa-<id>.png` (caseih, cat,
  mf, valtra, case, perkins; `PF_ORB_SAT` {nome, asp}); largura = diâmetro do planeta (3D sprite no lugar da plaquinha 🏛, `selC`; 2D
  drawImage acima). Automático pela concessionária (`pfOrbSatAuto`: CASE→case, CASE IH, CAT, MF, VAL, PERKINS) ou à mão no botão direito
  (`pfOrbSatMenuHtml`, `pfOrbMarcas.por[k].sat` = id | 'nenhum'). `PF_ORB_SAT_LIGADO` desliga tudo. Marca nova = imagem + linha no PF_ORB_SAT.
  Prévias em `docs/referencias/orbita-satelites/`.
- v115.2237 ("tá lento no MacBook"): os loops da órbita (2D `pfOrbDesenhar` e 3D `pfOrb3DQuadro`) desenhavam em todo quadro (120/s em tela
  ProMotion, Retina) — agora no máximo ~30/s (`st.ultDes`) e param quando a órbita sai da tela rolando (`st.foraTela`, conferido a cada 0,5 s).
  Obs.: no modo monitor 🖥️ (iframe 1920×1080 com `transform: scale`) o Mac pesa mais — tudo é redesenhado encolhido.
- v115.2247 ("deixe sempre como padrão o 2D"): a órbita abre SEMPRE em 2D (`pfOrb3DLigado` = `window._pfOrb3DSessao`; o 3D vale até recarregar);
  o `d3` do `pfOrbPrefs_v1` não é mais lido (só o estilo).
- v115.2253 (print da 3D: "essa que eu quero"): o padrão pra TODOS é a **3D** (`pfOrb3DLigado` = `_pfOrb3DSessao!==false`; sem three.js/WebGL
  cai sozinha pra 2D). Botão virou seletor "2D | 3D" com o ligado aceso (`pfOrb3DAlternar(v)`) — o antigo "◐ 2D" na 3D parecia o modo atual.
- v115.2244 ("a órbita precisa ficar gravada na visual que deixei"): 2D/3D e estilo em `pfOrbPrefs_v1` {d3,estilo,ts} (`pfOrbPrefs`/`pfOrbPrefsSet`),
  POR USUÁRIO no PF_SYNC_KEYS com merge próprio (ts mais novo vence) — volta depois do Liberar Espaço e vale em todo aparelho.
- v115.2148: balão do cliente dá pra alcançar com o mouse (`pfOrbTipEsconder` some só ~0,35 s depois; `pfOrbTipDentro` segura;
  clique = ficha `pfOrbTipClique`; `pfOrbTipPosicionar` mantém dentro do quadro). No 3D, mouse no balão = ele para de seguir o planeta.

## 🚚 Cotação de frete (atalho de texto com formulário)
- `pfFreteModalAbrir`/`pfFreteModalRender` — v115.2206 ("ta zuada essa janela"): janela de 760px com cabeçalho (✕) e rodapé
  presos e só o meio rolando (`#pfFreteModalCorpo`, guarda a rolagem ao re-renderizar), campos em grade de 6 colunas (2 no
  celular, `_estr` < 600px), volume numa linha só (Compr × Larg × Alt + Peso), botões padrão 📋 Colar print / ⬆ Carregar arquivo,
  fundo só fecha se o clique começou nele, termina acima do dock (`pfAiDockClearance`).

## Mapa de Compras — fornecedores do item
- v115.2207 BUG: nos cartões de fornecedor de cada item (`.mFornCard`, passo 1 do mapa) o nome não tinha cor e herdava o
  BRANCO do painel escuro (cartão é branco fixo) → nome com `color:#1A2B3C` fixo. Texto novo dentro de cartão de fundo fixo:
  sempre dar cor fixa também.

## 🤝 CRM (v115.2209 — Fase 1; prévia aprovada em `docs/referencias/crm/`)
- **Ficha do cliente** `pfCrmAbrir(k)` (tela cheia `#pfCrmFicha`, Esc fecha; k = chave do Painel de Clientes `pcMontarDados`:
  'c:CODIGO' ou 'r:RAZÃO'; `pfCrmChaveDe(razao,obj)`/`pfCrmAbrirPorRazao`). Abre pelo clique na Órbita (`pcAbrirFichaPorChave`),
  pelo Painel de Clientes (`pcAbrirFicha` desvia; a análise antiga fica no "📊 Análise completa" → `pfCrmAnalise`, flag
  `_pcFichaAntiga`), pela etiqueta "🤝 Ficha" no cliente da cotação e pela busca do "Meu dia".
  Esquerda: números 12m (`pfCrmNumeros`), ⏰ próxima ação, contatos do cadastro (`pfCrmContatos`), o que mais compra.
  Meio: linha do tempo `pfCrmTimeline` = eventos do CRM + `cad.anotacoes` (as da cotação) + cotações (clique abre, `pfCrmAbrirCot`)
  + pedidos (`pfCrmAbrirPed`) + títulos do Contas a Receber + RMAs + resposta do link de cadastro; filtros `_pfCrmFiltro`.
  Direita: mandar mensagem (WhatsApp via `pfWhatsAbrir` / e-mail via mailto, com ⚡ respostas prontas `pfCrmProntas`) — fica
  REGISTRADA; funil de cotações 90 dias.
- Dados: log compartilhado **`pfCrmEventos`** (logKeys + lista de sync) — SÓ ACRESCENTA (`pfCrmAdd`): tipos nota/ligacao/whats/
  email/prox{data}/feito{ref}. Próxima ação aberta = "prox" mais novo sem "feito" (`pfCrmProxAtual`). Nunca editar evento.
- **☀️ Meu dia** = aba em Vendas (`pfCrmMeuDiaRender`): retornos combinados (atrasados/hoje/7 dias), cotações pra cobrar
  (2–30 dias sem virar pedido, maiores primeiro, 💬 Cobrar `pfCrmCobrar`), clientes pra contatar (v115.2339: "ligar" virou "contatar" na tela — Registrar contato, ✔ Fiz contato; o tipo do evento continua `ligacao`) (sumindo = dias > 1,5× o
  intervalo e ≥30; inativo que ainda cota; crescendo ≥ +50%; título vencido). Vendedor vê a carteira dele; gestor escolhe.
- Próximas fases (decidir com o Vitor): WhatsApp API oficial (Meta) com conversa dentro da ficha; caixa de e-mail ligada
  (Microsoft 365 ou Google); IA resumindo a conversa; pesquisas com o cliente (ver pedido de 06/10).

## 📣 Chegou — oferecer pros clientes (v115.2223; opção B da prévia `docs/referencias/chegou-oferecer/`)
- `pfChegouAbrir(dias,fv)` / `pfChegouRender`: janela (z 99990) com UMA mensagem por cliente com tudo o que chegou da linha dele.
  `pfChegouCalc(dias,fv)` cruza `pfChegadasEventos` (3/7/15 dias, sem repetir código+marca) com `pcMontarDados`: prioridade 1 ⏳
  aguardando (`meAvise_lista` com `nome_cliente` → `pfCrmChaveDe`), 2 📄 cotou e não levou (90 dias, `_pcFech` falso), 3 🔁 já comprou o
  código (pedidos 12 meses), 4 🏷️ compra a marca (2+ itens da marca em 12 meses; vem DESMARCADO). Contato `pfChegouContato` (wa do
  Avise-me > contatos do cadastro); texto `pfChegouMsg` (editável; dá pra tirar peça da mensagem, `pfChegouItem`).
- Envio `pfChegouEnviar(k, whats|email|copiar)` → `pfWhatsAbrir`/mailto + `pfCrmAdd({origem:'chegou', refs})` (mostra "✔ enviado");
  rodapé "💬 Próximo: cliente (n de N)" manda um por um. Filtro Minha carteira / Todos (gestor). Entradas: botão no painel do sino
  "Chegaram recentemente" e faixa verde no ☀️ Meu dia (`pfChegouFaixaHtml(fv)`, últimos 3 dias).
- v115.2224 **conversão por cliente** ("cada cliente eu preciso enviar com o código da linha que ele trabalha"): `pfChegouConvIdx` lê as
  `conversoes` {ref,linha} das fichas das peças que chegaram (cache 60 s) → `c.opts` (nosso + conversões; conversão também casa histórico).
  `pfChegouCodPara(r,x)`: escolhido à mão (`st.conv[k|i]`, select na linha da peça, `pfChegouConvSet`) > o código que ESSE cliente usou
  nessa peça (`codigoOriginal` da cotação/pedido ou a conversão que casou — "o que ele usa") > a linha que ele mais usa
  (`pfChegouLinhasCli`: `idLinha` dos códigos dele em 12 meses, sem GENÉRICO — "linha dele") > o nosso. A mensagem e o CRM usam o escolhido.

## 📋 Pesquisas com clientes (v115.2211; prévias em `docs/referencias/pesquisas/`)
- Vendas → aba **📋 Pesquisas** (`pfPesqRender`): 📊 Resultados (NPS da pergunta `nps`, média/distribuição de notas e estrelas,
  barras das escolhas, comentários, ⚠️ insatisfeitos ≤6, 🍀 sorteio `pfPesqSortear` gravado em `pfPesquisas_v1.sorteios`),
  💬 Enviar (clientes do cadastro filtrados; cada envio = `formulario_links` tipo `pesquisa`, 30 dias, prefill = modelo +
  cliente + tipo — `pfPesqCriarLink`; WhatsApp `pfWhatsAbrir` com `m.msg` {nome}/{link}/{incentivo}; "👁 Testar como cliente"
  `pfPesqTestar` sem gravar), 📋 Respostas (+ **importar Excel do Microsoft Forms** `pfPesqImportarForms`: casa colunas pelo
  `alias`/texto da pergunta — cabeçalho idêntico > começo > trecho —, texto livre de marcas/estado vira opção pelos apelidos
  `PF_PESQ_APELIDOS`/`PF_PESQ_UF`; cliente por e-mail/telefone/nome `pfPesqAcharCliente`; sem cliente → "ligar ao cadastro",
  guardado em `pfPesquisas_v1.ligacoes`), ✏️ Modelos e perguntas (editor `pfPesqModelosHtml`, só gestor/admin; prévia ao vivo
  por tipo de cliente; 📚 listas prontas `PF_PESQ_LISTAS`).
- Modelos (`pfPesquisas_v1.modelos`, compartilhada): `forms_perfil` = a "Pesquisa de Perfil Comercial" do Forms do Vitor (24
  perguntas, com `alias` = cabeçalho do Excel) e `apres_conhecer` = "Conhecer você melhor (modelo da apresentação)" montado
  pelo sistema (blocos por tipo + NPS + estrelas + brinde/sorteio). Pergunta `{id,txt,tipo(uma|varias|lista|nota10|estrelas|
  curto|texto|numero),opcoes,outra,obrig,tipos[revenda|consumo|servico] (vazio=todos),nps,alias}`; o formulário pergunta "Sua
  empresa é:" (já marcado pelo `pfTipoCli` do cadastro) e mostra só o bloco daquele tipo.
- Página pública: `pfFormClienteBootstrap` → `pfPesqFormRender` (mesmo HTML da prévia, `pfPesqFormHtml`); envio grava
  `formulario_submissoes` dados {tipo:'pesquisa',modeloId,tipoCli,respostas,codigo do brinde}; chegada
  `pfPesqReceber` (em `pfFormClienteChecarSubmissoes`) → log **`pfPesqRespostas`** (e envios em **`pfPesqEnvios`**), os dois
  só-acrescenta nos logKeys.
- CRM: bloco 📋 Pesquisa na ficha (última resposta, nota, escolhas, "Ver todas", "📋 Mandar pesquisa" `pfPesqEnviarDaFicha`),
  eventos na linha do tempo, e nota ≤6 nos últimos 60 dias entra em "📞 Clientes pra ligar" do Meu dia.
- v115.2296 BUG ("o link abre isso mesmo?" — busca no Google): o "🔗 Link" da aba Enviar copiava a MENSAGEM inteira; agora copia só o
  endereço `?f=` (a mensagem pronta continua no 💬 Enviar). Pesquisa nova sem perder a atual: ✏️ Modelos e perguntas → ➕ Nova pesquisa / 📄 Duplicar.
- v115.2211 Ficha Técnica: a busca procura também em TODOS os campos (motor, transmissão, eixos…), palavra por palavra.

## 🗂️ Abas no topo (v115.2212 — etapa 1; prévia em `docs/referencias/area-tecnica-abas/`)
- Barra `#pfAbasBar` dentro do `#pfTopBar` (`pfAbasBarRender`, chamada também depois de todo `pfNavigate`): cada card da
  **Área Técnica** e das **Ferramentas** abre numa aba e a tela fica VIVA (o elemento de verdade vai pro `#pfAbasPool` /
  `#ferrTabsPool`) — trocar de aba não perde busca, item aberto, rolagem nem formulário. ✕ fecha; ＋ (`pfAbasMenu`) lista os
  cards das duas áreas (`window._pfAbasCat` {at,ferr}, preenchido pelos `mkCard`; `pfAbasCatColher` desenha o menu escondido
  se ainda não foi aberto). Abas não sobrevivem ao F5.
- **Alt+Q / Option+Q** = próxima aba (segurando o Alt aparece o seletor; Shift+Q volta; soltar o Alt abre; Esc cancela).
- Área Técnica: `window._atTabs`/`_atAtivo`, `pfAtAbrir(atalhoId,titulo,icone,fn)` (o card e o atalho 📌 do dock passam por
  ela; `PF_AT_SEM_ABA` = cards que só abrem janela), `pfAtIr`, `pfAtFechar`; `areaTecnicaRender` começa com `pfAtGuardarAtual()`
  (o "← Voltar" guarda a aba). Saiu do `PF_SNAPSHOT_VIEWS`; sair da AT e voltar pelo dock reabre a última aba (`_atUltima`).
- Ferramentas: o `_ferrTabs` de sempre; abrir a mesma ferramenta = volta pra aba dela; `ferrRender` (← Voltar) não desenha
  mais o menu DENTRO da aba.
- v115.2218 BUG: a aba, o menu ＋ e o seletor Alt+Q mostravam o ícone ORIGINAL do card; agora `pfAbasIcone(título, original)` usa o
  escolhido pelo Vitor (`pfIconOverrides`, chave `pfAtalhoSlug(título)`), igual ao card/dock; título interno da Ficha Técnica também.
- v115.2241: o fechar de cada aba é o ✕ padrão (`pfXGlossyHtml(16)` no `.pfAbaX`).
- **Etapa 2 (v115.2485)**: Vendas, Compras, Cadastros e Logística também viram aba (`window._pfTelaTabs`, tipo 'tela'). `pfTelaAbaAtual()` descobre a tela
  (Vendas = `_vendasMainTab` ≠ menu; Cadastros = `_cadGrupoAtivo` + `cadTab`; `PF_TELA_ABAS` dash/mapa/solicitacoes/pedido_compra/logistica/mapa_comercial) e
  `pfTelaAbasTick` (0,6 s) cria a aba ao entrar; `pfTelaAbaIr` volta (tela + sub-aba), `pfTelaAbaFechar` (se ativa, volta pro menu da área); ＋ ganhou Vendas/
  Compras/Logística/Cadastros (`pfTelaAbasMenuHtml`). Essas telas já moram em containers próprios (não vão pro pool). Tela nova nessas áreas → `PF_TELA_ABAS`.
  BUG junto: a lista de mapas esconde a `#pfTopBar` (inline) e ninguém mostrava de volta — o `pfAbasBarRender` mostra de novo fora do Dashboard.

## 👁 Ocultar card / 🚧 em construção (v115.2250; capturas em `docs/referencias/cards-ocultar/`)
- Todo card passa pelo `pfAtalhoPinHtml` → `pfCardOlhoHtml(id)`: 👁 e 🚧 (ícone `icons/pack/pf-icon-036.png`) só aparecem pra
  vitoregee@gmail.com (`pfEhVitorGmail`; a conta da Triex dele NÃO — pedido dele). `pfCardOlhoToggle(id, 'constr'?)` grava
  `pfCardsOcultosTodos` {ids, constr, ts} (compartilhada, ts mais novo vence). Oculto: some pros outros (marcador `.pfCardOcultoOutros`
  + CSS `:has`) e sai da barra de baixo; em construção: todos veem com a faixa "Em construção" (contorno âmbar), continua abrindo.
- **Alt+S / Option+S** (v115.2252 — no Windows o Alt+Espaço é do próprio Windows; Option+Espaço e Ctrl/⌘+K também abrem) = busca de funções (`pfBuscaFAbrir`, estilo Spotlight): telas (`PF_BUSCAF_TELAS`), abas de Vendas,
  2 cards de Cadastros e todo card do `_pfAjudaMeta` (desenha AT/Ferramentas/Compras escondido na 1ª vez). Card oculto não aparece pros
  outros. Funcionalidade nova com card → já entra sozinha se usar `pfAtalhoPinHtml`; tela nova → acrescentar no `PF_BUSCAF_TELAS`.

## Leitor de Peças — formato do JBoss (v115.2255)
- `PF_LP_JBOSS_NOVO=false` (Vitor: "deixa como era antes, o modo antigo vai voltar; essa não deu certo"): sem coluna MARCA (JBOSS) e
  sem "Marcar todas as marcas"; Copiar = CODIGO/QUANTIDADE/DESCRICAO (tab); Baixar = `lista_pecas_<data>.xls` só código + qtd, sem
  cabeçalho. O modo da v115.2048 (LP_JBOSS_COLS, 1 linha por marca) continua no código — `true` liga de novo.
- v115.2328 ("aquela nova planilha do JBoss, configura dessa maneira no leitor" — print "XLS Aviso (Conversão e Mudança)"): `PF_LP_JBOSS_CONV=true`
  → Copiar e Baixar saem no modelo novo: cabeçalho `LP_JBOSS_COLS` + 1 linha por peça (código em CODIGOINTERNOMANUAL, QUANTIDADE; marca VAZIA = o JBoss
  importa todas as marcas e procura nas conversões) — `lpLinhasJbossConv`/`lpPlanilhaJbossConv`, arquivo `ITENS_PEDIDOS_<data>.xlsx`, código como texto.
- v115.2342 BUG ("pq isso no leitor?" — "image dimensions exceed max allowed size: 8000 pixels"): copiar linhas do Excel põe TEXTO + FOTO das células na
  área de transferência; o 📋 Colar print mandava a foto (400 linhas = >8000 px). Agora tabela com TAB e cabeçalho "Cód" vira planilha (`lpColarTabelaDoClipboard`
  → `lpLerExcel`, sem IA); toda imagem do Leitor passa por `lpImgLimitar` (7900 px, ou 1950 com >20 imagens no pedido — limite da API); planilha sem coluna
  de quantidade (TECFIL) entra com qtd 1. BUG junto ("botão bugado"): o Colar print ficava VAZIO depois do clique (`textContent=''`) — volta o innerHTML.

## Botões duplos / PDF (v115.2252)
- "Botão duplo" (setinha ▾ colada) do Leitor de Peças e da Cotação SAIU: os 2 botões padrão (📋 Colar print + ⬆ Carregar arquivo) e o
  Carregar arquivo aceita planilha também (`pfEhPlanilha` → `lpLerArquivoAuto` / listener do `#vendasFileInput` → `vendasLerExcel`).
  Os de PDF com menu (Ranking, Avisos, PDF pro cliente, Cálculo NF) ficaram, com a setinha na MESMA cor do botão.
- Páginas de relatório em aba nova (Ranking, Solicitação de Compra) ganharam "⬇ Baixar PDF" direto em Downloads
  (`pfPdfBaixarScriptHtml(nome, sel)`, html2pdf na própria aba) além do 🖨 Imprimir. PDF do cliente baixa com o nome `cotacao-<nº>.pdf`.
- Órbita: "↺ Ver tudo" no cabeçalho quando tem filtro e "↺ Zerar filtros" sempre no popover (`pfOrbFiltrosLimpar` zera também o
  filtro do resumo, rastro 30 dias e zoom). Carlos Candis = role `gestor` em `profiles` (vê a carteira toda; pfVR2PodeGeral).

## 📖 História das marcas + 🎬 vídeos no banner (v115.2345; prévia `docs/referencias/historia-marcas/`)
- Vitor: "pegue a história de cada marca… banner como notícia… precisa ser verdadeira, com fotos, logo" + "pode contar inclusive das que a Triex não
  trabalha" + "deixar o espaço das marcas pros vídeos… shorts… cabe 2 telas" + "você procura e me manda pra aprovar e joga nas notificações".
- `data/historia-marcas.json` (15 marcas, pesquisadas com fonte, 3 perguntas de quiz cada; `logoUrl`/`fotoUrl` = Wikimedia Special:FilePath) e
  `data/videos-sugeridos.json` (37 vídeos do YouTube, 15 Shorts), carregados 1x por `pfHistCarregar`. Marca nova = item no json (fatos com fonte).
- Banner (`pfNoticiasRender`/`pfBannerHtml`): a cada 3 notícias entra 1 história (`pfHistHeroHtml`, rodízio pelo dia); notícia de marca sem foto ganha
  cor + logo (`pfHistMarcaNoticiaFundo`, `pfHistPorNome`); a coluna da direita = vídeos APROVADOS (`pfVideosLateralHtml`: 2 Shorts lado a lado ou 1 deitado;
  sem aprovado = notícias de marca, `pfBannerLateralHtml`, que também passam pro banner principal quando tem vídeo). Player `pfVideoAbrir` (youtube-nocookie).
- História completa `pfHistAbrir` (logo, fotos, linha do tempo, 🇧🇷, curiosidade, vídeos da marca, fontes); só o Vitor: logo/foto por 📋 Colar print /
  ⬆ Carregar arquivo / Ctrl+V (`pfMidiaGravarArquivo`: logo PNG 360 px em dataURL; foto 1400 px no Storage `ferramentas-arquivos/marcas/<id>/`).
- Compartilhadas: `pfMarcaMidia_v1` {por:{id:{logo,fotos[]}},ts} e `pfVideos_v1` {por:{ytId:{st:ok|nao}},extras[],ts}. Barra de notificações 🎬 `midia`
  (só o Vitor, conta = vídeos sem decisão + marcas sem logo/foto, `pfMidiaPendContar`) → `pfMidiaPendAbrir` (aprovar/recusar vídeo, colar logo/foto,
  ➕ vídeo pelo link `pfVideoAdicionar`).
  v115.2347 BUG ("não consigo subir o vídeo"): a maiusculização global (`aplicarMaiusculas`) virava o link em MAIÚSCULA e o código do vídeo (sensível
  a maiúscula) quebrava.
  v115.2350 ("como eu edito? está sobre rolamentos, mas é motor"): ✏️ Editar em cada vídeo (pendências 🎬 e player, só o Vitor) → `pfVideoEditar`/
  `pfVideoEditarGravar`: título, linha (`PF_VID_LINHAS`, + Óleos) e formato Short/deitado em `pfVideos_v1.ed[id]` (aplicado no `pfVideosTodos`). A lateral
  mostra 2 Shorts lado a lado só com 2+ Shorts aprovados. O 8ElIpVd9E2Y do json estava descrito como rolamento (é óleo diesel) — sugestões podem vir erradas.
  v115.2351 ("o algoritmo não está muito a minha cara" → C + D): `pfVideosLateralHtml` = 🆕 NOVIDADE (aprovado há < `PF_VID_NOVO_DIAS`=3 dias fica sempre,
  1º da dupla / deitado alterna) + 📅 ASSUNTO DO DIA (`pfVideosTemaHoje`: linha pelo dia entre as que têm aprovado; dupla do tema, com 1 só ele fica fixo e o
  par gira; deitado só entra se for do tema).
  v115.2353 ("por que você não consegue colocar os logos?" — o sandbox bloqueia Wikimedia, só o navegador dele baixa): fotos das 10 marcas sem foto achadas por
  busca + logo da Carraro redesenhado em SVG do print dele (`icons/marcas/carraro.svg`, arquivo do próprio site) (endereços Special:FilePath no json, sem conferir a imagem). Foto que não carregar volta pro 🎬 como "falta foto" (`pfHistImgFalhou`).
  v115.2354 ("aqui não tem logo" — lista de notícias da home): `pfNoticiaMarcaTile` usa o LOGO da história da marca (quadrinho branco, `pfHistPorNome`);
  sem história/logo que falha = quadrinho colorido com o nome (FPT ainda não tem história).
  v115.2355 BUG ("cadê os logos?"): a lista desenhava ANTES do json das histórias chegar e o `pfHistCarregar` só redesenhava o banner — agora redesenha a lista também.
  ("tem que ser ou as fotos das notícias ou os logos"): quadrinho = logo da história > logo colado da marca da notícia (`pfMarcaMidia_v1.por['n:<MARCA>']`,
  `pfNotMarcaChave`) > foto da história; marca de notícia sem história nem logo (FPT) entra no 🎬 com Colar print/Carregar arquivo direto na linha.
  v115.2352 ("pesquisa de novo… de preferência em português"): +81 sugestões (69 em pt, 25 Shorts pt) no topo do json, campo `idioma` (🇧🇷/🇺🇸/🇪🇸 na lista do 🎬). Etiqueta no card (`pfVideoCardHtml(v,vert,etq)`). Troca a cada 25 s (`_pfMarcasIdx`). Agora link (http/www), `type=url` e `data-pf-minusc` ficam de fora; `pfVideoIdDaUrl` aceita maiúscula/`live/`. Quiz com prêmios = `PF_FUNC_IDEIAS` (pra depois).
- **Coluna "%" da cotação** (Vitor: "precisa sempre ser do custo lá da margem"): `vendasPctDaVenda` = margem LÍQUIDA da Calculadora (mesma conta do
  `vendasCalcVenda`); digitar o % calcula o preço por `vendasCalcVenda(custo,uf,%)`. Custo 100, SP, 21% = R$ 140,58 = 21%.

## 🔎 Varredura de erros (v115.2344 — "faça uma varredura… erros nos detalhes")
- **Carimbo automático no salvar** (`pfCarimbarMudancas`, dentro do `pfSafeSetItem`, fora da sync = `!window._pfPullGravando`): item de lista com id que
  mudou ganha `tsMod=agora`; objeto com `ts` (ou em `PF_CARIMBO_OBJ_KEYS`) que mudou ganha `ts=agora`. Resolveu edições que a sync desfazia (etapa do
  pedido de venda, revisão da solicitação, foto da Solicitação de Fotos, anotação do cliente, transportadora, ofertas, config Órbita/Pesquisas…).
  Merge genérico compara em ms (`tsMod||ts||data`, data ISO convertida — main e worker); `pfMergeProdutosArr.tsDe` e os juntares especiais
  (`pfTsItem`) contam o `tsMod`. Importar planilha de produtos NÃO apaga mais foto/desenho/conversões (só entra o que veio preenchido, id mantido).
- Cotação: id novo único (`V-ano-<base36>`); gravação acha por id (número só p/ antiga sem id); demonstração numera 900001+; fechar sem mudar
  NÃO grava (`aoFechar`); `data`/atendente ficam os da criação, alteração em `tsMod`; desfazer mantém num/nr; PDF/e-mail com `v.num`; seleção do
  PDF por item; `vendasNumBR` aceita "1.500" e "R$ 150,00"; qtd atualiza resumo e autosalva; UF do cliente sem estado = SP; busca de cliente
  sem acento + fantasia + CNPJ só dígitos; `pfVR2ClienteCad` com índice 5 s; ler lista com IA (`vendasLerArquivo`) 8000 tokens + erro claro.
- Esc geral (`pfEscFecharJanela`, `PF_ESC_FECHAR`): ignora avisinho sem botão/opacity 0 e o selo da demo; janela com 2+ campos digitados ou
  textarea pergunta antes; chama o fechar próprio (alarme para de apitar, colunas do Excel resolvem, 3D libera WebGL). Ficha do CRM não fecha
  com janela por cima. Fundo de tela cheia só fecha se o clique COMEÇOU no fundo (listener geral de click em captura).
- `pfColarPrintLer` (Colar print da cotação/Mapa): tabela copiada do Excel vira planilha/texto, imagem reduzida (`lpImgLimitar`), mensagens em pt.
  `pfErroAmigavel` dentro do `pfAlert` traduz erro técnico em inglês. `ccDesenhoFamSalvar` (o "Trocar desenho" da família tinha o mesmo nome do
  desenho do item). Paste das janelas Cardan não acumula. Título "Ferramentas" no topo; Dashboard sem planilha mostra o upZone; Voltar solto
  não pinta a ferramenta inteira de escuro; Órbita sem 3D marca 2D; `ftSeedIfNeeded` lê pelo pfSafeGetItem.
- **Ficou pra depois** (lista no resumo da conversa): coluna "%" da cotação mostra margem bruta (≠ margem líquida do cálculo); celular 390 px quebra
  home/cotação; colunas MARGEM/AÇÕES somem em 1280; abas do topo sem rolagem; modo escuro (2 linhas, Painel de Clientes); janelas fora do padrão
  (Nova RMA, Lembrete, "×" das abas de cotação/ferramentas, cabeçalhos claros do Assistente/PDF do cliente); corrida da sync (grava sem reler).

## Barra de notificações rola (v115.2343)
- Vitor: "essa barra de notificações deveria rolar pra cima e pra baixo, caso tenha muitas". `pfAvisosRailAjustar` (MutationObserver no rail,
  resize e a cada 3 s): se os ícones não cabem entre a `#pfTopBar` e o dock (`pfAiDockClearance`), o `#pfAvisosRail` ganha `.pfAvisosRolando`
  (top/bottom fixos, overflow-y, sem barra visível, zoom do hover 1.12 em vez de 2x) e degradê na borda que tem mais (`pfAvisosRailBordas`).

## Painel de Tarefas da home (Timer/Pendências/Lembretes)
- v115.2278 BUG ("está atrás dos ícones"): o painel (`pfPainelTarefasRender`) se posiciona pela borda da coluna de avisos
  (`pfAvisosRailDireita()`, conta o ícone mais largo); um ResizeObserver no `#pfAvisosRail` (criado em `pfAvisosMonta`) redesenha o
  painel sempre que a coluna aparece/alarga — antes calculava 1x e ficava por baixo dela.

- v115.2308 ("não é cada computador, tem que ser cada usuário"): Timer/Cronômetro salvo POR USUÁRIO em `pfTimerEstado_v1` (PF_SYNC_KEYS,
  linha do usuário; `pfTimerSalvar`/`pfTimerRestaurar`, uid no estado; rodando = conta pelo `fimEm`/`crIni`; pull: o mais novo vence).
  Pendências pessoais (`pfPendenciasPessoais`) e Lembretes (`pfLembretes`) já eram por usuário e sincronizam entre computadores.
- v115.2356 BUG ("quando eu ajusto o tamanho de cada parte não está salvando"): a divisória Pendências × Lembretes (`_pfPainelSplit`) ficava só no
  navegador e o Sair limpa tudo. Agora também em `pfPainelPrefs_v1` {split,ts} por usuário (PF_SYNC_KEYS, merge próprio no pull, mais novo vence).

## Dashboard por baixo da tela inicial (v115.2300)
- BUG (iPad: "o dash tá aparecendo por baixo"): o `initUserUI` (depois do login) fazia `pfSetActive('dash')` com a tela inicial aberta →
  `pf-view-dash` no body e a regra `body.has-data.pf-view-dash #dash{display:block!important}` ligava o Dashboard embaixo da home (página
  640 → 2.100 px, rola no iPad). Agora com `#pfHomeSplash` visível / sem tela escolhida = `pfSetActive('home')`; senão mantém a tela atual.
- Obs.: existem DOIS motores de arrastar janela (um perto do `pfCotacaoAjudaAbrir`/`clicavel(t,janela)` e o IIFE com `INTERATIVO`).

## Dock — botão "⋯" (v115.2220)
- Os botões do canto direito do dock (🎓 apresentação, 🖥️ monitor, tema, 📌 auto-ocultar, usuários, pendências, avatar, sair) ficam
  dentro do `#pfDockMaisPop` (coluna que abre PRA CIMA) e aparecem só ao clicar no `#pfDockMaisBtn` (`pfDockMais(ev, abrir)`; fecha ao
  clicar fora, num botão dela ou Esc; com ela aberta o auto-ocultar não esconde a barra — `window._pfDockMaisAberto`). Botão novo
  desse canto: colocar DENTRO do `#pfDockMaisPop`. Capturas em `docs/referencias/dock-mais/`.

## Janelas arrastáveis (v115.2221)
- Pedido do Vitor: "mover e arrastar todas as janelas". Jeito GERAL (IIFE antes do `pfDockMais`): segurar a faixa de cima (44 px) e
  arrastar. Janela = o ancestral mais de fora que é fixed (sem cobrir a tela), absolute com sombra (menus/popovers) ou o cartão dentro
  de um fundo fixo de tela cheia (modais). Move com CSS `translate` (não mexe no `transform`); só arrasta depois de 5 px e engole o
  clique final; não deixa a faixa sumir da tela. Fora: dock, barra de cima, botão da IA, campos/botões/links/canvas e `[data-pf-no-drag]`
  (usar esse atributo se alguma janela nova não puder ser arrastada).
- v115.2295 BUG ("quando vou no X pra fechar fica uma seta pra cima/baixo/direita/esquerda"): o ✕ padrão (img dentro de span onclick) ganhava o
  cursor de MOVER. Agora `[onclick]`, img/svg e o que tem cursor pointer (`maozinha`) ficam fora do arrasto; o img do `pfXGlossyHtml` tem cursor pointer.
  Obs.: existem DOIS arrastadores (v115.2070 perto do `vendasAtualizarResumo` e v115.2221) — mexer nos dois se precisar.

## ⏱️ Tempo das cotações (v115.2180)
- Medição automática (`pfCotTempoTick`, a cada 10 s): conta só se a cotação aberta tem item, a tela da cotação está à vista
  (`#vendasCodInput` visível), a aba está ativa e houve clique/tecla nos últimos 90 s (`_pfCotUltAcao`). Acumula em
  `window._venda._tempoNovoSeg`; o `vendasSalvarCotacaoReal` (inclusive autosave) SOMA no `cot.tempoAtivoSeg` e zera; `cot.inicioEm`.
- Relatório: Ferramentas → ⏱️ Tempo das cotações (`ferrCotTempo`, períodos 1/7/30/90 dias, por vendedor; quem não é gestor vê
  só as suas): cotações, por dia, tempo médio/mediana, tempo em cotação/dia (% de 8 h). Base pro argumento da apresentação
  ("mais da metade do dia não é cotação").

## 📖 Catálogo sem código / link pro cliente (v115.2181)
- Área Técnica → 📖 Catálogos de peças (`pfCatEnvAbrir`; abas 📚 Catálogos / 📥 Recebidos). Carrega o PDF (pdf.js, SEM IA) e
  `pfCatEnvLerPagina` lê cada página no formato Carraro (desenho em cima, tabela "Pos. Ref. Q.ty Descrizione Description Kit
  Note", rodapé "TAB."): coluna pelo CENTRO do texto (títulos centralizados), qtd grudada no italiano separada, números do
  desenho com posição (fração cx/cy — clicáveis sem marcar à mão), aviso se tiver número com cara de código no desenho.
  Cabeçalho "20.22 ref 139721" vem em pedaços fora de ordem (junta pela posição). Tradução `pfCatEnvTraduz`
  (`PF_CATENV_DIC` eixo/transmissão + francês, depois `PF_CATPDF_DIC`, termo + resto "BOLT M12X45"→"PARAFUSO M12X45";
  ✏️ salva em `catpdf_traducoes_v1`). Kits (`pfCatEnvKits`): coluna Kit = código do kit → `kitPai`/`kitInclui`
  (aceita o erro 667693 = 66769); `pfCatEnvKitSelo` lista o que vem dentro; clicar no kit acende as peças dele.
- Guardado em `pfCatEnv_v1` {por:{id:{titulo,marca,modelo,ref,grupos[{id,nome,img,ar,nums,itens}],links,pdfPath}},base}
  (compartilhada); desenho PNG público em `ferramentas-arquivos/c/<id>/<g>.png` (caminho neutro), PDF original privado em
  `cadastro-clientes/interno/catalogos/<id>.pdf` (📄 PDF original = URL assinada). Tela interna: código, kit, saldo
  (`pfCatEnvSaldo`, tenta sem zero à esquerda), ➕ Cotação com as marcadas.
- Cotação: etiqueta 📖 grupo nº (`pfCatEnvEtqHtml` em `vendasEtiquetasHtml`, índice `pfCatEnvIdx`) abre o desenho POR CIMA
  (`pfCatEnvPopup`, "➕ Adicionar na cotação" entra na cotação aberta); peça de kit = "🧰 kit X · saldo" (laranja forte =
  sem saldo avulso e o kit tem); item que É kit = "🧰 kit com N peças" (lista no title).
- **Link SEM NOME** (o cliente pode repassar pro cliente dele): página separada `c.html?k=` (título "Catálogo de peças",
  nada de Triex/PartsFlow, leve). `formulario_links` tipo `catalogo`, cliente_ref = id do catálogo, prefill SÓ com desenho,
  nº, descrição, qtd e nº do kit (NUNCA código). Antes de ver: marca/modelo/ano da máquina + FOTO (sobe em
  `cadastro-clientes/<link>/`) → submissão `dados.tipo='acesso'`; pedido → `dados.tipo='pedido'`, itens {g,i,q}. No celular
  abre ampliado (números muito juntos no diferencial). Peça de kit → escolhe "só a peça" ou "o kit completo".
- v115.2232 BUG "➜ Abrir como cotação" (`pfCatEnvPedidoCotacao`): o cliente do link entrava só com o nome (UF vazia → seletor mostrava SP
  mas o cálculo usava ICMS 12%; margem geral). Agora passa por `vendasSelecionarCliente` (UF + margem do cliente); link sem cliente
  abre em SP e pede pra escolher o cliente. `vendasAbrirModal` sem uf = UF do cliente ou 'SP'.
- v115.2231: o que chega pelo link também vai pra **barra de notificações** (📖 Pedido pelo catálogo; log `pfCatPedEventos`,
  `pfCatPedEventoAdd`; painel abre a aba 📥 Recebidos) e o `c.html` NÃO pede mais nome/telefone (o link é repassado pro cliente do
  cliente — o Vitor não pode "atravessar"); só observação.
- v115.2377 **peça marcada no desenho** (Vitor: "na cotação quero ver no catálogo onde o item trabalha… as que trabalham perto"; A+B da prévia
  `docs/referencias/catalogo-marcado/`): `pfCatEnvLugares(cods,serie)` (pfCatEnvIdx, série buscada primeiro) → A = `pfCatEnvOndeHtml` (miniatura com anel laranja
  `pfCatEnvMarcasHtml` + "Ver as peças do grupo", ‹ › entre lugares) no Alt+B e na ficha do produto; B = `pfCatEnvNumEtqHtml` "📖 nº" nas linhas da busca
  Série/Modelo. `pfCatEnvPopup` agora z 100050 (por cima do Alt+B/busca). Em 21/10/2026 só existia 1 catálogo (Eixo dianteiro 20.16): W20 sem desenho.
  D (desenhos do Alimentar sem posição) NÃO feito — hoje não há desenho do Alimentar fora dos catálogos; o Alimentar nem guarda o nº do item.
- v115.2378 **W20E = referência de testes** (Vitor: "vamos fazer tudo em cima da W20… nos catálogos que temos dela"): os catálogos da W20E entraram pelo
  Importar Catálogo de Cadastros (só lista, SEM desenho/PDF no banco) → precisa subir de novo no 📖 Catálogos de peças com a REF = série que já existe
  (13.HR28443-501 / 12.1HR28421-503 / 260009 + modelo 176/413 ou 176/414). `pfCatEnvMandarAplic` agora NÃO duplica: peça que já está na série+marca (qualquer
  componente/máquina) = mesma aplicação (`flatPeca`); peça nova herda componente/máquina mais comum da série (e do MESMO modelo — os 2 eixos têm série 260009),
  `catGrupo` = grupo do catálogo. `pfAplicArrumarW20E` (no `pfAplicJuntarSemModelo`): componente com as letras de TRANSMISSAO → "TRANSMISSÃO"
  (TRASNMISSÃO/TRANSMSISÃO, 35 peças) e DANA "W20E" sem marca → CASE. Banco em 21/10: 176/413 = EIXO TRASEIRO e 176/414 = EIXO DIANTEIRO — **TROCADO na v115.2535** (Vitor 05/11: "vamos manter da planilha"): 176/413 = DIANTEIRO e 176/414 = TRASEIRO (`pfAplicW20eLados`, `PF_W20E_LADO`: aplicações, fichas, catálogos e descrições "- EIXO …").
- v115.2379 **porta única pra subir catálogo** (Vitor: "somente 1 lugar para subir catálogos… lá já serve para tudo"; "por enquanto só eu subo"; "cardan pode
  colocar junto"; prévia `docs/referencias/catalogo-unico/`): 📖 Catálogos de peças → "📥 Subir catálogo" (`pfCatSubirAbrir(tipo,alvo)`, só `pfCatPodeSubir` = Vitor):
  `PF_CAT_TIPOS` pdf (→ `pfCatEnvImportar`) / print (→ Alimentar) / lista (→ Importar Catálogo de Cadastros) / cardan (LNG `ccImportarLngAbrir`, Spicer
  `ccSpicerAtuAbrir`) / excel (Catálogo PDF → Excel). Marca/modelo/série com datalist das séries existentes (`pfCatSeriesExistentes`, 8 s) e aviso
  `pfCatSerieInfoHtml` (✅ já existe e junta / ⚠ você quis dizer — Levenshtein `pfCatDist` / 🆕 nova); `pfCatSerieLigar` põe o mesmo aviso nos campos do
  import do PDF e do Alimentar e preenche com `window._pfCatSerieAlvo`. Os outros botões de subir (Aplicações, Guia Perkins, faixas LNG/Spicer) abrem a
  central (`pfCatCentralAbrir`); o "📥 Importar Catálogo" de Aplicações saiu. Lista "Séries só com a lista de peças" (`pfCatSemDesenhoHtml`) → 📥 Subir o desenho.
- v115.2380 **catálogo ZF** (Vitor mandou o MT-B 3065 4475 058 052): `pfCatEnvZFLerPagina` (página "Figura" = nº 02.010… em TEXTO com posição → clicáveis;
  "Tabela" = Item|Qtd.|Componente|Nº ZF|Nº <montadora>|Jogos de Reparo; última página "Item|Nº ZF|Observação" = ANTIGO:) → `pfCatEnvZFMontar` (grupo = figura +
  tabelas seguintes; linha de continuação vai pro grupo cujo desenho tem o nº ou o prefixo; nome pelas peças `pfCatEnvZFNome`) → `pfCatEnvZFPrevia`. Código SEM espaço
  (igual ao cadastro/Aplicações), série = Nº ZF do cabeçalho (10 dígitos); nº da montadora + antigos = `x.conv` → conversões da ficha nova; '*' = jogo de reparo, 'op'
  = opcional (obs). Salvar corta o branco do desenho (`pfCatEnvAparar`, remapeia os nº). Posição vem da série que já existe (equip TRASEIRO/DIANTEIRO).
- Chegada: `pfFormClienteChecarSubmissoes` → `pfCatEnvReceber` → `pfCatPedidos_v1` + pendência; 📥 Recebidos mostra foto,
  máquina, itens com código/saldo, "➜ Abrir como cotação" (`pfCatEnvPedidoCotacao`) e "✅ Conferi — gravar como aplicação"
  (`pfCatEnvGravarAplic`: máquina = veiculo/marcaVeiculo, eixo = marca/modelo/série, grupo = equip, em todas as peças).
- v115.2182 **catálogo vale pro sistema todo** (Vitor escolheu a opção A): ao salvar, `pfCatEnvMandarAplic(cat)` faz o mesmo que o
  📥 Alimentar pra todos os grupos — aplicação {marca, modelo, série = ref., equip = grupo, qtd} em `APLIC_KEY` + fichas (card da
  série em Aplicações — Modelos & Séries), desenho de cada grupo em `pfAplicDesenhos_v1` (marca|série|grupo, `catEnv`) e peça sem
  ficha = ficha nova com `doCatalogo` (⚠️ conferir). Não duplica (roda de novo = só atualiza qtd). Botão "🔁 Mandar pras
  Aplicações"/"✅ Em Aplicações" na tela do catálogo (`pfCatEnvMandarAplicBtn`, `cat.aplicEm`).
- v115.2183 **eixo dianteiro/traseiro automático** (`pfCatEnvDetectarPosicao`): só pra catálogo de EIXO (`pfCatEnvEhEixo`); texto
  front/anteriore/rear/posteriore manda; senão PEÇAS de direção (steering/king pin/swivel/tie rod/double joint) = dianteiro, sem
  = traseiro. Campo POSIÇÃO no import (troca o título "Eixo dianteiro 20.22"), `cat.posicao`; descrição das fichas criadas pelo
  catálogo, aplicações e itens da cotação = `pfCatEnvDescCompleta` ("RETENTOR - EIXO DIANTEIRO"; fichas da empresa NÃO são
  mexidas). **Reparo do cilindro** (`pfCatEnvMarcarReparo`): kit de vedação cujo kitPai é cilindro → "KIT REPARO DO CILINDRO
  DE DIREÇÃO" + `x.reparo` → atalho 🔧 no topo do catálogo (`pfCatEnvReparosHtml`) e etiqueta "🔧 reparo do cilindro" na
  cotação. Catálogo antigo é atualizado ao abrir (`pfCatEnvAtualizarCat`, `v2183`); "🔁 Mandar pras Aplicações" atualiza as
  descrições das fichas que ele criou.
- v115.2190 **transmissão Carraro** (TLB1 UP 2WD, ref 371186 — mesmo layout desenho em cima/tabela "Pos Ref Qty Description Kit Note"
  embaixo, só inglês): cabeçalho "TRANSMISSION … REF: 371186" (`mRef2` → modelo/ref, título "Transmissão …", sem campo posição);
  **números do desenho são IMAGEM** (o desenho é foto, sem texto) → 0 números clicáveis, aviso no import e o cliente escolhe
  pela LISTA (c.html "Veja o nº no desenho e escolha na lista"); linha sem nº que repete código com nº sai; títulos repetidos
  (4.1/4.2) ganham "(tab)"; dicionário de câmbio/conversor em `PF_CATENV_DIC` + `pfCatEnvPalavras` (OLIO→ÓLEO,
  "2^ V."→"2ª MARCHA", AXE A→EIXO A…); siglas TDP/PTO no título; no LINK a descrição perde números de 5+ dígitos
  (`pfCatEnvDescPublica` — a Carraro põe código dentro da descrição: "KIT EIXO 147454 + RIVETT").
- v115.2191 **marcar os números do desenho** (pedido do Vitor: "melhor ter as 2 opções"; desenho com nº em IMAGEM): embaixo do
  desenho (tela interna, só quem `pfCatEnvPode`) "📍 Marcar números" (`pfCatEnvMarcaLigar`, `window._pfCatEnvMarca` {id,gid,n}):
  escolhe o nº (já vem o próximo sem marca, `pfCatEnvMarcaProx`), clica no desenho (`pfCatEnvMarcaClique`) — mesmo nº pode ser
  marcado 2x; clicar num círculo apaga (`pfCatEnvMarcaApagar`), ↶ Desfazer, 🗑 Limpar, ✓ Pronto. "🤖 Marcar com IA"
  (`pfCatEnvMarcarIA(id,gids)`, também "Todos os desenhos sem número"): manda o PNG + a lista de nº que faltam, IA devolve pixel
  do centro de cada nº → `nums` com `ia:1` (tracejado no modo marcar) e já abre o modo marcar pro Vitor conferir. Grava em
  `g.nums` igual aos lidos do texto; link JÁ mandado não muda (prefill fixo) → mandar de novo. Qualidade: o desenho da
  transmissão é imagem de 760 px dentro do PDF — o PNG salvo fica igual ao PDF (não tem mais resolução pra tirar).
- v115.2192 **catálogo ESCANEADO** (opção A do Vitor; ex.: Dana/Clark 13.5HR28410-4 de 1977, 28 páginas = fotos, sem texto):
  `pfCatEnvImportar` sem tabela e quase sem texto → `pfCatEnvEscaneado` (precisa da chave da Anthropic): `pfCatEnvEscLerPag` renderiza
  cada página (lado maior 1568 px, JPEG) e a IA (`pfCatEnvEscPedido`, 3 em paralelo, 2 tentativas) devolve tipo desenho/lista/misto/
  outro, marca/modelo/ref, título (+Pt), retângulo do desenho, posição dos nº e itens {n,qtd,codigo,impresso,manuscrito,desc,descPt,
  inclui,sub,subPt,obs}. **Código riscado + escrito à mão = vale o manuscrito** e fica "⚠️ conferir" (tabela na prévia: corrigir/✓ ok;
  salvo como `conferir`/`codImpresso`/`obs` → ⚠️ ao lado do código na tela interna). "Inc. items 45 and 46" = kit (`kitInclui`/`kitPai`).
  `pfCatEnvEscAgrupar`: lista entra no desenho ANTERIOR (ou o escolhido em "Páginas", `N.dono`; tipo trocável `N.tipoMao`); lista com
  sub-tabelas que repetem nº (embreagens LOW/REVERSE/FORWARD) = 1 grupo por sub com o mesmo desenho (sobe 1x, `jaSubiu`). Marca
  CLARK/DANA/SPICER → "DANA". Salvar = `pfCatEnvSalvarNovo` (escala 3, recorte `g.rec` com folga 1%, nº da IA com `ia:1` → conferir no 📍).
- v115.2193 **leitura escaneada não se perde** ("se eu não terminar, se der erro"): rascunho no IndexedDB DESTE computador
  (`PF_CATESC_RASC` = `pfCatEnvRascunho_v1`: PDF + `pags` lidas + nomes/dono/tipoMao/códigos corrigidos), salvo a cada página lida e a
  cada mudança na conferência (`pfCatEnvEscRascSalvar`, 300 ms). Faixa "♻️ … não terminado — ▶ Continuar / 🗑 Descartar" na lista
  (`pfCatEnvEscRascFaixa`); `pfCatEnvEscRetomar` manda pra IA só as páginas que FALTAM ou deram erro; carregar o mesmo PDF (nome+tamanho)
  também continua. "⏸ Parar e continuar depois" (`pfCatEnvEscPausar`; página que já estava na IA é guardada pela fila `_pfCatEscFila`),
  "⏸ Terminar depois" na prévia. Some ao salvar o catálogo ou no Descartar (`pfCatEnvEscDescartar`).
- v115.2194 **eixo DANA (Spicer Off-Highway Itália, 212/765)**: lista "DISTINTA PEZZI DI RICAMBIO … LIST OF SPARE PARTS" é TEXTO →
  `pfCatEnvLerPaginaDana` (sem IA; Pos | Part number | Q.ty | 4 linhas IT/FR/EN/DE; pdf.js junta ou separa "11   002.06.3163" → quebra por
  espaço duplo; vários códigos na mesma posição = "(OPÇÃO 1/4)", ex.: calços; posição sem código sai); cabeçalho "Drawing 212-01-0002",
  "Descr." = grupo, "Mod. 212/765"; página 2 dá "N° disegno" (= ref.) e "Macchina:". Desenho = página SEM texto (imagem).
  **A lista pode vir antes OU depois do desenho** (Vitor) → `pfCatEnvDanaMontar` liga por: 1) nº do desenho lido pela IA no carimbo
  (`pfCatEnvDanaDesIA`, também área do desenho, posição dos nº e legendas "Position KIT = 9+10+11" → kitInclui/kitPai), 2) título,
  3) página vizinha (sem chave da IA). Prévia `pfCatEnvDanaPrevia` com miniatura + select do desenho por grupo (`pfCatEnvDanaLigar`);
  `pfCatEnvDanaSalvar` → `pfCatEnvSalvarNovo` (escala 2, `N.dana`). Termos Dana novos no `PF_CATENV_DIC`.
- Endereço do link: `pfCatEnvBaseUrl` (padrão = o do sistema; "Endereço do link" no modal grava `base` — pra domínio neutro
  na Vercel). Prévias em `docs/referencias/catalogo-sem-codigo/`.
- **Portal do cliente — IDEIA (não feita)**: cliente com login cota sozinho DIGITANDO SÓ CÓDIGO E QUANTIDADE (decisão do Vitor
  05/10/2026); vendedor vira gestor de carteira; fila de oportunidades por nota. Prévia `docs/referencias/portal-cliente-previa.png`.
  Prévia nova (07/10, pra apresentação): `docs/referencias/portal-cliente/previa-codigo.html/.png` — cotação rápida código + qtd (ou colar lista),
  código de qualquer marca convertido ("CZ-180 = SPICER 5-280X"), disponibilidade + preço da tabela do cliente, código não achado → vendedor;
  lado do vendedor: "Cotações do portal" com nota + regras do gestor (sai sozinho até R$ X com saldo). Precisa decidir: login, preço visível, limite, segurança.
  **Decisões do Vitor (09/10/2026):** 1) login = usuário e senha ENVIADOS PELO VENDEDOR; 2) o cliente vê o preço NA HORA, pela margem da
  peça ou a do cliente (se ele tiver); 3) sai sozinho até X reais OU até X itens; 4) o cliente vê SOMENTE o preço (nada de custo, saldo
  exato, fornecedor ou outros clientes). Quando montar: já entra VISÍVEL PRA TODOS (sem 👁 oculto / 🚧 em construção).
  Prévia aprovada (09/10): `docs/referencias/portal-cliente/previa-portal.html/.png` (login · acesso pelo vendedor na ficha do CRM · cotação
  do cliente · fila "🌐 Cotações do portal" · ⚙️ regras do gestor). Ajustes do Vitor: ACIMA DO LIMITE o preço fica ESCONDIDO (o vendedor
  confere e responde); validade 3 dias + condição de pagamento do cadastro OK; portal em endereço separado (`/portal`), sem nada do sistema.
  Precisa: banco (tabelas com RLS + usuários do portal + Edge Function que calcula o preço sem mandar custo pro navegador).
  **FEITO (v115.2285):** página `portal/index.html` (`/portal`, nada do sistema) + banco em `supabase/portal-cliente.sql` (rodar 1x no SQL Editor
  do Supabase — sem isso a aba avisa "falta ativar"). Tabelas `portal_config/acessos/sessoes/itens/conversoes/cotacoes` com RLS (custo trancado;
  cliente só pelas funções `pf_portal_login/eu/cotar/enviar/minhas/sair`, senha bcrypt, trava 15 min após 8 erros). Preço calculado NO BANCO:
  custo × a ÷ (b − margem) — a/b/margem gravados no acesso por `pfPortalFatores(cad)` (mesma conta do `vendasCalcVenda`; refeitos a cada publicação).
  Lista publicada = só peças COM SALDO (+ conversões do cadastro de produtos) por `pfPortalPublicar` (lote novo e troca de uma vez; sozinho a cada 6 h
  por gestor/admin com a planilha carregada, ou "↻ Atualizar preços"). Acima de R$ X ou N itens (`portal_config`) o preço volta escondido.
  PartsFlow: Vendas → aba 🌐 Portal do cliente (`pfPortalRender`: Cotações / 🔑 Acessos / ⚙️ Regras), botão 🔑 Portal na ficha do CRM
  (`pfPortalAcessoAbrir(k)`: usuário, senha gerada, quem recebe, condição, 💬/📋 mandar, bloquear/apagar), "➜ Abrir como cotação"
  (`pfPortalAbrirCotacao`, cliente pelo `vendasSelecionarCliente`), aviso 🌐 na barra (log `pfPortalEventos`, `pfPortalChecar` a cada 2 min).
  Falta: margem POR PEÇA (coluna `portal_itens.margem` já existe, vai null).
  v115.2286 (Vitor: "'?' completa só pra mim; pros outros ou demonstração um resumo curto, ninguém precisa saber os bastidores"): "?" da aba
  (`pfPortalAjudaAbrir`) = completo só pro `pfPortalEuVitor()` (vitoregee@gmail.com), resumo curto pros outros e no modo demonstração (a aba
  mostra o resumo). Bastidores (SQL, publicação dos preços, margem/UF do cálculo) só aparecem pra ele. **Regra geral: ajuda/"como funciona"
  novo = completo pro Vitor, resumo curto sem bastidores pros outros.**
  v115.2287: pros outros/demonstração a aba mostra IMAGEM de exemplo do portal + resumo (`pfPortalExemploHtml`). **Guia de Vendas** = "?" na barra
  de abas de Vendas → `pfVendasGuiaAbrir(sec)` (`PF_VENDAS_GUIA`: 10 partes com imagem em `assets-visuais/guia-vendas/<id>.jpg`, tiradas com os
  dados de demonstração, + bullets + "➜ Ir pra lá"; setas/Esc; `pfVendasGuiaZoom`). Parte nova em Vendas → linha + imagem aqui.
  v115.2290 ("só essa imagem? não tem aquela que a gente configura?"): no MODO DEMONSTRAÇÃO a aba mostra a tela de verdade (Cotações /
  🔑 Acessos / ⚙️ Regras — Regras pra todos) com dados FICTÍCIOS (`pfPortalDemoDados`, dos clientes demo + `PF_DEMO_PECAS`, memória só);
  `pfPortalRpc` → `pfPortalDemoRpc` e os PATCH de regras/abrir cotação não vão pro banco (`pfPortalDemo()`).
  v115.2295: "?" na barra azul da COTAÇÃO → `pfCotacaoAjudaAbrir` (imagem `assets-visuais/guia-vendas/cotacao-explicada.jpg` com 19 partes numeradas,
  tirada com o pfDemoGerar + marcas por cima no Playwright; lista `PF_COT_AJUDA` + `PF_COT_AJUDA_MAIS`). Mudou a cotação → refazer imagem e lista.
  QR do Ajuste de Saldo pra imprimir: `docs/impressos/qr-ajuste-de-saldo.pdf` (→ ajuste.html).

## 📊 Painel de Clientes (Vendas → aba Painel de Clientes, `pvRenderKpis`)
- v115.2242 (Vitor: "trabalhamos com fechamentos trimestrais, bom pra comparativo"; "% de cotações que os clientes fecham"; "rankings
  maiores"): período **Trimestre** (`window._pcPeriodo='tri'`, `_pcTri` = 0 atual / 1 anterior…, `pcTriInicio`/`pcTriNome`/`pcSetTri`;
  `pcCalc(c,ini,fim)`) com select dos últimos 8 trimestres; os 5 números do topo mostram ▲/▼ contra o trimestre anterior
  (`pcResumoJanela`, `pcDeltaHtml`; o trimestre ATUAL compara com os mesmos N dias do anterior) + linha "📅 … comparado com …".
  "Clientes que mais cotam" mostra "N% fecha" (verde ≥50, âmbar ≥30, vermelho). "Ranking: Top 10/20/50/Todos" (`pcTopN`,
  localStorage `pf_pc_topn`) vale pra todos os rankings; acima de 10 a lista rola dentro do card (máx 560 px).

- v115.2244 lista de cotações: coluna Contato = nome + cargo embaixo, pequeno e cinza (`vendasContatoCargo`: cargo da lista de Contatos do
  cadastro com o mesmo nome, senão Compras/Financeiro; sem cargo e vindo do cadastro = "do cadastro").

- v115.2349 ("as abas estão meio apagadas" → opção C + "cards em Vendas" → "deixa o simples"; prévias `docs/referencias/abas-vendas/`): abas de Vendas
  com a ATIVA BRANCA (`.pfVendTab.on`, outras contorno fino e texto branco, 📌 só no hover — CSS `#pfVendTabsCss`); aba do topo (`#pfAbasBar .pfAba`) branca
  com contorno azul. Menu de cards `vendasMenuRender` (`_vendasMainTab='menu'`, `PF_VENDAS_CARDS`): ← Voltar/Esc das Cotações vai pros cards, dos cards
  vai pra tela inicial; o dock (pfNavigate vindo de outra tela) abre direto em Cotações.
- v115.2348 ("quando eu buscar algo já destaca pra mim… bater o olho"): na lista de Cotações, com CÓDIGO/DESCRIÇÃO no filtro, a linha expandida
  destaca o item que bateu (fundo amarelo `#FFF4C2` + faixa laranja + trecho em `<mark>`, `data-pf-busca-achou`). Captura `docs/referencias/busca-destaque/`.
- v115.2245 LENTIDÃO (diagnóstico `quadro_lento`: clicar em Vendas = 9,5 s, clicar numa linha = 1,7 s): `vendasAtualizarLista` lia o cadastro
  de clientes inteiro 3x POR LINHA (`cadLoad`+find em contato/transportadora/cargo) e desenhava TODAS as cotações. Agora índice
  `vendasCliPorNome` (5 s) e 150 linhas por vez (`window._vendasLimite`, "⬇ Mostrar mais" +300 / "Mostrar todas"; a selecionada sempre
  aparece). Teste com 3.000 cotações: 7,7 s → 0,2 s; clique na linha 0,26 s. Não voltar a chamar cadLoad dentro de loop de linhas.

- v115.2283/2285: a caixa de avisos do cliente na cotação (`vendasAvisosCliente`) mostra o TEXTO das 3 anotações mais novas e as regras
  do Assistente DESTE cliente (🤖, `pfVR2DescricaoTexto`); as regras livres do cliente saíram da faixa amarela (`pfVR2FaixaCotacaoHtml`).
- v115.2289 BUG ("está com a regra do Assistente e mesmo assim cotou" — Não cotar BG VEDAÇÕES, 230857A passou): `pfVR2MarcaBate` comparava
  o nome EXATO; agora `pfVR2MarcaIgual` (tokens sem acento, plural→singular, nome cortado "BG VEDA", sufixo de empresa `PF_VR2_MARCA_SUFIXO`).
  Palavra a mais que não é sufixo de empresa = marca diferente (SPICER × SPICER-R, DANA × DANA-R, TX × TX COMPONENTES).
  v115.2293: regra escrita com o nome TROCADO da demonstração ("ORIGINAL IMPORTADO") também vale — `pfVR2MarcaBate` compara o
  nome visto (`pfModoDemoMarcasTrocar`). Como as duas marcas viram o mesmo nome, essa regra bloqueia BG VEDACOES E VEDAMOTORS.
- v115.2294 BUG ("pedi pro assistente não cotar sem saldo e cotou" + "cotar sempre mais barato"): "NÃO COTAR SEM SALDO" virava regra LIVRE
  (só anotação). Tipo novo `so_com_saldo` (tira fichas com saldo ≤ 0) em `PF_VR2_TIPOS`/`pfVR2Descricao`/`pfVR2Aplicar`; o chat reconhece o
  texto ANTES da IA (`pfVR2PareceSoComSaldo`, `pfVR2PareceMaisBarato` → menor_preco sem marcas quando não cita marca) e o prompt da IA
  ganhou o tipo. Regra LIVRE antiga com esses textos passa a valer (convertida no começo do `pfVR2Aplicar`).
- v115.2284 BUG modo demonstração: gravar numa chave "só demo" (cotações etc.) vindo da TELA marca o novo como `demo:true` do lote e mantém os
  reais deste navegador (`pfModoDemoSoGravar`, no setItem e no pfRawSetItem); antes a cotação nova sumia da lista e a cópia local real era apagada.

## Cotação reorganizada (v115.2271; prévias em `docs/referencias/cotacao-reorganizar/`)
- Vitor: "tá muito poluído". Barra azul: "🤖 Assistente" (ícone escolhido por ele, `vendas_ia_regras`) + **📄 PDF com setinha**
  (clique = baixa em Downloads `vendasPdfRapido('baixar')`; ▾ `vendasPdfMenu`: Visualizar / Enviar por e-mail `vendasPdfEmail` (baixa + mailto,
  e-mail do cadastro `vendasPdfEmailDoCliente`) / Copiar texto pro WhatsApp / Escolher itens = `pfVendasPdfClienteAbrir`; sem escolha feita,
  vão os itens com saldo `vendasPdfSelecaoPadrao`) + minimizar/maximizar amarelo/verde `pfJanelaBtnHtml(tipo,px)` ao lado do ✕. O "— Minimizar" de dentro saiu.
- Cabeçalho (`vendasCabecalhoCompactoHtml`, prévia C2, nomes dos campos em MAIÚSCULA): CÓDIGO | RAZÃO SOCIAL + 🔍 + "Detalhes do cliente ›"
  (painel) + Ficha (CRM); embaixo FANTASIA / CNPJ / ENDEREÇO (bairro, cidade — UF) / PERFIL em campos cinza só-leitura + UF / CONDIÇÃO /
  COMPRADOR. Sem etiquetas coloridas: avisos numa caixa só (X2) `vendasAvisosCliente`/`vendasAvisosHtml`, recolhível `vendasAvisosAlternar`.
  `pfRevFaixaCotacaoHtml(v,true)` = só o 🚨 emergência. Versão anterior em `vendasCabecalhoCompactoHtmlAntigo`.
- v115.2273 ("pra que serve rascunho? por que salvar bem aí no meio?"): Rascunho SAIU (a cotação já se salva sozinha, "✓ salvo") e o
  "✔ Salvar" verde foi pra barra azul (`vendasSalvarPos()`='barra'; 'rodape' = embaixo dos itens, `vendasSalvarBtnHtml`). Campos do
  cabeçalho com a mesma altura (36px, CSS `#vendasCabCompacto`; a UF sem a aparência nativa do Mac).
- v115.2274 ("botão de desfazer" -> "faz os 2"; "se já salva automático nem precisa de botão"): ↶ Desfazer / ↷ Refazer na barra azul +
  Ctrl/⌘+Z, Ctrl/⌘+Shift+Z ou Ctrl+Y (fora de campo de texto). `vendasUndoMarcar` (chamado no `vendasAutoSalvarDebounced`, 500 ms = 1 passo)
  guarda a foto anterior numa pilha por cotação (WeakMap `_vendasUndoMap`, até 30, não vai pro banco); `vendasDesfazer`/`vendasRefazer`.
  Botão Salvar SAIU (`vendasSalvarPos()`='nenhum'): ao fechar a aba (×/Esc → `vendasFecharTabUI`) ou tudo (✕ → `vendasFecharTudoUI`) grava COM
  histórico de preços (`vendasGravarAoFechar`); cotação com itens e SEM cliente pergunta antes de fechar (não se salva sozinha).
- v115.2346 (Vitor: "precisa ser mais claro pra que serve… Subir lista; principal colar print e a seta carregar arquivo" → opção A da prévia
  `docs/referencias/botao-print-seta/cotacao.png`): na barra dos itens, "Colar print" + "Carregar arquivo" viraram UM botão azul "📥 Subir lista / colar print"
  (`vendasColarPrint` → `pfColarPrintLer`: print ou tabela do Excel) com a parte ⬆ à direita = `<label>` com o `#vendasFileInput` (PDF, foto ou planilha). Só na cotação.
- v115.2376 ("vou clicar no PDF pra mandar pro cliente; caso tenha item da mesma marca com preço diferente, é bom avisar"): `vendasPdfConferir(continuar)`
  antes de gerar/copiar (vendasPdfRapido e os botões da tela Escolher itens): `vendasPdfConflitos` junta os itens que vão pro cliente por código+marca; 2+ preços →
  janela `vendasPdfConfRender` ("Usar R$ X nos N" `vendasPdfConfUsar` / Mandar assim mesmo / Voltar e corrigir).
- v115.2530 **PDF da cotação com prazo, impostos, total líquido e observações** (Vitor: "precisa mostrar o prazo, os impostos, total líquido… campo de observações…
  kit composto por tais itens" → opção A da prévia `docs/referencias/cotacao-pdf-impostos/`, captura `feito.png`): `pfVendasPdfClienteDados` dá por item prazo
  (`vendasItemPrazo`: `it.prazoTxt` > saldo ≥ qtd = IMEDIATO > `mapaDec.prazo` > "A CONSULTAR"), IPI/ST por unidade (`vendasItemValores`), total com impostos e info
  (`vendasItemInfo`: `it.infoOff` / `it.infoTxt` / automático `vendasItemInfoAuto` = obs da ficha + "Composto por" do `composicaoKit`, ficha por `vendasFichaIdx`);
  doc com colunas PRAZO/IPI/ST (IPI/ST somem se ninguém tem), quadro Produtos/IPI/ST/TOTAL LÍQUIDO, caixa 📝 Observações (`v.obsCli`, salvo na cotação e no
  "fechar sem mudar"); WhatsApp/HTML também. Na tela: `#vendasPdfInfoBox` embaixo do resumo (`vendasPdfInfoHtml`: textarea + itens com info ou prazo ≠ IMEDIATO,
  ✏️ prazo/informação por prompt, ✕ não mandar). Valores com ponto de milhar (`vendasMoedaBR`).
- v115.2533 BUG ("Alt+V só está exibindo… quando digito de novo não esconde"): o keydown repetia e trocava 2x — agora ignora `e.repeat` e 2º disparo em < 400 ms (`window._vendasInfoUlt`). "?", ▶ Tour e ⌨️ Atalhos da barra azul com 22 px. v115.2534: precisavam de `min-height:0` (regra geral `button{min-height:36px}` esticava). Fichas Técnicas (planilha de eixos DANA, direto no banco): + CASE W20E REFORÇADO (T 176/428), XCMG XS122 (192/75 — rolo de 1 cilindro, eixo único de tração = traseiro), MANITOU MLT-X 840-140 PS (D 212-C21 / T 212-10066639_APL-5), DL200 K1016630A ganhou T 176/365. W20E: ficha diz 413 D / 414 T, Aplicações dizem o contrário — esperando o Vitor.
- v115.2541 ("na verdade pode tirar… pega esses números New Holland e coloca como conversão dos códigos Dana — essas peças já estão dentro do eixo ou
  transmissão"): `pfSpicerRolForaTirar` (no `maqAbrir`, 1x por navegador, flag `pf_spirol_fora_2541`, lê `data/catalogos/spicer-rolamentos-2022.json`): a tabela de
  rolamentos Spicer (modelo "TABELA DE ROLAMENTOS SPICER", veicDireto) sai das máquinas de FORA DE ESTRADA (veículo cujo `tiposVeic` não bate `MAQ_ROD_RE`; rodoviário fica),
  em `APLIC_KEY` e nas `aplicacoes` das fichas; aplicação sem veículo nenhum = apagada (`pfMarcarAplicacoesDeletadas`). Os códigos originais com linha (NEW HOLLAND…) dessas
  peças viram conversão nas fichas DANA/DANA-R do mesmo código (a importação não tinha posto nas fichas DANA que já existiam). Em 05/11: ~135 peças em 30 máquinas.
  **v115.2542: SEGURADO (chamada comentada no `maqAbrir`)** — os 10 rolamentos da W20E NÃO estão na transmissão 12.1HR28421-503 nem nos eixos 176/413/414; esperando o Vitor decidir.
  **v115.2543 ("deixa essa lista oculta então, por enquanto"):** `PF_MAQ_SPICER_ROL_OCULTA=true` → o `maqIndice` não põe a tabela de rolamentos Spicer nas máquinas de
  FORA DE ESTRADA (veículo cujo tipo não bate `MAQ_ROD_RE`); dados intactos, rodoviário continua. Mostrar de novo = `false`.
- v115.2562 (Confirmar Pedido de Venda: "melhor não deixar já selecionado o transporte, mas umas linhas pontilhadas da sugestão" + "lista com as últimas transportadoras" + "no resumo valor de itens comprados fora e do estoque… quantidade de itens sem estoque e que não foi comprado… pra relatórios"): a entrega sugerida (`window._pvEntregaSugTipo`) fica só TRACEJADA no botão (`pvSetEntregaTipo(null)`), o vendedor clica; "🚚 Últimos envios pra esse cliente" (`pvUltimosEnvios`, 5 pedidos com transportadora, data e nº; clique = `pvEnvioEscolher`). Resumo: `pvOrigemItens(itens,v)` divide cada item (original = `v.itens[it._idx]`) em 📦 do estoque (até o `saldo` de quando entrou), 🛒 comprado fora (`mapaDec.q`) e ⚠ sem estoque e não comprado (resto); gravado em `pedido.origem` {estoque,fora,semEstoque,nEstoque,nFora,nSemEstoque,qSemEstoque}, `it.origem` {est,fora,sem} e `pedido.entregaSugerida`. Captura `docs/referencias/pedido-condicao/feito-2562.png`.
- v115.2558 **prazo e entrega sugeridos no Confirmar Pedido de Venda** ("já pode sugerir de acordo com o nosso modo de parcelamento… com opção de escolher outra… ou de acordo com o cadastro ou assistente" + Tabela Triex por faixa + "sugerir a entrega"): `pvCondSugestoes(v,total)` = 📑 prazo1/prazo2 do cadastro (`cad.ent`) > 🤖 regra livre do Assistente com prazo (texto com prazo/condição/DDL + "28/56" ou "N dias") > 📊 `PF_COND_FAIXAS` (até 1.000 = 28 · até 1.500 = 28/42 · até 2.500 = 28/56 ou 28/42/56 · até 3.999,99 = 28/56/70 ou 28/42/56/70 · 4.000+ = 28/56/84 ou 28/42/56/70/84; abaixo de 100 = À VISTA/28 — não estava na tabela dele). Campo vem com a condição da cotação ou a 1ª sugestão; etiquetas `pvCondChipsHtml` (clique = `pvCondEscolher`, acesa a que está no campo `pvCondMarcar`). Entrega `pvEntregaSugerida`: transportadora do cadastro = Transportadora; senão a mais usada nos últimos 8 pedidos do cliente (+ transportadora) → já marcada, com "💡 sugerido: … — pelo/pelos …". Captura `docs/referencias/pedido-condicao/feito.png`. Botão "cotar frete" na cotação = proposta (ainda não feito): já existe o Mapa de frete (`transpMapa*`) em Logística; produto NÃO tem campo de peso no cadastro (só `pesoCatalogo` de catálogo).
- v115.2557 **📑 Cadastro do cliente: Comercial / Fiscal / Financeiro / Entrega** (prints do ERP → prévia `docs/referencias/cadastro-entidade/` → "à mão ou por envio de arquivo de cadastro e talvez por planilha de ERP" + "já liga agora"; capturas `feito-*.png`): `cad.ent` {chave:valor}, campos em `PF_ENT_CAMPOS` [aba, chave, rótulo, tipo t/n/d/s/c/a, opções, dica, sinônimos p/ importar]. Formulário `pfEntFormHtml` (abas `pfEntAba`) no `cadFormCliente` V2 depois do Regime/Finalidade; grava no `cadSalvarClienteV2` (`pfEntColetar`). **Liga:** `pfEntFiscal(cad)` {fin,icmsV,icmsInt,semPis,semCofins,isIpi,isSt,suframa} → `vendasCalcVenda`/`vendasPctDaVenda` → `calcMargemLiq(...,opc)` (isento ICMS/Suframa válida = ICMS 0; Suframa + isento PIS/COFINS tira do fator; alíquota ICMS do cadastro troca a do estado; contribuinte NÃO = DIFAL; alíquota interna = a do DIFAL); `vendasItemImpostos` zera IPI/ST de cliente isento; `prazo1` vira a condição da cotação (`_condAuto`); transportadora do cadastro 1ª sugestão no pedido; `pfEntAvisos` na caixa de avisos (limite de crédito vencido/estourado com vencidos, condição > prazo limite, ⚖️ recuperação judicial, fiscal, entrega); recuperação judicial = pedido só gestor (`pvCriarPedido`). **Entrada:** 📄 Ler documento (`cadLerDocumentoV2` pede `cadastro_extra`) e 📥 Importar do ERP na lista de clientes (`pfEntImpAbrir`: Colar do Excel/planilha, acha por CNPJ/código, coluna pelo rótulo/sinônimo, % vira PCT, select casa pelo nome — "2 - DESTINATÁRIO" do ERP vira DESTINATÁRIO; vazio não apaga). Teste: custo 100 PE 21% = R$ 115,94 → isento ICMS R$ 104,30 (margem continua 21%).
- v115.2556 ("selecionado já vai a solicitação… desmarcado, e selecionado no mapa, já aparece na cotação, mas só envia pra Mesa quando eu ativar o pedido de venda"): já funcionava assim; o texto da caixinha do Decidir pelo mapa agora diz o que acontece em cada caso (`#pfMdPedirTxt`). BUG junto: `pvGerarSolicitacaoAutomatica` procurava o mapa só na `mapas_lista_v1` — mapa fora da lista (caso da 2554) = pedido sem solicitação; agora cai no `pfMdMapaDaCot(venda)`. Testado: desmarcado = 0 solicitação; pedido PV = SOL com fornecedor + aviso `pv|…`.
- v115.2555 **prazo no lugar do fornecedor** (prévia `docs/referencias/status-fornecedor/`, opção B: "ao invés de encomendada, já deve vir como 1 dia… dentro do estado e 2 pra fora… quero poder ajustar… pra itens que não são imediato, mesmo aqui em SP" + "aparecer também no PDF"): item NEGATIVO com `mapaDec` = status laranja "1 DIA" + fornecedor embaixo cinza (`pfMdPrazoBadge`, 3 visões). Prazo `pfMdPrazoInfo`: `mapaDec.prazoDias` (à mão, ✎) > dias que o fornecedor mandou no mapa > estado do fornecedor no cadastro = `PF_VENDAS_FORN_UF` (ou sem estado) `PF_MD_PRAZO_DENTRO`=1, fora `PF_MD_PRAZO_FORA`=2. Clique no prazo = `pfMdPrazoAjustar` (1–30 dias / outro / voltar pro padrão); clique no fornecedor = Decidir pelo mapa. `vendasItemPrazo` (PDF/WhatsApp) usa o mesmo. Capturas `feito-*.png`.
- v115.2554 BUG ("pq tá dando esse aviso se tinha mapa?" — cotação 901106 do modo demonstração, LUBRACO escolhido): o mapa_estado_ existia com vendaOrigem certo, mas o mapa tinha sumido da LISTA (`mapas_lista_v1` da base demo não tinha ele) e o `pfMdAbrir` dizia "não tem mapa". `pfMdMapaDaCot` agora, sem achar na lista, procura pelos `it.mapaDec.mapa` da cotação e pelos `mapa_estado_*` do navegador (cache 3 s `_pfMdAchCache`). Por que sumiu da lista não ficou claro.
- v115.2553 ("dá pra tirar isso daqui… UF do cliente já mostra do lado… arrumar um lugar pro nome do comprador… prazo de pgto também pode tirar"): no cabeçalho A da cotação saiu a caixa UF/Condição/Comprador; comprador = pílula com campo na linha das etiquetas (`compChip`), MARGEM (quando vem do cliente/perfil) = etiqueta; seletor de UF só aparece se o cliente não tem estado (`semUf`). Condição continua vindo do cadastro (PDF). Visual B não mudou. Captura `docs/referencias/cotacao-sem-uf/feito.png`.
- v115.2552 ("essas colunas não precisam estar alinhadas?" — página da máquina, tabelas de Cruzetas/Pontuvas do cardan): as tabelas do `maqCardanHtml` têm `table-layout:fixed` + colgroup 20/38/32/10% — mesma largura de coluna em todas.
- v115.2551 BUG ("cadê a transmissão que coloquei na ficha?" — CASE W-18): a ficha nova (pelo "+ Preencher ficha técnica" da máquina) saiu SEM marca e modelo
  (só transmissão DANA HR18.000) e não ligou em nenhuma máquina. `maqNovaFicha` esperava 120 ms fixos pra preencher; agora tenta até os campos existirem (até 4 s)
  e guarda `window._ftNovaMaq` (zerado no `ftAbrirForm`); o `ftSalvarForm` usa essa máquina se o modelo ficou vazio e NÃO salva ficha sem modelo (avisa).
  Ficha `ft_1793897321444` acertada direto no banco (CASE W18, PÁ CARREGADEIRA).
- v115.2550 BUG ("pq aqui não aparece e no Alt+B aparece W18?"): a máquina vinha do Cardan como "CASE W-18"; a busca da lista de Máquinas só comparava
  letras+números com 4+ caracteres. Agora o nome (marca + modelo) também bate só letras+números a partir de 2 (`maqAN`), igual ao Alt+B.
- v115.2549 BUGs do 🧮 Cálculo NF ("tá estranho esse botão" + "não tô conseguindo copiar nem baixar o pdf, só visualizar" + "pq tá diferente as margens?"):
  1) `nfGerarPDF`: `nomeArquivoPdf` era criado dentro do 1º `.then` e usado no 2º → ReferenceError e Copiar/Baixar não salvavam nada (Visualizar não usa o nome).
  2) `pfPdfCaberNaFolha` (vale pra todo PDF que usa ela): `text-size-adjust:100%` + `overflow:hidden` — o Safari do iPad aumenta a letra de bloco largo e a tabela passava da folha
  (torto e cortado à direita; não reproduzido aqui). 3) "📋 Copiar PDF ▾" e "Novo cálculo" viraram `.pfBtn pfBtnVerde`/`pfBtnClaro` (as 2 partes com a mesma altura e sombra).
  Testar PDF aqui: o cdnjs é bloqueado — `npm pack html2pdf.js@0.10.1` e servir o bundle pelo `page.route(/html2pdf/)`. Captura `docs/referencias/botao-copiar-pdf.png`.
- v115.2548 BUGs (print do iPad): card com "ANO [object Object]" — `maqAnosTxt` lia `r.ano` (objeto {v:''}) quando o ano estava vazio; agora `maqFtV(r,'ano')`.
  E "pq a barra inferior está subindo quando rola?": no Safari do iPad a área visível cresce ao rolar e o dock fixo ficava no meio — IIFE antes do `pfDockMais` acompanha o
  `visualViewport` (gap = offsetTop+height − clientHeight → `#pfSidebar.style.bottom = 12 − gap`; com zoom de pinça não mexe). Não deu pra testar no iPad daqui.
- v115.2547 **ano dos catálogos** ("no catálogo Spicer não aparecia o ano né?" → "sim"): Spicer diferenciais 2016 ganhou `anosVeic` {veículo:"1998–2007"} em cada aplicação
  (`anos_norm` no `gerar_diferenciais.py`; json NÃO foi regerado inteiro — o script de hoje perde 12 conversões da referência cruzada, os anos foram juntados no json antigo), levado
  pela importação (como o posVeic) → `a.anosV` nas diretas do `maqIndice`. Cruzetas Meritor: "(1970–1987)" no veículo do Cardan → `ccG[gk].anos` (`maqCcIdx`). Card: sem ano de
  ficha = `maqAnosCatTxt` + "(catálogo)"; página: "📅 ano" em cada peça (`maqAnoPecaHtml`, diretas e cardan). Pros anos chegarem: reimportar o catálogo de diferenciais em 📚 Catálogos já lidos.
  Rolamentos Spicer 2022 e LNG não têm ano.
- v115.2546 BUG ("W20G não abriu com o Alt+B"): com a aba Máquinas já aberta e outra tela na frente, `maqAbrirMaquina` só redesenhava a aba escondida — agora só redesenha direto se `#maqTela` está à vista; senão passa pelo `pfAtAbrir` (→ `pfAtIr`, que navega).
- v115.2545 **📋 Outras máquinas** (print do site da CASE: eixo 87606958 = DANA 176/428 em W20E/W20F/W20G T3/W20G T3 FERTILIZER → "faça a parte do colar print"; "só na reforçada"):
  botão em cada componente da aba Componentes (`maqAplAbrir(chave,g)`, janela `pfNcJanela('maqAplJan')`): 📋 Colar print / ⬆ arquivo / Ctrl+V (imagem → IA `maqAplIA`) ou texto
  da página (`maqAplParse`/`maqAplLinha`: modelo antes da palavra de tipo `MAQ_APL_TIPO_RE` — "W20G WHEEL LOADER W20G T3 - BR" = W20G T3 —, tipo `maqAplTipo`, datas MM/AA → "2008–2016").
  Conferência (`maqAplStatus`: é esta / já ligada / ⚠ já tem OUTRO componente do tipo = desmarcada / existe / 🆕). `maqAplGravarCore`: série ligada → `maqSerieMaquinasSet`;
  componente só da ficha → copia modelo/fabricante/PN pra ficha (cria ficha mínima com categoria e ano) + confirmação `pfMaqCompConf_v1`. `pfMaqCase428Ligar` (1x, flag
  `pf_case428_2545`): 176/428 em CASE W20F (2017–2023), W20G T3 e W20G T3 FERTILIZER (2023–); a W20E comum continua com o 176/414. Captura `feito-outras-maquinas.png`.
- v115.2544 ("deixa a série e ano visível"): o card da máquina tem SEMPRE a linha "SÉRIE … · ANO …" (`maqSerieAnoLinha`, "—" quando a ficha não diz; até 3 séries + "+N") no lugar do ANO ao lado do tipo e das etiquetas `maqSeriesHtml` do card. Captura `docs/referencias/telas-maquinas/feito-serie-ano.png`.
- v115.2540 ("como eu faço para excluir se quiser?" + "deixa o campo ano visível no card"): "🗑 Excluir" no cabeçalho da página da máquina (`maqExcluirAbrir`/
  `maqExcluir`: fichas técnicas viram lápide, tira a máquina das séries marcadas, peças de manutenção apagadas com `pfMarcarAplicacoesDeletadas` + máquina do `pfPecasMaq_v1`,
  limpa `pfMaqSerieComp_v1`/`pfMaqCompConf_v1`; peças de tabela DANA/Meritor/Cardan ficam). **BUG junto:** ficha técnica apagada voltava na sync (lista junta por id) —
  agora `{id,del:true,tsMod}` (lápide): `ftLoad` filtra, `ftSave` mantém as lápides, `ftExcluir` usa. Card da máquina mostra "· ANO 2012" (`maqAnosTxt`: anos das fichas;
  3+ anos = "2010–2014"). Captura `docs/referencias/telas-maquinas/feito-ano-card.png`.
- v115.2539 ("quero poder confirmar o eixo, pq tá ficando amarelo" + "fui editar o nome, aí já criou outra"): componente SÓ na ficha (sem série nas
  Aplicações) ganha "✓ Confirmar" na aba Componentes da máquina → `pfMaqCompConf_v1` {por:{chaveMaq:{GRUPO:{txt,por,em}}},ts} (sync), `l.conf` no `maqCompLinhas`;
  conta no ✓/◐ (`maqConfInfo`), card e lista mostram ✓; "desfazer" no componente. Renomear a máquina na ficha (`ftSalvarForm` → `pfMaqRenomear`) leva junto as outras
  fichas da mesma máquina, as séries marcadas (veiculo nas Aplicações), `pfMaqSerieComp_v1` e `pfMaqCompConf_v1`. Acerto 1x por navegador `pfMaqW20eRefArrumar`
  (no `maqAbrir`, flag `pf_w20eref_2539`): REFORÇADO + REFORÇADA → CASE W20E REFORÇADA (D 176/413 e transmissão da W20E ligados, T DANA 176/428 confirmado, 176/414 sai).
  Captura `docs/referencias/telas-maquinas/feito-confirmar-eixo.png`.
- v115.2538 ("fui em Máquinas e já abriu aqui [CASE W20E] ao invés de abrir na lista"): o card Máquinas começa SEMPRE pela lista (`maqAbrir` zera `_maq.sel`;
  com a aba já aberta numa máquina, o `pfAtAbrir` do card volta pra lista). Quem pede uma máquina (`maqAbrirMaquina`: Alt+B, frota, links) marca `_maqAbrindoSel`
  e cai direto nela. Trocar de aba lá em cima continua mantendo a máquina aberta.
- v115.2537 ("acho que precisa alinhar esse cabeçalho… na versão A também"): no B a 1ª linha (código, razão, lupa, Detalhes, Ficha e os botões do mapa `.pfCabBtns`)
  toda com 40 px e rótulos na mesma altura; nº da cotação + seletor A|B numa linha só em cima dos botões; 2ª linha ocupa a largura (Fantasia/Endereço/Perfil com flex — `campo()`
  aceita largura "flex:…"). No A o código tem 40 px como a razão e as etiquetas (Fantasia/CNPJ/Cidade) 28 px como Detalhes/Ficha. Capturas `docs/referencias/cotacao-cabecalho-alinhar/`.
- v115.2536 **voltar pra cotação de onde veio** ("eu estava na cotação, fui no mapa pela cotação, saí e saiu da cotação também… revisão de sair ou voltar pra onde
  estava, inclusive em outros lugares"): ir DA cotação pra outra tela (qualquer `pfNavigate` com a cotação aberta, Alt+B, Conferir no Aplicações) marca `window._pfVoltaCot`
  {dest,de,ts} (`pfVoltaCotMarcar`; '*' = destino ainda não definido, a 1ª navegação vira o destino). O 1º "voltar" reabre a cotação (`pfVoltaCotTentar`/`pfVoltaCotAbrirDeNovo`):
  `pfNavigate` pra uma tela de "voltar" (`PF_VOLTA_COT_BACK`: compras/home/vendas/ferramentas/cadastros/logistica/area_tecnica) troca o destino pela tela de antes e reabre;
  `mapaBtnVoltarClick` (o botão vira "← Voltar pra cotação"), `atAplicVoltar`, `maqVoltar`, `ftVoltarCards`, `pfTelaAbaFechar` e `pfIrParaHome` também. Ir pra FRENTE pra
  outra tela apaga a marca. Tela nova com "← Voltar" próprio (sem pfNavigate) → chamar `pfVoltaCotTentar()` no começo dele.
- v115.2532 ("preciso de um botão aqui na cotação para eu ver os atalhos pq nem lembro mais"): "⌨️ Atalhos" na barra azul ao lado do ▶ Tour → `pfCotAtalhosAbrir`
  (lista fixa `PF_COT_ATALHOS`: na cotação / em qualquer tela + os configurados na Central de Atalhos via `pfAtalhosEfetivos`; "⚙️ Criar meus atalhos"). Atalho novo → linha no PF_COT_ATALHOS.
- Barra dos itens: Código + Qtd + Adicionar numa caixa só; Série / modelo visível; Marcar aplicação / Colar print / Carregar arquivo BRANCOS
  (exceção ao padrão de cor do print/arquivo, pedido do Vitor "menos colorido"); CSS v115.2271 tira o 3D dos botões da cotação.

## Cotação em 2 linhas (v115.2140)
- Botão "▦ Tabela | ▤ 2 linhas | ☰ Compacta" (`vendasViewModo()`/`vendasViewModoSet`, localStorage `pf_vendas_view_modo`);
  a tabela de 1 linha NÃO mudou. `vendasItens2LinhasHtml(v)` (tabela `#vendasItensTable2`, sem arrastar/redimensionar coluna):
  linha de cima = a de hoje sem CUSTO (linha `tr[data-vidx]`, tem os inputs venda/pct → `vendasAtualizarLinha` funciona);
  linha de baixo `tr[data-vidx2]`. CÓDIGO: laranja = o que o cliente passou (`codigoOriginal`), azul embaixo = principal
  (só se diferente); MARCA: em cima a do cliente (`marca`), azul embaixo a interna (`marcaInterna`). Descrição editável.
- Último preço do cliente (`pfHistCliDados`, cache `_pfHistCliCache`, vem de `item_historico_precos` via
  `pfBuscarHistoricoPreco`; PV- = vendido, V- = só cotado; ignora a cotação aberta; mesma marca, senão outra avisando):
  etiqueta + preço + data, apagado; mouse/toque → `vendasHistPop` mostra o OUTRO (vendido ↔ só cotado).
- v115.2374 ("dois cliques na seta e o preço ficasse igual da última venda"): setinha do preço (`pfPrecoUltimoBadge`) — 1 clique = histórico
  (`pfPrecoUltimoClique`, espera 280 ms), 2 cliques = `pfPrecoUltimoUsar` (vendaOverride = preço do `_pfPrecoUltimoCache`: último VENDIDO, senão o cotado;
  avisinho verde/âmbar com preço, data e marca se for outra; autosave + desfazer).
  v115.2375 ("o preço pode estar abaixo da margem de hoje"): compara com `vendasCalcVenda(custo, uf, v.margem)`; abaixo = aviso VERMELHO 6 s
  "⚠ Margem fica X% — abaixo dos Y% de hoje (pela margem seria R$ Z)" e a mesma linha no balão da setinha.
- Total do item embaixo (`vendasAtualizarTotalLinha`). Ações = `vendasItemAcoesHtml` (compartilhado com a tabela).
- v115.2144: largura das colunas ajustável (alça na borda do cabeçalho, `vendas2ColRes`; 2 cliques/"↺ larguras" volta,
  `vendas2ColPadrao`; localStorage `vendas_item2_cols`, padrão `VENDAS_C2_PADRAO`); v115.2158: a divisória troca espaço SÓ entre as duas vizinhas
  (antes saía da DESCRIÇÃO, a elástica); 🎨 no cabeçalho DESCRIÇÃO = cor do último
  preço (`vendasHistCor`, localStorage `pf_hist_cor`, com cor = sem transparência); listra do tema por ITEM (`vendas2Fundo`).
- v115.2150 IPI/ST (jeito "Y"): vêm do CADASTRO DO PRODUTO — campos `ipi`/`st` em % (form do produto `prodIpi`/`prodSt`,
  importação de planilha mapeia colunas ipi/st; `pfImpostoPct` lê "3,25"/"3.25%"). Ficha = código + marca interna/cliente,
  senão a 1ª do código com imposto (`vendasProdImpIdx`, cache 60 s, zerado no `cadSave` de produtos). Modo 2 linhas: em cima
  UNIT. FINAL (`data-final`) = preço + IPI + ST (ambos % sobre o preço, `vendasItemValores`); embaixo a caixa do preço sem
  imposto (`data-field=venda` na `tr[data-vidx2]`) + "+ IPI x + ST y" (`data-imp`) + total com impostos. Tabela de 1 linha,
  resumo e PDF da cotação NÃO mudaram (ainda sem imposto).
  Prévias em `docs/referencias/previa-cotacao-2-linhas*.png`.

## Ideias guardadas pra testar depois (não implementadas)
- **📺 TVs do estoque — PENDÊNCIA** (prévias aprovadas em 30/set/2026, falta decidir e fazer): `docs/referencias/tv-estoque/`
  (`tv-solicitacoes.png`, `celular-estoque.png`, `tv-pedidos.png`). TV 1 = fila de solicitações ao estoque (📏 medida, 📷 foto,
  🔍 conferir saldo, 📦 amostra) com quem pediu, o quê, horário, tempo esperando (verde ≤15 min, amarelo ≤30, vermelho >30),
  "🔔 NOVA" + som/voz, "🙋 fulano pegou"; QR code → celular do estoque (Peguei / Feito com foto ou medida → cadastro + aviso
  ao vendedor). Base: tabela `fotos_solicitacoes` (+ campo tipo), medida em `medida_pecas_v1`; botão 📷/📏 na linha do item da cotação.
  TV 2 = pedidos em colunas A separar → Separando → Separado → Faturado (urgente em vermelho). Em aberto: andamento dos pedidos
  vem do ERP ou o estoque marca no celular? Som = bipe ou bipe + voz? URL própria em tela cheia (ex. `?tv=solicitacoes`).

  **Demonstração pra apresentação** (02/10/2026): `demo/estoque-tv.html` — página SEPARADA do sistema (dados fictícios,
  não lê/grava nada) com as 2 TVs vivas pro iPad: solicitações (tempo ao vivo, 🔔 NOVA + bipe + voz pt-BR, tocar = pegou/feito)
  e pedidos em colunas que andam sozinhos. Botões no topo (trocar tela, ⏸ automático, 🔊, ↺); teclado 1/2, espaço, N, P.

- **🧾 Itens cotados SEM cadastro — PENDÊNCIA** (pedido do Vitor em 30/set/2026): na cotação, todo item — mesmo sem cadastro
  (código que não existe no estoque/cadastro) — precisa ficar registrado (código, marca/descrição digitada, cliente, vendedor,
  data, qtd). Quando esse item for cadastrado no futuro, o sistema avisa "este item foi cotado N vezes (por X clientes) antes de
  ter cadastro". Base provável: as cotações salvas (`partsflow_cotacoes_v1`) já guardam os itens — dá pra contar de lá; se não
  guardarem o item sem ficha, gravar num log próprio compartilhado (colapsar por código normalizado — ver regra do sync).
- **🔄 Substituto quando o item está ZERADO — PENDÊNCIA** (pedido do Vitor em 30/set/2026): na TELA DA COTAÇÃO, item sem saldo
  (ou sem cadastro) precisa mostrar na própria linha se tem outro que dá pra usar no lugar e que TEM saldo (ex.: "🔄 212345 tem
  saldo 8 — trocar"), com botão pra trocar/adicionar. Já existe: pares "substituto" em `rel_decisoes_v1` (`relSubstitutosDe`,
  resposta "🔄 Um substitui o outro") — mas só aparecem dentro do modal 🔗 (`relSubstitutosHtml`), e a etiqueta conta `_nSubst`
  sem dizer se tem saldo. Juntar outras fontes: irmãos substitui/similar dos Componentes Cardan (`pfDesenhoDe`/equivalentes),
  conversões/equivalentes do cadastro de produto, e as outras fichas do mesmo código (a "cotação enxuta" já troca por marca com
  saldo). Mostrar só quem tem saldo > 0 primeiro.
- **⌨️ Atalho de busca de PEDIDO do cliente — PENDÊNCIA** (pedido do Vitor em 30/set/2026): um atalho rápido igual ao Alt+B
  (`pfItemCardAtalho`/`pfItemCardBuscaAbrir`, busca de item) que busque pelo pedido do cliente (nº do pedido, nome do cliente,
  talvez nº da NF/OC do cliente) e mostre como está o pedido — situação (solicitado/comprado/faturado/chegou: logs
  `pfSolicitadosEventos`/`pfComprasEventos`/`pfFaturadosEventos`/`pfChegadasEventos`, pedidos de venda) e a PREVISÃO DE ENTREGA,
  pro vendedor responder o cliente na hora. Tecla ainda a definir (Alt+C já é usado; sugerir Alt+P).
- **📲 Avisos ao cliente pelo WhatsApp — PENDÊNCIA** (pedido do Vitor em 30/set/2026): sincronizar com o WhatsApp pra avisar o
  cliente (1) quando o PEDIDO FOI EMITIDO e (2) quando foi FATURADO e está DISPONÍVEL PRA RETIRADA. Hoje o sistema só abre
  link `wa.me` (a pessoa aperta enviar); não há API. Opções a propor: (a) semiautomático — botão/lembrete no pedido que abre o
  WhatsApp com a mensagem pronta (grátis, sem risco de bloqueio); (b) automático — WhatsApp Business Cloud API (Meta, oficial,
  modelos de mensagem aprovados, custo por conversa, precisa de número próprio e Edge Function no Supabase guardando o token)
  ou provedor tipo Z-API/Evolution (mais simples, não oficial, risco de banimento). Gatilhos: pedido de venda criado
  (`pfPedidoVendaEventos`) e faturado (`pfFaturadosEventos`); telefone/WhatsApp do cadastro do cliente; opt-in do cliente.
  Casa com a pendência do atalho de pedido (mesma "situação do pedido").

## Segurança do banco (revisão de 30/09/2026) — LER antes de criar tabela/política
- O app COMPARTILHA linhas entre usuários (dados da empresa gravados em `user_id = MY_USER_ID`, logs de todos): a regra
  é "da empresa", não "só o dono". Função `pf_eh_da_empresa()` (logado + tem linha em `profiles`) e `pf_eh_admin()`
  (security definer, só `authenticated` executa). `user_sync`, `user_cadastros`, `transit_notas_processadas`, `cot_*` =
  RLS ligado + política "empresa acessa (logado com perfil)". Antes estavam com RLS DESLIGADO = abertas pra quem tivesse
  a chave pública do site (inclusive sem login) — incluindo a `anthropic_key` que vai no sync.
- **Tabela nova: SEMPRE `enable row level security` + política** (nunca deixar RLS off). Backups/temporárias: RLS ligado
  sem política (trancadas). Testar com `set local role anon` / `authenticated` + `request.jwt.claims` num `begin…rollback`.
- `profiles`: só admin cria/remove (`pf_eh_admin`); leitura só logado; `handle_new_user` (sem gatilho) grava sempre role
  'user'. Edge Functions temporárias `claude-tmp-*` e `debug-scrape` DESATIVADAS (410 + JWT) — não criar função aberta
  com service role; `resposta-fornecedor` usa segredo no header.
- Pendências (doc "PartsFlow — Segurança e manutenção"): trocar a chave da Anthropic; desligar signup público e ligar
  proteção de senha vazada no painel; rever login externo (Encopel, role `ferr_margem`); `cached_credentials` guarda
  `btoa(senha)` no navegador (login offline) — trocar; levar a chave da IA pra Edge Function.

## ⏱ Sessões dos usuários (v115.2003; atalho v115.2357)
- Relatório `pfSessoesAbrir` (só admin `pfSessEhAdmin`, senha em `pf_admin_config.senha_sessoes`, liberado 10 min) → `pfSessoesRelatorio(dias)`: online agora,
  tempo ativo, telas, navegador, IP. Entradas: ⋯ → 👤 Usuários → ⏱ Sessões e, desde a v115.2357, card **Ferramentas → ⏱ Sessões dos usuários** (`ferrSessoes`).
- v115.2358 **📝 Modificações dos usuários** (Vitor: "é importante registrar também as modificações" → opção C): tabela `pf_auditoria` (RLS: insert só do
  próprio `user_id = auth.uid()` + `pf_eh_da_empresa()`, select só `pf_eh_admin()`; pg_cron `pf_auditoria_limpar` apaga > 180 dias). Captura no
  `pfCarimbarMudancas` (só gravação da TELA, fora do modo demonstração) das chaves em `PF_AUDIT_KEYS` [área, importante]: lista com id → criou/alterou/apagou
  por item; objeto → alterou. Importante = antes → depois por campo (`pfAuditDiffCampos`, até 14 campos, valor curto); resto = só quem/quando/o quê. Fila
  `_pfAuditFila` (mesmo item junta) sobe a cada 2 min e no pagehide (`pfAuditSubir`); > 25 itens numa gravação = 1 linha "N itens de uma vez".
  Tela `pfAuditAbrir` (mesma senha do Sessões: `pfSessoesAbrir(depois)`): período, pessoa, área, busca, ⬇ Excel. Botão 📝 no relatório de sessões e no card.
  Área nova importante → linha no `PF_AUDIT_KEYS`.

## 🧩 Cargos e permissões (v115.2366; prévia `docs/referencias/cargos/`)
- Vitor: "quando criarmos usuários, colocamos o cargo e as permissões serão de acordo com o cargo… com suas exceções". Tabela `pf_cargos`
  {id,nome,nivel user|gestor,modulos,ordem} (RLS: empresa lê, só `pf_eh_admin` grava) + `profiles.cargo`/`profiles.excecoes`. O `_canSee` continua lendo
  `profiles.modulos` = `pfCargoEfetivo(cargo, excecoes)` (recalculado no `savePermissions` e no `pfCargosGravar` pra todos do cargo). Sem cargo = avulso (como antes).
- Tela: ⋯ → 👤 Usuários → "🧩 Cargos" (`pfCargosAbrir`/`pfCargosRender`, matriz permissão × cargo, ➕ Novo cargo, apagar só com 0 pessoas); no usuário
  (`openPermPanel` → `pfPermCargoMontar`) select Cargo + Nível, cada linha "do cargo" ou "★ exceção … só pra ele" + "↺ padrão" (`pfPermMarcar`). Convidar/cadastrar
  sem convite têm select de cargo (`.pfCargoSel`). Permissão nova → linha no `#adminPermPanel` (a matriz e o cálculo leem de lá: `pfPermGrupos`/`pfPermChaves`).
- Triex hoje (21/10/2026): Comprador = Murilo, Everton · Vendedor = Mineiro (adenicio), Alaina, Fellipe, Carlos Candis (nível gestor) · Gerência = vitor.lima (gestor)
  · sem cargo: carlos.henrique, Bruno (Encopel, externo). Faltam criar: Marco, Leila, Matheus, Danilo, Cesar, Caina (vendas), Fernando + 3 (estoque). Financeiro usa o da Encopel.
- v115.2367 ("já cria de diretor"): níveis `PF_NIVEIS` Usuário/Gestor/Diretor (`pfNivelOk`, `pfNivelOptsHtml`); Diretor pode tudo o que o gestor pode
  (`pvEhAdminOuGestor`, `pfVR2PodeGeral`, `pfEhGestorOuAcima`); `pfEhDiretor` pro que for só de diretor. Carlos Henrique = Gerência, nível gestor.
  Checagem nova de "gestor" → usar `pfEhGestorOuAcima()` (nunca `role==='gestor'` sozinho).

## Liberar Espaço (Ferramentas, só dono)
- v115.2233: "Selecionar todos" (`ferrLiberarMarcarTodos`) + soma do marcado (`ferrLiberarSoma`); a chave do LOGIN (`sb-…-auth-token`,
  selo 🔒 LOGIN) fica fora do "todos" e o confirmar avisa se ela estiver marcada.
- v115.2243 BUG ("cadê os ícones? sumiram depois que limpei"): a sync é incremental (só busca o que mudou) e o apagado só voltava no F5;
  agora o Apagar zera a marca d'água (`_pfSyncMarca`/`_pfUltimoPullCompleto`), chama `pfSyncPull` e reaplica os ícones (`pfAplicarIconOverridesNaTela`).

## Notícias do setor / banners de marca (v115.2133)
- Robô `noticias-scraper` (Edge Function, v5): lê a home da Revista M&T CARD POR CARD (bloco de um `DataNota` até o próximo);
  a v4 casava data/foto/título por ORDEM em listas separadas e, com 30 datas × 22 fotos, trocava foto/categoria/data das
  notícias. Foto só vale se o nome do arquivo bater com o slug do link (mesma trava no app, `pfNoticiasBuscarViaScraper`).
  Pra testar o robô daqui: `net.http_get` (pg_net) pelo SQL e ler `net._http_response` (o proxy bloqueia supabase.co/revistamt).
- Marcas (lateral do banner): `pfNoticiasLoad` NÃO apaga mais notícia de marca sem foto; `pfNoticiasBuscarMarcasComIA` não
  apaga as antigas quando volta vazio (nova substitui só a da mesma marca, até 7) e aceita notícia sem imagem; lateral completa
  com as marcas da semente se tiver < 2; card sem foto/foto bloqueada = degradê AZUL (v115.2137, era laranja) com o NOME DA MARCA grande (foto por cima); banners trocam a cada 10 s, marcas a cada 25 s;
  "🔄 Atualizar agora" do dono busca marcas na hora.
- v115.2240 (Vitor vai apresentar: "arruma as notícias sem foto"): na lista de notícias da home (`pfCategoriasRender`) notícia sem foto
  (as de MARCA nunca têm) = quadrinho com o nome da marca na cor dela (`pfNoticiaMarcaTile`, cores em `PF_NOT_MARCA_COR`); o `pfNoticiasLoad`
  tira notícia de marca que só tem o NOME igual (prefeito/candidato/eleição/futebol… — "Jackson Carraro pré-candidato").

## Campos de número / link do cliente (v115.2136)
- Clicar num campo de NÚMERO seleciona o valor inteiro (é só digitar): listener global `focusin`+1º `mouseup` (perto de
  `pfItemCardGarantirCss`); vale pra type=number, inputmode numeric/decimal e texto que só tem número/preço/% —
  código com letra (212279-1XSC), data e telefone ficam normais; `data-pf-no-sel` desliga.
- Link de cliente (`?f=`): CSS no `<head>` (`#pfLinkPublicoCss`) esconde tudo do body menos `#pfFormClienteOverlay` e mostra
  "Carregando formulário…" — o sistema por trás nunca aparece (nem logado). Todo formulário público usa esse id.
- Garantia: o PartsFlow NÃO tem nº de NF (é do ERP); a janela do link lista os pedidos de venda da peça pro cliente
  (`pfGarVendasRender`, via `pvLoad`) e "usar esta data" preenche a data.

## Garantia DANA pelo RMA (v115.2132)
- RMA de cliente → bloco "🛠️ Garantia DANA" (`pfGarBlocoHtml` dentro de `rmaVerDetalhe`); desde v115.2135 também dá pra marcar
  "🛠️ É garantia DANA" na Nova RMA (`rmaGarDanaIn` → `r.garantiaDana`, abre `pfGarLinkAbrir` ao salvar) e o card da lista mostra a etapa. "🔗 Mandar link pro cliente"
  (`pfGarLinkAbrir`/`pfGarLinkEnviar`) grava `formulario_links` com tipo `garantia_dana`, `cliente_ref` = id do RMA, prefill
  {cliente, rma, peca, pecaDesc, nf, nfData} (NF = a da Triex pro cliente = "venda ao consumidor final" da Dana).
- Página pública: `pfFormClienteBootstrap` desvia pra `pfGarFormRender` quando o link é `garantia_dana`; campos em
  `PF_GAR_DANA_CAMPOS` (cada um com a célula do modelo), fotos em `PF_GAR_DANA_FOTOS` (marca/lote/NF/defeito obrigatórias),
  reduzidas pra ~1600 px JPEG e subidas em `cadastro-clientes/<codigo>/` (policy já existente), `arquivos[].slot`.
- Resposta: `pfFormClienteChecarSubmissoes` joga em `rma.garantia.resposta` + pendência "🛠️ Cliente respondeu a garantia".
  O Vitor confere/corrige no RMA (`pfGarCampo` → `rma.garantia.validado`) e "📄 Gerar formulário Dana" (`pfGarGerarExcel`)
  preenche o modelo oficial `data/modelos/garantia-dana.xlsx` com ExcelJS 4.4.0 (jsdelivr/cdnjs, `pfGarExcelJS`) — mantém
  logo/formatação — e encaixa as fotos nos quadros da aba FOTOS (`PF_GAR_DANA_BLOCOS`). Dados fixos da Triex em `PF_GAR_TRIEX`
  (CNPJ 00.609.213/0001-15, São Paulo/SP, (11) 2632-5622). Só Dana (cada fábrica tem formulário próprio).
- v115.2151: no link, cada foto tem "📷 Tirar foto" (capture) e "📁 Escolher arquivo" (galeria/arquivos, aceita PDF). A foto da
  NF SAIU do link (`PF_GAR_DANA_FOTOS` nf com `triex:true`): a Triex anexa a nota no RMA — `pfGarNfBoxHtml` (janela do link
  e bloco do RMA) com "📋 Colar print" (`pfGarNfColar`, clipboard; Ctrl+V com a caixa na tela também cola) e "📎 Enviar
  arquivo" → `pfGarNfSalvar` sobe em `cadastro-clientes/interno/rma-<id>/` e grava `r.garantiaNf`; o Excel usa ela no quadro
  da NF. PDF não entra como imagem na planilha (avisa). Fotos ocupam o quadro todo do modelo (~545x410 px, centralizadas).
- v115.2146: `formulario_links` ganhou política SELECT pra `authenticated` (`pf_eh_da_empresa()`) — antes o logado não lia o
  link e a resposta de garantia virava "📋 Novo cadastro recebido" e era marcada processada sem ir pro RMA. Agora sem achar o
  link/RMA a submissão NÃO é marcada (tenta de novo); pendência com mesmo id não duplica.
- v115.2145: aviso 🔄 **RMA / Garantia** na barra de notificações (`rma` em PF_AVISOS_CONFIG_DEFAULT/LABELS/LOG_KEYS e
  iconePorEtapa): log compartilhado `pfRmaEventos` (`pfRmaEventoAdd`, entra no merge de logs do sync), hoje gerado quando o
  cliente responde a garantia pelo link; painel lista e abre `rmaVerDetalhe`. Outros eventos de RMA: usar `pfRmaEventoAdd`.

## RMA — consulta, relatório e RMAs do item (v115.2152)
- `ferrRMA` = busca (cliente/código/descrição/nº) + filtros vendedor/período/status/tipo/motivo em `window._rmaF`
  (`rmaFiltradas`, resultado em `#rmaRes` via `rmaRenderRes`, sem perder o foco da busca) + números (`rmaKpisHtml`).
  Aba 📊 Relatório (`rmaRelatorioDados`/`rmaRelatorioHtml`): agrupa por peça/cliente/vendedor/motivo; "% do vendido" =
  peças devolvidas ÷ peças dos pedidos de venda do período (`rmaVendidoPorCodigo`); ⬇️ Excel (`rmaRelatorioExcel`, SheetJS).
- RMA ganhou `vendedor` (Nova RMA com sugestão `rmaSugerirVendedor`: PV do cliente com a peça > PV do cliente > vendedor do
  cadastro; editável no detalhe, `rmaVendedorSalvar`). Motivo vazio = "garantia DANA"/"(sem motivo)" (`rmaMotivo`).
- v115.2641 ("qnd eu colocar o código do item, já deve puxar descrição e as marcas que eu tenho"): na Nova RMA, código do item (onchange `rmaItemCod(i)`) →
  `vendasBuscarItem(cod,{semEquiv,silencioso})` puxa a descrição (se vazia) e as marcas; marca única entra sozinha, várias viram datalist no campo Marca + dica
  "✔ DESC · marcas: X, Y" (código não cadastrado = aviso). Campos temp `_marcas`/`_achou`/`_descCad` são tirados no salvar (`rmaSalvarNova` mapeia só os campos limpos).
  PENDENTE (pedidos do Vitor, a confirmar): campo Cód. cliente (igual cotação) + puxar últimos pedidos de venda do cliente (PF não tem NF, é do ERP); mensagem genérica
  de RMA quando a peça NÃO é DANA (hoje `pfGarMsg` é só Dana).
- Cotação: botão direito → "🔄 RMAs deste item (N)" → `vendasRmasItem(i)` (números 12m, aviso se o cliente da cotação já
  devolveu, lista clicável). `rmaDoCodigo(cod)` compara código normalizado. Prévias em `docs/referencias/rma-consulta/`.

- v115.2208 BUGs do RMA: (1) "🔗 Mandar link" de novo APAGAVA `garantia.resposta`/`validado` → agora mantém; e
  `pfGarRecuperarResposta(r)` (no `rmaVerDetalhe` e ao abrir o `ferrRMA`, 1x por RMA/sessão) busca a última submissão de
  QUALQUER link de garantia do RMA (`formulario_links.cliente_ref` = id) e põe de volta (`recuperada:true`) — a conferência
  (`validado`) não fica no banco. (2) Dashboard aparecia embaixo do RMA (redesenho sem pfNavigate, body com pf-view-dash) →
  `pfGarantirTelaFerramentas()` no começo do `ferrRMA` (navega pras Ferramentas sem pular pro menu, esconde #dash).
  (3) E-mail automático "RMA Concluída - Ajuste de Estoque" pro Henrique DESLIGADO (`PF_RMA_AVISO_AJUSTE_LIGADO=false`,
  pedido do Vitor "não enviar nada pro Henrique por enquanto"); o Ajuste de Saldo manual (`ajEnviarAjuste`) continua.

## Ofertas complementares na cotação (v115.2130)
- Faixa "💡 Ofereça também" (`#vendasOfertaBox`, `pfOfertaRender`, chamada no render da cotação e no `vendasRefresh`).
  Regras compartilhadas `pfVendasOfertas` (`PF_OFERTAS_PADRAO`: eixo→óleo 85W140/80W90, motor de REFORMA→aditivo/silicone/
  trava-rosca/15W40, transmissão→óleo de transmissão, hidráulico→óleo hidráulico): termos na descrição (`relComeca`) + % mínimo
  dos itens + família opcional + `soReforma`. Reforma = pontos em `pfOfertaReforma` (kit do motor, qtd 3/4/6/8, cliente
  serviço/consumo) contra estoque (qtd ≥10, cliente revenda); precisa ≥2.
- "Oferecer" aceita código (sem espaço, com número → `vendasBuscarItem`) ou palavras da descrição (`pfOfertaBuscarProdutos`,
  filtro rápido `pfOfertaRegexSemAcento`, cache 2 min; normalizar as 228 mil linhas travava ~3 s). Item adicionado leva
  `it.oferta=<id da regra>` (estatística de 30 dias sai das cotações salvas); "dispensar" = `v.ofertasDispensadas`.
- Tela de regras `pfOfertasAbrir` (⋮ Mais ações e Assistente de Vendas → Geral); só admin/gestor altera (`pfVR2PodeGeral`).
  Os códigos reais dos químicos ainda não foram passados pelo Vitor — as regras padrão buscam por descrição.
- "❓ Como funciona" (v115.2131, `pfOfertasComoFuncionaHtml`) no topo da tela de regras + "?" na faixa da cotação (pra todos)
  abre direto nele. Se mudar a pontuação da reforma ou a busca, ATUALIZAR esse texto junto.

## Sessão 08/10/2026 (v115.2257 → v115.2266) — resumo em `docs/CONTINUAR-AQUI.md`
- 🎓 Modo Apresentação salvo por usuário (`pfModoApresPrefs_v1` {on,ts}, merge próprio no pull, mais novo vence) — sobrevive ao Sair.
- 👁/🚧 compactos em cards baixos/abas (`pfCardOlhoMarcarCompactos`, classe `.pfOlhoCompacto`, < 56 px).
- Cotações demo de lote apagado: filtradas na LEITURA (`pfDemoCotSemApagados` no `pfRawGetItem`).
- Notícias: `pfNoticiasPuxarRapido()` no começo do `pfSyncPull` (3 linhas da empresa, ts mais novo vence, redesenha).
- 📺 card TVs do estoque (`ferrTvsEstoque`, só dono).
- 🧾 **Solicitação de NF ao Fiscal** (`ferrSolicNF`, `pfSnf*`, `_canSee('ferr_solic_nf')` + toggle): modelo `data/modelos/solicitacao-nf.xlsx`
  (aba "H. MATIAS"; linha 46 estava escondida no modelo original), ExcelJS (`pfGarExcelJS`), histórico `pfSolicNF_v1` (lista por id, `__cfg` =
  e-mail, padrão `PF_SNF_PARA_PADRAO`), valor = CUSTO das fichas do estoque (`pfSnfFichas`). Falta: código numérico da marca (Vitor manda a lista).
- Solicitação de Fotos: ícones `PF_SF_IC_WHATS` (pack 384) / `PF_SF_IC_CAM` (095). Foto recebida = aviso na barra (`foto`, log `pfFotosEventos`,
  `pfFotosEventoAdd`, `pfFotoEvMeu` — só quem pediu, admin vê todas); o popup `sfMostrarPopupFoto` não é mais chamado.
- Assistente de Vendas: `pfVendasRegrasIAAbrirPainel(opc)` — `{cliente:true}` abre em "De um cliente" com o cliente da cotação, `{lista:true}`
  sem cliente; chip "🤖 Regras do cliente" no cabeçalho da cotação; busca de cliente sem acento. `pfAtalhoIdSemAlfinete` tira `vendas_ia*`,
  `<button>` e `.pfBtn` das 3 rotinas de opacity do alfinete.
- Carta de Correção: `CCC_PARA_EXTRA_EMAILS` (faturamento@encopelrolamentos.com.br no "Para").
- Testes: Playwright **1.56.1** (casa com /opt/pw-browsers/chromium-1194); servidor http no MESMO comando do teste.

## Sessão 23–24/10/2026 (v115.2381 → v115.2405) — descrições padrão, catálogo, kits e grupos
- **Substituições de Descrição são da empresa** (v115.2381): `desc_substituicoes_v1` e `catpdf_traducoes_v1` no sync (PF_SYNC_KEYS + sharedKeys +
  PF_CATALOGO_UNICO_KEYS). Regra = {id:'s:DE', de, para, exato, comeca, tsMod}; remover = lápide `del` (`substSalvar` monta; `substCarregar` só ativas).
  Antes ficavam só no navegador e o Sair apagava. Tipo **"começa com"** (v115.2388, `comeca`): "PARAFUSO…" → "PARAFUSO". `substAplicarSeguro` (cache, não
  reaplica regra cujo "para" contém o "de"). **As regras valem pra TUDO** (v115.2400): itens da cotação (`vendasDescPadrao`, 1x por item `it._dr`),
  lista da busca Série/Modelo, catálogo. 🔁 Aplicar nas peças já cadastradas (`substCadAbrir`, prévia antes→depois; Triex marcada também).
- **2 descrições** (v115.2384): Descrição = resumo (com regras); Descrição Completa = igual ao catálogo em português SEM regra; texto em
  inglês/italiano vai pra `descricaoOriginal`. Ficha vazia do estoque recebe a do catálogo (v115.2385, `descDoCat`).
- **✏️ Arrumar descrições** no 📖 Catálogo (v115.2386, `pfCatEnvArrAbrir`): completa × resumo editável + 💾 regra; abre ao salvar catálogo novo e já
  vem com as regras de hoje aplicadas (linhas amarelas, v115.2389).
- Catálogo: salvar não trava com "Failed to fetch" (v115.2387: `pfStorageSubir` tenta 3x, continua de onde parou `N._up`, escaneado em JPEG, PDF > 15 MB
  não bloqueia). Números do desenho: **arrastar o círculo** e **🎯 Ajustar com IA** (recorte ampliado, `pfCatEnvMarcaRefinarIA(btn,id,gids)`; todos os
  desenhos de uma vez; caixa "ajustar ao salvar" no escaneado/Dana) — v115.2394/2395. `pfCatEnv_v1` sincroniza **catálogo por catálogo** (tsMod + `del`, v115.2396).
- Cotação: cabeçalho do cliente em 2 visuais A/B (v115.2392, `vendasCabEstilo`, `pfCotCabPrefs_v1` por usuário; botão "🤝 FICHA (CRM)"; "#NOVA").
  Cotações abertas reabrem sozinhas após F5/modo monitor (v115.2393, `pfCotAbertas_v1`, 30 min). Esc na lista Série/Modelo fecha só a lista (v115.2391).
- **Busca Série/Modelo** (cotação): janela acima do dock (v115.2397); "+ Adicionar" só o que está à vista (v115.2398); **kits** (`vendasKitInfo`: catálogo
  kitInclui/kitPai, cadastro ehKit/composicaoKit, descrição KIT/JOGO/CONJUNTO/"INCLUI ITENS") em bloco próprio, fora do "selecionar", aviso de duplicidade
  kit × avulsas (`vendasKitConflitoAbrir`) — v115.2401–2403; **TIPO DE PEÇA** (`vendasSerieTipoPeca`, v115.2404); **GRUPOS** (v115.2405,
  `pfPecaGrupos_v1`, padrão `PF_PECA_GRUPOS_PADRAO`: Vedação/Fixação/Rolamentos e buchas/Engrenagens e eixos/Kits; tela 🧩 `pfPecaGruposAbrir`).
- Vedação: "anel retentor"/"retentor do anel/de mola" = trava, não vedação (v115.2399).
- v115.2406 BUG ("estava na cotação e veio pra cá do nada, sozinho" — iPad): o Chrome do iPad descarta a aba em segundo plano e recarrega (sessão nova
  no `pf_sessoes`), sem `pagehide`. `pfCotAbertasGuardar` agora roda também no `visibilitychange` hidden e a cada 5 s com a cotação aberta (só grava se
  mudou); `vendasFecharModal` atualiza/apaga o guardado (fechar de propósito não reabre).
- v115.2407 BUG ("quando eu transfiro os itens, não vem pra cotação com a descrição certa" — lista ANEL ORING, cotação "ANEL O"): a transferência da busca
  Série/Modelo usava a descrição da PLANILHA do estoque (cortada no ERP). `vendasDescDaAplic(descLista, prodCad, descEst)`: lista > cadastro do produto > planilha,
  passando pelo `substAplicarSeguro` (no `vendasAplicAdicionarSelecionados` e no `vendasAdicionarPorAplicacao`).
- v115.2408 ("mas por que a IA não acha?"): o 🤖 Marcar com IA só procura os nº SEM círculo (`pfCatEnvNumsFaltam`); com todos já marcados ela nem era
  chamada e o aviso dizia "não achou". Agora avisa "✅ todos já estão marcados" e aponta o 🎯 Ajustar / arrastar o círculo (`jaTodos` no `pfCatEnvMarcarIA`).
- v115.2409 ("por que já não estava assim?"): o 🤖 Marcar com IA já roda o 🎯 Ajustar sozinho logo depois (`pfCatEnvMarcaRefinarIA(btn,id,gids,silencioso)`
  devolve {ajust,tot,erros} sem aviso) nos desenhos que ganharam marcas; um aviso só no fim.
- v115.2410 ("esse código aí, na verdade, é o part number do eixo" — catálogo DANA 176/414, ref 176.97.000.414): o eixo já existia SEM série (176/413 ·
  EIXO TRASEIRO · W20E e 176/414 · EIXO DIANTEIRO · W20E) e o catálogo do 176/413 criou a série "176.97.000.413" com 91 peças REPETIDAS. `pfAplicSerieVaziaJuntar
  (marca,modelo,pn)`: aplicações da mesma marca+modelo sem série ganham o part number como série (mesmo id, mantêm componente/máquina), a cópia do catálogo sai
  (grupo do catálogo vai pra `catGrupo`), peça só do catálogo herda componente/máquina. Roda no `pfCatEnvMandarAplic` e no `pfAplicJuntarSemModelo`
  (`pfAplicSerieVaziaReparar`, idempotente). Aviso ✅ "esse eixo já existe sem número de série" no `pfCatSerieInfoHtml`; posição do Dana vem do eixo que já existe;
  `pfAplicDesenhoDe` usa `catGrupo` antes do equip.
- v115.2411 ("ainda marca errado"): o 🎯 Ajustar (`pfCatEnvMarcaRefinarIA`) agora faz 2 aproximações por número — recorte GRANDE (35% do desenho) pra achar
  e recorte FECHADO (11%) em volta do achado pra centralizar —, a IA devolve o RETÂNGULO dos algarismos (box) em vez de um ponto. ≈ US$ 0,002 por número.
  `pfCatEnvNumAjustar(x)` = ia:1 ou ia:2 sem `aj2` (os do ajuste antigo voltam a aparecer no botão); arrastar à mão tira o `ia` (não é mexido de novo).
- v115.2412 ("perdi tudo que tinha feito?" — "Sem conexão" no meio do 🎯 Ajustar): nada se perde (cada grupo de até 6 nº é gravado assim que a IA responde;
  o botão mostra só os que faltam). Agora cada pedido tenta 3x (2 s, 6 s) em queda de conexão/IA sobrecarregada; grupo que falhar fica "pra depois" e o
  resto continua; aviso final mostra "ajustou X de Y — já gravados" + "⚠ N ficaram pra depois". `window._pfSemTraduzirErro` faz o `pfAlert` não trocar a
  mensagem inteira pelo `pfErroAmigavel`.
- v115.2413 (catálogo DANA 176/413 conferido com o PDF — as posições "faltando" estão VAZIAS na lista da DANA: Carcaça Central "FREE NUMBERS 12 13 14 20" +
  5/6/7/16/18/19 "Optional" sem código; o leitor estava certo). Ajuste: o nº do desenho no cabeçalho da lista pode vir "176-04--057" (2 tracinhos, Diferencial) —
  o regex do `pfCatEnvLerPaginaDana` aceita `[-.]{1,2}` (antes a lista ligava ao desenho só pela página vizinha).
- v115.2414 **📝 observações do desenho** (Vitor: "essas informações descritas nas figuras… seria bom estar em alguma observação do catálogo… sempre em inglês";
  prévia `docs/referencias/catalogo-observacoes/` aprovada): `pfCatEnvObsIA(g,pdf,key)` manda a PÁGINA INTEIRA do PDF (o recorte salvo corta o rodapé) + o desenho
  do sistema → `g.obs` {opc, livres, notas[{pt,en,nums}], lidoEm, ed} e `g.numsOp` [{n,cx,cy}] = nº no desenho SEM peça na lista (círculo cinza tracejado, só aviso).
  `pfCatEnvObsLer(btn,id,gids,{pdf,silencioso,forcar})` (abre o PDF por `pfGarUrlAssinada(c.pdfPath)`; editado à mão `ed` não é relido sem forcar); roda sozinho depois
  de salvar catálogo novo (depois do 🎯 ajuste). Caixa amarela `pfCatEnvObsHtml` embaixo do desenho (tela, popup da cotação): chips azul = tem peça / cinza = não vai,
  código de desenho de outro grupo vira link pro grupo, 🌐 texto original, ✏️ `pfCatEnvObsEditar` (janela padrão), 🔁 ler de novo. Link do cliente: prefill `op` + `obs`
  (c.html: `.hs.op` + caixa "📝 Observações"). Link já mandado não muda. Prévia da LISTA de catálogos (busca/filtros, por máquina + tabela) em
  `docs/referencias/catalogo-lista/` — o Vitor quis as DUAS (feito na v115.2415).
- v115.2415 **🗂️ lista de catálogos** ("como vão ficar organizados quando tiver vários?" → "gostei das 2 opções"): `pfCatEnvListaRender` = barra
  `pfCatListaBarraHtml` (busca `pfBuscaPalavras` em título/marca/série/máquina/código das peças do catálogo, selects Marca/Componente/Máquina, chips Todos /
  ✔ Com desenho / ⚠ Só lista / 🔗 Mandados pro cliente, modo 🚜 Por máquina | 🧩 Por componente | ☰ Lista) + `pfCatListaRes` (redesenha só o resultado, a busca
  não perde o foco). Linhas `pfCatListaLinhas`: catálogos + séries só com a lista (`pfCatSeriesExistentes` sem desenho, n≥5, só quem sobe); máquinas pelas
  aplicações da série (`pfCatListaMaqs`: "W20, W20E" + marca CASE → CASE W20 / CASE W20E), componente `pfCatListaComp`. Estado `window._pfCatL`, modo em
  localStorage `pf_cat_modo`. Tabela ordena clicando no título. A antiga seção "Séries só com a lista" (`pfCatSemDesenhoHtml`) não é mais chamada.
- v115.2416 BUG ("esse tem observação no desenho, já leu, mas onde vai mostrar?" — Bolts e Nuts do 176/413): a leitura daquele desenho deu erro e nada avisava
  (os outros 4 foram lidos). Agora erro fica em `g.obsErro` {msg,em} e aparece embaixo do desenho com "Tentar de novo" (lê SÓ aquele, `forcar`); o botão geral
  lê só os desenhos sem `obs.lidoEm` ("📝 Ler os N desenhos que faltam"); JSON da IA com vírgula sobrando é aceito.
- v115.2417 ("os cinzas ficaram fora do lugar"): a posição dos `numsOp` vinha da leitura da página inteira (imprecisa). `pfCatEnvMarcaRefinarIA(btn,id,gids,silencioso,campo)`
  ganhou `campo` ('nums' padrão | 'numsOp': ajusta os sem `aj2`); o `pfCatEnvObsLer` roda sozinho no fim nos desenhos com cinzas; link "🎯 acertar os cinzas" na
  caixa de observações (some quando todos têm `aj2`).
- v115.2418 ("os cinzas ainda não estão legais… melhor nem ter, já que está explicando… também vai pro cliente?"): círculos cinza SAÍRAM (tela interna e link).
  Fica só a caixa de observações (chips cinza no texto). Link do cliente: `op:[]` e a 1ª observação vira "Os números X, Y do desenho são opcionais e não vão nesta
  máquina." (opcionais sem peça na lista). `g.numsOp` continua sendo gravado, mas não é mostrado; o `campo` do `pfCatEnvMarcaRefinarIA` ficou sem uso.
- v115.2419 (conferindo o link 51fopqice1 do 176/413): no link do cliente a observação "ver desenho 176-01-0010" vira o NOME do grupo ("Bolts e Nuts" — o cliente
  não vê nº de desenho) e nota que só cita números que não vão nesta máquina (ex.: "(21) Versão longa" com 20/21 opcionais) não vai pro cliente.
- v115.2420 ("aqui vamos colocar a série, mas não obrigatório"): c.html pede "Série / chassi (se souber)" (opcional) antes de ver o catálogo → `maqSerie` na
  submissão (acesso e pedido) → `ped.maq.serie` (📥 Recebidos e aviso mostram "· série X").
- v115.2421 ("a foto é complicado ser obrigatória… o cliente pode acessar pelo PC"): no c.html a FOTO da máquina virou opcional ("(se tiver)"); sem foto o acesso
  é gravado com `arquivos:[]` (Recebidos já lidava com pedido sem foto). Obrigatórios: marca, modelo e ano.
- v115.2422 ("ainda está dando msg dos cinzas, mas não vai ter cinzas"): a caixa de observações não fala mais em "cinzas" — os opcionais viram 2 linhas
  "Opcionais que vão neste equipamento" (chips azuis) / "Opcionais que não vão neste equipamento (sem código na lista)".
- v115.2423 BUG ("eu ajusto o desenho mas ainda continua pra ajustar no botão azul"): número que a IA procura no 🎯 Ajustar e NÃO acha ficava ia:1 sem aj2 pra
  sempre (176/414 tinha 23) e cada clique tentava de novo. Agora ganha `ajNao=1` (sai do `pfCatEnvNumAjustar`), fica VERMELHO no 📍 Marcar números, a barra avisa
  "⚠ a IA não achou X, Y — arraste" (`pfCatEnvNaoAchou`) e o aviso final lista. Arrastar à mão tira `ia`/`ajNao`.
- v115.2424 ("fiz a cotação pelo link do catálogo… quando for enviar pro cliente, a maioria das vezes não quero mandar o código… o número no desenho, tipo 05";
  opção C): itens vindos do catálogo guardam `it.catRef` {gn: nome do desenho, n} (`pfCatEnvItensCotacao`, link e "➕ Cotação" do catálogo). `v.pdfCod`
  'desenho'|'' (salvo na cotação; a aberta pelo link já vem 'desenho') → `pfVendasPdfClienteDados` troca o código por `vendasDesenhoTxt(vendasDesenhoRef(it))`
  ("Carcaça Central · 05"; sem catRef procura no `pfCatEnvIdx`; sem desenho = vazio) no PDF (coluna DESENHO · Nº), WhatsApp e HTML. Troca no ▾ do PDF
  (`vendasPdfCodSet`) e na caixinha do "Escolher itens". O link NÃO pede CNPJ nem fica amarrado a cliente (Vitor: o cliente pode repassar).
- v115.2425 ("eu já não tinha subido o arquivo? tá pedindo pra eu subir"): na faixa 📥 Atualização da Spicer (`ccSpicerAtuBotaoHtml`), com folheto já lido
  no sistema aparece "✔ Gravar folheto pronto" (e o selo vermelho é clicável) → `ccSpicerAtuAbrir` (Ver o que muda → Gravar). Antes só tinha "Subir catálogo"
  (central), que pedia arquivo. Tarefa agendada "Vídeos novos pro banner" (seg e qui 8h39, Brasília): sessão nova pesquisa vídeos e acrescenta no videos-sugeridos.json.
- v115.2426 ("tá me levando pra cá o gravar"): o "✔ Gravar folheto pronto" já abre no "Ver o que muda" do 1º folheto pronto (`ccSpicerAtuPronto`).
- v115.2427 BUG GRAVE ("troquei pra ANEL ORING e salvei, não deveria trocar já de todos?"): o 💾 virou a regra "O → ORING" (só a palavra que mudou) e as
  regras "qualquer descrição" trocavam por PEDAÇO de texto — no Arrumar não rodava ("ORING" contém "O") e no resto trocaria TODO "O" (PARAFUSO → PARAFUSORING).
  Agora troca a PALAVRA inteira (`pfSubstRegex`/`pfSubstTrocar`, usados no `pfSubstAplicarUma`, `substAplicarSeguro` e `substAplicar`; até 3 letras, - ' . /
  contam como parte da palavra: "O-RING" não é tocado). Reparo 1x por navegador `pfSubstRepararOring` (ORING grudado em letra volta a "O"). A regra ainda não
  tinha subido pro servidor (conferido). E ("na ficha da Triex não deveria ficar a que eu coloquei?"): no ✏️ Arrumar descrições, resumo DIGITADO à mão vai também
  pra ficha da Triex do código (`pfCatArrGravar`, antiga em `descricaoAntes`); o que só a regra mudou não mexe na ficha da Triex. Aviso da linha `pfCatArrTxTexto`.
- v115.2428 **📘 Nomes padrão** ("quero as fichas padronizadas… a maioria das peças devem ter o mesmo nome, independente do fabricante"; prévia
  `docs/referencias/nomes-padrao/` aprovada, capturas `feito-*.png`): NÃO é lista nova — são as Substituições de Descrição agrupadas pelo "Para" (`pfNpGrupos`;
  nome sem jeito = regra "NOME → NOME"). Tela `pfNpAbrir`/`pfNpRender` (botão 📘 nas Substituições de Descrição e no cabeçalho do ✏️ Arrumar): jeitos em etiquetas
  (× `pfNpTirar`, "+ jeito" `pfNpJeito`), ➕ nome `pfNpNovo`, ✏️ `pfNpRenomear` (o nome antigo vira jeito), "Peças hoje · N fora" (`pfNpContar`, `pfNpRegraBate`) e
  "🔁 Padronizar" = `substCadAbrir`. No Arrumar: `pfNpSugerir` (jeito achado no texto do catálogo, ou mesma 1ª palavra + metade das palavras; "PARAFUSO" sozinho não
  sugere) → "📘 Parece X ✔ Usar / não é" (`pfCatArrNpUsar` ensina: descrição antiga vira jeito; `pfCatArrNpNao` em localStorage `pf_np_naoe`) e "➕ virar nome padrão".
  A regra "O → ORING" (criada no 💾 da v115.2427) vira "ANEL O → ANEL ORING" 1x. PF_FUNCOES ganhou a linha.
- v115.2429 **🖱 Cliques + 📍 local do IP** ("dá pra saber cada clique onde foi? e de onde é o IP?" → opção A): tabela `pf_cliques` (SQL em `supabase/pf-cliques.sql`,
  rodado pelo Vitor no SQL Editor — o apply_migration pelo MCP expirava; RLS: insert só do próprio + `pf_eh_da_empresa()`, select só `pf_eh_admin()`; cron
  `pf_cliques_limpar` 90 dias). Captura `pfCliqueReg` (click em captura, ligado no `pfSessaoIniciar`): botão/link/[onclick]/.pfBtn/checkbox/select/aba — campo de
  texto não conta; rótulo `pfCliqueRotulo`, janela `pfCliqueJanela` (overlay *Ov/*Modal/#vendasModal/#pfCrmFicha + título), extra "cotação N"; fila `_pfCliques`
  sobe no `pfSessaoFlush` (60 s, pagehide keepalive) por `pfCliquesEnviar`. Relatório "🖱 Cliques" nas Sessões (`pfCliquesAbrir`/`pfCliquesRender`, mesma senha,
  Hoje/7/30 dias, pessoa, busca). IP: `pfIpGeoHtml`/`pfIpGeoPreencher` (ipwho.is, cache `pf_ip_geo` 30 dias neste navegador; "🏢 rede usada por N pessoas").
- v115.2430 ("pensei que mostrasse o endereço do computador… esse não faz diferença pra mim" → opção A): SAIU a cidade/operadora do IP nas Sessões
  (`pfIpGeo*`, ipwho.is — só dava a cidade da operadora); volta a mostrar só o número. 🖱 Cliques continua.
- v115.2431 ("essas 3 telas de máquinas, não sei bem pra que serve cada uma" → prévias `docs/referencias/telas-maquinas/` → opção C "pode fazer"): as 3 continuam
  (Máquinas / Aplicações / Catálogos), cada card diz QUANDO usar (nome da máquina × série do componente × desenhos) e cada tela pula pras outras: `pfCatDaSerie(marca,modelo,serie)`
  acha o catálogo da série (ref = série, modelo desempata); Máquinas → botão "📖 desenhos ›" no componente; Aplicações → "📖 Ver os desenhos ›" (`pfCatLinkHtml`) embaixo do
  🚜 Vai em; Catálogo → "🧩 Lista de peças (N) ›" + "🚜 máquina ›" (`pfCatLigacoesHtml`); abrir catálogo de fora = `pfCatAbrirDe(id)`. Ideia combinada: depois de umas
  semanas olhar o 🖱 Cliques e juntar a tela menos usada (A ou B da prévia). Títulos dos cards NÃO mudaram (slug dos atalhos/ícones).
- v115.2432 (print da ☰ Lista de Máquinas: "tá certo?"): componente só da ficha saía "DANA DANA HR28000" / "FPT FPT F4HFE613" (fabricante + modelo que já
  começa com o fabricante) — `maqTxtLimpo` no `maqCompLinhas` tira a palavra repetida. Coluna "PEÇAS" da lista virou "PEÇAS MANUT." (conta só peças de manutenção).
- v115.2433 BUG ("tô no 2431 ainda" — modo monitor): o Cmd+Shift+R recarrega só a MOLDURA; o sistema de dentro (`?pfmonframe=1`) vinha do cache. O iframe
  agora ganha `pfv=<agora>` no endereço a cada abertura (script do começo do `<head>`).
- v115.2434 ("quero poder organizar por equipamentos que têm mais componentes confirmados, ex.: eixo, motor e transmissão"): select "Ordenar: por marca |
  mais componentes confirmados" na lista de Máquinas (`maqOrd`/`maqOrdSet`, localStorage `pf_maq_ord`): agrupa por nº de componentes com série ligada
  (`maqConfInfo().c`, mais completos primeiro; card/linha mostram MARCA + modelo). Vale pra Cards e Lista. Captura `docs/referencias/telas-maquinas/feito-ordenar.png`.
- v115.2435 BUG ("cadê as notícias?"): a Revista M&T TROCOU O SITE (links `/noticias/?slug=…`, cards `<a class="nc|lanc-card">` com img/`-cat`/`-t`/data
  "27 de outubro de 2026" ou "20/10/2026" dentro do próprio `<a>`) e o robô v5 voltou vazio — a lista vazia apagava todas as notícias (só ficavam as 3 de marca).
  Robô `noticias-scraper` **v6** (deploy direto no Supabase): lê card por card pelo `<a href="/noticias/?slug=">`, foto do próprio card; card sem data (ranking) fica fora.
  App: `pfNoticiasBuscarViaScraper` com robô VAZIO e notícias antigas na lista = mantém as antigas e dá erro (não apaga mais). Site mudar de novo → olhar o HTML
  pelo `net.http_get` + `net._http_response` (o proxy daqui bloqueia revistamt).
- v115.2436 **zoom + ⛶ tela cheia no desenho do catálogo** ("vou precisar ampliar a imagem pra conseguir ajustar" → opção C): `pfCatZStageHtml(MK,g,hs,modo)`
  (quadro `[data-pfcatvp]` + palco `[data-pfcatstage]` com `transform: translate scale`, botões ＋ − ↺ ⛶), rodinha/pinça (`pfCatZRoda`, ctrlKey = trackpad),
  arrastar o fundo / 2 dedos (`pfCatZPan`, listeners no window — NÃO usar pointer capture no quadro, senão o clique de marcar não chega no palco), limites
  `pfCatZAplicar`. Tela cheia = `#pfCatZFull` no body (z 100070, ‹ anterior / próximo ›, barra do 📍 Marcar números embaixo, Esc em captura no window),
  montada no `pfCatZDepois` (fim do `pfCatEnvVer`). Estado `window._pfCatZ` {id,bid,gid,full,n,f}. Círculos com `scale(calc(1 / var(--pfz)))` = mesmo tamanho na tela.
- v115.2437 ("ainda precisa dos 3 cards?" → opção A): o card **Aplicações — Modelos & Séries SAIU da Área Técnica** (a tela continua). Entradas: "N peças ›" do
  componente em Máquinas, "🧩 Lista de peças ›" do Catálogo, Alt+S (item fixo no `pfBuscaF`) e atalho do dock (`pfAtalhoRegistrar` junto dos slugs antigos).
  Alimentar = 📥 Subir catálogo → Print de 1 grupo. Ficam 2 cards: Máquinas e Catálogos de peças.
- v115.2438 BUG ("por que o desenho está ruim assim?" — ZF Flange de acionamento): na ZF o desenho ocupa só um pedaço da página e o corte saía com ~600 px
  (borrado na tela Retina e no zoom). Ao salvar catálogo ZF o PDF (vetor) é renderizado de novo na escala que dá `PF_CAT_DES_LADO`=2200 px no lado maior do
  desenho (`pfCatEnvEscalaHD`, máx. 8x e ~30 Mpx). Catálogo já gravado: botão "🔍 Desenhos em alta" (marca ZF, com PDF, algum grupo sem `hd`) → `pfCatEnvDesenhosHD`
  (refaz o corte igual ao da importação, confere a proporção com o `ar` antigo — diferença > 3% não troca —, sobe `c/<id>/<g>_hd.png` e marca `g.hd`; nº marcados ficam).
- v115.2439 BUG (print do ✏️ Arrumar da ZF: ARRUELA DE ENCOSTO → "📘 Parece ARRUELA DE PRESSÃO"): o `pfNpSugerir` aceitava só a 1ª palavra igual (2 palavras =
  50%). Agora precisa de 2+ palavras em comum (fora DE/DO/DA/PARA/COM/SEM).
- v115.2440 ("pra conferir o que realmente é a peça… olhar na imagem ou pesquisar no Google" → opção C, "com o código ZF"): no ✏️ Arrumar descrições cada linha
  tem a miniatura do desenho com anel laranja no nº (`pfCatArrVerHtml`; clique → `pfCatArrVerDesenho` = `pfCatEnvPopup`, que com o Arrumar aberto sobe pra z 100080;
  Esc fecha só o desenho) e "🔎 Google" (Google Imagens `"<código>" <marca do catálogo>`, aba nova). Tela cheia do desenho (`#pfCatZFull`) foi pra z 100090.
- v115.2441 **🚚 Rodoviário em Máquinas + catálogo Meritor** (Vitor: "quero subir esse catálogo da Meritor" → "já colocar em Máquinas… divisão de fora de estrada e
  outros veículos"; prévia `docs/referencias/maquinas-rodoviario/` aprovada, capturas `feito-*.png`): tabela de aplicação de rolamentos Meritor (2021, sem desenho)
  lida aqui do PDF (pymupdf, colunas pelas linhas da tabela) → `data/catalogos/meritor-rolamentos-2021.json` + PDF em `PF_CAT_PRONTOS` (Cadastros → Importar Produtos →
  📚 Catálogos já lidos). 113 rolamentos; Cone/Capa = `conversoes` (desc "cone/capa (tabela Meritor)"); modelos abreviados abertos no Python ("1113 /14 /16" = 1113,1114,1116;
  "26-310 /320"; "GM A/C/D 60 / 70"; MB "O355" = ÔNIBUS; "16/17/… 24 Ton." sem veículo → vai em `obs`) — ~314 veículos "MARCA MODELO". Aplicação = 1 por rolamento×componente
  {marca MERITOR, modelo 'TABELA DE ROLAMENTOS', equip EIXO DIANTEIRO/EIXO TRASEIRO/TRANSMISSÃO (= caixa de mudança)/EIXO, veiculo = lista "FORD CARGO 1317, VOLKSWAGEN
  17-220…", **`veicDireto:1`**, `posicao` (DIFERENCIAL/RODA/CÂMBIO/PONTA DE EIXO), `tipoVeic` CAMINHÃO/ÔNIBUS/UTILITÁRIO/MICRO-ÔNIBUS}. O `pfCatProntoAbrir`/`cadConfirmarImport`
  levam conversões, veículo e esses campos (reimportar atualiza o veiculo). `maqIndice`: aplicação `veicDireto` NÃO vira série de componente (G) — cada veículo vira
  máquina com `x.diretas`/`x.dirComp[equip][codigo]`/`x.nDir`; tipo = mais comum (`maqTipoVeicDe`). **Linha** `x.linha` = `maqLinhaDe` ('rod' se o tipo bate `MAQ_ROD_RE`
  caminhão/ônibus/utilitário/cavalo/van… ou só tem diretas; senão 'fora'); chips 🚜 Fora de estrada | 🚚 Rodoviário | Todos (`maqLinhaChipsHtml`, localStorage `pf_maq_linha`,
  padrão fora). Card/página com 🚚 e fundo azul (`maqIcone`), chip "⚙️ N peças MERITOR" + linhas por componente (`maqDirLinhasHtml`); página = bloco "⚙️ Peças por componente"
  (`maqDiretasHtml`: código → Alt+B, descrição, cone, capa com saldo, onde, saldo); veículo só com a tabela mostra só esse bloco. Busca de Máquinas acha pelo código e pelo
  cone/capa. Cotação: "cargo 1317" no Série/Modelo já traz os rolamentos (aplicBuscar procura no veiculo). Tabela nova de veículo pesado → mesmo formato (veicDireto).
  Depois (combinado): puxar os veículos dos Componentes Cardan pro Rodoviário.
- v115.2442 ("esse Cummins eu não tinha subido ainda?… marca os importados"): selo em cada 📚 Catálogo já lido (`pfCatProntosMarcar`, chamado pelo
  `pfCatProntosHtml` e depois do `cadConfirmarImport`): conta quantos códigos do json já estão no cadastro com a marca do catálogo (ou família, TX CUMMINS) →
  ✅ Importado (≥95%) · N de N peças / ◐ Em parte / ⬜ Ainda não importado; botão vira "🔁 Abrir prévia de novo". Json baixado 1x por sessão (`_pfCatProntoJson`).
  Cummins já estava importado (861 peças em Aplicações, conferido no banco em 28/10).
- v115.2443 BUG ("uma mesma cruzeta da LNG tem o mesmo código de um rolamento Meritor" — print do Carlos: Sorocard LR-40R rolamento "SIMILAR 801154 (MERITOR)",
  e no PF 801154 = CRUZETA LNG): `ccEqMarcaPeloCodigo` trocava QUALQUER marca pela do cadastro (801154 existe como LNG → virava LNG e a peça entrava no card da
  LNG). Agora marca escrita no catálogo (MERITOR, EATON, STAHL…) é mantida; só corrige vazio / SPICER / SOROCARD / REI. **Mesmo número em 2 marcas = peça diferente.**
  Aviso "⚠ mesmo nº em <MARCA> (<o que é>) — outra peça" SÓ nos códigos que coincidem (Vitor: "só os códigos que coincidem mesmo"): `pfCodMarcasIdx` (cadastro de
  produtos com a marca crua + Componentes Cardan pela linha + equivalentes com marca escrita, 60 s) → `pfCodOutrasMarcas(cod,marca)`/`pfCodOutrasMarcasHtml` na busca
  geral do Cardan (lista e tabela), na prévia do Importar Produtos (coluna Status; ex.: Meritor 802702 × DANA 802702 KIT DE VEDAÇÃO, 802760 × DANA KIT DE ENGRENAGENS)
  e nas peças do 🚚 Rodoviário. `pmInfo(cod, marcaSo)`: com marca, o saldo/descrição/conversões são SÓ dessa marca (não soma a peça da outra). Prévia do catálogo já lido
  mostra também "🔁 conversões: Cone X · Capa Y" e "🚚 N veículos: …" (antes as aplicações não apareciam).
- v115.2444 ("esses de conjuntos, como vão ficar? geralmente cjt de rolamentos ficam assim: JHM720249/JHM720210 OU JHM720249/10"): no json da Meritor
  cada cônico com cone ≠ capa ganha conversão de CONJUNTO (desc "conjunto cone/capa (tabela Meritor)") nos 2 jeitos: cheio "CONE/CAPA" e curto "CONE/cauda" (a
  parte da capa que muda; só com cone e capa do mesmo tamanho, cone 4+ caracteres, cauda até 2 — ou 3 com 3+ iguais: JHM720249/10, 9278/20, H715334/11; 387A/382S
  e 64450/64700 ficam só cheios) + cone e capa separados. Máquinas → "conjunto: …" com saldo embaixo da descrição; cone/capa pelo começo do desc (`^cone`/`^capa`).
- v115.2445 **🔗 conjunto na cotação** (Vitor: "não correr o risco de o cliente pedir o conjunto e eu mandar só a capa ou o cone… ele me mandando o número Meritor"
  + "fica separado capa ou cone, mas às vezes fica o conjunto mesmo… com a /"): ficha do cadastro com conversões `^conjunto` = conjunto (`vendasConjuntoIdx`, 30 s:
  'p:'+código da ficha e 'c:'+cada ref de conjunto). No `vendasAdicionarItem`, ANTES da busca normal, `vendasConjuntoDe(cod)` (código da ficha, ou o próprio ref do
  conjunto quando ele não está no estoque) → `vendasConjuntoDigitado`: mesmo número no estoque em OUTRA marca (Meritor 802702 × DANA kit) = janela
  `vendasEscolherAbrir` (padrão: cabeçalho escuro, ✕, Esc) "qual o cliente pediu?" (a outra = fluxo normal com `_vendasConjPular`). `vendasConjuntoAdicionar`:
  1) conjunto com código próprio no estoque ("JHM720249/JHM720210" ou "/10") = 1 linha; 2) senão cone E capa, mesma qtd, as 2 linhas; parte que não tem no estoque
  entra sem saldo ("CAPA DO ROLAMENTO (conjunto …)") + aviso. Regras do Assistente (`pfVR2Aplicar`) valem. Linhas marcadas `it.conjMeritor` {cod,marca,parte,grupo} →
  etiqueta `vendasConjEtqHtml` (🔗 cone/capa/conjunto · MERITOR X; vermelha "⚠ falta a capa do conjunto" se a outra sair; âmbar se as qtds ficarem diferentes).
  Captura `docs/referencias/maquinas-rodoviario/feito-cotacao-conjunto.png`.
- v115.2446 ("e esses sem aplicação?" — 802724/802752/802753/802754 na prévia sem veículo): a tabela da Meritor só diz "Mercedes Benz 16/ 17/… 24 Ton." nesses 4
  (sem modelo) — viraram o veículo "MERCEDES-BENZ 16/17/18/19/22/23/24 TON" (13/14/… e "11 A 24 TON") no json. Códigos pra testar a Meritor:
  `docs/referencias/maquinas-rodoviario/TESTAR.md`.
- v115.2447 ("aqui nos rodoviários, não deveria aparecer os rolamentos que subi? e também agora colocar os componentes que tenho?"): na ☰ Lista de Máquinas
  as peças da tabela Meritor aparecem na coluna do componente ("⚙️ N peças MERITOR") e contam como componente confirmado (`maqConfInfo` soma dirComp + Cardan);
  no Rodoviário PEÇAS MANUT./FICHA = "—" (não é aviso). **Componentes Cardan no 🚚 Rodoviário**: `maqCcIdx` (cache pelo tamanho do CC_KEY) lê os `veiculos` de
  cada peça → `maqCcVeicParse` (marca `MAQ_CC_MARCAS`: MERCEDES→MERCEDES-BENZ, GEN. MOTORS→GM…; fora = `MAQ_CC_FORA_RE` trator/carregadeira/guindaste/APLIC./
  DIVERS/SUPORTE; ruído `MAQ_CC_RUIDO_RE` 6X4/C/ MOTOR/CAMBIO…; faixa "1419 A 2425" e código de peça "90-3-21X" fora; família carregada AXOR 2035/ 2040;
  FORD: 4 dígitos sem 00 / 8xx-9xx = "CARGO NNNN" (nome da Meritor), resto = série F; GM carrega a letra "D10/ 20"). Mesmo nome = mesmo veículo da Meritor
  (chave só letras+números: 17.220 = 17-220). Peças agrupadas como no Cardan (`ccPontChave`, Spicer/DANA na frente): `x.ccG`/`x.nCc`, tipo `maqCcTipoDe`
  (ônibus O/OF/OH, B10M; utilitário Hilux/S10/F250…). Card: chip "🔩 N cardan" + linha "✓ Cardan · 2 cruzetas…" (`maqCcLinhaHtml`); lista: coluna CARDAN; página:
  `maqCardanHtml` (uma tabela por tipo de peça, outros códigos do grupo, saldo; clique = Componentes Cardan com a busca `maqCcAbrir`). Busca de Máquinas acha
  pelo código da peça. Com o LNG 2015: 1.147 veículos rodoviários, 1.029 com cardan, 199 também com Meritor. Captura `feito-lista-cardan.png`/`feito-cargo-1317-cardan.png`.
  Catálogo **Cruzetas Meritor 2013** (801xxx, ref. Spicer 5-280XS, medidas A/B, veículo×ano, referência cruzada) ainda NÃO subido — o LNG cita essas cruzetas no
  "monta com" (CRUZ. 801018 = Meritor).
- v115.2448 **Cruzetas Meritor 2013** ("top. quero"): PDF lido aqui (pymupdf; aplicação em 2 colunas por página — marca = Helvetica-BoldOblique 11, modelo = Bold 8,
  ano/PN/ref = Helvetica 8; medidas págs. 17–18; referência cruzada 19–21) → `data/meritor-cruzetas-2013.json` (47 cruzetas, 672 veículos com ano, 170 originais) +
  `data/catalogos/meritor-cruzetas-2013.pdf`. Faixa "📘 Catálogo Meritor — Cruzetas (2013)" no menu dos Componentes Cardan (admin, some depois de importar
  `importacoes.meritor_cruzetas_2013`) e botão na central 📥 Subir catálogo → Cardan → `ccImportarMeritorCruzAbrir`/`ccImportarMeritorCruzPlano`/`ccImportarMeritorAplicar`.
  Linha MERITOR no card da Spicer **pela referência Spicer** (5-280XS = 5-280X; `porTok` de codigo/substitui/similar/equivalentes Spicer) — **NUNCA pelo número**:
  a LNG usa os mesmos 801xxx; até ~801033 é a mesma peça, do 801034 em diante é OUTRA (Meritor 801036 = SPL170, LNG 801036 = 5-12018X). Sem Spicer: mesmo nº + mesmas
  medidas da LNG (±0,6) = mesma peça (801028). Medidas: "Diam. castanha (A)" Meritor = B (Ø copo) no PF; "Comp. total (B)" = A (ponta a ponta); C…J e a figura →
  especificações. Originais = equivalentesExtra ORIGINAL com `obs` = montadora. `pfCodOutrasMarcas` agora NÃO avisa quando as duas marcas estão no MESMO card do
  Cardan (`pfCodMarcasIdx` guarda `g` = família|ccPontChave). Veículos entram no 🚚 Rodoviário pelo `maqCcIdx`. Captura `feito-importar-meritor-cruzetas.png`.
- v115.2449 ("coloca já" — linha amarela/agrícola dos Componentes Cardan no 🚜 Fora de estrada): veículo que o `maqCcVeicParse` (Rodoviário) recusa passa pelo
  `maqCcVeicParseFora`: marca `MAQ_CC_MARCAS_FORA` (J.I.CASE→CASE, VALTRA/VALMET→VALTRA, CLARK/MICHIGAN→CLARK MICHIGAN; VOLVO/FORD/FIAT/MERCEDES só com palavra de máquina,
  `MAQ_CC_FORA_SO_COM_TIPO`), tipo pela palavra do pedaço (`MAQ_CC_FORA_TIPOS`: PÁ CARREGADEIRA, TRATOR (DE ESTEIRA), RETRO, MOTONIVELADORA, MOTOSCRAPER, EMPILHADEIRA,
  GUINDASTE, ROLO COMPACTADOR, COLHEITADEIRA), corta o que é do cardan (`MAQ_CC_FORA_CORTE_RE`) e código de peça (8V-7336, 1G-632); letra carregada só com o mesmo nº de
  dígitos (CT-20/25 = CT-25; W-36/ TRATOR 4490 = 4490). `maqCcIdx` marca `e.rod`/`e.fora`; `x.ccRod` decide o Rodoviário (`maqLinhaDe`), tipo da máquina nova = o do texto.
  Com o LNG 2015: 219 máquinas do Fora de estrada com cardan (CASE W20 = a mesma da ficha). Card de fora com cardan continua mostrando peças de manutenção/ficha.
  Capturas `feito-fora-cardan.png` / `feito-case-w20-cardan.png`.
- v115.2450 ("eu nem lembro o que são esses avisos… coloca lá no que o sistema faz"): a linha 'Máquinas' do `PF_FUNCOES` explica os botões da lista (⚠️ sem ficha
  técnica / sem peças de manutenção / componente sem série ligada, ✓ Confirmadas, ◐ Parcial) e cita o cardan. Ideia nova no `PF_FUNC_IDEIAS`: **📉 Vendas perdidas por
  falta de saldo** (Vitor, 28/10: "contabilizar item que foi cotado com saldo zero… cliente que sempre compra a marca X, quando cotou não tinha e comprou outra marca…
  nos relatórios de itens cotados e não vendidos"). Hoje NÃO existe: o card "💡 Mais Cotações / Menos Vendas" do Dashboard vem da planilha do ERP (sem saldo/marca
  da hora), a ficha do cliente tem "Cotou e não fechou" (sem o motivo). Dá pra montar com o que já está gravado: o item da cotação guarda o `saldo` de quando entrou
  (`it.saldo`, não é atualizado depois), `marca`/`marcaInterna`, e o `_pcFech`/pedidos (`pvLoad`) dizem o que virou pedido e com qual marca.
- v115.2451 **📉 Vendas perdidas** (Vitor: "contabilizar item cotado com saldo zero… cliente que sempre compra a marca X e levou outra… se cotei 3 marcas e ele
  confirmou uma, como saber o motivo?" → prévia `docs/referencias/vendas-perdidas/` aprovada "já com a 3"; capturas `feito-*.png`): aba/card em Vendas (`perdidas`,
  `pfVpRender`). Peça = itens da cotação com o mesmo `codigoOriginal` (`pfVpGk`): levou qualquer marca (`it.pvNumero` ou pedido com `cotacaoNum` com código+marca) =
  vendida; nenhuma = perdida; cotação sem pedido < 7 dias = em aberto (`PF_VP_ABERTO_DIAS`). Saldo = `it.saldo` de quando entrou (null = sem saldo). Perfil
  `pfVpPerfil(x,gk,marcas,exceto)`: a mesma peça 2+ compras e 60%+, senão a marca entre as cotadas 4+ e o dobro da 2ª (sem o pedido da própria cotação). Motivo
  `pfVpMotivo` (`PF_VP_MOT` preco/marca/saldo/tecnica/nao/sem/dele): resposta do vendedor `q.motivos[gk]` {m,por,em,pulou} > perfil > saldo das outras > preço.
  Pergunta ao gerar pedido (`pvConfirmarCriarPedido` → `pfVpPerguntarAbrir`/`pfVpPerguntas`, grava `pfVpGravarResp` na cotação e no `window._venda`): só quando o
  motivo dá "sem" (ou `sempre`) e, com `naoLevou`, as peças que não foram no pedido; Pular grava `pulou`. Config compartilhada `pfVendasPerdCfg` {perguntar,naoLevou,
  sempre,ts} (⚙️ do gestor, `pfVpCfgAbrir`). Vendedor vê só as dele. ⬇ Excel `pfVpExcel`. PF_FUNCOES 'Vendas perdidas' (saiu do PF_FUNC_IDEIAS).
- v115.2453 BUG ("a barra inferior sumiu?"): a Gestão estava em z 9995 por cima do dock (z 60) — agora `#pfGestao` z 58.
- v115.2452 **📊 Gestão** (Vitor: "card de gestão… relatórios e dashboards de todos os setores… kpis dos usuários" → prévias `docs/referencias/gestao/`, escolheu
  A + B + D (sem a barra lateral do C); "o que é importante: clientes novos, reativados, inativados, nº de cotação por vendedor, tempo de cotação"; capturas `feito-*.png`):
  tela cheia `#pfGestao` (`pfGeAbrir`/`pfGeRender`, z 9995, Esc fecha) — card "📊 Gestão" no menu de Vendas (`_gestao` em PF_VENDAS_CARDS, fixável no dock) + Alt+S;
  só `pfGeAcesso` (gestor/diretor/Vitor); aba Equipe só `pfGeAcessoEquipe` (diretor/Vitor). Período `pfGePer` (trimestre atual × mesmos N dias do anterior, trimestres
  fechados, 30/90/365 dias). `pfGeCalc(ini,fim,lista)` sobre pcMontarDados: vendido/pedidos/ticket/cotações/% fecha/tempo (mediana de `q.tempoAtivoSeg`), por vendedor
  (pedido = `vendedorEmail`, cotação = `atendenteEmail`), marcas/produtos (itens dos pedidos), cliente NOVO = 1ª compra no período, REATIVADO = comprou depois de
  > PF_INATIVO_DIAS, INATIVADO = última compra + 90 dias caiu no período. `pfGeSetores` = Compras (solicitações abertas/+7 dias, Avise-me, trânsito, chegadas),
  Financeiro (Contas a Receber), Logística (pedidos aberto/separado/conferido, RMAs). `pfGeDados` (cache 20 s) + perdido sem saldo do `pfVpAnalisar`.
  🔔 `pfGeAvisos` (frases com botão: peça perdida por saldo, vendedor ±5 p.p. com 15+ cotações, inativados, novos/reativados, solicitações paradas, marca ±20%,
  tempo ±20%, meta abaixo do ritmo, vencidos). 🎯 metas `pfGestaoMetas_v1` {por:{'AAAA-T':{vendido,fecha,perdMax,cotDia,vend:{email}}},ts} (compartilhada, ✏️ `pfGeMetasAbrir`).
  Abas Compras/Financeiro/Logística = números + atalhos (relatórios completos = etapa 2). Equipe: sessões de `pf_sessoes` (dias/tempo ativo, última vez). 📺 `pfGeTv`
  (escuro, tela cheia, atualiza a cada 5 min).
- v115.2454 **Gestão por grupo + 💲 Margem e comissão** (Vitor: "somos divididos em grupos: motores, filtros, eixos e transmissões… margem de venda, quem vendeu acima,
  quem vendeu abaixo… comissão"; "por família de produtos"; "eu, Carlos Candis e Mineiro = eixos/transmissões/cardan; Fellipe, Marco, Leila, Alaina = motores; os outros 4 =
  filtros"; "comissão fixa de 1% ao valor líquido"; "considerar devoluções"; "KPI de marcas, se aumentou ou baixou"; prévia `docs/referencias/gestao-grupos/`, capturas `feito-*.png`):
  `PF_GE_GRUPOS` eixos/motores/filtros. Grupo da PEÇA `pfGeGrupoItem(it,vendEmail)`: descrição filtro (`PF_GE_FILTRO_RE`) / cardan (`PF_GE_CARDAN_RE`) > família do cadastro
  (`pfPerfilFamDe` + mapa `fam`, padrão `PF_GE_GRUPO_FAM_PADRAO`) > grupo do vendedor (`pfGeGrupoVend`: config ou nome por `PF_GE_GRUPO_VEND_PADRAO`). Config compartilhada
  `pfGestaoGrupos_v1` {vend:{email:grupo},fam:{família:grupo},ts} (⚙️ Grupos da equipe `pfGeGruposCfgAbrir`, gestor+). `pfGeDados(per,grupo)` (cache `_pfGeCacheG` por per|grupo;
  `pfGeListaDoGrupo` deixa só os itens do grupo nos pedidos e as cotações com item do grupo) + `d.M`/`d.MB` = `pfGeMargemCalc`: margem LÍQUIDA por item (`pfGeMargemPct` =
  conta do `vendasPctDaVenda` com UF/tipo do cliente), certa = `q.margem` da cotação do pedido senão o padrão (21%), "na margem" ±`PF_GE_NA_MARGEM_PP`=0,5; deixou de ganhar =
  (vendasCalcVenda(custo,uf,certa) − preço) × qtd; devoluções = RMA de cliente não cancelado no período, valor = preço do último pedido do cliente com o código, vendedor pelo
  nome do RMA (`FUNC_KEY`) ou o do pedido; comissão = `PF_GE_COMISSAO_PCT`=1% × (vendido − devoluções). Aba `margem` (só `pfGeAcessoEquipe`): KPIs, por vendedor, piores
  vendas, devoluções, por grupo, ⬇ Excel `pfGeMargemExcel` (3 abas). Vendas: chips de grupo (`pfGeGrupoChipsHtml`), KPI margem média, ⚖️ Grupos lado a lado
  (`pfGeGruposLadoHtml`, sem grupo escolhido), 🏷️ Marcas vendidas (`pfGeMarcasHtml`: 📈 mais cresceram / 📉 mais caíram / 🆕 começaram + tabela com antes/diferença).
  Avisos ganharam grupo ±15% e grupo com 15%+ dos itens abaixo da margem.
- v115.2455 **meta automática** (Vitor: "as metas, vamos colocar um % de 10 a mais que no trimestre passado" → "ou melhor 10% a menos… pq é fim de ano"): sem meta
  gravada no trimestre, `pfGeMetas` usa `pfGeMetaAuto(triIni,pct)` = trimestre anterior × (1 + pct/100) pra vendido, cotações/dia útil e vendido de cada vendedor
  (% que fecha = o do trimestre anterior; perdido sem saldo fica sem meta). `pct` = `pfGestaoMetas_v1.autoPct` (padrão `PF_GE_META_AUTO_PCT` = −10), trocável no
  ✏️ Definir metas (campo "🤖 Meta automática" + "Preencher"); gravar fixa os números. Faixa "🤖 Meta automática: −10% sobre o 3º tri" em cima das barras.
- v115.2456 **🔓 Liberação de preço** (Vitor: "algumas marcas trabalhamos com margem mais baixa… tecfil, mahle, wega 18%, cat e mann 21%, fleetguard 15%, perkins 21…
  preço mínimo. preço de tela é outra coisa… não mais do que 10% de desconto do preço de tela" → "do PF · avisa e envia liberação pro gestor · o preço é definido na entrada,
  caso a caso"): preço SUGERIDO não muda. Config compartilhada `pfMargemMinMarca_v1` {por:{MARCA:%}, padrao (vazio = outras marcas sem mínimo), descMax 10, ts}
  (`PF_LIB_MIN_PADRAO`, ⚙️ `pfLibCfgAbrir`, só gestor+; marca pelo começo "MANN-FILTER" ou `pfVR2MarcaIgual`). `pfLibChecar(v,it)`: preço de tela = vendasCalcVenda(custo,uf,v.margem),
  mínimo = vendasCalcVenda(custo,uf,% da marca) → ⛔ abaixo do mínimo / ⚠️ desconto > descMax. Selo `[data-libslot]` ao lado do preço (`pfLibSeloHtml`, atualiza no
  vendasAtualizarLinha) + faixa `#vendasLibBox` (`pfLibBoxRender`). `pvCriarPedido` → `pfLibBloqueiaPedido` → janela `pfLibAbrir` (vendedor: 📨 pedir com o porquê;
  gestor: 🔓 Liberar e gerar o pedido, registrado com auto). Log só-acrescenta `pfLibEventos` (pedido {cotKey=v.nr, cotNum, itens[k=código|marca, preco…]} / decisao {ref,ok,resp,paraEmail})
  → barra de notificações `liberacao` (gestor vê pedidos, vendedor respostas, `pfLibEvMeu`, painel `pfLibPainelHtml`, ✅/❌ `pfLibResponder`). Liberado vale pra preço ≥ o
  liberado (`pfLibIdx`/`pfLibSituacao`); baixar mais = pede de novo. Gestão → 💲 Margem: KPI e tabela "⛔ abaixo do mínimo da marca" com quem liberou. Capturas `docs/referencias/liberacao-preco/`.
- v115.2457 ("as que não tiver é 21%"): marca fora da lista do `pfMargemMinMarca_v1` = mínimo 21% (`PF_LIB_PADRAO`=21; campo "Outras marcas" vazio também vale 21).
- v115.2458 **⚙️ Regras na Gestão + exceções** (Vitor: "um quadro lá em gestão para essas configurações… exceções em promoções" → prévia `docs/referencias/gestao-regras/`
  opção B, "monta com as 3. diretor e gerente"; capturas `feito-*.png`): aba `regras` no `PF_GE_ABAS` (`pfGeRegrasHtml`, todo gestor+ vê; mexe `pfLibExcPode` = gestor/diretor/Vitor):
  Margem e desconto + Margem mínima por marca (→ `pfLibCfgAbrir`), 🎯 Exceções (cartões de 🎉 promoção / 📦 lote com vendido e dias/un. que faltam, encerradas escondidas;
  lista 👤 clientes), Metas e Grupos (botões pras janelas de sempre). Lista compartilhada `pfLibExcecoes_v1` [{id,tipo lote|promo|cliente,nome,cod,marca,cliente,minPct,
  descMax ('' = desconto livre até o mínimo),ini,fim,qtd,motivo,por,porNome,tsMod,del}] (janela `pfLibExcEditar`; promoção exige fim; lote exige código e acaba sozinho quando
  os pedidos desde o início somam a qtd, `pfLibLoteVendido` cache 10 s). `pfLibRegraPara(cod,marca,cliente,t)`: 📦 lote ganha; entre 👤 cliente e 🎉 promoção vale o MENOR mínimo;
  sem exceção = marca. Usada no `pfLibChecar` (selo 🎉/📦/👤 quando dentro da exceção) e no "abaixo do mínimo" da Gestão (data do pedido).
- v115.2459 BUG ("digitei 098537 e não apareceu marca… por que não puxou nenhuma ficha?"): código que NÃO está na planilha do estoque mas tem ficha no cadastro
  entrava em branco — `vendasInserirItensNaLista` sem resultado agora usa marca e descrição da ficha (`daFicha`). Conjunto Meritor sem cone, capa nem conjunto no estoque
  (`vendasConjuntoAdicionar`) = 1 linha com a ficha do código pedido ("ROLAMENTO… (CONE X + CAPA Y)", 🔗 conjunto) em vez de 2 linhas vazias + aviso.
- v115.2460 ("botões com alturas diferentes e textos com posições diferentes"): cabeçalho de Máquinas (`maqCabHtml` → `maqCssGarantir`, `<style id="maqAlinhaCss">`):
  botões `.maqCabBtns>*` + Voltar `.maqCabVoltar` = 36 px (o mínimo de toque do sistema é 36; o Voltar padrão `pfBtnVoltar` é 34 — sobrescrito só aqui), texto centrado;
  Cards/Lista `.maqTog` estica; chips da linha `.maqChipL` 38 px e filtros `.maqChipF` 30 px. Captura `docs/referencias/telas-maquinas/feito-botoes-alinhados.png`.
- v115.2461 ("status confirmado deve aparecer quando um COMPONENTE é confirmado no veículo, e não uma peça… cada componente teria que ser confirmado"):
  `maqConfInfo` NÃO conta mais as peças da tabela Meritor (dirComp) nem do Cardan como componente confirmado (desfaz a v115.2447) — só série ligada conta; `ci.pecas`
  = nº de componentes só com peças → selo azul "⚙️ só peças" (`maqConfSeloHtml`, lista e card); nas linhas do card o ✓ verde dessas peças virou ⚙️/🔩.
- v115.2462 ("o status confirmado… AGRALE 575 COMPACT só tem o motor confirmado"): `maqConfInfo` → ✓ confirmado SÓ com os 4 principais (`MAQ_LISTA_COLS`:
  transmissão, eixo dianteiro, eixo traseiro, motor) ligados à série; senão ◐ N/4 (`ci.pc`/`ci.np`). Máquina sem eixo (escavadeira de esteira) nunca fica ✓.
  **Rolamentos Spicer** ("já subimos catálogo Spicer de rolamentos?" → "quero que faça sim"): o catálogo nov/2022 só estava no Descobridor de Equivalência
  (`PF_ROL_DIM_SPICER`/`PF_SPICER_CRUZADA`/`PF_SPICER_APLICACAO`, 1ª ocorrência de cada código). `scripts/catalogo-spicer/gerar_rolamentos.py` monta
  `data/catalogos/spicer-rolamentos-2022.json` (244 peças, ~330 veículos/máquinas; cone/capa = conversões "cone/capa (tabela Spicer)" — NUNCA "conjunto", senão a
  cotação troca a peça Spicer pelo cone+capa; código OEM = "referência original"; medidas e texto original no obs) → 📚 Catálogos já lidos. `familia` no
  PF_CAT_PRONTOS: código que já existe como DANA/DANA-R/SPICER ROLAMENTOS-R/ALLISON SPICER usa essa ficha. `tiposVeic` {veículo: tipo} na aplicação (caminhão,
  utilitário, ônibus, AUTOMÓVEL — entrou no `MAQ_ROD_RE` —, trator, pá carregadeira…) → linha amarela/agrícola vai pro 🚜 Fora de estrada. Falta o PDF original
  (aplicações de código repetido no catálogo ficaram só com a 1ª linha).
- v115.2463 BUG ("coloquei eixo nessa 310, mas não tá aparecendo… achei complicado ligar na série, impressão de fazer a mesma coisa várias vezes"): a série ZF MS-B 3025
  4475004125 estava gravada com equip "EICO DIANTEIRO" (→ DIVERSOS) e máquina partida `marcaVeiculo` "JOHN" + `veiculo` "DEERE, DEERE 310L" — a ligação nunca
  caía no card JOHN DEERE 310L. `vendasSerieGrupoAplic` aceita EICO/EXIO; marca de 2 palavras inteira: `PF_MARCAS_2P` + `pfMarcaDoTexto` (usado no
  `pfAplicMaquinasParse` — "JOHN DEERE" sozinho sai —, no `maqVeicTokens` — junta o que já foi gravado partido —, nas tabelas veicDireto e na máquina nova do
  `maqMarcarNaSerie`). Marca nova de 2 palavras → acrescentar no `PF_MARCAS_2P`. Ainda no banco: ZF MT-B 3065 4475058044 (EIXO TRASEIRO) com máquina só "JOHN DEERE" (sem modelo).
- v115.2464 BUG ("já salvei uma descrição ali em cima e no outro item aqui embaixo não mudou… só altera quando fecho a janela e abro de novo" — ✏️ Arrumar do
  MT-B 3065, 0634303427 repetido): o mesmo código repetido no catálogo ("repete — vale a 1ª") ficava com o texto antigo. `pfCatArrEspelhar(k)` (no `pfCatArrSet` e
  depois do 💾 da regra) copia o resumo digitado pras outras linhas do MESMO código e atualiza os campos na tela (`input[data-pfarrk]`) sem redesenhar.
- v115.2465 LENTIDÃO ("lentidão pra abrir os desenhos pra alterar a descrição… deu umas travadas" — longtasks de 13 s/13 s/7 s em 28/10 21h): `pfCatEnvSaldo`
  (saldo de cada peça no desenho do catálogo, no popup do ✏️ Arrumar, no kit e nos Recebidos) usava `vendasBuscarItem(c)` COMPLETO — código fora do estoque
  (quase todo o catálogo ZF) caía na equivalência de rolamento que varre a planilha (~80 ms × peça × 2 com zero à esquerda). Agora `{semEquiv,silencioso}` +
  cache de 20 s (`_pfCatSaldoCache`); o saldo mostrado é só o do próprio código (antes somava equivalentes de rolamento).
- v115.2466 ("quando clicar no Vendas abrir aqui nos cards, ao invés da cotação"): o clique no Vendas do DOCK (`elNat.onclick` do `PF_DOCK_NATIVE_MAP` e o `nv`
  antigo) marca `window._vendasIrMenu` → `pfNavigate` abre nos cards (`_vendasMainTab='menu'`), mesmo estando em Cotações. Outros caminhos (abrir cotação, CRM,
  atalhos, reabrir cotações) continuam como antes.
- v115.2467 ("aqui, acho melhor exibir os top 10 ou 15 do cliente e talvez a data da última venda" — ficha do CRM): "🔩 O que mais compra (12 meses · top 15)"
  mostra 15 peças (era 5) e, embaixo de cada uma, "última DD/MM/AAAA (há N dias)" + nº de pedidos e unidades (`pfCrmNumeros`: `top[].ult`/`nPed`, pedido contado 1x).
- v115.2468 **🚫 O que o cliente NÃO compra** (Vitor: "mostrar também o que ele não compra: família, marca" → prévia `docs/referencias/nao-compra/` → "gostei dos 3… ver nos
  clientes de mesmo perfil o que compra e ele não, indicar pro vendedor oferecer, perguntar se não tem demanda… baseado também nas pesquisas"; capturas `feito-*.png`):
  na ficha do CRM, embaixo do "O que mais compra". **A** `pfNcBlocoHtml` (abas Famílias/Marcas/Linhas, `window._pfNcTab`): pares = clientes ativos do mesmo `pfTipoCli`
  (menos de 8 = todos os ativos, `pfNcPares`); família/marca/linha que 25%+ (mín. 3) compram e ele não comprou em 12 meses, ordem por % × mediana/ano; ▼ parou (12–24 m),
  📄 só cota, 📋 citou na pesquisa (`pfNcPesqTexto`/`pfNcPesqBate`, texto das respostas dele). 🔎 peças (`pfNcPecasAbrir`: o que os parecidos levam, nº de clientes, saldo,
  clique = Alt+B) e 💬 Perguntei (`pfNcPerguntar`/`pfNcResponder` → `pfCrmAdd` nota com `nc` {tp,key,r}; `PF_NC_RESP` sim/outro/nao; "sem demanda" sai da lista 180 dias).
  **B** "📄 Cota mas não leva" (`pfNcCotas`: peças das cotações de 12 m agrupadas como nas Vendas perdidas, % que virou pedido, motivo `pfVpMotivo`; 2+ cotações e até 40%).
  **C** "🗺️ Ver tudo" (`pfNcMapaAbrir`): todas com ✔ compra / ▼ parou / 📄 só cota / 🚫 sem demanda / ✖ nunca. Índice de todos os clientes `pfNcIdx` (10 min),
  cálculo por cliente `pfNcCalcDe` (20 s). **Família = `PF_NC_FAMILIAS`** pela descrição (Filtros, Óleos, Cardan, Rolamentos, Vedação, Motor — internos, Injeção,
  Arrefecimento, Correias, Turbo, Embreagem e freio, Engrenagens e eixos, Hidráulico, Elétrica, Fixação, Buchas, Material rodante, Ferramentas de corte), senão o
  subgrupo do `pfClassificarGrupoSubgrupo` (o grupo do Perfil é largo demais: filtro, pistão e junta caíam todos em "Motor"). Família nova → linha no PF_NC_FAMILIAS.
- v115.2469 BUG antigo ("os ícones da barra inferior aparecem os antigos quando atualiza e depois mudam pros novos… faz muito tempo"): os itens do dock (`#pfNav`
  `.pf-nav-icon[data-pf-atalho-id^="nav_"]`) vêm no HTML com o ícone padrão e o escolhido só entra no `pfAplicarIconOverridesNaTela` (DOMContentLoaded, depois das
  ~94 mil linhas). Agora um `<style id="pfIconesEsperaCss">` logo no `<head>` deixa a imagem invisível (o lugar fica) até `html.pfIconesProntos` — posta pelo
  `pfAplicarIconOverridesNaTela` quando já tem ícone escolhido ou depois da 1ª sincronização (`window._pfIconesPullOk`, no pull); trava de 6 s no próprio `<head>`.
- v115.2470 **🚜 Frota na ficha do CRM** (Vitor: "frotas, será que é bom estar no CRM?" → "amarrar peças vendidas de acordo com a frota" + "se o cliente for
  frotista, dicas pro vendedor sondar" + "revenda geralmente não tem frota" + horas trabalhadas não dá pra garantir → ritmo do cliente; prévia `docs/referencias/frota-crm/`,
  capturas `feito-*.png`): embaixo do 🚫 Não compra, `pfFrBlocoHtml`. Máquinas da `cad.frotaLista` agrupadas por marca+modelo (`pfFrDadosDe`, 20 s) → `frotaMaqDe` →
  códigos da máquina (`pfFrCodsDaMaq`: séries ligadas + peças de manutenção + veicDireto + Cardan, só letras+números `pfFrAN`) × compras de 12 m (código e código
  original) → "✔ R$ · comprou N peças · última há N dias" / "nunca comprou" / "⚠ sem peças no PF"; 🚜 abrir › (`maqAbrirMaquina`) e 🔎 peças dela (`pfFrPecasAbrir`:
  não compra primeiro, componente, saldo). Máquina sem modelo/ano → aviso + perguntas. **⏰ Já devia ter comprado de novo** (`ritmo`): peça com 3+ dias de compra em 24 m,
  dias > max(1,5× mediana, mediana+15) e ≤ max(4× mediana, 180); vale pra qualquer cliente, 🚜 quando é peça da frota. **🧭 Frotista sem frota** (`pfFrFrotista`): não-revenda
  + 2 motivos (consumo/serviço, grupo Linha amarela/agrícola…, ramo/nome `PF_FR_RAMO_RE`, 3+ pedidos de filtro/vedação em 12 m) → `PF_FR_PERGUNTAS` + ✍️ Anotar (`pfFrAnotar`
  preenche a nota) / 💬 Pedir a lista (`pfFrPedirLista` preenche a mensagem) / 🚜 Cadastrar a frota (`pfFrIrCadastro`). Nada de horas trabalhadas.
- v115.2471 ("aqueles códigos que estão como originais… identificar os padrões e mudar pro nome da linha" → "fora de estrada segue o nosso padrão cadastrado" +
  "fontes confiáveis… descubra o padrão e inclua na nossa lista"): o catálogo Spicer de rolamentos (PDF nov/2022, pág. 13–16) só diz "referência cruzada". A linha
  sai da tabela **`LINHAS`/`idLinha`** do PF (cópia em Python no `gerar_rolamentos.py`, MESMA ordem — mudou a LINHAS, mudar lá também). Entraram na LINHAS:
  JOHN DEERE AL+5/6 dígitos (CTP/Costex) e JD+nº (shop.deere.com); NEW HOLLAND = Ford trator "NN" no prefixo (D2NN7N854A; D2NNA765B na New Holland Rochester);
  **AGCO** F+12 dígitos (Fendt, usado em MF/Valtra — bartsparts/masseyparts); **FORD** prefixo-base-sufixo grudado (BH3X4K209AA; catálogo do eixo Spicer S-130 cita BH3X
  como Ford Cargo 1119/Foton). Sem fonte = sem linha ("referência original"): SJ27145, X619069000005, 28043230, 28969370, 6950117004. Pela LINHAS: 11xxxxxx/20xxxxxx
  = VOLVO e 7019578 = CATERPILLAR (7 dígitos). Conversão com linha = desc "código original <LINHA> (tabela Spicer)"; 005090803 (= o próprio código sem pontos) saiu.
  Reimportar (📚 Catálogos já lidos) dá a linha às conversões já gravadas.
- v115.2472 (Vitor, sobre a 2471: "esses muito provavelmente estão errados… 1199 acho que são Michigan, não estou com a minha tabela"): SAÍRAM da LINHAS a regra
  Ford trator "NN" = NEW HOLLAND e a linha AGCO (F+12 dígitos). No catálogo Spicer, original de aplicação MICHIGAN que a LINHAS daria VOLVO/CATERPILLAR fica SEM
  linha (11998189, 11703845, 11993334, 11993768, 20045200, 7019578) — esperando a tabela dele. D2NN7N854A agora cai no formato FORD (prefixo-base-sufixo).
- v115.2473 ("deve ter diferentes, pq tem de trator e de caminhão"): na LINHAS, **FORD TRATOR** = prefixo Ford antigo com a 3ª letra N (década A–G + ano + N + divisão:
  D2NN7N854A = 1972, C5NN… = 1965; N = trator desde 1958, H = caminhão médio/pesado — The Ranger Station / Blue Oval Trucks / Eaton Detroit Spring) ANTES da **FORD**
  (caminhão, BH3X4K209AA). Mesma regra no `gerar_rolamentos.py`.
- v115.2474 ("mais botões com tamanhos diferentes" — Cadastros → Produtos): com a letra maior o emoji deixava cada botão de uma altura. `<style>` no começo da
  barra (`cadRenderProdutosV3`, classe `.cadProdBarra`): busca + botões = 38 px fixos (inline-flex, sem padding vertical); Voltar (`.pfCadHead .pfCadVoltar`) e
  abas do `#cadTabBarProdutos` também 38 px. NÃO forçar `display` nas abas (a 🚜 Aplicações é escondida com display:none inline).
- v115.2475 **linha dos códigos ORIGINAIS no Cardan** ("esses que estão como originais, como vamos colocar a linha? da parte de componentes" → "já faz tudo"): na tela
  (cadastro intacto) `pfOrigLinhaDe(eq,rec)` → selo com a montadora (azul) no card (`pfOrigPillHtml`, no lugar do selo cinza ORIGINAL de `equivalentesExtra` marca ORIGINAL).
  Ordem: 1) marcado à mão — `pfOrigLinhas_v1` {por:{códigoSóLetrasNúmeros:{l,j=jeito 9/A,em,por}},ts} (compartilhada; clique no selo, só admin, `pfOrigMarcarEl`/`pfOrigGravar`,
  janela `pfNcJanela('pfOrigJan')`) 2) `eq.obs` (Meritor escreve a montadora) 3) a peça vai numa marca só (`pfOrigMarcasDe` = marcas dos `veiculos` por MAQ_CC_MARCAS(_FORA) +
  `PF_ORIG_MARCAS_EXTRA`) 4) formato (`PF_ORIG_FORMATOS` Ford / Lada 21xx. / Mercedes 10 dígitos, depois `idLinha`) SÓ se a marca está nos veículos 5) jeito aprendido
  (3+ marcados com o mesmo jeito e uma marca só, `pfOrigAprendidos`). LNG 2015: 778 de 1.356 com linha (504 marca única + 274 formato). Sem linha = title "pode ser de: …".
- v115.2476 **Gestão — Compras, Financeiro e Logística de verdade** (prévia `docs/referencias/gestao-setores/` → "pra começar deve estar bom" + "financeiro: contas a
  pagar e a receber" + "logística: KPIs dos usuários que atenderam os pedidos e solicitações, tempo, erros nos RMA de separação e conferência" + "recebimento e expedição"):
  `pfGeComprasHtml`/`pfGeCompras(P)` (solicitação→decisão = `dataDecisao`−`data`; compra→chegada = `pfComprasEventos` × 1ª `pfChegadasEventos` do mesmo código+marca
  em 120 dias; abertas = `PF_GE_SOL_FECHADA`; por comprador = **`decididoPor`/`decididoEm`, gravados no `solicSave` a partir desta versão**; fornecedores = `fornecedoresMap`
  das decididas em 12 m com prazo até a chegada; perdidas sem saldo). `pfGeFinHtml`: Contas a Receber + **Contas a Pagar NOVA `pfContasPagar_v1`** (`cpLoad`/`cpSave`, sync,
  PF_MODO_DEMO_NADA) — vencido por idade, devedores (vendedor pelo pedido), fluxo 8 semanas, saldo 30 dias, prazo médio/condição pelos pedidos; **📥 Importar do ERP**
  (`pfGeFinImportarAbrir(receber|pagar)`: planilha `pfGeFinArquivo` ou Ctrl+V/Colar do Excel `pfGeFinTexto` → `pfGeFinLinhas` acha cabeçalho nome/vencimento/valor|saldo/
  doc/pagamento → `pfGeFinGravar`: `origem:'erp'`, a importação anterior do ERP vira lápide `del` — `crLoad` agora filtra `del`). `pfGeLogHtml`/`pfGeLogistica(P)`: 📤 Expedição
  pelo `logHistorico` dos pedidos (etapa, data, nome — impresso/separado/conferido/faturado/despachado): tempos, parados +2 dias, por etapa, entrega; **👤 por pessoa** (separou/
  tempo p/ separar desde a impressão, conferiu/tempo desde separado, faturou, despachou, 📷 fotos atendidas `fotos_solicitacoes` atendido_por/atendido_em via `pfGeFotosCarregar`
  2 min, 📥 chegadas lançadas `pfChegadasConf.criadoPor`, ❌ erros); **❌ erros** = RMA de cliente do período com motivo `PF_GE_ERRO_LOG_RE` (peça/qtd errada, faltou, separação,
  conferência…) → pedido (`pfGeRmaPedido`: refPedido = nº do PV, senão último pedido do cliente com o código em 180 dias) → conta pra quem SEPAROU e quem CONFERIU.
  📥 Recebimento: chegadas, em conferência agora, tempo em conferência (**`resolvidoEm` gravado no `pfChegouConfAtivo` quando o saldo entra**), fotos atendidas/esperando.
- v115.2477 (Vitor: "fluxo de caixa entra onde? contas a pagar tem ligação com compras?" → "não sei se o comprador deve ter acesso a fluxo de caixa" → "talvez só o
  diretor" → "talvez depois liberar aos gestores" → "faz as 3 partes"): aba 💰 Financeiro da Gestão = **só diretor e o Vitor** (`pfGeAcessoFin`; o quadro Financeiro da
  Visão geral e o aviso de vencidos também); o diretor libera pros gestores em ⚙️ Regras → 🔐 (`pfGestaoAcesso_v1` {finGestor,ts}, `pfGeAcessoFinSet`). Fluxo de caixa
  (`pfFinFluxoHtml`, card largo) ganhou: 1) **compra decidida = previsão a pagar** (`pfFinPrevPagar`: fornecedoresMap das solicitações decididas em 150 dias, vencimento =
  decisão + prazo do fornecedor, some quando o ERP traz título do mesmo fornecedor com valor ±5% ou 20 dias depois de vencer); 2) **🏦 saldo do banco** digitado → coluna SALDO
  acumulado; 3) **pedido não faturado = previsão a receber** (`pfFinPrevReceber`: aberto/separado/conferido sem título com o pvNumero, parcelas da condição a partir de hoje);
  cotações abertas 15 dias = só "pode entrar" (`pfFinCotAbertas`). Config compartilhada `pfFinCfg_v1` {saldo,saldoEm,prazoPadrao 28,prazoForn:{chave `pfFinFornChave`:"28/56"}}
  em ⚙️ Ajustes do fluxo (`pfFinCfgAbrir`/`pfFinCfgGravar`). O PF não tinha prazo de pagamento de fornecedor em lugar nenhum.
- v115.2478 ("e na demonstração, já está atualizada nessas novas áreas?" → "refaz a demonstração… um ciclo quase completo"): o `pfDemoGerar` agora dá a cada pedido o
  `logHistorico` (impresso → separado → conferido → faturado → despachado com nomes do estoque fictício `PF_DEMO_ESTOQUE` + "Patrícia (faturamento)"; os recentes param
  no meio: aguardando/separado/conferido) e só pedido faturado/despachado ganha título a receber. `pfDemoGerarListas(lote,pecas,clis,comEventos)`: +14 solicitações
  DECIDIDAS (dataDecisao, decididoPor "Ricardo/Paula (compras)", fornecedoresMap, totalGeral), `por.pfContasPagar_v1` (16 títulos), +6 RMAs de erro de separação/conferência
  ligados a pedidos da demo (refPedido = nº do pedido); com `comEventos` (só no pfDemoGerar do Vitor) grava compra + chegada (`pfComprasEventos`/`pfChegadasEventos`
  demo) de cada item decidido. `PF_GE_ERRO_LOG_RE` sem "embalag" (avaria = transporte). Pra valer: Ferramentas → 🎭 Dados de demonstração → 🔄 Refazer.
- v115.2479 **📘 Catálogo Spicer — Eixos diferenciais de caminhões (2016)** ("olha esse catálogo da Spicer… o que podemos usar pra agregar informações no PF" → "pode fazer"):
  lido aqui do PDF (texto, sem IA) por `scripts/catalogo-spicer/gerar_diferenciais.py` (colunas pela posição do cabeçalho de cada página; linha nova = tem relação/eixo;
  veículo/anos/motor/eixo herdados das células mescladas; nome partido "A-20 / C-20 /" + "D-20" junta; "Continuação" ignorado) → `data/catalogos/spicer-diferenciais-2016.json`
  + PDF, em `PF_CAT_PRONTOS` (📚 Catálogos já lidos, marca SPICER, família SPICER/DANA/SPICER ROLAMENTOS/DANA-R). 311 peças: coroa e pinhão (descrição com os DENTES 41X11),
  caixa completa/vazia, kits de reparo/calços/rolamentos, semieixo, terminal/flange; 89 veículos (veicDireto → 🚚 Rodoviário; tipo por `tipo_veic`: S10/Hilux/Ranger/F-250/
  Daily/Sprinter… = UTILITÁRIO, Volare/Scudato/Agrale MA = MICRO-ÔNIBUS). **1 aplicação por peça × eixo** (a importação junta por modelo+série+código+marca+eixo e a 2ª
  apagava os veículos da 1ª) com **`posVeic` {veículo: "DIFERENCIAL · Dana 284 OT · 3.90:1"}** — passa pelo `pfCatProntoAbrir`/gravação e o `maqIndice` usa a posição de
  CADA veículo. Kits: `ehKit` + `composicaoKit` [{codigo:'',desc,qtd}] (componentes do desenho × qtd) e obs "Vem no kit: …" — `cadConfirmarImport` grava (não troca kit já
  montado à mão). Acessórios por modelo de eixo (Dana 44/60/70…) = aplicação {marca DANA, modelo DANA 44}. Referência cruzada (266) = conversões "código original <MONTADORA>"
  com `linha`. **LINHAS ganhou (fonte = essa referência cruzada)**: AGRALE (40|60|80)+11 dígitos, GM (93|52)+6, IVECO 50+7, MERCEDES-BENZ A+10, VOLKSWAGEN
  (\d[A-Z]\d|TL\d|T\d\d)+6+letra (antes da CATERPILLAR; TH7 fora — a Ford também usa) — mesma ordem no `gerar_rolamentos.py`. Cotação: etiqueta "⚙ relação 3.90:1 · confirme"
  (`vendasEtiquetasHtml`, ficha com "Relação de redução:" no obs e descrição COROA/CAIXA DO DIFERENCIAL). Máquinas (`maqDiretasHtml`): colunas CONE/CAPA só quando o eixo
  tem rolamento com cone/capa; senão "original: AGRALE 6007… · FORD BF6T…" embaixo da descrição. Captura `docs/referencias/spicer-diferenciais/feito-agrale-8500.png`.
- v115.2480 ("na verdade essas entidades não são parceiros, são concorrentes… num momento que eu não tenha o produto, se for pra um cliente final, pode ser que eu consiga
  comprar lá e mandar pro cliente, caso o cliente não os conheça… um concorrente que pode ser um fornecedor"): o `distribMarcas`/`ri.parc` continua igual, mas na TELA
  "🤝 parceiro" virou **"⚔️ concorrente (vende a marca)"** (cadastro, selos, Órbita, resumo, PF_FUNCOES). A faixa 🚨 da cotação (`pfRevFaixaCotacaoHtml`) só aparece em
  cotação de **cliente final** (cliente revenda/concessionária/concorrente = não aparece) e diz "dá pra comprar deles e mandar pro cliente · uso interno, não citar o nome".
- v115.2481 ("esse número aqui é o número da cotação né? coloca o nosso X padrão"): o fechar de cada aba de cotação (barra de abas da cotação) = ✕ padrão
  `pfXGlossyHtml(16)` (quadrado vermelho), não mais o "×" em texto.
- v115.2482 **⚔️ Concorrência na região** (Vitor: "quando um cliente for do mesmo estado e cidade desses distribuidores, avisar o vendedor com quem eles estão
  concorrendo" → opção B "só quando importa"): `pfConcRegiao(cad, marcas)` = clientes com `distribMarcas` (cache 10 s `pfConcLista`) do MESMO ESTADO que vendem
  alguma das marcas (mesma comparação do `pfRevParceirosDaMarca`), separados em mesma cidade (`pfBuscaN`) × só estado; o próprio cliente fica fora. Cotação:
  `vendasAvisosCliente` com as marcas dos itens (marca + marcaInterna) → `pfConcAvisos` (cidade = laranja em destaque, estado = cinza discreto, "uso interno").
  Ficha do CRM: card "⚔️ Concorrência na região" depois da 🚜 Frota, com as marcas que ele comprou/cotou em 12 meses. Vale pra qualquer tipo de cliente.
- v115.2483 **🛒 Mesa do comprador + 📄 Ordem de compra do PF** (Vitor: "como acha que deveria ser a tela de compras?" → prévias `docs/referencias/compras-mesa/` →
  "agora já estamos criando pra ser um ERP" + cobertura "bom poder ajustar" + "sim"; capturas `feito-*.png`): card 1º em Compras (`_canSee('mapa')`) → `pfMesaAbrir`
  (`#pfMesa` z 58, Esc). Abas 🛒 Mesa (4 colunas `pfMesaColunasHtml`) / 📦 Repor estoque (`pfMesaReporHtml`, filtros, busca, "pôr os da tela no carrinho") / 📄 Ordens de compra.
  📨 Pra comprar agora = itens de solicitações NÃO enviadas (`pfMsSolItens`: sem `it.oc`, casada = vendaCasada/numeroPedido/cliente primeiro, urgente, mais antiga).
  📦 Repor (`pfMsRepor`, cache 60 s + `_pfDashDataRev`, fonte `pfComprarFonteItens`): disp = saldo + trânsito + pedido ERP + em OC (`pfMsEmOcIdx`) + já solicitado;
  entra se disp < consumo/dia × (prazo do fornecedor + folga); sugerido = consumo/dia × max(cobertura da curva, prazo+folga) − disp; curva com cobertura 0 (C) só com
  Avise-me. Motivos: zerado, 📉 vendas perdidas sem saldo 90 d (`pfMsPerdidas` ← `pfVpAnalisar`), 🔔 Avise-me, abaixo do mínimo, acaba antes de chegar.
  Config compartilhada **`pfComprasCfg_v1`** {cob:{A:45,B:60,C:0}, folga 15, prazoEnt 15, forn:{chave `pfFinFornChave`:{nome,prazo,min}}} — ⚙️ Ajustes (`pfComprasCfgAbrir`, gestor+).
  Prazo de entrega `pfMsPrazoForn`: combinado > mediana das OCs recebidas > padrão. Último fornecedor/preço `pfMsUltCompra` (OCs + solicitações). 🗂️ Em cotação = mapas sem
  decisão (`pfMsMapas`: fornecedores do fornSel × respostas em precos). 🚚 = OCs enviadas/parciais (atrasada = prevEm < hoje).
  🧺 Carrinho LOCAL (`pf_mesa_carrinho`) por fornecedor (`pfMsCarrRender`: trocar fornecedor, qtd, preço, mínimo do fornecedor) → "🗂️ Cotar" = mapa NOVO (`pfMsCarrMapa`, não mexe no
  aberto) ou "📄 Gerar ordem de compra" (`pfMsCarrGerarOc`). **`pfOrdensCompra_v1`** (lista por id, sync + PF_MODO_DEMO_NADA/COMPARTILHA, auditoria): {num OC-0001, status rascunho/
  enviada/parcial/recebida/cancelada, forn{nome,email,tel,cnpj}, cond, prazo, frete, obs, itens[{ref,desc,marca,qtd,preco,orig casada|solic|estoque,sol{id,i,num},pv,cliente,rec}],
  enviadaEm, prevEm, recebidaEm, hist}. Janela `pfOcAbrir`/`pfOcRender` (rascunho editável; 📄 Ver/PDF `pfOcDoc` = documento com os dados da Triex `PF_GAR_TRIEX` + ⬇ Baixar PDF;
  ✉️ e-mail = PDF + mailto; 💬 `pfWhatsAbrir`; pergunta "marco como enviada?"; Chegou por item / Chegou tudo). Item de solicitação na OC ganha `it.oc`; OC enviada com todos
  os itens da solicitação = `s.status='enviado'` (`pfOcMarcarSolic`); cancelar devolve. OC enviada = previsão a pagar no fluxo de caixa (`pfFinPrevPagar`, condição da OC).
  Demo: 7 OCs fictícias no `pfDemoGerarListas`. Ainda NÃO: aviso de OC atrasada na barra de notificações, Gestão → Compras contando as OCs, opção B (juntar com o Mapa).
- v115.2484 ("dá pra mudar no modo de apresentação também?"): o "?" do 🎓 Modo Apresentação no card da Mesa do comprador ganhou o texto próprio
  (`PF_AJUDA_TEXTOS['mesa-do-comprador']`: para que serve, como usar em 4 passos, o que a empresa ganha) — antes mostrava só "Função do PartsFlow.".
- v115.2485 **Mesa + Mapa juntos** (Vitor: "junta a mesa no mapa" = opção B da prévia `docs/referencias/compras-mesa/previa-B-fluxo-unico.png`): barra dos 5 passos
  em cima da Mesa (`pfMesaPassosHtml`: Itens · Cotar ou pedir direto · Decidir preço (Mapa) · Ordem de compra (aba OC filtro 📝 Rascunhos) · Acompanhar). Mapa passo 4:
  por fornecedor "📄 Ordem de compra" (`pfMapaOcPF`/`pfMapaOcBtnHtml`: OC do PF com o preço/qtd decididos, `o.mapa`={id,fid,num}; rascunho é refeito, enviada só abre;
  item com cliente/pedido = casada, `solRef` vira `sol`) — o antigo "📄 OC" virou "📧 Solicitação por e-mail (compras@)". Mesa → 🗂️ Em cotação mostra mapa decidido
  (30 dias) sem OC do PF (`pfMsMapasDecididos`; "📄 Gerar a OC ›" `pfMesaAbrirMapaPasso4`, "✔ já resolvido" em localStorage `pf_mesa_mapa_ok`). Card "Pedido de Compra"
  SAIU de Compras: virou "📋 Colar lista" na Mesa (`pfMsColarAbrir`/`pfMsColarLinhas`/`pfMsColarGravar`: código + qtd + marca → carrinho, k 'l:'); rascunhos antigos
  (`cad_pedidos_compra_v1`) = botão "📋 Pedidos antigos (N)" na Mesa. Capturas `docs/referencias/compras-mesa/feito-passos.png`.
  **⏰ OC atrasada na barra de notificações** (`oc`): log só-acrescenta `pfOcEventos` {id 'atr|ocId|dia', ocId, num, forn, prevEm, n, valor, cas, porEmail} gerado por
  `pfOcAtrasoVerificar` (90 s + 30 min, fora da demonstração); vê `pfOcAvisoPodeVer` (gestor+/Vitor/quem tem 'mapa') ou quem fez a OC (`pfOcEvMeu`); painel
  `pfOcPainelHtml` (atrasadas agora + avisos anteriores com o estado de hoje). Captura `feito-aviso-atrasada.png`.
  **⏱ Sessões por ferramenta** (Vitor: "não dá pra saber qual ferramenta exatamente usou e por quanto tempo?" + "assim também na área técnica"): `pfSessaoTelaAtual`
  grava 'f:<ferramenta>' / 'at:<card da Área Técnica>' / 'v:<aba de Vendas>' / 'c:<cadastro>' / 'x:<Mesa|Gestão|Ficha do CRM|Cotação aberta>'; `pfSessTelaNome` dá o nome
  ("Ferramentas › RMA"); relatório ganhou a tabela "Por ferramenta / tela" (tempo total + quem usou, cada um com o tempo). Antes de 30/10/2026 = só a área.
- v115.2486 BUG (print da Mesa: "a barra de notificações some aqui?"): Mesa e Gestão (tela cheia z 58) cobriam o `#pfAvisosRail` (z 55). `pfTelaCheiaEsq()` põe o
  `left` das duas na borda direita da barra (no render e no resize). Obs.: rail é fixed → `offsetParent` é sempre null, não usar pra saber se está visível.
- v115.2531 ("solicitações tem que ficar lá em cima mesmo? ou na mesa?" → prévia `docs/referencias/mesa-barra/` "acho que ficou bom"): a barra de cima da Mesa ficou só com 📋 Colar lista / ⋯ Mais / ⚙️ Ajustes — Pedidos antigos, Dashboard, Todas as solicitações e Mapa de Compras foram pro menu `pfMesaMaisAbrir` (`#pfMesaMaisPop`) e viraram link no título de cada coluna (`pfMsColLink`: 📨 ver todas as solicitações · 📊 abrir no Dashboard · 🗂️ abrir o Mapa de Compras · 📄 ver ordens de compra). Captura `feito.png`.
- v115.2487 **🧾 Ordem de compra sem NF** (Vitor: "ordem enviada com faturamento pro mesmo dia… não chegou NF/XML no e-mail em determinado tempo → notificar
  o compras… pra não o motorista ir buscar e não estar pronto… configurado a cada fornecedor" → prévia `docs/referencias/oc-sem-nf/` → A + B, ícone separado, "considerar já
  pra ler e-mail"): prazo pra faturar `pfComprasCfg_v1.forn[k].fatH` (horas; ⚙️ Ajustes "FATURA EM" aceita 1h/30min/3d, `pfNfParseHoras`; coluna "COSTUMA" = `pfNfMedido`,
  mediana envio→NF das últimas 20) → `pfNfPrazoForn` (combinado > medido×1,5 > `PF_NF_PRAZO_PADRAO_H`=24), fim de semana não conta (`pfNfSomaHoras`). `pfNfSit(o)`:
  ok (o.nf, parcial/recebida) / atrasada / retAlerta (`o.retiradaEm` − `o.retAvisoH`, padrão 2 h). Bloco na janela da ordem `pfOcNfBlocoHtml` (💬 Perguntar ao vendedor
  `pfOcNfPerguntar` → pfWhatsAbrir/mailto, 🧾 NF chegou `pfOcNfAMao`, ⬆ Carregar XML `pfOcNfXmlArquivo`, +2 h `o.nfAdiadoAte`, 🚚 retirada datetime), chip `pfNfChipHtml`
  na coluna 🚚 da Mesa. `o.nf` {num,serie,chave,em,emissao,de:transito|mao|xml|email}. **Porta única pro e-mail de compras**: `pfNfXmlLer(xml)` (NF-e: ide/emit/det/
  xPed/infCpl) → `pfNfReceber(nf,'email')` (acha a ordem: nº da OC no xPed/infCpl > CNPJ/nome do emitente + códigos em comum) — o leitor de e-mail (a fazer) só precisa
  chamar isso. Automático: item em trânsito (`pfFaturadosEventos` depois do envio, `pfNfPeloTransito`). Barra 🧾 `nf`: log `pfNfEventos` (`pfNfVerificar` 90 s + 10 min;
  'snf|ocId|prazo' / 'ret|ocId|retirada'), painel `pfNfPainelHtml`, mesmo público do ⏰ (`pfOcEvMeu`). Capturas `feito-*.png`.
- v115.2488 ("na cotação não identifica a linha do código que o cliente passou? … precisa aparecer na tabela 1 e 2 … ler o código que o cliente informa"):
  etiqueta 🏷️ LINHA nas visões Tabela e 2 linhas (dentro do `vendasEtiquetasHtml`) e na Compacta, pelo CÓDIGO DO CLIENTE (`codigoOriginal`): `vendasLinhaCliente(it,prod)`
  = conversão da ficha com esse código e `linha` preenchida > `idLinha` (tabela LINHAS; com traço/espaço tenta sem: 1R-0750 = 1R0750, Spicer N-NNN fica como está);
  GENÉRICO não aparece; nosso código de outra linha vai no title. Tipo `linha` no `PF_COT_ETQ_TIPOS` (liga/desliga em 🏷️ Etiquetas). Obs.: a regra CASE da LINHAS
  (letra + 4–7 dígitos) pega também filtros Donaldson P550084. Capturas `docs/referencias/linha-cotacao/`.
- v115.2489 **🏷️ Informações da cotação liga/desliga** (Vitor: "a cotação pode ficar muito cheia de etiquetas… com algum botão exiba… configurável… atalho no teclado"
  + "prefiro código do cliente e o nosso separados por colunas… etiquetas embaixo de cada código" + "linha do nosso código também" + "as colunas têm que ter no mínimo o
  tamanho das etiquetas" + "caterpillar deixa só CAT"; prévias `docs/referencias/cotacao-informacoes/`): botão `vendasInfoBtnHtml` na barra dos itens + **Alt+V** (keydown
  em captura com a cotação aberta) → `vendasInfoSet` (por usuário em `pfCotCabPrefs_v1.info`; `vendasCabEstiloSet` agora preserva os outros campos). `vendasEtiquetasHtml`
  separa `al` (alertas, sempre: ⚠️ conferir, conjunto com ⚠, relação do diferencial) de `inf` (informações); escondido = "ⓘ N" (`title` lista; clique liga). Etiquetas
  num wrapper que quebra linha e nunca é cortado; descrição corta com "…" (min 110 px). Linha: `vendasLinhaCliChip` embaixo do CÓD. CLIENTE e `vendasLinhaNossoChip`
  embaixo do CÓDIGO (Tabela) / ao lado de cada código (2 linhas, coluna padrão 215 px) — `vendasLinhaChipHtml` (classe `.vendasLnChip`, nome curto `PF_LINHA_CURTO`
  CATERPILLAR→CAT; código só com números = `duvida` → tracejado + "?"). `vendasLinhaColMin` (depois de desenhar) alarga as colunas de código até caber a etiqueta e o
  arrastar não deixa ficar menor (`_vendasColMinChip`/`_vendasColMinChip2`). Logos (`PF_LINHA_LOGOS`: placas da Órbita CAT/CASE/PERKINS/MF/VALTRA + carraro.svg)
  DESLIGADOS — o Vitor viu a prévia (`previa-logos.png`) e preferiu as etiquetas de TEXTO (30/10/2026: "logos ainda não está legal"); não ligar sem ele pedir. LINHAS: CASE não começa com T (`[A-SU-Z]`), PERKINS reconhece
  T+6, U9AA9999, 9999A999; CARRARO não começa com 2 nem 8 (nos 4 catálogos Carraro do repo nenhum começa com 8; 8xxxxx = LNG/Meritor). Mesmo no `gerar_rolamentos.py`.
- v115.2490 ("gostei da B e da C" — prévia `docs/referencias/linha-cores/`): a etiqueta da linha na cotação tem 2 visuais, escolha POR USUÁRIO no seletor
  "Linha: ■ Cor cheia | ● Discreta" ao lado do 🏷️ Informações (`vendasLnCor`/`vendasLnCorSet`, `pfCotCabPrefs_v1.lnCor`, padrão cheia): cheia = fundo na cor
  da marca (`ln.c`) e letra branca (linha com `ln.x` = amarela → letra escura); discreta = bolinha na cor + nome cinza. Dúvida (só números) = tracejado + "?" nas duas.

## 📨 Chamados entre setores (v115.2491; prévia `docs/referencias/chamados/`, capturas `feito-*.png`)
- Vitor: "card de solicitações gerais… como os chamados… o e-connect, onde são feitas as solicitações entre os setores" → "gostei desse formato da mesa" + Marketing
  + Financeiro com contas a pagar/receber + "o setor inteiro recebe" + "serve pra gestão/diretoria com KPIs". Tela cheia `#pfChamados` (`pfChAbrir(id?)`, z 58, Esc; ícone 📨 no
  dock `navChamados`, Alt+S, cotação ⋮ → `pfChNovoDaCotacao`, ficha do CRM → `pfChNovoDoCrm`). Abas 📥 Pro meu setor / 📤 Que eu abri / sigo / 🗂️ Todos (gestor+);
  ▦ Quadro (colunas `PF_CH_ST` aberto/andamento/esperando/resolvido 7 dias; arrastar = `pfChMudar`) | ☰ Lista (`pf_ch_modo`); ⛶ amplia uma coluna (`_pfCh.ampl`).
- Dados = log SÓ-ACRESCENTA **`pfChamadosEventos`** (logKeys, PF_MODO_DEMO_NADA) — tipos novo/msg/pegar/status/setor/seguir; o chamado é montado por `pfChTodos` (cache pelo
  tamanho do log). Nº = maior + 1. Config compartilhada `pfChamadosCfg_v1` {setorDe:{email:[setores]}, prazoH:{u,n,b} horas úteis (padrão 2/24/72, `pfNfSomaHoras`)} —
  cada um marca o setor na 1ª vez (`pfChSetorEscolher`), gestor ajusta em ⚙️ (`pfChCfgAbrir`). Setores `PF_CH_SETORES` (+ `PF_CH_SUB` financeiro pagar/receber), tipos
  sugeridos `PF_CH_TIPOS`. Anexos no bucket privado `cadastro-clientes/interno/chamados/<id>/` (`pfChSubirAnexos` → `pfCadDocSubir`, abre com `pfCadDocAbrir`).
  Ligado a `PF_CH_LIGA_T` cot/ped/peca/cli/rma (`pfChLigaAbrir`). Quem do setor responde um chamado aberto já pega.
- Barra de notificações 📨 `chamado` (`pfChEvMeu`: novo/passado pro meu setor; o resto só nos que abri, sigo ou peguei), painel `pfChPainelHtml`. Gestão → aba 📨 Chamados
  (`pfGeChamadosHtml`: abertos/resolvidos, tempo pra pegar/resolver, % no prazo, por setor, atrasados, quem mais resolveu, quem mais pede, assuntos).
- Junto: ⛶ ampliar coluna também na 🛒 Mesa (`pfMsCol(...,key)`, `pfMesaAmpl`, `_pfMs.ampl`; Esc volta pras colunas). `pfToast` NÃO existe — usar `pfChToast`.
- v115.2492 ("providenciar notificações dos chamados também, pra barra de notificações"): além de novo/resposta, ⏰ **passou do prazo** — `pfChAtrasoVerificar`
  (90 s + 10 min, fora do modo demonstração) grava evento `atrasou` {id:'atr|<chamado>|<prazoEm>'} (id fixo = sem repetir entre computadores; prazo novo = aviso novo);
  `pfChEvMeu` mostra pro setor, quem abriu, pegou ou segue, só enquanto continua atrasado; linha vermelha na conversa e no painel. Captura `feito-aviso-atraso.png`.
- v115.2493 ("na verdade chama TomTicket" + "Encopel é do grupo da Triex" + "parte adm da Triex é a Encopel quem faz" + "vamos na sua sugestão… e sim" = o pessoal da
  Encopel VAI usar o PF): `PF_CH_SETORES` [k,ícone,nome,bloco] em 2 blocos — 't' Triex (Vendas, Compras, Estoque, Logística, Fiscal, Diretoria) e 'g' Grupo/Encopel com os
  nomes do TomTicket (Facilities / Manutenção Predial e Frota, Financeiro › Cadastro de Clientes | Contas a Pagar, Jurídico, Marketing, RH, Recepção, T.I. – Suporte Técnico,
  Telefonia / Internet / Câmeras e Biometria); 'x' = só pros chamados antigos (Cadastro, Contas a receber). `pfChSetoresBlocosHtml` (abrir, meu setor), `pfChSetoresVis`/`pfChSubVis`.
  Departamento do grupo SEM ninguém marcado nele (`pfChDeptNoPf`) = aviso âmbar + botão "🎫 Copiar e abrir no TomTicket" (`pfChTomTicket`: copia assunto/texto/ligações e abre
  `pfChamadosCfg_v1.ttUrl`, padrão `PF_CH_TT_PADRAO` jboss03.tomticket.com/helpdesk/novo, editável no ⚙️) e não dá pra "passar" pra ele; alguém da Encopel marcou o setor =
  passa a atender pelo PF sozinho. Captura `feito-tomticket.png`.
- v115.2494 ("todos os departamentos servem tanto pra Triex quanto Encopel… esquece TomTicket" → "esquece Encopel, depois a gente inclui… vamos entender todos aqueles
  departamentos pra Triex, como base só"): LISTA ÚNICA de departamentos da Triex — Vendas, Compras, Estoque, Logística, Fiscal, Financeiro (Cadastro de Clientes / Contas a Pagar /
  Contas a Receber), Facilities / Manutenção Predial e Frota, Jurídico, Marketing, RH, Recepção, T.I. – Suporte Técnico, Telefonia / Internet / Câmeras e Biometria, Diretoria.
  Sem blocos e sem TomTicket (`pfChDeptNoPf` = true; `pfChTomTicket`/`ttUrl` ficaram sem uso). Captura `feito-setores.png`.
- v115.2495 ("financeiro… tem o cadastro também… a parte dos atalhos lá: cadastro à vista, cadastro cliente a prazo, reativação"): os tipos do Financeiro mudam pela
  parte (`PF_CH_TIPOS_SUB.financeiro` cadcli/pagar/receber, `pfChTiposDe(setor,sub)`); escolher "Cadastro de cliente à vista / a prazo / Reativação de cadastro"
  (`pfChTipoSet`, `PF_CH_TIPO_ATALHO`) coloca no "O que precisa" o texto do ATALHO de texto (`pfCadTextoDoModo` novo_vista/novo_prazo/reanalise — o mesmo do Cliente
  inativo/novo) e o assunto "tipo — cliente ligado". Captura `feito-financeiro-cadastro.png`.

## 💰 Preços dos fornecedores (v115.2496; prévias `docs/referencias/preco-fornecedores/`, escolheu a coluna C2)
- Vitor: "o vendedor vê os preços que foram cotados e ele mesmo tira uma média, pra chutar um preço sem ter que cotar de novo… quantos fornecedores,
  preço, marca e data" + "se o item entrou nessa lista nos últimos 3 dias e for criado um mapa, já aparecer no mapa preenchido".
- `pfFpIdx()` (cache 30 s, assinatura = nº de mapas + maior ts) lê `mapas_lista_v1` + `mapa_estado_<id>`: por código (`pfFpN` = só letras+números) as respostas
  {mapa,num,cliente,fid,forn,marca,preco,prazo,ts (entry.ts ou criação do mapa),ganhou (decisoes[key||fid] === key||fid||ei)} + "não tinha"/"sem resposta"
  (`nada`); preço reaproveitado (`p.reuso`) não entra (já está pelo original). `pfFpDoItem(it)` junta codigo/codigoOriginal; `pfFpResumo`.
- Cotação: coluna **FORN.** (`th data-col="14"`, nasce no fim do HTML; `vendasItemColReorderApply` põe o '14' antes do '10' CUSTO na ordem padrão e nas
  ordens salvas antigas) com `pfFpCelHtml` = 💰 + nº de preços (sem preço = "—"); 2 linhas = o ícone ao lado do preço (linha de baixo). Clique ou **Alt+F**
  (item ativo) → `pfFpAbrir(i)` (`pfNcJanela('pfFpJan')`, z 100045; menor/maior/média/último, filtro marca e período `window._pfFpF`); clicar numa linha =
  `pfFpUsar(preco)` → `custoOverride` (venda pela margem).
- Mapa: `pfFpReusar()` no começo do `mapaStep2` copia pro mapa novo o preço que o MESMO fornecedor mandou há até `PF_FP_REUSO_DIAS`=3 dias
  (`mapaPrecos[pk].reuso` {mapa,num,ts}); `pfFpPrecisa(item,fid)` tira esses itens do envio (cartões do passo 2, `mapaEmail`, `mapaEmailBccTodos`,
  `mapaCopiarWhatsAppTodos`). Passo 3: etiqueta "♻️ do mapa #N" + "🔄 pedir de novo" (`pfFpPedirDeNovo` grava `semReuso`, não reaproveita mais).

## 🎓 Treinamento (v115.2497; prévia `docs/referencias/vitrine-cotacao/`, capturas `feito-*.png`)
- Vitor: "tela de demonstração com a lista de funções da cotação, onde vai ticando e mostrando como exibe" + "treinar os usuários e novos usuários… vamos ter
  isso como base" → "faz as duas · um card · o gestor manda". Card **Ferramentas → 🎓 Treinamento** (`ferrTreinamento`, todos veem).
- `PF_TREINO_AULAS` {cotacao:{titulo, img:'assets-visuais/treino/cotacao.jpg', passos:[{id,g c|b|i,ic,t,d,f,r:[x,y,l,a] fração da foto]}]}} — 34 funções.
  A FOTO é a cotação de exemplo (pfDemoGerar fixo, seed 11, nomes inventados) SEM os números; r = posição de cada função (tiradas com Playwright pelo
  mesmo roteiro da foto da proposta). **Mudou a cotação → tirar a foto de novo e conferir os r.** Tela nova pra treinar → mais uma entrada no PF_TREINO_AULAS.
- Tela `#pfTreino` (z 100030, Esc, `pfTrAbrir(aula,modo)`): **Vitrine** = lista com caixinhas por grupo (`PF_TR_GRUPOS`), desmarcada fica coberta na foto,
  marcada com contorno + balão (`pfTrBalaoHtml`); Limpar/Marcar tudo. **Aula** = passo a passo (`window._pfTr.i`), área acesa com o resto escurecido
  (`pfTrVeuHtml`, 4 faixas), "👉 Agora faça você" → clicar na área (`pfTrAcertou`, avança sozinho em 1,8 s) / fora dela = "Quase…" (`pfTrCliqueFoto`).
- Log só-acrescenta **`pfTreinoEventos`** (sync + logKeys): atrib {para, aula} (gestor manda), feito {id 'f|email|aula|passo'}, fim. `pfTrProg(email,aula)`.
  Gestor+ (`pfTrPodeMandar`): "👥 Mandar aula pra equipe" (profiles, `pfTrUsuarios`), tabela com mandada em / progresso / situação. Barra de notificações
  🎓 `treino` (`pfTrEvMeu` = aula mandada pra mim e não concluída, painel `pfTrPainelHtml` com "▶ Começar/Continuar a aula").
- v115.2499 (Vitor: "faz a mesa de compras"): aula **🛒 Mesa do comprador** (33 funções) com 3 telas — `telas:[{img,nome}]` (Mesa / Repor estoque / Ordem de compra,
  fotos `assets-visuais/treino/mesa-*.jpg` com a demo + planilha e carrinho de exemplo) e cada passo com `p` = índice da tela (`pfTrTelas(A)`; `S.tela`; botões das telas
  em cima da foto na Vitrine, `pfTrTela(k)`; na Aula a tela troca sozinha com o passo). Grupos novos `m` colunas e carrinho, `r` repor, `o` ordem de compra.
  Balão de área que vai até o fim da foto sobe (`pfTrBalaoHtml`). Aula nova com várias telas = mesmo formato (`telas` + `p`).

## 📊 Gestão — Ordens de compra + 📦 Estoque (v115.2500)
- Vitor: "gestão já fizemos de todos setores?" → "1 e 2". Aba Compras ganhou o bloco 📄 Ordens de compra do PF (`pfGeOcs(P)`/`pfGeOcsHtml`, âncora `pfGeF_ocs`):
  enviadas no período × anterior, valor, casadas, abertas, ⏰ atrasadas agora (prevEm < hoje), 🧾 sem NF no prazo (`pfNfSit`), % que chegou no prazo (recebidaEm ≤ prevEm+1 dia),
  prazo real (envio → chegada), tempo pra faturar (envio → NF), rascunhos parados +3 dias e tabela por fornecedor; OC clicável (`pfOcAbrir`). Avisos ⏰/🧾 no 🔔 O que mudou.
- Aba nova **📦 Estoque** (`pfGeEstoque` cache 60 s pelo `_pfDashDataRev`, `pfGeEstoqueHtml`): FOTO DE HOJE da planilha do Dashboard (`pfComprarFonteItens`, consumo do `periodo`):
  valor (saldo × custo), cobertura (valor ÷ consumo/dia em R$), giro, zerados que vendem (curva A primeiro, R$/mês em risco), abaixo do mínimo, parado (saldo e sem consumo),
  excesso (> 180 dias de consumo), 🛒 pra repor (`pfMsRepor`), por curva e por família. Sem planilha = aviso + botão pro Dashboard. Aviso "curva A zerada" no 🔔.
- Ainda sem KPI próprio: Fiscal, Marketing, RH, Facilities, Jurídico, T.I. (só pelos 📨 Chamados).
- v115.2501 ("em compras deve ter um card de gestão? e logística também" → "os dois"): card **📊 Gestão de Compras** no menu de Compras (`pfGeAbrir('compras')`) e botão
  **📊 Gestão da Logística** no cabeçalho da Separação de Pedidos (`pfGeAbrir('log')`), só pra quem tem `pfGeAcesso`. Selo da demonstração ("muda de lugar… nem onde estava
  antes, estava atrapalhando"): virou pílula pequena DENTRO do dock, logo depois do `#pfVersionBadge` ("🎭 Demo ligada" + "👁 ver"; laranja "👁 Vendo como os outros · voltar"),
  não flutua mais (`pfModoDemoVigiar`). Prévia do "📈 Meus números" (comprador/estoque) em `docs/referencias/meus-numeros/`.
- v115.2502 (print do Dashboard: "esses são os relatórios que eu costumo usar pra solicitar peças… usar eles na mesa" → prévia `docs/referencias/mesa-relatorios/` → "algo assim… é por aí"):
  aba **📦 Repor estoque** da Mesa = relatórios do Dashboard com a MESMA conta (`calcItems`: sk U/A/OP, qtdC, pedido, tA, grupo; `solicitacoes[solKey]`) — `pfMsRelBase` (cache 60 s),
  cards `PF_MS_REL_CARDS` (UA/U/A/OP + 📉 perd + 🔔 av + T, `window._pfMs.rel`), filtros `rSol`/`rPed` (I = pedido < qtdC)/`rCur`/`rGrp`/`rMarca`/`rForn` (último fornecedor `pfMsUltCompra`)/busca,
  tabela `pfMesaReporTabela` (600 linhas; ordem U→A→OP, curva, dura) com COMPRAR = `pfMsRepor` (se o item está lá) senão qtdC − em OC − solicitado; ⬇ `pfMesaReporExcel`; carrinho pela chave
  'r:'/'d:' (`pfMsItemPorK` → `pfMsRelPorK`). Família filtrada no Dashboard vale aqui (aviso). Botão 📊 Dashboard no topo da Mesa. A foto `assets-visuais/treino/mesa-repor.jpg` da aula ficou antiga.
- v115.2503 ("está considerando reposição pra quanto tempo? no que está baseada a urgência?" → "melhor só na Mesa"): o 📦 Repor estoque da Mesa tem CONTA PRÓPRIA (Dashboard
  não muda) no `pfMsRelBase`: vem = trânsito + pedido ERP + OC do PF; prazo = `pfMsPrazoForn` do último fornecedor; 🔴 U = (saldo+vem)/venda dia < prazo; 🟡 A = < prazo + folga
  (`pfComprasCfg_v1`); "✔ o que vem cobre" quando só o saldo daria aviso; OP = a do Dashboard; Comprar = venda/dia × max(cobertura da curva, prazo+folga) − (saldo+vem+solicitado).
  Faixa "📐 Como a Mesa calcula" em cima da tabela; Dura mostra também "só saldo". ~0,45 s pra 60 mil itens (cache 60 s).

## 📺 Modo TV da Gestão
- v115.2505 **📺 Modo TV em rodízio** (Vitor: "seria bom ter uma versão de TV para o diretor? de geral… o modo que tem é somente vendas" → prévia `docs/referencias/gestao-tv/` → "b"):
  `pfGeTv` troca a tela a cada `PF_GE_TV_SEG`=30 s (`pfGeTvTelas`: resumo, vendas, fin só `pfGeAcessoFin`, compras, estoque só com planilha, log, chamados; `pfGeTvIr`,
  `pfGeTvPausar`, ← → espaço Esc, bolinhas clicáveis; dados novos a cada 5 min). Telas `pfGeTvResumoHtml`/`pfGeTvVendasHtml` (a tela antiga)/`pfGeTvFinHtml`/`pfGeTvComprasHtml`/
  `pfGeTvEstoqueHtml`/`pfGeTvLogHtml`/`pfGeTvChamadosHtml`, peças `pfGeTvK`/`pfGeTvCard`/`pfGeTvL`/`pfGeTvRk`. Setor novo na Gestão → tela nova no rodízio.

## 🔎 Busca geral dos Componentes Cardan — descrição e montadora (v115.2506)
- Vitor (print "KIT PONT" = 0): "quero poder buscar por descrição também. e por modelo de veículo e montadora". Botão novo **📝 Descrição** (`porDesc`, modo `desc`):
  todas as palavras digitadas em descricao/descricaoCatalogo/descSemTipo (pedaço de palavra vale); grupo que já saiu por código não repete. Veículo: `ccBgVeicTxt`/`ccBgVeicBate`
  = também só letras+números (LO 814 = LO814, 17.220 = 17-220) + apelidos da montadora `CC_BG_MONT_ALIAS` (MERCEDES-BENZ/MB, VW, GM/CHEVROLET/GEN. MOTORS, MF/AGCO…). Montadora nova → linha no alias.
- v115.2519 ("coloquei 1519 em veículo, mas não sei se todas vão no 1519… exibisse a montadora" → opção A da prévia `docs/referencias/cardan-montadora/`):
  BUG: "15.190" virava 15190 e batia com 1519 — `ccBgVeicBate`: termo que começa/termina com número só bate com o número INTEIRO (separador entre dígitos some, entre
  letra e número também: LO814 = LO 814). Montadora: `ccBgVeicInfo(hit,toks)` (marca pelo começo do texto, `MAQ_CC_MARCAS`/`_FORA`; modelo que bateu entre os "/") →
  `ccBgVeicHtml` (selo verde MONTADORA + modelo destacado + outros em cinza; sem marca = amarelo "❔ montadora não informada"), na lista e na tabela (`subHtml`);
  chips MONTADORA (`ccBuscaGeralMont`, `window._ccBgMont`, '?' = não informada) em cima dos resultados por veículo.
- v115.2521 ("o monta com vem muito longe da tela, tenho que deslocar pro lado" → opção A da prévia `docs/referencias/cardan-montacom/`): na tabela da busca
  geral (`ccBgDetPorTipo`) a coluna MONTA COM fica logo depois do CÓDIGO (antes da descrição e das medidas).
- v115.2520 (aplicações "1218 L / 1313 LA / 1314 LAK / 1418 EL…" sem montadora: "tenho quase certeza que é tudo Mercedes"): `ccBgVeicInfo` dá `prov`='MERCEDES-BENZ'
  pra 4 dígitos + letras de modelo MB (L/LA/LAK/LK/LS/LP/A/AK/K/EL/E) ou LO/LPO/OF/OH/O + nº → selo amarelo "· provável MERCEDES-BENZ ✎"; admin (`ccDesenhoEhAdmin`) clica →
  `ccBgMontEscolher` (menu `CC_BG_MONT_OPCOES`, a provável em 1º, Outra…) → `ccBgMontAplicar` (pfConfirm; põe "MONTADORA " na frente de TODA aplicação sem marca do grupo
  `ccPontChave` da peça naquela família, `tsMod`, ccSave + pfSyncPush). Captura `docs/referencias/cardan-montadora/feito-provavel.png`.

## Mapa de Compras — coluna Fornecedores no passo 1 (v115.2507)
- Pedido ("por que aqui não está mostrando os fornecedores que é para serem cotados? só me mostra essas exceções que eu nem lembro pra que é"): a coluna "Exceções"
  (v115.1912, só a diferença "sem X / + Y" em relação ao painel "Fornecedores do mapa") virou **Fornecedores** com o NOME de cada um que vai cotar o item: azul = ligado
  pra todos no painel, verde "+" = só neste item, vermelho riscado = ligado pra todos mas tirado deste item. Captura `docs/referencias/compras-mesa/feito-mapa-fornecedores.png`.

- v115.2514 BUG (iPad: "quando eu desativo os fornecedores, eles continuam em fornecedores"): no painel "Fornecedores do mapa" o botão laranja (parcial)
  parece ligado mas o toque LIGAVA pra todos; agora `mapaFornPainelToggle` desliga de todos quando o fornecedor está em algum item (`u.n>0`).

## 🧰 Kits de máquina e componente (v115.2517; prévia `docs/referencias/kits-maquina/`, capturas `feito-*.png`)
- Vitor: "cadastrar kit tanto pra máquinas quanto pra componentes… nem sempre vão ter código nem de peça" (ex.: adaptação flex plate da transmissão 28.000 na
  Michigan 55C) → "manda bala". Lista compartilhada **`pfKits_v1`** [{id,nome,cod?,tipo (`PF_KIT_TIPOS`),maqs:[maqChave],series:[gk],obs,itens:[{desc,cod?,qtd}],
  por,porNome,ts,tsMod,del}] (sync + PF_CATALOGO_UNICO_KEYS; apagar = lápide `del`). Editor `pfKitEditar(id,{maq,gk})` (janela padrão z 100040, Esc/fundo,
  confirma se mudou; 📋 Colar print `pfKitColar` / ⬆ `pfKitArquivo` / Ctrl+V: texto com TAB/linhas → `pfKitTextoLer` (1ª linha sozinha = nome; última célula
  número = qtd; célula com número sem espaço = código), imagem/PDF → IA `pfKitIA`; máquina por datalist `pfKitEMaqAdd` (nova = maqChave), série `pfKitESerieAdd`).
  Exige nome, peças e máquina ou série. Onde aparece: página da máquina aba 🧰 Kits + bloco no Tudo (`pfKitsDaMaq`: máquina ou série ligada nela), série em
  Aplicações (`pfKitSerieBlocoHtml`), cotação Série/Modelo (`pfKitsCotHtml` → `pfKitPorNaCot`: código vai como na aplicação, sem código = linha com a descrição,
  `semCodigo` + etiqueta ⚠ s/ código `pfKitAlertaHtml`; `kitRef` → etiqueta 🧰 kit `pfKitEtqHtml`) e Alt+B (`pfKitsAltbHtml`). Ver peças `pfKitVer`.
- v115.2518 ("preciso poder colocar só o modelo de transmissão, sem colocar série"): componente pode ser `m:<MODELO>` = todas as séries do modelo
  (`pfKitEhModelo`/`pfKitCompBate` por letras+números; datalist mostra "… · todas as séries" antes das séries; modelo sem série cadastrada também vale).

## 🚜 Alt+B busca máquina (v115.2515; prévia `docs/referencias/altb-maquina/`, escolheu B "o completo")
- Alt+B (`pfItemCardBuscar`) sem peça com aquele código → `pfAltbMaqHtml(termo)` (só letras+números, `maqIndice`): 🚜 máquinas que batem no nome/modelo/série
  (selo ✓/◐ do `maqConfInfo`, "abrir ›" = `pfAltbMaqAbrir` → `maqAbrirMaquina`) + ⚙️ séries de componente dessas máquinas e as que batem no modelo/série
  ("ver peças ›" = `pfAltbSerieAbrir` → `pfIntercAbrirSerie(maqTermoSerie)`). Captura `feito.png` / `feito-abrir.png`.
- v115.2516 BUG ("fui abrir uma série aqui e não abriu"): com a cotação aberta a lista de peças/máquina abria POR TRÁS dela — `pfAltbFecharBusca` minimiza a cotação
  (`_vendasMinimized` + `vendasRenderTabs`) e fecha a ficha do CRM (`pfCrmFechar`) antes de abrir.

## Lentidão no filtro de medidas dos Componentes Cardan (v115.2508)
- BUG ("é normal eu digitar no campo de medidas e demorar alguns segundos pra aparecer o que eu digitei?"): o `perf_diagnostico_v1` mostrou `ccExecutarBusca` ~1,9 s
  por tecla. Os campos de medida/veículo/extra/tolerância chamavam a busca a cada tecla e, dentro dela, cada card chamava `ccLoad()` de novo (irmãos, `pfDesenhoDe`,
  `ccFotosGrupoCC`) = JSON de ~1,4 MB + migrações relidos centenas de vezes. Agora `ccExecutarBusca` = `ccLoad()` 1x em `window._ccLoadMemo` (o `ccLoad` devolve o memo
  só enquanto desenha) → `ccExecutarBuscaReal`; campos com espera de 250 ms (`ccBuscaFiltroDebounced`). Teste 608 cruzetas: 1.389 ms/266 leituras → 39 ms/1 leitura.
  **Função chamada por card que precisa do cadastro: usar a lista já carregada, nunca `ccLoad()` dentro de loop.**

## 🗂️ Mapa da cotação: rascunho até confirmar + aviso pros compradores (v115.2509)
- Vitor: "quando vou em criar mapa dos itens que não tem… precisa primeiro me mostrar essa tela, pra eu criar o mapa somente quando confirmar os fornecedores" +
  "quando confirmar, já aparece pros compradores, com notificação na barra… eles ou eu mandamos pros fornecedores… tanto eles quanto eu preenchemos" + "na cotação quero acesso àquele mapa".
- `vendasEnviarTodosNeg` (⚠️ Negativos→Mapa) e, quando não há mapa aberto, `vendasEnviarSelecionados`/`vendasEnviarMapa` → `pfMapaRascIniciar(itens)` (`pfMapaRascItemDe`):
  Etapa 1 como **rascunho** `window._mapaRascunho` — `mapaSalvarEstado`/`mapaSalvarNaLista` não gravam; faixa `pfMapaRascFaixaHtml` (✅ Criar o mapa e avisar os compradores /
  🗑 Descartar `pfMapaRascDescartar`); ir pra etapa 2 ou "Processar" = `pfMapaRascConfirmar` (grava, step 2, aviso). Wrappers ficam logo antes do `vendasEnviarTodosNeg`.
- Aviso 🗂️ `mapacot` na barra: log só-acrescenta **`pfMapaCotEventos`** {id 'novo|mapaId', mapaId, num, titulo, cliente, cotNum, nItens, nSemForn, porEmail, porNome}
  (`pfMapaCotEventoAdd`; vê `pfMapaCotEvMeu` = quem tem o Mapa liberado/gestor, menos quem criou); painel `pfMapaCotPainelHtml` com a etapa atual do mapa → `pfMapaCotAbrir`.
- BUG junto: o `mapaSalvarEstado` (wrapper da v115.x perto da linha 43630) não gravava `vendaOrigem` → a 1ª gravação apagava a ligação e o "📍 Editar Mapa" da cotação sumia.
  Agora `window._mapaVendaOrigem` (setado no carregar/rascunho, zerado no `mapaLimparEstado`) vai em toda gravação e o resumo da lista mantém o anterior.

## 🗂️ Decidir pelo mapa na cotação (v115.2510; prévias `docs/referencias/mapa-decidir/`, escolheu A + caixinha marcada + 2 linhas)
- Vitor: "entrar na cotação e com um atalho já aparecer pra eu selecionar o fornecedor… aplicar a margem e trazer pra cotação… já solicitar a compra…
  no pedido de venda gerar solicitação, notificar os compradores e aparecer na mesa deles" + "posso querer 2 fornecedores por item".
- Botão "🗂️ Decidir pelo mapa · N de M com preço" ao lado do 📍 Editar Mapa (`pfMdBotaoHtml`) ou **Alt+D** → `pfMdAbrir` (`pfNcJanela('pfMdJan')`, z 100045,
  rodapé `[data-pfmd-ft]`). Mapa = `pfMdMapaDaCot(v)` (vendaOrigem = v.nr, o mais novo). Respostas `pfMdRespostas` (cada entry = 1 linha; não tinha/sem resposta).
  Estado `window._pfMd` {id,num,sel:{key:{fid:{ei,q}}},pedir:true,dig}; marcar `pfMdMarcar` (qtd sugerida = o que falta), `pfMdQtd`; ✏️ preço recebido `pfMdDigGravar`.
- `pfMdUsar`: grava NO MAPA no formato da Etapa 4 (decisoes key||fid → key||fid||ei, qtdDecidida, precoDecidido {preco,custo}; tudo decidido = step 4) por
  `pfMdGravarEstado` (NÃO usa mapaSalvarNaLista — ele mexe no título do mapa aberto; atualiza a memória se o mapa está aberto na tela). Cotação `pfMdAplicarNaCot`:
  1 linha por fornecedor (base + cópias), qtd, custoOverride, marca/marcaInterna = marca do fornecedor, `it.mapaDec` {mapa,num,key,fid,forn,ei,q,custo,prazo,de};
  v115.2511 ("os itens que não tenho imediato, aparecer o nome do fornecedor que estou pegando"): fornecedor + prazo embaixo do NEGATIVO na coluna STATUS
  (`pfMdStatusHtml`, Tabela/2 linhas/Compacta; item `enviadoMapa` sem escolha = "🗂️ escolher fornecedor"); a etiqueta `pfMdEtqHtml` saiu da descrição (sem uso). A venda continua pela margem da cotação sobre o custo do fornecedor.
- Compra: `pfMdSolGravar` (solicitação venda casada `mdMapa`, itens de `pfMdSolItens` com fornecedor/fornNome/custo por item; atualiza a não enviada, mantém
  itens já em OC; Avise-me; aviso `pfMapaCotEventoAdd` tipo 'sol' → painel 🗂️ abre a Mesa `pfMapaCotSolAbrir`). Mesa: `forn` = `it.fornNome`.
- `pvGerarSolicitacaoAutomatica`: mapa com decisões → só itens decididos que estão no pedido (reaproveita a solicitação e liga o nº do pedido). BUG antigo
  v115.2512: o aviso 🔔 Cotações recebidas (fornecedor respondeu no mapa, `cotacao`) ganhou "📄 Abrir a cotação N" quando o mapa tem vendaOrigem
  (`pfCotacoesCotDoMapa`/`pfCotacoesAbrirCot`: abre a cotação e já o Decidir pelo mapa) + "🗂️ Abrir o mapa".
  v115.2513 ("caso a cotação tenha mapa, coloque na lista das cotações e com um clique abra o mapa… no mapa um botão pra abrir a cotação"): selo "🗂️ mapa N"
  na coluna # da lista de cotações (`pfMapaPorCotIdx` 10 s, `pfMapaCotSeloHtml` → `pfMapaAbrirPorId`) e "📄 Abrir a cotação N" no cabeçalho do mapa
  (`mapaRenderInfoHeader` → `pfMapaAbrirCotacao` = `pfCotacoesAbrirCot(null,id,soVer)`, só abre a cotação).
  corrigido (2510): gravava em 'solicitacoes_compras_v1' (a lista é `cad_solicitacoes_compras_v1`) — a solicitação automática nunca aparecia.
- v115.2559 BUG ("no Leitor… precisamos de uma abordagem diferente pra peças de cardan… tem traços que não podem ser ignorados" — planilha PRODUCT_LIST_SPICER):
  o `lpApplyRuleCase` lia "26-320" como qtd 26 + código 320. `lpEhCodCardan` (1–3 dígitos [.d] + traço + 1–4 dígitos/letras, mais partes: 41-230, 41-059A, 2-70-59,
  6.5-40-191, 3-3-1601KX1, 5-280X) = código inteiro na planilha, no texto colado (1ª palavra) e no pedido à IA (`PF_LP_CARDAN_PROMPT`); "02-A17908"/"04-8603281" continuam qtd+código.
  **Fotos LNG melhores** ("pega as fotos desses itens e coloca nos que não tiver foto da Spicer"): os arquivos `fotos-componentes-cardan/lng/<código>.jpg` (eram 164×110) foram
  trocados pelas 149 fotos da planilha (500–1200 px) — item com a foto padrão LNG melhora sozinho, foto da Spicer (fotoSpicer/cadastro Spicer) continua; 13 códigos que não tinham
  foto (`PF_CC_LNG_FOTOS_2026`) ganham a nova no item LNG sem foto (`ccFotosLng2026`, 1x por sessão no ccRender).
- v115.2560 ("talvez seja bom colocarmos filtro aqui. por fornecedores, por solicitante e cliente" — Mesa, 📨 Pra comprar agora): 3 selects embaixo do link da coluna
  (`pfMsSolFiltroHtml`, opções tiradas dos itens com a quantidade; `pfMsSolFiltro(campo,v)` → `window._pfMs.sf` {f,s,c}; ✕ limpa). Contador "N de M"; os números de cima
  continuam contando tudo. Captura `docs/referencias/mesa-filtros/feito.png`.
- v115.2561 **🧴 Material de uso e consumo** ("as solicitações de materiais diversos pra consumo vão pra onde?" → opção C): 📨 Chamado pro Compras, tipo
  "Material de uso e consumo" (`pfChTipoSet` põe o modelo `PF_UC_MODELO`, um item por linha: quantidade + o que é) → na Mesa, topo do 📨 Pra comprar agora
  (`pfMsUcPendentes`: chamado de compras aberto/andamento com esse tipo e sem solicitação) com "✔ Aceitar → solicitação" (`pfMsUcAceitar`: `pfMsUcItens` lê as linhas,
  solicitação `usoConsumo:true` + `chamadoId`/`chamadoNum`/`setorPedido`, itens SEM código; chamado ganha "pegar" + mensagem com o nº). `pfMsSolItens` aceita item sem
  ref quando `s.usoConsumo` (`x.uc` → etiqueta 🧴, "pediu X"). Captura `docs/referencias/uso-consumo/feito.png`.
  BUG junto ("quando tô na mesa, não consigo ir pra outro lugar?"): Mesa/Gestão/Chamados (tela cheia z 58) ficavam por cima e o dock trocava a tela POR TRÁS —
  listener de click em captura no `#pfSidebar` (menos o ⋯) fecha as três antes (perto do `pfMesaFechar`).
- v115.2562 BUG ("entrei no mapa por aqui [Mesa → Em cotação] e não consigo voltar pra Mesa" + "com Esc volta pra lista de mapas"): ir DA Mesa pra outra tela
  (`pfMesaIr`, `pfMesaAbrirMapa`, `pfMesaAbrirMapaPasso4`) marca `window._pfVoltaMesa` {dest,ts} (`pfVoltaMesaMarcar`/`pfVoltaMesaPendente`, vale 4 h). O "← Voltar pra Mesa"
  do mapa (`mapaBtnVoltarClick` → `pfVoltaMesaTentar`, rótulo nas 3 rotinas que escrevem o `#mapaBtnVoltar`), o Esc com o mapa aberto (antes do passo 2 do Esc geral) e o
  `pfNavigate` pra Compras/tela inicial reabrem a Mesa; ir pra outra tela apaga a marca. Mapa aberto sem passar pela Mesa continua voltando pra lista.
- v115.2563 **Mapa · etapa 2 Enviar mais limpa** ("muita informação que até assusta" → opção A da prévia `docs/referencias/mapa-enviar/` + "precisa ter o botão de enviar e-mail
  c/c oculta a todos… editar e-mail ou incluir… já alterar no cadastro do fornecedor"): `mapaStep2` = "N fornecedores · M itens" + "✔ enviado pra X de N" + seletor Código
  Principal/Do cliente; botões "✉️ E-mail pra todos (CCO)" (`pfMapaEnvTodos` → `mapaEmailBccTodos`, avisa quem está sem e-mail), 💬 Copiar pro WhatsApp, 🖨️; o parágrafo de
  explicação saiu. 1 linha por fornecedor (e-mail pequeno ✏️ / "⚠ sem e-mail · + colocar", nº de itens, ✉️ `pfMapaEnvUm(fid,'email')` → `mapaEmail`, 💬 `pfMapaEnvUm(fid,'whats')`
  → `pfWhatsAbrir(telefone)` ou copia o texto `pfMapaEnvTexto`). Clicou pra mandar = linha verde "✔ enviado HH:MM" (`window._mapaEnviados[nº do mapa]`, só nesta sessão).
  ✏️ `pfMapaEnvEmailEditar`/`pfMapaEnvEmailGravar`: e-mail na hora no `cotFornecedores` e, com "gravar no cadastro do fornecedor" marcado, no `FORN_KEY` (`tsMod` + pfSyncPush;
  vários e-mails separados por ";"). Capturas `docs/referencias/mapa-enviar/feito*.png`.
- v115.2564 ("aqui tá faltando a saudação né? no cadastro à vista dos atalhos"): o 🧾 Preencher atalho com ficha do cliente copiava o cadastro À VISTA só com o formulário;
  agora o Copiar põe `pfSaudar('setor:cadastro')` + "Por gentileza, realizar o cadastro do cliente abaixo para pagamento à vista." (`ferrPreencherEhVista`; não repete se o texto já começa com saudação). O a prazo já tinha.
- v115.2565 ("esse aqui não foi enviado não né? pq eu não enviei"): o ✉️/💬 da linha só ABRE o e-mail/WhatsApp — o sistema não sabe se foi mandado. A marca virou
  "✉️ e-mail aberto HH:MM" / "💬 WhatsApp aberto" / "no e-mail CCO aberto" (âmbar, `pfMapaEnvRotulo`, estado {h,c}) com ✕ pra tirar (`pfMapaEnvDesmarcar`); contador "✉️ aberto pra X de N". Captura `feito-aberto.png`.
- v115.2566 ("opção de exibir como vai pro fornecedor" → B "pra abrir sem ter que abrir outra tela"): na etapa 2 do mapa, clicar no NOME do fornecedor (▸/▾) ou no ✉️ abre
  embaixo da linha a mensagem como vai (`pfMapaEnvVer`/`pfMapaEnvVerHtml`, estado `window._mapaEnvVer`: Para, Assunto `pfMapaEnvAssunto`, texto `pfMapaEnvTexto`) com
  ✉️ Abrir no e-mail (`pfMapaEnvMailto`: mailto com assunto + corpo), 💬 WhatsApp, 📋 Copiar texto (`pfMapaEnvCopiar`) e 🖼 Ver formatado (`mapaEmail`, a janela antiga).
  Só olhar NÃO marca; "aberto" só no Abrir no e-mail/WhatsApp (e no Outlook/WhatsApp da janela formatada → `mapaMarcarFornAberto`). Captura `feito-ver-mensagem.png`.
- v115.2567 **🏭 Montadora das aplicações de uma vez** ("corrigir isso aqui tudo de uma vez… pesquise fontes confiáveis pra colocar a montadora dos caminhões"): regras de
  MODELO → MONTADORA pela nomenclatura de cada fábrica (`CC_MONT_REGRAS`; `ccMontDoModelo(pedaço)`, `ccMontDaAplic(aplicação)`: todos os modelos reconhecidos têm de
  concordar, número solto só acompanha). **Número puro de 4 dígitos NÃO decide** — no LNG 2015 a Ford usa 1114/1314/1418/1618 na série F; GMC também usa "12.170" (`CC_MONT_GMC_DOT`).
  Teste contra o LNG 2015 (que tem montadora, tirando a marca): 1.097 certas, 0 erradas, 623 sem regra. Tela `ccMontRevAbrir`/`ccMontRevRender`/`ccMontRevGravar`
  (janela `ccMontJan`): reconhecidas / conflito / sem regra, select por aplicação, grava "MONTADORA " na frente em TODO o cadastro (tsMod + pfSyncPush). Entradas (admin):
  "🏭 Corrigir todas de uma vez" na linha MONTADORA da busca geral e no menu do ✎. O selo "provável …" usa as mesmas regras. Captura `docs/referencias/cardan-montadora/feito-corrigir-todas.png`.
- v115.2568 ("a cruzeta tá, o código é o mesmo da Spicer" — aviso "⚠ mesmo nº em TX COMPONENTES — outra peça" no 5-12213XS): a TX usa o MESMO número da Spicer/Dana →
  `pfCodTxSpicer(a,b)` no `pfCodOutrasMarcas`: mesmo nº entre TX* e SPICER/DANA = mesma peça, sem aviso. Os outros casos (Meritor × LNG etc.) continuam avisando.
- v115.2569 **🎨 Trocar emoji com o botão direito** ("em todo o sistema, onde tiver emojis, quero poder alterar com o usuário de adm, com o botão direito" → "o adm troca, troca pra todos"):
  `contextmenu` em captura (só `pfEhAdminTela`; Shift = menu normal) → `pfEmoNoPonto` (caretRangeFromPoint + Intl.Segmenter, confere que o clique caiu no caractere; img já
  trocada = `data-pf-emo`) → menu `pfEmoMenu` → janela `pfEmoTrocarAbrir`/`pfEmoTrocarRender` (`pfNcJanela('pfEmoJan')`: outro emoji ou imagem por 📋 Colar print / ⬆ arquivo /
  Ctrl+V, reduzida a 72 px PNG dataURL). Config compartilhada **`pfEmojiTroca_v1`** {por:{emojiSemFE0F:{t:'emoji'|'img',v,por,em}},ts} (PF_SYNC_KEYS + empresa + sharedKeys).
  Aplicação NA TELA: `pfEmoLigar` (MutationObserver no body, rAF) + `pfEmoPassar`/`pfEmoTrocarNo` (troca o texto dos nós; img inline `.pfEmoImg`; fora: SCRIPT/STYLE/TEXTAREA/
  INPUT/contenteditable/`#pfEmoJan`/`[data-pf-emo-nao]`; <option> só emoji→emoji). Mudou/voltou uma troca que já existia = recarrega a página. Não pega: title/placeholder, canvas, PDF/e-mail.
  Captura `docs/referencias/emoji-trocar-feito.png`.
- v115.2570 BUG ("já foi melhor a IA pra ler os desenhos" — Carraro 26.22, círculos ~13% puxados pro canto de cima/esquerda): o 🤖 Marcar com IA (`pfCatEnvMarcarIA`) mandava o desenho inteiro; acima de 1568 px no lado maior (ou 1,15 Mpx) a API ENCOLHE a imagem antes de a IA ver e ela devolve o pixel da imagem encolhida, mas a conta dividia pelo tamanho original. Agora o sistema encolhe num canvas antes (`esc`) e conta pela imagem enviada. O 🎯 Ajustar (recortes de 420 px) não tinha o problema. **Imagem nova pra IA com posição: mandar no máximo 1568 px / 1,15 Mpx e contar pelo tamanho ENVIADO.**
- v115.2571 ("não consigo ler de novo? com IA"): no 🤖 Marcar com IA com todos os números já marcados, pergunta "🔁 Ler de novo" (`pfConfirm`): apaga só os círculos que a IA pôs (`ia`/`ajNao`; arrastados à mão ficam) e chama o `pfCatEnvMarcarIA` de novo — pra refazer os desenhos marcados com a conta errada da v115.2569.
- v115.2572 ("se eu não ler todas, se faltar pra marcar, coloque um aviso"): no catálogo (`pfCatEnvVer`, só quem pode marcar `pfCatEnvPode`) cada aba de desenho com número da lista SEM círculo (`pfCatEnvNumsFaltam`) ganha "⚠ N" e contorno laranja; faixa em cima "⚠ Faltam marcar N número(s) em X de Y desenho(s)" + "Marcar os que faltam com IA" (só esses desenhos); embaixo do desenho o aviso forte "⚠ Faltam marcar N nº neste desenho: …" (antes era um texto pequeno que só aparecia com algum círculo). Captura `docs/referencias/catalogo-faltam/feito.png`.
- v115.2573 **🧩 PartsFlow no WhatsApp (extensão do Chrome)** (Vitor: "quero o WhatsApp funcionando como o Watidy… PF como extensão" → caminho A, "aquelas funções",
  "como extensão"; print do Watidy: "a gente consegue criar funções assim?"): pasta `extensao-whatsapp/` (LEIAME lá; zip `partsflow-whatsapp.zip` baixado pela janela
  `pfExtInstalarAbrir`, instala por chrome://extensions → Carregar sem compactação). PF ↔ extensão por `window.postMessage` (`pfExtTem`, `data-pf-app`/`data-pf-ext`
  no <html>). **Painel no WhatsApp Web**: `pfExtQuem(tel,nome)` (telefone `pfExtTelBate` — últimos 8 dígitos + DDD — nos contatos do cliente `pfCrmContatos` e do fornecedor,
  senão pedaços do nome "Fulano - Empresa (1234)") → cartão cliente `pfExtCardCliente` (12 meses, cotações abertas, o que mais compra, próxima ação, 📝 registrar na ficha =
  `pfCrmAdd` tipo whats) / fornecedor `pfExtCardForn` (mapas esperando resposta `pfMsMapas`, OCs abertas); ações `pfExtAcao` (ficha/cot/mapa/oc). **Mapa passo 2**: "💬 Mandar
  pra todos pelo WhatsApp" (`pfMapaEnvWhatsTodos` → `pfMapaEnvWhatsExt` → `pfExtEnviarLote`) e o 💬 da linha pela extensão; estado `whatsFila/Indo/Ok/Erro` no `pfMapaEnvEstado`
  (verde = confirmado que saiu, `pfMapaEnvCor`). Sem extensão = link "🧩 Instalar a extensão". Testado com WhatsApp Web de mentira (Playwright `channel:'chromium'` + --load-extension).
  Próximas etapas combinadas: etiquetas nas conversas (barra em cima da lista como no Watidy), ler a resposta do fornecedor e lançar no mapa, status/envio em massa.
- v115.2574 **WhatsApp: painel com abas + Cotar no PF + visual A | D** (prévias `docs/referencias/whatsapp-pf/` A/B/C/D/A+D → "gostei do A e do D… queria as 2 poder escolher";
  etiquetas = "decidir depois"; capturas `feito-*.png`): extensão 1.1 — painel com abas Cotação / Cliente / Histórico / Peças e o seletor A | D no cabeçalho (`visual` no chrome.storage:
  A = coluna de botões ao lado das mensagens, D = barra flutuante embaixo + cabeçalho laranja). Botões: Cotar no PF, Saldo (código selecionado na conversa), Ficha, Lembrete, Prontas, PDF.
  Aviso "O PF achou um pedido de cotação" em cima da conversa quando o cliente mandou 2+ códigos (ou 1 + "cota/preço/tem"). PF: `pfExtLerPedido(msgs)` (códigos = token com 4+ dígitos,
  sem data/hora/telefone/dinheiro; qtd da linha "2x / 2 un / qtd 2" ou geral "06 de cada") → `pfExtCotar` (ficha `vendasEscolherFichaResumo`, preço `pfExtPreco` = vendasCalcVenda com
  `window._venda` trocado SÓ durante a conta pelo cliente, margem `pfExtMargemDe` = Assistente > própria/perfil > padrão; resposta pronta) → "💬 Pôr na conversa" (escreve na caixa do
  WhatsApp por paste/insertText, NÃO manda; registra no CRM), "📄 Abrir a cotação no PF" (`pfExtAbrirCot`: vendasAbrirModal + vendasSelecionarCliente), "📤 PDF" (abre e `vendasPdfRapido('baixar')`).
  Cartões `pfExtCardCliente`/`pfExtCardForn` ganharam `hist`, `pecas`, `prontas` (pfCrmProntas) e `contato`; ações `lembrete` (pfCrmAdd prox) e `saldo` (`pfExtSaldo`). Mexeu na extensão →
  subir a `version` do manifest e refazer o zip.
- v115.2575 ("https://vitoregee-dotcom.github.io/dashV/" — o PF abre no GitHub Pages, não no vercel.app): extensão 1.2 libera `https://vitoregee-dotcom.github.io/*` no manifest
  (host_permissions + matches do ponte.js) e no `PF_URLS` do fundo.js. Zip: https://vitoregee-dotcom.github.io/dashV/extensao-whatsapp/partsflow-whatsapp.zip
- v115.2576 **📥 Importar contatos do WhatsApp pela extensão** (Vitor: "salva meus contatos" + "não quero fazer do celular, é monitorado"; o backup do Watidy vem criptografado e o "Exportar perfis" só traz quem tem ficha): botão "📥 Importar meus contatos" no rodapé do painel da extensão (`whatsapp.js` → `lerListaConversas`: rola `#pane-side`, junta nome `span[title]`, grupo `[data-icon*=group]`, etiqueta `[aria-label^=Etiqueta/Label]`, número só quando o nome É o número) → manda pro PF (`acao:'importarContatos'`) → `pfExtImportarAbrir` (janela `pfImpCont`): casa com o cadastro pelo tel/nome (`pfExtQuem`, código "(7849)"), checkboxes, filtro por etiqueta/novos, "marcar todos/só novos". Grava em **`pfContatosWhats_v1`** (compartilhada: PF_CATALOGO_UNICO_KEYS + sharedKeys + PF_MODO_DEMO_NADA; lista por id com lápide `del`+`tsMod`); casado com tel vira contato no cadastro do cliente (`pfExtImpLigarCadastro`). Gerenciar em 🧩 PartsFlow no WhatsApp → "📇 Contatos salvos" (`pfExtContatosAbrir`, busca, 🗑, abre a ficha do cliente). Nada vai pro repositório público. Extensão v1.3 (zip refeito). Prévia/capturas `docs/referencias/importar-contatos/`. Leitura de etiqueta no WhatsApp Web é best-effort (seletor pode mudar) — testado em mock, falta validar no WhatsApp Web real.
- v115.2577 ("anota q quero um botão de ligar e desligar isso" — o aviso "O PF achou um pedido de cotação"): 🔔 no cabeçalho do painel da extensão (`whatsapp.js`, `data-acao="sino"`) liga/desliga o aviso amarelo de cotação; guardado por navegador (`chrome.storage.local.avisoLigado`, padrão ligado), 🔕 quando desligado (`pintaAviso` checa `avisoLigado`). Extensão v1.4 (zip refeito).
- v115.2578 ("pq não cria um card pra isso? negócio escondido assim. facilita minha vida" + "já um botão para baixar e escolher o lugar"): card **🧩 PartsFlow no WhatsApp** em Compras (`comprasRender`, abre `pfExtInstalarAbrir`, pinável/Alt+S). A janela ganhou botão verde **⬇ Baixar** (`pfExtBaixarZip`: `showSaveFilePicker` deixa escolher a pasta no Chrome/Edge, senão download normal `pfExtBaixarZipSimples`) e, quando já instalada, a caixa azul "Pra atualizar" (↻ recarregar). Extensão não mudou (sem novo zip).
- v115.2579 ("quero em ferramentas o card" — a 2578 tinha posto em Compras): o card 🧩 PartsFlow no WhatsApp saiu de Compras e foi pra **Ferramentas** (`ferrRender`); como ele só abre janela (`pfExtInstalarAbrir`), `ferrAbrirTab` ganhou exceção `/PartsFlow no WhatsApp/` pra não criar aba vazia (igual ao `PF_AT_SEM_ABA` da Área Técnica).
- v115.2580 ("quero poder minimizar isso" — a coluna/barra de botões do PF que flutua na conversa): 🔽 na coluna A (`–`) / barra D (`‹`) da extensão minimiza os 6 botões num só "PF" (`botsMin` em `chrome.storage.local`, `data-acao="botsToggle"` no `posicionar`); clicar no "PF" expande. Extensão v1.5 (zip refeito).
- v115.2581 (importou 419 contatos, todos sem número — a lista do WhatsApp Web só mostra o nome de quem está salvo no celular): a tela dizia "o número entra quando você abrir a conversa" e nada fazia isso. Agora o `pfExtQuem` chama `pfExtContPegarTel(tel,nome)`: contato salvo com o MESMO nome e sem número ganha o número (e vira contato do cliente casado, `pfExtImpLigarCadastro`). WhatsApp novo às vezes só tem id @lid (sem número) — aí não pega.
- v115.2582 BUG GRAVE ("nada de navegador. pelo amor de Deus"): `pfContatosWhats_v1` estava no PF_CATALOGO_UNICO_KEYS/sharedKeys mas NÃO no `PF_SYNC_KEYS` — os 419 contatos importados ficaram só no navegador. Agora sobe. **Chave nova compartilhada = as TRÊS listas (PF_SYNC_KEYS é a que decide o que sobe).**
- v115.2583/2584 (contatos ainda não subiam): a sync só sobe uma lista quando ela muda → `pfContatosWhats_v1` sobe 1x depois do 1º pull de cada abertura. Causa de fundo: a chave estava no PF_MODO_DEMO_NADA e o Vitor estava com o "👁 Ver como os outros" ligado → gravava na sombra local `pfDemoSombra__pfContatosWhats_v1`. Saiu da lista; `pfExtContResgatarSombra` (fim do pull) devolve a sombra pra lista real; outros na demonstração não veem os contatos. Conferido no banco 06/11 21:09: 419 contatos (74 com número). **Lista real nova que o Vitor alimenta na tela: NÃO pôr no PF_MODO_DEMO_NADA.**
- v115.2585 **📞 Buscar números que faltam** (Vitor: "mais lenta quanto?… o que precisa pra gente fazer?" + "pelo cel esquece"; o "Exportar perfis" do Watidy só tinha 3 linhas): extensão 1.6, botão no rodapé do painel (`buscarNumeros`): pede ao PF os contatos salvos sem número (acao `contatosSemTel`), pra cada nome escreve na pesquisa do WhatsApp (`caixaBusca`/`escreverBusca`), abre a conversa de nome IGUAL (`linhaDoNome`), pega o número da conversa (`contatoAtual`, @c.us) ou clica no cabeçalho e lê nos dados do contato (`telNaTela`: texto só de telefone fora da lista/conversa/painel do PF), fecha e manda (acao `contatoTel` → `pfExtContPegarTel`, que agora devolve true/false). Só lê; ~4–6 s por contato; clicar de novo = parar, continua de onde parou (`chrome.storage.local.numEstado`). `pfExtContatosSave` sobe com espera de 3 s. Testado num WhatsApp Web de mentira (Playwright + extensão carregada); falta validar no WhatsApp de verdade.
- v115.2586 (print da ☰ Lista de catálogos: "vamos mostrar o modelo do componente"): coluna **MODELO** entre Componente e Série/ref. (`pfCatListaRes`, ordena pelo título); modelo e título lidos do PDF Carraro vinham "26.22 (CM12957){{0001}}" — `pfCatModeloLimpo` (tira {{…}} e o parêntese do fim) / `pfCatTituloLimpo` (tira {{…}}) só na tela.
- v115.2587 BUG ("marcando tudo errado ainda" — Coroa e Pinhão do 26.22, círculos na ponta das linhas): o 🤖 Marcar com IA agora roda ANTES da IA um **leitor de números**
  no navegador (OCR Tesseract.js 5.1.1 do jsdelivr, `pfTessGarantir`/`pfTessWorker`/`pfCatEnvOcrNums(im,lista,prog)`): normaliza pra 1600 px, tira corridas retas ≥ 2% do lado
  (linhas de chamada), pedaços ligados de 12–60 px de altura (2 dígitos juntos), lê cada pedaço (psm 7, só dígitos) e aceita só número da lista com certeza ≥75 ou ≥20 com
  linha encostada ("1" = ≥85 ou linha + ≥30). Achados = `ia:3` + `aj2` (tracejado, "lido no desenho", fora do 🎯 Ajustar); a IA só procura os que faltarem. Teste (Carraro
  20.43, 4 desenhos): 81/84 nítido, 72/84 em baixa resolução. Teste local: npm `tesseract.js@5.1.1` + `@tesseract.js-data/eng` servidos pelo `page.route`.
- v115.2588 ("cadê o marcar com IA?"): com o 📍 Marcar números ligado a barra laranja não tinha o 🤖 Marcar com IA (só aparecia depois do ✓ Pronto) — agora tem nas duas.
- v115.2589 ("mto ruim" — Mangas e Cilindro, círculos longe dos números): o aviso do 🤖 Marcar com IA mostra sempre o que o 🔎 leitor de números fez (N achados ou "NÃO FUNCIONOU (erro)"), pra saber se foi ele ou a IA.
- v115.2590 BUG ("e aqui vou onde?" — série 26.22 em Aplicações sem máquina): o "🚜 Vai em / + marcar máquina" só aparecia com máquina já ligada; agora o card da série sempre mostra (`maqVaiEmHtml(k,{sempre:true})`, "🚜 AINDA NÃO LIGADA A NENHUMA MÁQUINA").
- v115.2591 BUG ("abre mas sem o nome do cliente" — contato "Dener - Triangulo Locacoes (7840) (13468)"): o `pfExtQuem` jogava fora o número entre parênteses do nome do WhatsApp; agora cada número entre parênteses é procurado como CÓDIGO do cadastro (`c.cad.codigo`, sem zeros à esquerda; o que existir vale, `pelo`="código N") antes do fornecedor e da busca por nome — o painel e o "📄 Abrir a cotação no PF" já vêm com o cliente.
- v115.2592 ("exibir a versão da extensão" + "tela de simulação pra ir criando funções sem ficar atualizando a extensão"): (1) versão da extensão no cabeçalho do painel (`whatsapp.js` `var VER=chrome.runtime.getManifest().version` → `<span class="pfwa-ver">v1.7</span>` ao lado do título; NÃO usar `.pfwa-cabsub`, que o `pintaCorpo` sobrescreve com Cliente/Fornecedor). (2) **`extensao-whatsapp/simulador.html`** = WhatsApp Web de mentira que carrega o `whatsapp.css`/`whatsapp.js` REAIS (relativo, sempre a última versão publicada) com `chrome` falso (sendMessage/storage/getManifest) e dados fictícios (`CONTATOS` cliente/fornecedor/não cadastrado/grupo, barra pra trocar) — pra ver a cara da extensão SEM instalar. Abre pela janela da extensão ("🧪 Abrir o simulador", `PF_EXT_SIM`). Mexeu no painel (whatsapp.js/css) → só push, o simulador mostra na hora; mexeu em dado/card novo → acrescentar no `CONTATOS`/`respAcao` do simulador. Extensão v1.7 (zip refeito). Capturas `docs/referencias/importar-contatos/sim-*.png`.

## 🧩 Extensão WhatsApp — plano de auto atendimento (combinado 07/11/2026, ainda NÃO feito)
- Decisões do Vitor: **NÃO responder cotação automático pro cliente**; o que for automático é INTERNO (no PF) ou é o humano que confirma/envia. Hoje a extensão NÃO tem IA — a leitura de código é regra (`pfExtLerPedido`: token 4+ dígitos, tira data/hora/tel/dinheiro; qtd "2x/06 de cada"). O PF tem a chave da Anthropic → plugar IA "regra primeiro, IA no que sobrar" pra texto solto ("quero kit de vedação da 28000, transmissão e conversor" → componente DANA 28.000 + tipo vedação + escopo trans/conversor → Kits/Aplicações filtrando 🛡 vedação).
- **1) Saudação automática humanizada** (ÚNICO que envia sozinho → risco baixo, 1 msg/conversa, teto por hora, horário comercial): se o Vitor não responde em X min, manda UMA frase de espera SORTEADA de 3–5 frases que ELE escreve ("tô terminando uma cotação, já te respondo"). Config: minutos, horário, frases. Falta ele mandar os minutos + horário + frases.
- **2) Cotação automática INTERNA** (sem risco, nada vai pro cliente): códigos chegam → abre/atualiza uma cotação NO PF pra aquele cliente (casado por tel/código), acrescenta na cotação aberta dele do MESMO dia; sem cliente = "a conferir". Como abre cotação de verdade, **herda TODAS as regras do PF** (margem do cliente, Assistente de Vendas marca/saldo/mais barato, conversão código/marca, liberação de preço, kits). O preço do painelzinho é cálculo rápido; a fonte da verdade é a cotação no PF. PENDENTE decisão A (abre sozinho) × B (1 clique de confirmação) — recomendei B pra começar.
- **3) Resposta do fornecedor → Mapa** (só leitura, sem risco; prévia `docs/referencias/whatsapp-mapa-resposta/`): extensão sabe fornecedor↔mapa (ela mandou). Resposta por **texto** (IA separa código→preço→prazo) / **PDF** (pdf.js+IA, igual catálogo/NF-e) / **print** (IA imagem) → casa com os itens do mapa → **prévia** "li isso, lançar no mapa?" (nunca grava por cima sem confirmar; o que o forn não tem = "não tinha"; dúvida = ⚠ conferir) → lança na coluna do fornecedor do mapa (preço + prazo). Botão "📥 Ler respostas dos fornecedores" varre as conversas de um mapa. **Áudio = depois** (precisa serviço de transcrição/Whisper, custo); por ora só avisa "🎤 respondeu com áudio" e abre o mapa pra ouvir e digitar.
  - **FEITO v115.2593 (parte PF, manual)**: botão 📥 na linha de cada fornecedor na etapa 2 (Enviar) do Mapa → `pfRespFornAbrir(fid)` (janela padrão `pfRfJan`): lista os itens que ESSE fornecedor cotou (`pfRfItensDoForn` = o mesmo filtro do `pfMapaEnvTexto`), textarea + 📋 Colar print / ⬆ Carregar arquivo (PDF/imagem, Ctrl+V cola imagem) → `pfRespFornLer` manda pro `_anthropicReadDoc` (arquivo) / `_anthropicAsk` (texto) com o prompt `pfRfPromptBase` (devolve JSON [{item,codigoForn,marca,preco,prazo,naoTem}]) → `pfRfParse`/`pfRfCasar` casa pelo ref exato ou `pfBuscaAN` (sem acento/traço/espaço) → prévia editável `pfRfPrevRender` (MARCA que ele ofereceu + preço/prazo editáveis, caixa "não tem") → `pfRespFornLancar` grava em `mapaPrecos[ref||marca||fid]` {entries:[{marca,preco,prazo}], origemAuto:true} (ou `declinou:true` pro "não tem"), `mapaSalvarEstado`, pula pro passo 3. `origemAuto` já existia (selo "📥 Recebido automático" no passo 3). **FALTA**: a extensão chamar `pfRespFornAbrir`/uma versão que recebe texto+anexos da conversa do fornecedor (hoje é colar à mão); "📥 Ler respostas dos fornecedores" que varre as conversas de um mapa; áudio.
- **4) CRM estruturado** (não copiar texto): cada ação pelo painel vira evento `pfCrmEventos` (whats) COM dados (códigos, valor, cotação nº), ligado ao cliente/cotação; botão "📝 Resumir com IA" (resumo + próxima ação); dado novo do cliente (endereço/CNPJ/contato) a IA SUGERE atualizar o cadastro (confirma, nunca grava sozinho).
- **5) Atalhos** (endereço, dados bancários, PIX…): botão "⚡ Atalhos" no painel lista os atalhos de texto do PF (Central de Atalhos) → escreve na caixa do WhatsApp (humano envia). Rapidinho.
- Tudo desenhado no 🧪 simulador antes de ligar no WhatsApp real. Ordem sugerida: resposta do fornecedor (mais economiza tempo) → saudação → cotação interna → CRM → atalhos.
- v115.2597 BUG ("quando eu abro uma imagem no whats tá ficando isso lá na imagem"): extensão **1.9** — foto/vídeo/janela do WhatsApp por cima da conversa = `html.pfwa-coberto`
  (`conversaCoberta`: `elementsFromPoint` em 3 pontos do `#main`, ignorando os elementos da extensão; checa a cada 400 ms) → CSS esconde `#pfwa-bots`/`#pfwa-aviso`/`#pfwa-of`/`#pfwa-ja`.
  Junto ("gosto de saber o estado… exibir a cidade também"): etiqueta "📍 Cidade · UF" do cadastro no painel do cliente (`pfExtCardCliente`).
  E 🚚 transportadora ("no JBoss fica meio escondida"): linha no painel = aba Entrega do cadastro (`pfEntDe(cad).transportadora`) > `cad.transportadoras[0]` > a mais usada nos últimos 8 pedidos.
  Combinado também (ainda NÃO feito): **🏢 faturar pela filial** no cadastro (Matriz SP / Filial / Cotar pelo melhor — a cotação calcula
  pelos dois com o ICMS de cada origem) — falta o Vitor dizer o ESTADO da filial e a mudança do ICMS de SP. "Gueri" (cliente que compra com NF abaixo do valor) NÃO vai ser feito.
- v115.2598 **BUG GRAVE no preço da cotação** (Vitor conferindo a 2045005 Spicer com kardex + NF 648 da filial SC; escolheu "A" = corrigir e manter 21%):
  a planilha do Dashboard traz o **"custo Medio Matriz"** do JBoss = custo MÉDIO, que JÁ vem SEM o ICMS da compra e COM o IPI (DANA: 776,20 + IPI 25,23 = 801,43 bruto
  → 708,28 médio, −12% ICMS). O `calcMargemLiq` tratava como bruto e tirava 18% de ICMS de novo (crédito em dobro, preço ~20% baixo). Agora `pfIcmsCreditoCusto()`
  (`PF_CUSTO_PLANILHA_SEM_ICMS=true`) = 0 em `vendasCalcVenda`, `vendasPctDaVenda`, `pfGeMargemPct` e `pfPortalFatores`; só o PIS/COFINS (Lucro Real 9,25%) sai do custo.
  **Custo 100, SP, 21% = R$ 175,36** (antes 140,58); 2045005 (701,45) = R$ 1.230,08 em SP, R$ 1.102,28 com ICMS 12%. A Calculadora de Margem (custo digitado bruto + ICMS
  da compra) e as contas com preço de fornecedor do Mapa (linhas ~30186/32921) NÃO mudaram. Portal: preços refeitos na próxima publicação (`pfPortalPublicar`, 6 h).
  Filial SC (CNPJ 00.609.213/0002-04, Joinville, empresa 5 no JBoss): recebe por transferência ~pelo custo e vende pra SP com ICMS 12% destacado, sem ST/IPI (NF 648 →
  Cardans Bauru, 2045005 a R$ 1.060). Triex = Lucro Real. SP tirou o anexo de autopeças da ST em 01/10/2026 (Portaria SRE 34/2026). **"Faturar por" (Matriz SP / Filial SC /
  Cotar pelo melhor) ainda NÃO feito** — revenda credita só 12% vindo de SC, consumo paga DIFAL; cotação deve mostrar os dois preços.
- v115.2599 ("altere também o cálculo de margem das ferramentas"): a Calculadora de Margem (`ferrMargem`) ganhou "O custo é" (`mgTipoCusto`/`mgTipoCustoSet`,
  localStorage `pf_mg_tipocusto`, padrão **medio**): 📦 Custo médio do estoque = sem crédito de ICMS da compra e sem somar IPI (igual à cotação, coluna ICMS "C: já saiu",
  UF do fornecedor apagada) · 📄 Preço da nota do fornecedor = conta de antes (credita ICMS pela UF do fornecedor + IPI/ST). Ler PDF/print de cotação de fornecedor muda pra
  "nota". 2045005 (701,45) SP 21%: médio R$ 1.230,08 · nota R$ 1.030,15.
- v115.2600 **flange de orelha: campo G + letras da Spicer** (print do site da Spicer, 170-2-35: "no spicer é chamado de G" → "quero sim"): campo novo
  `G` = "Encaixe da cruzeta (G)" em `flangesOrelha` (e coluna "Encaixe cruzeta" no `CC_BG_PRINC`). A Spicer usa letras DIFERENTES das do PF: Spicer A (Ø corpo) = A,
  **B (Ø furação) = C**, **E (altura) = B**, D = D, G = G — `CC_MED_SIN.flangesOrelha` com `so:'SPICER'` (regra com `so` só vale quando o print é do catálogo daquela marca:
  `ccMedidasDasEspecs(fam,specs,marca)`, chamado com `marcaCat` no ➕ Cadastrar item). E do PF = quantidade de furos → número > 24 que a IA pôs no E é apagado.
  G NÃO é o Ø do copo: 170-2-35 G 109,5 com SPL170 (copo 55, ponta 164). Flange 2060002 monta com a cruzeta 2060005 = LNG 801103 = Stahl HCZ-214 (copo 59,05 · ponta 167,8)
  — achado no `scripts/dados-spicer-aplicacao.json`. Peças já cadastradas NÃO foram mexidas (precisa colar o print de novo ou um catálogo Spicer de flanges).
- v115.2601 **📏 Medidas das peças — catálogo Spicer** (Vitor mandou o PDF "Dimensões das peças · Cruzetas e componentes de cardans", págs. 88–95, só imagem):
  transcrito à mão pelo `gera.py` (scratchpad) → `data/catalogos/spicer-medidas.json` {familias:{fam:[{codigo,grupo,serie,tipo,letras…,estrias,emaior,emenor,furos,tubo,graxeira}]}}
  + PDF. 247 peças (54 cruzetas, 6 flanges acopl., 25 flanges de orelha, 32 garfos, 36 luvas, 56 ponteiras, 1 pontuva, 37 terminais). **CORREÇÃO da 2600:** no desenho
  da Spicer o **D** das flanges de orelha/garfos/luvas/terminais é o Ø do FURO DO COPO da cruzeta (250-2-15 D 59,9 ↔ SPL250 copo 60; 170-2-35 D 54,9 ↔ SPL170 copo 55),
  E = vão entre orelhas (campo novo **V**), G = da face ao centro da cruzeta. Campos: flangesOrelha D "Ø do copo da cruzeta", V, G; garfos ganharam D/V; luvas e terminais
  D relabel + V; `CC_BG_PRINC` mostra "Ø copo cruzeta". Letra Spicer → campo PF em `CC_SPMED_MAPA` (cruzeta A/B, C→G trava a trava; flange acopl. R→A, G→B, B→E, furos→D,
  estrias→H; ponteira F→F, K→E, L→C, Ø maior→B, Ø menor→A; luva J→B, L→A; terminal G→B, R→A; pontuva K→A, L→B); cruzeta de castanha só especificação. Tudo também em
  especificações ("Medidas no catálogo Spicer (mm)", série, tipo, tubo, estrias). Importador `ccSpMedAbrir`/`ccSpMedPlano`/`ccSpMedAplicar` (faixa `ccSpMedBotaoHtml` no
  menu dos Componentes Cardan, só admin, some depois de gravar `importacoes.spicer_medidas`; central 📥 Subir catálogo → Cardan → 📏 Medidas Spicer): acha pelo código
  (aceita S no fim, Spicer primeiro, `ccSpMedAchar`); medida diferente no item Spicer é trocada pela do catálogo e a antiga fica em `medAntesSpicer`; sem cadastro Spicer =
  peça nova (`spmed_<cod>`) no card que já cita o código (`ccChaveSpicerExistente`). Obs.: o catálogo marca as ponteiras 2-53-501/3-53-1361… e 2-53-1131/3-53-23xx como [PD]
  deslizante (a regra do PF diz -53- = fixa) — peça nova entra "PONTEIRA DESLIZANTE" como o catálogo. 2060002/2060005 NÃO estão nessas páginas.
  Junto: a janela 🧩 PartsFlow no WhatsApp avisa "⚠ Está desatualizada: você tem a X e a mais nova é a Y" (`PF_EXT_VER_NOVA`='1.9', `pfExtVerMenor`) —
  **subiu a version do manifest da extensão → subir o PF_EXT_VER_NOVA também.**
- v115.2602 ("mostra pra mim a versão que estou aqui" — janela dizia "não está instalada"): sem extensão detectada a janela mostra "Versão mais nova: 1.9" +
  "recarregue esta aba do PF (F5)" (o `data-pf-ext` só aparece depois que o ponte.js roda, ao carregar a página) + conferir chrome://extensions.
- v115.2603 **🧩 Menu do PF em volta do WhatsApp** (extensão **2.0**; 1º item do combinado abaixo, versão A aprovada `docs/referencias/whatsapp-menu/`, capturas `feito-A-*.png`): barra `#pfwa-menu` em cima (PF + Tudo + 🤝 Clientes N / 🏭 Fornecedores N / etiquetas do WhatsApp (top 5, com contagem) / 📄 Cotação aberta N / ⏳ Sem resposta N — clicar FILTRA a lista; "Menu do PF" liga/desliga + cor azul|discreta à direita, fixas com `position:sticky`), coluna `#pfwa-rail` à esquerda (📄 Cotações / 🛒 Mesa / 🏠 Início / 🧩 Extensão → `data-acao="irTela"` → `pfExtIrTela`), e etiquetas embaixo de cada conversa (`.pfwa-rowb`: 🤝 cliente · 📄 cot. N / 🏭 fornecedor · mapa N / ⏳ sem resposta — a etiqueta do WhatsApp NÃO é duplicada, ele já mostra). `linhasLista()` lê `#pane-side [role=listitem]` (nome `span[title]`, etiqueta aria-label "Etiqueta X", não-lida = aria-label "não lida/unread"); `carregarSituacoes()` (debounce 500 ms, assinatura = nomes) manda a lista pro PF (ação **`situacoes`** → `pfExtSituacaoDe`/`pfExtAcharK` = matcher LEVE sem gravar telefone nem montar card: cliente/fornecedor + cotação aberta (≤30 dias) / mapa esperando) e guarda em `sitCache`; `badgesRender`/`aplicarFiltro`/`pintarMenu` rodam no tick de 1,5 s. Liga `html.pfwa-menu #app{padding-top:46px;padding-left:52px}`; desligado = só um chip "🧩 Menu do PF ▸" pra religar. Prefs por navegador (`chrome.storage.local` menuLig/menuCor/menuFiltro). Testado no 🧪 simulador (Playwright: barra, filtro, cor, liga/desliga, etiquetas — 0 erro). **Pendente de validar no WhatsApp REAL**: a coluna de ícones fica em `left:0` (pode cobrir/concorrer com a navbar nativa do WhatsApp — se atrapalhar, o Vitor desliga ou a gente esconde a navbar). Atalho `irTela` novo → acrescentar em `pfExtIrTela`.
- v115.2606 BUG ponteira ("se não tem rosca, são deslizantes" — 2-53-501/3-53-1361/3-53-1371/53-1443 apareciam FIXA): a regra da v115.2139 "-53- = fixa" estava ERRADA
  (o catálogo Spicer de medidas marca várias -53- como [PD]). Agora: marcado à mão > **catálogo Spicer** (`PF_CC_PONT_SPICER`, 56 códigos tirados do spicer-medidas.json,
  `ccPontSpicerCat`, aceita S no fim; qualquer código do grupo) > descrição > rosca G = fixa > -40- = deslizante > dedução Stahl. `PF_SPICER_TIPO_MEIO['53']` sem `pont`.
  Descrição que o próprio sistema escreveu ("PONTEIRA FIXA/DESLIZANTE" com `descSemTipo`, `ccPontDescAuto`) NÃO conta como fonte; grupo que ficou sem tipo volta à
  descrição antiga; `ccPontDescAplicar` reescreve o resto (com tsMod). Junto: `PF_EXT_VER_NOVA` estava '1.9' com o manifest na 2.2 → '2.2' (mudou o manifest = mudar aqui).
- v115.2607 **🤖 Avisos do cliente + Assistente no painel do WhatsApp** (extensão **2.3**; item da revisão do Watidy): `pfExtAvisosCli(c)` roda o MESMO `vendasAvisosCliente`
  da cotação (com `window._venda` vazio na hora — concorrência fica fora) e manda em texto (`pfExtTxt`) → `R.avisos` [{ic,t,cor}] + `R.nRegras`. Extensão: bloco "⚠ N avisos
  deste cliente" no topo da aba Cliente (`avisosHtml`), faixa curta clicável na aba Cotação, botão 🤖 na coluna/barra (`b-assist`) e "Ver as regras do Assistente" →
  acao `assistente` → `pfExtAssistente(k)` (abre `pfVendasRegrasIAAbrirPainel` em "De um cliente" com esse cliente). Simulador com avisos de exemplo. Captura
  `docs/referencias/whatsapp-menu/feito-avisos.png`. `PF_EXT_VER_NOVA`='2.3'. Zip: pasta interna `partsflow-whatsapp/` (script `zipext.sh` no scratchpad).
- v115.2608 **❓ Ajuda "Como funciona" na extensão** (extensão **2.4**; item da revisão do Watidy): ❓ no cabeçalho do painel troca o corpo pela explicação de cada
  função em linguagem simples (`AJUDA` no whatsapp.js, grupos: começo, barra de cima, botões, abas, avisos automáticos, rodapé; `htmlAjuda`, estado `ajuda`, trocar de aba
  fecha). **Função nova na extensão → linha no `AJUDA`.** Captura `docs/referencias/whatsapp-menu/feito-ajuda.png`. `PF_EXT_VER_NOVA`='2.4'.
- v115.2609 **💰 Crédito do cliente** (prévia `docs/referencias/credito-cliente/` aprovada; capturas `feito-janela.png`/`feito-print.png`): log só-acrescenta **`pfCreditoEventos`**
  (sync + logKeys) {id,k,razao,tipo lanc|uso|desf,valor,motivo,cot,total,ref,por,porEmail,ts}; saldo = lançamentos − usos (desfeito não conta; `pfCredDe`/`pfCredSaldo`), nunca vence.
  Janela `pfCredAbrir(k,nome)` (pfNcJanela `pfCredJan`, z 100060): saldo, ➖ Usar (quanto, cotação, total antes — com a cotação do cliente aberta já vem o nº/total e "dá pra abater
  até R$ X" = soma de (preço − mínimo da liberação `pfLibChecar.pMin`) × qtd, `pfCredCotInfo`; passar disso pergunta), ➕ Lançar (valor + motivo), extrato com desfazer, uso em
  cotação que não virou pedido em 7 dias (`PF_CRED_VOLTA_DIAS`) pergunta "o crédito volta?". Depois de usar: texto pronto (`pfCredTexto`: Crédito / Desconto neste pedido /
  Resta de crédito / linha em branco / Total do pedido) com 📋 Copiar, 🖼 Copiar como imagem (`pfCredCanvas`, igual à prévia) e 💬 Abrir no WhatsApp. Cada lançamento/uso vira
  nota no CRM. Onde: aviso 💰 no topo da caixa de avisos da cotação (`pfCredAvisoCot`), card na ficha do CRM (`pfCredFichaHtml`, antes da Próxima ação), botão "💰 Crédito R$ X"
  no painel do WhatsApp (acao `credito`). O preço da cotação NÃO muda sozinho. PF_FUNCOES 'Crédito do cliente'.
- v115.2610 **🗂️ Quadro de vendas (Kanban automático)** (revisão do Watidy, item 1; extensão **2.5**; captura `docs/referencias/quadro-vendas/feito.png`): `pfKbAbrir` (tela `#pfKanban`
  z 10040, Esc) — card em Vendas (`_quadro` no PF_VENDAS_CARDS) e ícone 🗂️ na coluna da extensão (irTela `kanban`). `pfKbDados` (cotações dos últimos `PF_KB_DIAS`=45 via
  pcMontarDados + pfCrmEventos): 💬 Novo contato = conversa (whats/ligação/e-mail/nota/oferta) nos últimos 7 dias sem cotação no período (inclusive cliente que só conversou),
  ✏️ Cotando, 📤 Proposta enviada = `q.pdfEm` (gravado pelo `vendasPdfRapido` em baixar/whats/email; o salvar da cotação guarda e não pula por "sem mudança"), 🤝 Negociando =
  mexida 1h+ depois do envio ou conversa depois, ✅ Fechou = `_pcFech`, ❌ Perdeu = sem pedido há > `PF_KB_PERDEU_DIAS`=15. Arrastar/menu "Mover pra" só corrige: `pfKanban_v1`
  {por:{'q:<nº>'|'c:<k>':{col,por,ts}},ts} (3 listas da sync); voltar pra coluna automática apaga a correção; cartão movido mostra "✋ movido por… (o PF dizia X)". Clique no
  cartão: abrir cotação / 💬 conversa no WhatsApp (`pfKbWhats` → telefone do cadastro) / ficha. Vendedor vê só os dele, gestor escolhe. PF_FUNCOES 'Quadro de vendas'.
- v115.2611 **📣 Disparo pelo WhatsApp** (revisão do Watidy, item 2; extensão **2.6**; captura `docs/referencias/disparo/feito.png`): card em Vendas (`_disparo`) → `pfDispAbrir(fonte)`
  (pfNcJanela `pfDispJan`). Lista montada pelo PF (`pfDispMontar`, estado `window._pfDisp`): 📣 o que chegou (`pfChegouCalc` 3/7/15 dias, mensagem de cada cliente = `pfChegouMsg`),
  🏷️ quem comprou uma marca em 12 meses, 🟡 grupo (`PF_GRUPOS`) ou tipo de cliente, 😴 sumidos (60/90/180/365 dias sem comprar, até 2 anos), 📇 etiqueta do WhatsApp
  (`pfContatosWhats_v1`). Mensagem com {nome} (1º nome do contato), ASSUNTO obrigatório = chave da oferta (`pfDispH`), POR HORA (padrão 30) → `pfExtEnviarLote(itens,titulo,cb,{pausaSeg})`
  (novo 4º parâmetro; ponte passa `pausaSeg`; fundo.js `L.pausa`, espera > 25 s por alarme `pfProx`). Cada envio que sai = oferta no CRM (`pfOfSalvar`, alvo tp 'disp', canal 'disparo';
  contato sem cliente → localStorage `pf_disp_tel`) → na próxima lista quem já recebeu o mesmo assunto vem desmarcado ("já recebeu em dd/mm"). ⏹ Parar. Só texto (foto ainda não).
  Gestor pode tirar "só minha carteira". AJUDA da extensão ganhou a linha. PF_FUNCOES 'Disparo pelo WhatsApp'.
  Junto, BUG ("pq não encontrei essa pelo número do diâmetro da cruzeta?" — 2045002 Sorocard SF-49 "CRUZETA Ø 52,0 MM"): nas tabelas Stahl/Sorocard o Ø do copo veio em `cruzetaDiametro`
  ou escrito no `cruzetaNumero`; o filtro D só olhava o D. `ccMedRec(fam,rec,k)` (flanges de orelha, garfos, luvas, terminais — `CC_COPO_FAMS`): D vazio usa esses dois — no filtro
  da família, no `ccBgPrincValor`, `ccBgValor` e `ccBgCruzMedHtml`.
- v115.2612 BUGs do painel do WhatsApp ("Mas esse cliente eu tenho no PF né?… pelo nome, não pelo código" — "Tiago - maximus cardans (12662)": 12662 é o código do JBoss,
  no PF são 3 cadastros MAXIMUS CARDANS MECANICA DE AUTO LTDA 000017/000018/000183 em Itupeva): a busca pelo NOME só separava por " - " comum — traço longo (– —), emoji etc.
  não casavam e caía no "código não está no PF". `pfExtNomeMatcher(nome)` (usado no `pfExtQuem` e no `pfExtAcharK` das etiquetas): separa por - – — | / : · • e espaço duplo,
  tira emoji, casa pedaço inteiro, pedaço sem espaços (8+) ou 2+ palavras seguidas (sem LTDA/COMERCIO/DE…). Vários cadastros com o mesmo nome = fica o com mais pedidos/cotações/
  CNPJ (`pelo` "nome (3 cadastros com esse nome)"). E a QUANTIDADE do 📄 Cotar no PF: "Cruzeta 5-438x" virava 438 unidades — `pfExtLerPedido` só aceita número solto
  (começo da linha ou depois de espaço, não colado em código) como "2x / 3 un / qtd 3".
- v115.2613 **👤+ Salvar contato rápido** (extensão **2.7**; Vitor: "do lado do contato… um botão de salvar o contato do cliente mais rápido, igual tem no Watidy" + "já salva no
  contato do cliente do PF também depois que eu colocar o nome do cliente, ou código"; captura `docs/referencias/whatsapp-menu/feito-salvar-contato.png`): bolinha verde `#pfwa-svb`
  logo depois do nome no cabeçalho da conversa (fixa pelo retângulo do nome, `svPos`; azul quando o contato já é do PF; some em grupo e com foto por cima) → quadrinho `#pfwa-sv`
  (`svAbrir`): NOME DA PESSOA / EMPRESA (sugere clientes do PF, acao `clientesSugerir` → `pfExtClientesSugerir`: palavras ou só letras+números; número = código do cliente) /
  CÓDIGO NO JBOSS (digitar o código também procura) → "Vai ficar: Fulano - Empresa (código)" (`svMontar`, já vem do nome atual do WhatsApp). 💾 Salvar no PF → acao `salvarContato`
  → `pfExtSalvarContato`: grava em `pfContatosWhats_v1` (mesmo número = atualiza; `codJboss`, `de:'salvar'`) e põe o contato (pessoa + telefone, cargo WhatsApp) no cadastro do
  cliente (`pfExtImpLigarCadastro`) — cliente = o escolhido na lista, senão o que tem o código digitado, senão a empresa que bate com 1 cliente só. Número sem nome salvo no celular →
  "📱 + salvar no celular" (`svWa`: clica no "Adicionar aos contatos" do próprio WhatsApp e escreve o nome; falhou = nome copiado). AJUDA ganhou a linha. `PF_EXT_VER_NOVA`='2.7'.
  ATENÇÃO (09/11): o cadastro de clientes do PF (`user_sync` cad_clientes_v1) tem só 20 clientes reais + 150 da demo; 823 ids em `cad_clientes_deletados` (222 dos 242 da cópia
  antiga de 02/09 em `user_cadastros`, inclusive os 3 MAXIMUS 000017/000018/000183). Perguntei ao Vitor se foi de propósito (A só o Maximus / B os 222 / C nada) — sem resposta ainda.
- v115.2614 **clientes do backup + 🙈 só eu vejo + Código JBoss** (Vitor: "tem um backup dos clientes q tinha antes… quero que apareça só pra mim" + "abrir um campo no
  cadastro de cliente e colocar esse código… como código JBoss"): 171 clientes reais voltaram (backup `backup_clientes_20260923` de 03/07 + `user_cadastros` de 02/09, sem
  repetidos nem os 20 ativos) com id NOVO `r2613_<antigo>` (a lista `cad_clientes_deletados` é união e esconderia o id antigo), `restauradoDe`, `soDono:true`. Cópia de antes
  em `backup_clientes_20261109`. **`PF_SO_DONO_KEYS`** {cad_clientes_v1}: item `soDono` só aparece pro vitoregee@gmail.com (`pfSoDonoEu`) — filtro na leitura (`pfSoDonoFiltrar`
  no getItem e no pfRawGetItem, depois do filtro da demonstração); gravação da TELA de outra pessoa devolve os soDono do navegador (`pfSoDonoGravar`); a sync passa direto.
  Campo **Código JBoss** (`codJboss`, `clieCodJboss`) no cadastro do cliente; o número entre parênteses do nome no WhatsApp bate com ele ou com o código do PF (`pfExtCodBate`, no
  pfExtQuem/pfExtAcharK/codFalta/pfExtClientesSugerir); 👤+ Salvar contato grava o Código JBoss no cliente se estiver vazio. Maximus = 1 cadastro, código 000183, Código JBoss 12662.
- v115.2615 (extensão **2.8**; prints do WhatsApp: "ainda está aparecendo isso por cima da imagem" + "salvar contato e cargo pra já ficar no cadastro do cliente" + "não tá
  abrindo a cotação já com os itens no PF"): 1) `telaPorCima()` no `conversaCoberta`: dialog/aria-modal/media-viewer grande ou img/video/canvas grande fora do #main e da lista =
  coberto (o visualizador de documento tem partes com pointer-events:none e o elementsFromPoint não via); coberto agora esconde também o menu/coluna do PF. 2) 👤+ Salvar contato
  ganhou CARGO (`sv-cargo`, datalist) → `pfExtImpLigarCadastro` grava o cargo (contato do mesmo número = troca nome/cargo); empresa fora do PF → "➕ Criar cliente no PF" (`criar`:
  cadastro mínimo razão + Código JBoss + contato, `criadoDe:'whatsapp'`) e "abrir o cadastro ›" (irTela `cadcliK`). 3) "📄 Abrir a cotação no PF" mandava só os códigos ACHADOS
  no estoque (sem achado = cotação vazia) — agora vão todos. BUG junto: o campo Código JBoss da 2614 foi no formulário de cliente ANTIGO (35411, sobrescrito) — agora está no que vale
  (`cadFormCliente` da linha ~37666, depois do Estado); `cadcli` da extensão usa `codJboss` (não `codigo`).
- v115.2616 BUG (extensão **2.9**; print do 👤+ Salvar contato: "esse cliente estava no cadastro antes, não estava?" — "P - Adailton - Cardan Brasil (1427) Cardan" =
  COMERCIO DE CARDAN BRASIL LTDA 000070, um dos 171 do backup): a empresa vinha "Adailton - Cardan Brasil Cardan" (tudo depois do 1º traço) e a busca exigia TODAS as palavras →
  "não está no PF". Agora `svNomeBase`/`svEmpBase` (`svPartes`): pessoa = 1º pedaço com 3+ letras, empresa = ÚLTIMO pedaço; `pfExtClientesSugerir` também acha pelo `pfExtNomeMatcher`;
  `pfExtSalvarContato` sem cliente tenta `pfExtAcharK` com o nome inteiro do WhatsApp/empresa (e grava o Código JBoss no cliente achado). "🔗 ligado a" vazio não aparece; o quadrinho
  rola e não passa da tela (o "➕ Criar cliente" ficava cortado). Sem número na conversa (só @lid) o contato NÃO entra no cadastro (precisa do telefone) — só o Código JBoss.
- v115.2617 **🌱 CNPJ no Salvar contato = pré-cadastro (prospect)** (extensão **3.0**; Vitor: "coloca um campo pra CNPJ, que se eu preencher e o cliente ainda não tiver cadastro,
  ele já entra no cadastro de prospect ou pré-cadastro"; captura `docs/referencias/whatsapp-menu/feito-salvar-cnpj.png`): campo CNPJ (`sv-cnpj`, formata ao digitar) → acao
  `salvarContato` vai pro `pfExtSalvarContatoCnpj` (async — o listener `pfExt req` agora espera Promise): CNPJ de um cliente que já existe = liga nele (`cnpjJa`); CNPJ novo =
  busca na BrasilAPI/cnpj.ws (`pfExtCnpjDados`: razão, fantasia, cidade, UF, endereço, e-mail, telefone) e cria o cliente com **`prospect:true`** (+ Código JBoss, contato com cargo,
  `criadoDe:'whatsapp'`), sem dados da Receita usa a empresa digitada. Selo "🌱 PROSPECT" na lista de clientes e caixinha "🌱 Pré-cadastro (prospect)" no cadastro (desmarcar e
  salvar = cliente completo; `cadSalvarClienteV2` grava `prospect`).
- v115.2620 BUG (extensão **3.1**; print: painel "Abra o PartsFlow numa aba deste Chrome" COM a aba do PF aberta): a aba guardada (`pfTab`) tinha a ponte MORTA (extensão
  atualizada depois que o PF abriu) e o `fundo.js` devolvia `semPF` sem procurar de novo. Agora `acharPF` confere com `pingPF`; aba do PF (título PartsFlow / url dashV) que não
  responde ganha o `ponte.js` de novo por `chrome.scripting` (permissão nova "scripting") e, se nem assim, o painel diz "Dê F5 na aba do PartsFlow" (erro `pfF5`).
- v115.2621 (extensão **3.2**; "vamos colocar algum aviso de conectado" + "tenho ctza q eu tinha esse cliente" — "Alessandro - Trackpeças (1750) PR" = TRACKPECAS COM DE PECAS
  PARA TRATORES 000074, do backup): pílula no cabeçalho do painel ao lado da versão (`.pfwa-con`: verde ● Conectado / laranja Dê F5 no PF ou nesta aba / vermelho PF fechado; clique
  = confere) + bolinha no "PF" da barra de cima (`html[data-pfwa-con]`); `conChecar` a cada 10 s e ao voltar pra aba → `{t:'pfStatus'}` no fundo.js (acharPF). `pfExtNomeMatcher`
  tira a sigla de UF solta do fim/meio dos pedaços ("TRACKPECAS PR" → "TRACKPECAS"). Captura `docs/referencias/whatsapp-menu/feito-conectado.png`.
- v115.2622 ("mas como eu vejo os dados reais" — lista de clientes do Vitor com os 150 fictícios DEMO… misturados): filtro 🏢 Reais | 🎭 Fictícios | Todos no topo da
  lista de clientes (`cadRenderClientes`, `window._clieOrig`, padrão Reais; só aparece quando tem os dois). Junto (dados, sem código): Código JBoss de 148 clientes preenchido pelo
  CNPJ da planilha "Listagem de Entidades" do JBoss (151 clientes, cópia antes em `backup_clientes_20261110`) + 3 cadastrados (000199 MAXI 748, 000200 OPCAO 2656, 000201 LIGIA
  8470, soDono); o 1427 que estava na CARDANS ITAIPU (fictícia da demo) saiu.
- v115.2623 BUGs do painel do WhatsApp ("NÃO ACHOU O CLIENTE E NÃO RECONHECEU A QUANTIDADE" — "Alessandro - Trackpeças (1750) PR", mensagens "02-148933A1"/"04-87457092"):
  1) o `pfExtQuem` tinha cópia própria dos pedaços do nome sem tirar a UF → agora usa `pfExtNomeMatcher(nome).pedacos`. 2) `pfExtLerPedido`: quantidade grudada com traço
  na frente do código ("04-87457092" = 4 × 87457092) quando começa com 0 e o resto tem 5+ letras/números, ou o resto tem 7+; código de cardan (5-12018X, 2-70-59, 6.5-40-191) fica inteiro.
- v115.2638 **peças de Componentes Cardan no 📄 Cotar do WhatsApp** (Vitor: "não entendeu o código das peças. São peças de componentes cardan, o sistema precisa reconhecer" —
  "LUVA03541X2"/"CRUZETA512278X" davam "não localizei"): 1) `pfExtLerPedido` tira a PALAVRA DO TIPO colada no código (LUVA/CRUZETA/PONTEIRA/PONTUVA/FLANGE/GARFO/TERMINAL/CARDAN +
  código com 4+ dígitos → fica só o código). 2) `pfExtCotar`: não achou no estoque → `pfItemCardCcAcha(cod)` (código/conversão/equivalente/similar nos Componentes Cardan, só
  letras+números) — se o código do catálogo tiver estoque, usa o preço; senão reconhece a peça (`o.cardan`, descrição do catálogo) e responde "— vou verificar o prazo" (antes "não
  localizei"). `pfItemCardCcAcha` agora devolve também `desc`. Palavra nova de tipo → acrescentar no regex do `pfExtLerPedido`.
- v115.2639 + extensão **4.4** (Vitor: "o CNPJ virou item da cotação — inclusive bugado" + "cliente sem cadastro mas tem CNPJ, não deveria perguntar pra cadastrar?"): 1) `pfExtLerPedido`
  ignora CNPJ (`00.000.000/0000-00`) e CPF mascarado — não viram item. 2) Extensão: quando o contato NÃO está no PF e o cliente mandou um CNPJ na conversa (`cnpjNaConversa`), a aba Cliente
  mostra "➕ Cadastrar no PF" (`data-acao="svCnpj"`) que abre o 👤 Salvar contato com o CNPJ já preenchido → `pfExtSalvarContatoCnpj` (pré-cadastro 🌱 com dados da Receita). Testado no
  simulador (contato "cnpj" novo) + leitura do PF. `PF_EXT_VER_NOVA`='4.4', zip refeito. Captura `docs/referencias/whatsapp-menu/feito-cadastrar-cnpj.png`.
- v115.2640 + extensão **4.5** BUG (Vitor: "quando abro imagem ainda estão os ícones da extensão" — PDF/DANFE "Exibido por Adobe Acrobat" com o menu/coluna/rail do PF por cima):
  o leitor de PDF/documento do WhatsApp é um `<embed>/<iframe>/<object>`, que o `telaPorCima()` não olhava (só img/vídeo/canvas). Agora inclui embed/iframe/object (grandes, fora
  de `#main`/`#pane-side`) → `html.pfwa-coberto` esconde tudo (`#pfwa-menu`/`#pfwa-rail`/`#pfwa-bots`/`#pfwa-svb`…). Testado no simulador (leitor por cima = esconde; fechar = volta).
  `PF_EXT_VER_NOVA`='4.5', zip refeito.
- v115.2624 ("esses não são os dados reais… via de regra eu sempre vejo os dados reais e os outros os fictícios; coloca um botão pra eu ver o modo fictício se eu quiser"):
  pro dono as listas "só demo" (`PF_MODO_DEMO_TODAS`=so: cotações, pedidos, títulos, clientes, CRM, avisos) escondem `demo:true` na leitura (`pfDonoSemDemo`/`pfDonoSemDemoFiltrar`,
  no getItem e pfRawGetItem); gravação da tela dele devolve os demo:true do navegador (`pfDonoSemDemoGravar`, setItem e pfRawSetItem); o push lê cru; as ferramentas da demo
  (pfDemoGerar/Apagar/Contagem/GerarListas/ApagarListas/pfModoDemoSet) enxergam tudo (`window._pfDemoTool`, embrulhadas no DOMContentLoaded). Ver os fictícios = "👁 ver fictício" na pílula
  da demonstração (= Ver como os outros). Extensão **3.3** ("isso aqui no meio da tela não está legal… e coloca um jeito de desligar"): o aviso largo "O PF achou um pedido de cotação"
  saiu — virou bolinha laranja com o nº de códigos no botão 📄 da coluna/barra do PF (`marcaCot`, `.pfwa-temcot`); desligar = 🔔 do cabeçalho ou botão direito na bolinha.
  Captura `docs/referencias/whatsapp-menu/feito-bolinha-cot.png`.
- v115.2625 **⚙️ Configurações da extensão** (extensão **3.4**; "coloca botão de eu ligar ou desligar essas configurações. igual no Watidy"): engrenagem no cabeçalho do
  painel (o 🔔 saiu de lá) → `htmlConfig`/`cfgTog`, liga/desliga por navegador: Menu do PF (`menuLig`), Etiquetas nas conversas, Botões do PF, Aviso de cotação (`avisoLigado`),
  Salvar contato, Guardar ofertas, "Você já ofereceu", Anotar "vou verificar" (`CFG` em `chrome.storage.local.cfg`, `CFG_LISTA`). **Função nova na extensão → linha no CFG_LISTA** se
  der pra desligar. Captura `docs/referencias/whatsapp-menu/feito-config.png`.
- v115.2626 (extensão **3.5**; "esse PF aí, desbloqueia pra eu poder colocar ele pra cima ou pra baixo"): a coluna/barra de botões do PF e o "PF" minimizado se arrastam
  na vertical (`botsArrastoLigar`, pointerdown/move/up; 5 px = arrasto e engole o clique), presos dentro da conversa; altura guardada por visual em `chrome.storage.local.botsDy` {A,D}.
- v115.2627 **🤖 IA no WhatsApp** (extensão **3.6**; revisão do Watidy, item IA — "do 1 ao 3, o 4 deixa pra depois"; o 4 = melhorar o texto antes de mandar, guardado):
  1) 📥 resposta do fornecedor → mapa: botão "📥 Lançar a resposta dele no mapa N" no cartão do fornecedor (`pfExtCardForn` → `R.botoes`, arg mapaId|fid); a extensão junta
  as mensagens dele depois da sua última (`respFornColher`: texto + até 4 fotos blob→dataURL) → `pfExtRespForn` abre o mapa no passo 2 (`mapaAbrirDaListaSeguro`), `pfRespFornAbrir(fid)`,
  põe texto/fotos e já roda o `pfRespFornLer` — o Lançar continua manual. 2) 📝 Resumir a conversa (aba Cliente, `resumoHtml`): `pfExtResumir` (IA → {resumo,proxima,dias}) → você edita
  e "✔ Gravar na ficha" (registrar + lembrete). 3) 🧠 Entender com IA (aba Cotação): `pfExtCotarIA` (IA lista {codigo,descricao,qtd,onde}; sem código procura em `aplicBuscar(onde)`
  filtrando pela descrição, senão `pfOfertaBuscarProdutos`) → `pfExtCotar({itensDiretos})` (o pfExtCotar aceita a lista pronta), `cot.ia`. ponte.js espera 90 s pra resumir/cotarIA.
  Capturas `docs/referencias/whatsapp-menu/feito-resumo-ia.png` / `feito-cotar-ia.png`. Foto da resposta no WhatsApp real: lida por blob (não testado no real); PDF do fornecedor ainda não.
- v115.2628 **⚡ Respostas rápidas + 🔤 variáveis no WhatsApp** (extensão **3.7**; revisão do Watidy, itens 1+2 — "vamos no que vc recomendou e sempre adaptando as funções ao pf";
  capturas `docs/referencias/whatsapp-menu/feito-respostas*.png` / `feito-variaveis.png`): NÃO é lista nova — as respostas são os **Atalhos de Texto** do PF (`pfAtalhosFerramentas`,
  versão `whats||conteudo`, ordenados pelo uso `pf_rr_uso` neste navegador) + as prontas do cliente (`pfCrmProntas`, com a saudação da hora). Extensão: ⚡ da coluna ou "/" no começo da
  caixa (`rrAbrir`, lista `#pfwa-rr`, ↑ ↓ Enter/Tab, Esc; nome que bate vem primeiro; "/xxx" é trocado pelo texto) → acao `respostas` → `pfRrLista`. Variáveis `PF_RR_VARS` + `pfRrVarsDe(c,
  nomeContato)` / `pfRrAplicar(txt,V)` (vazia some sem deixar "Olá , "; `falta` = selo "⚠ sem cnpj"; marcadores antigos {{RAZAO_CLIENTE}}… via `PF_RR_ANTIGOS`). "🔤 Variáveis" mostra o valor
  de cada uma na conversa; "➕ Salvar o que escrevi como resposta" → `pfRrSalvar` (atalho novo `de:'whatsapp'`; nome/empresa/saudação/nº da cotação viram variável). Atalho com formulário
  (frete) = "📝 abre no PF" (acao `rrForm`). 📣 Disparo usa as mesmas variáveis (`pfDispTexto`); editor do atalho lista as variáveis. Config `barra` (CFG_LISTA) desliga o "/".
  Decisões pendentes mostradas em `docs/referencias/whatsapp-decisoes/previa.png`: aviso de cotação (hoje / A grifar / B selo / C faixa) e cotação interna (A sozinho / B 1 clique).
- v115.2629 **📄 selo no balão + criar cotação com 1 clique** (extensão **3.8**; decisões da prévia `docs/referencias/whatsapp-decisoes/`: aviso = "gosto de como está e da B", cotação = "prefiro eu decidir, mas mais discreto";
  capturas `feito-selo*.png`): a bolinha do botão 📄 continua e o ÚLTIMO balão de cada sequência de mensagens do cliente com códigos (`selosVigiar`: blocos até a próxima mensagem sua, regra `spContaCods` = 2+ códigos ou 1 + cota/preço/tem)
  ganha o selinho laranja "📄 N" (`.pfwa-selo`, dentro do `[data-pre-plain-text]`). Clique = janelinha `#pfwa-sp` (acao `cotar` só com as mensagens do bloco: código × qtd e saldo) + "Criar cotação no PF" (acao `abrirCot`) e "ver no painel ›".
  Nada é criado sem o clique; criada = selo verde ✓ cot. (`sessionStorage pfwa_sp_feitos`, hash conversa+texto). Desliga em ⚙️ (`selo` no CFG_LISTA) ou com o aviso de cotação. Falta validar a posição do selo no WhatsApp real.
  v115.2642 + extensão **4.6** ("o balãozinho tampar o horário atrapalha"): o `.pfwa-selo` saiu do canto inferior DIREITO (onde fica a hora da mensagem) pro canto inferior ESQUERDO (`left:-6px;right:auto`). `PF_EXT_VER_NOVA`='4.6', zip refeito.
- v115.2630 **👋 Saudação automática** (extensão **3.9**; Vitor: "se eu não responder em 3 min pode mandar alguma msg. mas quero configurável"; capturas `docs/referencias/whatsapp-menu/feito-saudacao-*.png`):
  ⚙️ Configurações → 👋 Saudação automática (`htmlAuto`, `config='auto'`), VEM DESLIGADA. Config por navegador `chrome.storage.local.auto` (`AUTO_PADRAO`: min 3, 08:00–18:00, segunda a sexta, só clientes do PF,
  não repetir por 4 h, máx 15/h, `abrir` desligado, 4 frases com {saudacao}/{nome}). `autoTick` (15 s, fora do horário/lote de disparo não roda): conversa ABERTA com a última mensagem do cliente
  há ≥ min (e < 3 h, caixa vazia) → frase sorteada (`autoTexto`; {nome} = contato do PF ou a pessoa de "Pessoa - Empresa", nome de empresa sozinho = sem nome) → envia e confere. Com `abrir` ligado e você parado
  1 min: abre até 3 conversas não lidas da lista com hora ≥ min (`autoCandidatas`), manda e volta pra conversa de antes. Etiqueta "👋 saudação enviada · responda" na lista (`autoPend`/`autoBadges`) até você
  mandar outra mensagem; acao `autoSaud` grava "👋 Saudação automática: …" no CRM do cliente. Hora da mensagem = `[HH:MM, DD/MM/AAAA]` do data-pre-plain-text (`msgQuando`). Falta validar no WhatsApp real.
- v115.2631 **🗓️ Meu status + mensagens naturais** (extensão **4.0**; Vitor: "a msg quero mais humanizada, como se eu tivesse mandado" + "deixa uma de ausência também, reunião, ausente, férias"; capturas
  `docs/referencias/whatsapp-menu/feito-msg-natural.png` / `feito-status-ferias.png` / `feito-ferias-enviada.png`): ⚙️ → 👋 Mensagens automáticas. Saudação de espera com estilo `estilo` ✨ natural (padrão:
  `autoNatural` = abertura variada `autoAbertura` (às vezes sem nome) + frase pelo que o cliente mandou `autoContexto` — códigos/foto/áudio/preço/prazo/pergunta, lido do bloco desde a sua última msg em
  `ultimaMsg` (foto/áudio sem texto contam; hora pelo data-pre-plain-text ou pela hora da folha) — sem repetir a última `autoUlt`, espera 1,5–4 s "lendo" + tempo de "digitando") ou ✍️ minhas frases.
  **Meu status** `AUTO.modo` normal/reuniao/ausente/ferias (`AUTO_MODOS`, `autoModoSet`: `ate` padrão +1 h / +2 h / +7 dias, `ausDesde`; férias com `subst`/`substTel`; `ausMin` 1 min; texto próprio
  `ausTxt[modo]` com {saudacao}{nome}{volta}{substituto}): manda UMA vez por conversa no período (`autoAusEnv` = modo|ate|ausDesde), a QUALQUER hora (ignora horário/liga), abre as outras conversas sozinho
  quando você está parado; no `ate` volta pra Disponível (`autoAusente`). Pílula `.pfwa-stpill` no cabeçalho do painel; etiqueta "🏖️ avisei que tô fora · responda"; CRM "🗓️ Aviso de ausência (modo)".
  Pedido do Vitor (próximo): mudar o status mandando WhatsApp ("preciso poder ajustar essas coisas enviando um whatsapp") — proposta: comandos na conversa com você mesmo.
- v115.2632 BUG ("fui colar um print de uma foto na ficha do item e fechou a janela e veio pra cá"): o invólucro `cadSalvarProdutoV2=function(idx)` (seção "APLICAÇÕES NO FORM DE PRODUTO")
  jogava fora o `opts` → o salvar automático ao colar/anexar foto (`{silencioso:true}`) virava o salvar COMPLETO (`cadVoltarDeProduto`). Agora passa o opts. Junto: as aplicações da tela eram gravadas no
  ÚLTIMO produto da lista (não no aberto) e o salvar montava o produto só com os campos da tela (perdia `aplicacoesCatalogo`, `kitsQueContem`…) — agora grava no produto editado e devolve os campos que a tela não mostra.
- v115.2633 (extensão **4.1**; Vitor: "cuidado na msg automática de ausência, pra não responder a cada msg do cliente… o Watidy manda um monte de vezes, isso é irritante"): `autoPodeConv` não manda NADA
  automático numa conversa que já recebeu uma mensagem automática e você ainda não respondeu (`autoPend`) — ausência e saudação de espera juntas = 1 mensagem só; o período da ausência é `modo|ausDesde`
  (mudar o "até" não reenvia). Testado: cliente mandando mais 3 mensagens seguidas = continua 1 automática.
- v115.2634 BUG ("de novo eu estava na ficha e veio pra cá sozinho", já na 2632): o `cadPullSupabase` (sincronização automática) e o `cadSyncManual` redesenhavam Cadastros (`cadGoTab`)
  e só poupavam a tela com o cursor DENTRO de um campo — ficha aberta sem foco voltava pra lista. `pfCadFichaAberta()` (#prodCodigo/#clieCodigo/#clieCnpj/#fornRazao/#fornCnpj/#transpRazao/#funcNome no #cadBody) segura o redesenho.
- v115.2635 **📱 Mudar pelo WhatsApp** (extensão **4.2**; Vitor: "preciso poder ajustar essas coisas enviando um whatsapp" + "mandando msg de outro cel, exemplo do meu pessoal"; capturas `docs/referencias/whatsapp-menu/feito-comando-*.png`):
  ⚙️ → Mensagens automáticas → 📱 Mudar pelo WhatsApp (`AUTO.cmdOn`, `cmdQuem` números/nomes, `cmdNomes` conversas autorizadas, `cmdEu` conversa com você mesmo). A lista do WhatsApp só mostra o NOME salvo →
  botão "➕ Autorizar esta conversa" (`cmdAutorizar`) ou o número digitado aprende o nome quando a conversa é aberta (`cmdNormTel`: tira 55 e o 9). `cmdTick` (8 s) lê a prévia da última mensagem na lista
  (`cmdPreview`, sem abrir): "pf …" de autorizado → `cmdExecutar` (reunião/ausente/férias + até `cmdAte`: 15h, 15:30, 1h, 30 min, 20/11, dia 20; férias tira substituto e telefone; voltei; saudação liga/desliga/N min;
  status; ajuda) → resposta "✅ …" na mesma conversa quando você está parado 30 s (abre, responde, volta). Dedup `cmdFeitos` (conversa|texto|hora); só comando de até 12 h. Autorizados nunca recebem mensagem automática.
- v115.2636 ("quero uma opção de abrir o item também no catálogo, pq quero inserir essas informações" — card do Alt+B + print do site da Sorocard): botão "🔩 Abrir no catálogo (Componentes Cardan)" embaixo
  do ✏️ Cadastro no card do Alt+B (`pfItemCardAbrirCardan`; `pfItemCardCcAcha` acha a peça pelo código ou por conversão/equivalente/similar, só letras+números) → Área Técnica › Componentes Cardan na família
  filtrada no código (`ccBuscaGeralAbrir`), onde fica o 📋 Colar print de aplicação. Sem a peça lá = "Procurar no catálogo" (busca geral, `maqCcAbrir`). Extensão **4.3** ("com o botão direito eu desligo, mas como
  ligo de volta?"): botão direito no 📄 da coluna/barra liga E desliga o aviso de cotação (avisinho ao lado), title diz quando está desligado.
- v115.2637 BUG ("não abriu no componente de cardan"): o botão "🔩 Abrir no catálogo" do Alt+B (`pfItemCardAbrirCardan`) e o `maqCcAbrir` chamavam `pfFuncIr('at:Componentes Cardan')` — o pfFuncIr recebe o ÍNDICE da lista, com texto não faz nada. Agora usam `ccAbrirDoLink(fam,cod)` / `pfNavigate('area_tecnica')+ccNavigate()`. **Abrir tela da Área Técnica de fora: nunca `pfFuncIr` com texto.**
- v115.2643 BUG ("RMA no genérico, sem ser o DANA, deixa como não obrigatório os campos e fotos" — cliente RS Tork com peça TX 3-28-97 não conseguia enviar o link de garantia): o formulário do link (`pfGarFormRender`/`pfGarFormEnviar`) só exige campos/fotos quando `pfGarEhDana(prefill)` (prefill.dana, ou marca DANA/SPICER/ALBARUS/VICTOR REINZ). Link novo grava `prefill.marca` + `prefill.dana` (pela marca do item; sem marca = `r.garantiaDana`). Link antigo sem marca = genérico: nada obrigatório, título "Solicitação de garantia" e texto azul "nenhum campo é obrigatório".
- v115.2644 + extensão **4.7** (cliente Extremo Peças do WhatsApp: "veio com histórico, não entendi" + "um caminho aqui na cotação pra ir direto pro cadastro do cliente" + "coloquei o contato e não veio pro cadastro" + "escolher o grupo do cliente na extensão" + "quando salvar aqui, tem que salvar o contato no WhatsApp também"): 1) BUG painel 👤 Cliente da cotação: os quadros "Última compra por cliente"/"Top 5 itens" (`pvKpisInnerHtml`) eram de TODOS os pedidos — agora só os pedidos desse cliente (nada se ele não tem). 2) "✏️ CADASTRO" ao lado do 🤝 FICHA (CRM) nos 2 visuais (`pfCotAbrirCadastroCli`: acha por código/CNPJ/razão; o cliente da cotação fica em `v.cliente` como OBJETO) → pfNavigate cadastros + `cadGoTab(clientes)` + `cadEditCliente(i)` (o `cadFormCliente` direto ficava escondido atrás do menu de Cadastros — o "abrir o cadastro ›" da extensão `cadcliK` tinha o mesmo bug, corrigido). 3) Contato salvo SEM número (conversa só @lid) agora entra no cadastro pelo nome (`pfExtImpLigarCadastro`); cargo Compras/Financeiro preenche o contato do setor vazio; a ficha do cliente mostra "👥 Outros contatos" (`cadContatosOutrosHtml`/`cadContatoTirar`, `window._cadContatos` gravado no `cadSalvarClienteV2`) — antes a lista `contatos` não aparecia na ficha. 4) Extensão: GRUPO DO CLIENTE no 👤+ Salvar contato (`SV_GRUPOS`, `svGrupoSet`, arg `grupo` → `cad.grupo`, também no pré-cadastro e no criar). 5) Salvar no PF já salva/renomeia o contato no WhatsApp (`waSalvarNome`: "Adicionar aos contatos" ou dados do contato → Editar, Nome = tudo, Sobrenome vazio, aperta Salvar; sem achar = avisa e deixa o nome copiado). **Seletores do Editar contato NÃO testados no WhatsApp real.** Capturas `docs/referencias/whatsapp-menu/feito-cadastro-outros-contatos.png`/`feito-salvar-grupo.png`.
- v115.2645 + extensão **4.8** (Vitor: "quando salva por ali, já fica salvo também no cel?" → "já deixa a extensão ligada pra isso"): antes de apertar Salvar no contato do WhatsApp, o `waSalvarNome` liga a chave "Sincronizar contato no telefone" (`waSincLigar`: acha o texto sincronizar contato/sync contact fora do #main e sobe até 6 níveis atrás de [role=switch]/[role=checkbox]/input checkbox/[aria-checked]; desligada = clica) → o contato vai pra agenda do celular. Sem achar = avisa "confira no celular". Testado só com janela de mentira (switch e checkbox); falta o WhatsApp real.
- v115.2646 **🔄 Aviso de RMA na cotação** (Vitor: "coloca uma regrinha no assistente da cotação… deixar lá como opção… avisar nos avisos se tiver algum item que já houve um RMA pro cliente da cotação"): opção liga/desliga no Assistente de Vendas → Geral (`pfVR2AvisoRmaAtivo`/`pfVR2AvisoRmaSet`, gestor+; vem LIGADA; guardada em `pfVendasCotEnxuta.avisoRma` — o `pfVR2EnxutaSet` agora mantém os outros campos). `pfVR2RmaDoCliCot(c,v)`: itens da cotação (código e código do cliente, `rmaCodNorm`) com RMA não cancelado cujo `nome` = razão/fantasia do cliente (`rmaNorm`) → linha vermelha "🔄 Já teve RMA: COD — RMA-N em data · motivo (em aberto)" na caixa de avisos (`vendasAvisosCliente`), "Ver RMAs" = `vendasRmasItem(i)`. PF_FUNCOES "Aviso de RMA na cotação". Captura `docs/referencias/aviso-rma-feito.png`.
- v115.2647 + extensão **4.9** ("normal esse erro aqui?" — chrome://extensions → Erros: "PF Error: Extension context invalidated", whatsapp.js `setInterval` do vigiar): é o WhatsApp Web aberto com o código VELHO depois de atualizar a extensão. Agora o `setInterval` do whatsapp.js é embrulhado (`vivo()` = chrome.runtime.id): sem contexto o timer para quieto e aparece um aviso laranja "A extensão do PartsFlow foi atualizada — clique aqui (ou F5)" (`avisoF5`). Junto ("dá pra descer mais um pouquinho o card laranja"): selo 📄 N do balão `bottom:-18px` (era -11).
- v115.2648 + extensão **4.10** ("e se eu quiser salvar o contato só aqui no whats?" + "ao invés de mostrar cliente, prefiro cidade-estado e grupo"): no 👤+ Salvar contato o botão "📱 Só no WhatsApp" aparece sempre (`svWa` → `waSalvarNome`: renomeia/salva no WhatsApp com o Sincronizar no telefone, nada vai pro PF; a rotina antiga ficou em `svWaAntigo`); "➕ Criar cliente "?"" não aparece mais sem empresa. Etiqueta da conversa na lista: cliente = "📍 Cidade - UF" + grupo na cor do grupo (`pfExtSituacaoDe` devolve cid/uf/grupo/gCor/gTxt) + "📄 cot. N" separado; sem cidade nem grupo = "🤝 cliente". BUG junto da 4.9: o simulador não tinha `chrome.runtime.id` e o `vivo()` parava tudo — fake ganhou `id:'simulador'`. Captura `docs/referencias/whatsapp-menu/feito-etiqueta-cidade-grupo.png`.
- v115.2649 + extensão **4.11** BUG ("ainda está por cima das coisas" — janela "Encaminhar mensagem para" do WhatsApp com o PF por cima): o `telaPorCima` só contava dialog com mais de 40% da largura da tela (essa tem ~490 px de 1620). Agora basta 280 px de largura (ou 40%, o menor) e 40% da altura. "⏳ sem resposta" das etiquetas = conversa NÃO LIDA no WhatsApp (não sabe se você respondeu) — explicado ao Vitor, esperando ele escolher renomear ou mudar o critério.
- v115.2650 + extensão **4.12** ("se só repete, não precisa dela" + "ainda não está identificando os itens com nossas regras" — cliente Super Máquinas mandou "E 158960" / "D 55252"): 1) etiqueta "⏳ sem resposta" (era só a bolinha de não lida do WhatsApp) e o filtro "Sem resposta" da barra SAÍRAM (filtro salvo `semresp` = vê tudo). 2) `pfExtLerPedido`: letra sozinha + número vira um código só ("E 158960" = E158960; menos o "x" de quantidade) e letra + até 5 dígitos completa com zeros até 6 (D55252 = D055252 — mesma regra do `vendasAdicionarItem`). 3) `pfExtCotar`: não achou → procura nas CONVERSÕES do cadastro de produtos (código do cliente → nosso, `x.codCli`), igual à cotação. 148962A1 também não existia no estoque numa cotação antiga (não é bug).
- v115.2651 + extensão **4.13** BUG ("pq não salva no whats?" — "📱 Só no WhatsApp" dizia "Não achei o Editar contato"): o `waSalvarNome` clicava no `span[title]` do cabeçalho e só achava o Editar por texto. Agora abre os Dados do contato pelo `[role=button]` do cabeçalho (mousedown/mouseup + click), espera 4 s e `waEditarBotao` acha também pelo ÍCONE do lápis (`span[data-icon*=pencil|edit|contact-add|add-user]`, fora do #main). Não achou = `waDiag()` lista os botões/ícones na tela embaixo do aviso (pro Vitor mandar print e acertar). Seletores NÃO testados no WhatsApp real.
- v115.2652 + extensão **4.14** ("vi que puxou até de uns dias atrás… e se o cliente for enviando mais antes de eu cotar?"): o 📄 Cotar no PF, o 🧠 Entender com IA e a bolinha do 📄 liam as últimas 40 mensagens de QUALQUER dia. Agora `msgsPedido()` = só o que o cliente mandou depois da SUA última mensagem (ele mandando mais, vai somando; mensagem automática de saudação/ausência não conta como sua — `autoUlt`/`autoPend`); se a última é sua, vale o último bloco do cliente antes dela. Pedido antigo = selo 📄 do balão (já era por bloco).
- v115.2653 + extensão **4.15** (dois pedidos do Vitor): 1) **selo 📄 lê só a mensagem dele** ("não to achando esse número que ele encontrou 13X32"): o `selosVigiar` lia o BLOCO
  inteiro de mensagens do cliente e podia puxar código de outra mensagem; agora põe o selo em cada balão que tem código e lê SÓ aquele balão. 2) **GRUPO do cliente multi + criar**
  (no 👤 Salvar contato): `svGrupos` virou array (multi-seleção), chip "➕ grupo" cria grupo novo (guardado neste navegador em `chrome.storage.svGruposExtra`). O PF guarda `cad.grupos`
  (array) + `cad.grupo` = 1º grupo BASE (Dashboard/Órbita continuam pelo grupo único; grupo criado é guardado como texto, sem cor no PF por enquanto — lista compartilhada fica pra depois).
  `PF_EXT_VER_NOVA`='4.15', zip refeito. Obs.: o "📱 Só no WhatsApp" não renomear é a mesma coisa da v2651 (seletores do WhatsApp real ainda sendo acertados).
- v115.2655 Leitor de Peças ("qnd eu altero aqui o código não fica mais amarelo para salvar a alteração para as próximas vezes"): código mexido na revisão = linha amarela + "💾 vai lembrar: X → Y (grava ao Copiar/Baixar)" (`lpCodEditado`/`lpNotaHtml`). As correções guardadas em `lp_exemplos_v1` (até 400, uma por código lido) viram REGRA: o mesmo código lido de novo já entra corrigido em qualquer leitura (`lpCorrecoesIdx` no `lpMergeItens`, `it._aprendido`/`it._corr`, selo "🧠 corrigido como da última vez"); voltar à mão pro código lido = esquece a correção. Antes a correção só ia de exemplo pro pedido à IA (não valia pra planilha/texto).
- v115.2654 ("se a peça não é DANA, a msg não deve ser essa; algo como esse é nosso processo de rma"): a mensagem do WhatsApp do link de garantia (`pfGarMsg`) só fala "com a
  fábrica (Dana)" quando a peça é Dana/Spicer (`pfGarEhDana` pela `r.garantia.marca` > `r.garantiaDana`); nas outras = mensagem genérica "seguimos o nosso processo de RMA…". O
  formulário dentro do link já era genérico desde a v115.2643.
- v115.2656 + extensão **4.16** (dois pedidos do Vitor): 1) **mudar o nome do contato** (print "Dados do contato" do Fabio Wagner): o `waEditarBotao` caía no lápis das ANOTAÇÕES
  ("Adicione notas sobre seu cliente", errado). Agora prioriza "Editar contato" (salvo) → "Adicionar aos contatos"/"Adicionar" do painel (número NÃO salvo, bonequinho+, nunca
  "Adicionar à lista") → ícone contact-add/lápis que NÃO seja o das notas (`waEhNota`). Seletores ainda **não validados no WhatsApp real** (preciso de novo print se não pegar).
  2) **🎤 Descrever áudio**: botão 🎤 na coluna/barra da extensão (`transcreverUltimoAudio`) pega o último `<audio>` blob da conversa → dataURL → PF (`transcreverAudio`). O Claude
  NÃO escuta áudio, então o PF usa um serviço externo: **`PF_STT_PROV`** groq (padrão, `whisper-large-v3`) / openai (`whisper-1`), chave em `pf_stt_cfg_v1` (localStorage, SÓ neste
  navegador — como a chave da IA), config em `pfSttCfgAbrir` (abre pela própria caixa do áudio → ⚙️, ou acao `sttConfig`). `pfExtTranscreverAudio` monta FormData (file+model+language
  pt) e chama `/audio/transcriptions` com Bearer. Resultado numa caixinha flutuante (`#pfwa-audio`): "💬 Pôr na conversa" (`escreverNaCaixa`) + 📋 Copiar. Sem chave = avisa + ⚙️.
  **FALTA validar:** CORS do Groq/OpenAI direto do navegador (github.io) — se bloquear, pôr um atalho no servidor (Edge Function). `PF_EXT_VER_NOVA`='4.16', zip refeito.
- v115.2668 (Vitor: "pq não tem essa chave lá nas minhas chaves do PF?"): a chave de transcrição entrou no cofre **🔑 Minhas Chaves** (`PF_CHAVES_CAMPOS` campo `sttKey`), igual à Anthropic. Dois sentidos no
  `ferrChavesRenderDesbloqueado`: chave só na janelinha (`pf_stt_cfg_v1`, por navegador) aparece no cofre; chave vinda do cofre (sincronizada de outro aparelho) já ativa no runtime. `ferrChavesSalvar` espelha
  `sttKey`→`pfSttCfgSet({chave})`. A janelinha (`pfSttCfgAbrir`) continua, com aviso de que a chave também fica em Minhas Chaves (lá criptografada e sincronizada). Chave de serviço externo nova → mesmo padrão.
- v115.2669 + extensão **4.25** (Vitor, print do "Odair Cardans": "muda a posição do grupo, pra não comer a prévia da msg… mude SÓ a do grupo, tipo linha amarela, agrícola" → prévia aprovada):
  na lista de conversas (`badgesRender`) o GRUPO saiu da linha da mensagem e desce pra linha 3 (à esquerda, `.pfwa-rowgp`, `gh`); a 📍 cidade continua na linha da mensagem (`.pfwa-rowln` = só `txt` = cidade);
  o tipo fica à direita da linha 3 (`.pfwa-rowtp`). Faixa de cor do grupo segue na esquerda. Conversa SEM 3ª linha (`!L3s.length`) = grupo volta pra linha da mensagem (`txtFull`), pra não sumir. `rowLimpar` tira `.pfwa-rowgp`; `sig` inclui `gh`. Não validado no WhatsApp real.
- v115.2670 + extensão **4.26** (Vitor, no 👤 Salvar contato: "se eu colocar concessionária, quero colocar a Marca. exemplo esse é Massey" → "classificar, inclusive pro PF"; prévia aprovada): ao marcar
  🏛 Concessionária aparece a linha **MARCA DA CONCESSIONÁRIA** (chips multi-seleção `SV_MARCAS` + ➕ marca digitada; `svConcMarcas`, `svMarcaRender`/`svMarcaSet`/`svMarcaNova`, revelada no `svTipoSet`/`svAbrir`). Vai no
  `salvarContato` (arg `concMarcas`) → `pfExtTipoAplicar(cad,t,concMarcas)` grava `cad.concMarcas` (substitui; só quando t==='conc'). A etiqueta da conversa já mostra "🏛 Concessionária MARCA" (`tpc`/`pfRevInfo`). `R.concMarcas`
  no painel pré-marca as marcas atuais. `PF_CONC_MARCAS` ganhou as agrícolas (Massey Ferguson, John Deere, Valtra, Case IH, Agrale, Yanmar…). Marca de concessionária nova → `SV_MARCAS` (extensão) + `PF_CONC_MARCAS` (PF).
- v115.2657 + extensão **4.17** (Vitor: "perdão, eu tinha pegado errado" — print do GIL - Gm Silva cardans, contato SALVO): o lápis de editar o nome de um contato salvo é o
  do CABEÇALHO do painel "Dados do contato" (ao lado do Fechar), NÃO o das anotações lá embaixo. `waEditarBotao` passo 3 agora junta os ícones de lápis/editar (fora `#main` e
  fora do das notas `waEhNota`) e pega o **mais ALTO da tela** (`getBoundingClientRect().top` menor = o do cabeçalho); também casa aria-label "Editar"/"Edit". Seletores ainda
  **não validados no WhatsApp real**. `PF_EXT_VER_NOVA`='4.17', zip refeito.
- v115.2658 ("coloca um botão de copiar aqui… pra colar no JBoss" — card da família dos Componentes Cardan, ex.: 3-53-451): 📋 `ccBgCopiarHtml` (o mesmo da busca geral,
  copia o código SEM espaço, `event.stopPropagation` não abre o item) ao lado do código no cabeçalho do card (`ccRender`); copia o código mostrado (Spicer quando tem cadastro Spicer, senão `rec.codigo`).
- v115.2659 **📥 Importar vendas do ERP** (Vitor mandou o relatório "Vendas por Vendedor" do JBoss em PDF: "consegue fazer a órbita funcionar com isso?"): a Órbita/Painel/CRM/Gestão
  montam pelos pedidos de venda (`partsflow_pedidos_venda_v1`); o relatório é a lista de pedidos por cliente que faltava. Card **Ferramentas → 📥 Importar vendas do ERP**
  (`ferrImportVendasErp`/`pfVErpAbrir`, só `pfEhGestorOuAcima`): sobe o PDF (pdf.js, agrupa por Y) ou cola o texto → `pfVErpParse` (regex por linha: nº | dd/mm/aaaa | cód | razão |
  valor BR | %; pula cabeçalhos/Total/página; seção "Vendedor: X" e "(DEVOLUÇÕES)" = negativos) → casa o cliente pelo **Código JBoss** (`pfVErpAcharCad`: codJboss sem zeros à
  esquerda, senão razão-prefixo única) → prévia (nº pedidos, soma, clientes casados/novos, por vendedor, devoluções NÃO entram) → `pfVErpGravar` grava 1 pedido por linha
  {numero:'ERP-<nº>', erpNum, origem:'erp', data ISO, clienteRazao (do cadastro se casou), vendedorNome/Email (por nome no FUNC_KEY), itens:[{venda:valor,qtd:1}] — o ERP só traz o
  total, não os itens}. Idempotente por `erpNum` (não duplica). Testado: o PDF do Vitor = 1324 vendas R$ 3.115.575,89 + 12 devoluções −10.030,70 (bate o Total Geral). **Aviso: com
  "👁 ver fictício" ligado não grava no real.** Parser validado local (pdftotext + regex idêntico ao JS). PF_FUNCOES ganhou a linha. PENDENTE: export com ITENS (pra margem/peça por pedido) e importação recorrente.
- v115.2660 + extensão **4.18** BUG (print do ⋮ da conversa: "ele ainda não salva aqui"): número NÃO salvo tem o "Adicionar aos contatos" no menu ⋮ (Mais opções) do cabeçalho — `waPeloMenuMais` abre o ⋮ (aria-label Mais opções / ícone menu) e clica no item (`waMenuItem`: o menor elemento visível com o texto, fora do painel do PF); sem o item fecha com Esc e segue o caminho antigo (Dados do contato → lápis). Não testado no WhatsApp real. Prévias pendentes `docs/referencias/whatsapp-grupos-audio/previa.png`: barra de cima com GRUPOS (Linha Amarela…) no lugar de Clientes/Fornecedores/Cotação aberta + 🎤 virando liga/desliga e "📝 Descrever este áudio" embaixo de cada áudio.
- v115.2661 + extensão **4.19** (prévia `docs/referencias/whatsapp-grupos-audio/previa.png` aprovada: "a barra ok" + "os botões de pôr na conversa, deixa como opção… por regra desativado. quero só clicar para descrever"): barra de cima do Menu do PF = GRUPOS dos clientes (`audGruposDe`: `sitCache.grupos` — `pfExtSituacaoDe` agora devolve `grupos` = todos do `cad.grupos`) com bolinha na cor, contagem e "❔ Sem grupo"; filtro `g:<grupo>`/`semg` (os antigos Clientes/Fornecedores/etiquetas/Cotação aberta saíram). 🎤 da coluna = liga/desliga (`CFG.audio`, padrão ligado; riscado quando desligado). Cada áudio da conversa (`AUD_SEL`, balão `audBalao`) ganha "📝 Descrever este áudio" (`audVigiar` 1,5 s) → `audDoBalao` (blob do próprio áudio; sem carregar aperta o ▶ e pausa) → `transcreverAudio` → descrição embaixo do áudio (`b._pfAud`). Botões Pôr na conversa/Copiar/Cotar só com `CFG.audioBotoes` (⚙️, padrão DESLIGADO). Simulador: áudio de exemplo no Tork. Captura `feito.png`. Falta validar o seletor do áudio no WhatsApp real.
- v115.2662 + extensão **4.20** **💡 Sugestões pra oferecer no WhatsApp** (Vitor: "aqui no whats também pode aparecer aquelas dicas… coisas que outros clientes do mesmo perfil consomem e ele não" → opção C da prévia `docs/referencias/whatsapp-oferecer/`; capturas `feito-cliente.png`/`feito-cotacao.png`): **A** aba Cliente = `R.sug` (`pfExtSugOferecer`: até 3 do `pfNcCalcDe(c).op` — 2 famílias + 1 marca, ordem pen×mediana) → `sugHtml`: 🔎 peças (acao `sugPecas` → abre a ficha do CRM + `pfNcPecasAbrir`), 💬 Oferecer (escreve a frase na caixa com o 1º nome + acao `sugOfereci` → `pfOfSalvar` resp 'sem', entra no 💡 Já ofereci), 🚫 (acao `sugSemDem` → nota com `nc` r 'nao' = sai da lista 180 dias). **B** aba Cotação = `cot.junto` (`pfExtJunto`: índice `pfExtJuntoIdx` dos pedidos com código, cache 10 min — peça que vai junto em 30%+ e 3+ vendas com a pedida; até 3, com saldo e preço `pfExtPreco`) → `juntoHtml` "➕ Pôr na cotação" (entra na lista do painel e na resposta). Liga/desliga `CFG.sug` em ⚙️. Pedidos importados do ERP não têm itens → não contam no B.
- v115.2663 + extensão **4.21**: 1) **etiqueta E1 na lista de conversas** (prévia `docs/referencias/whatsapp-etiquetas-lista/previa5.png` aprovada, captura `feito.png`): cliente do PF = faixa da cor do(s) grupo(s) na esquerda (`.pfwa-rowbar`, 2 grupos = metade de cada), "GRUPO · 📍 Cidade-UF" no fim da linha da mensagem ANTES da bolinha de não lidas (`.pfwa-rowln`; "Linha" → "L.") e o tipo (`tpc` do `pfExtSituacaoDe`: 🏛 Concessionária MARCA / 🏪 Revenda / 👤 Consumidor / 🔧 Serviço) na linha da etiqueta do WhatsApp, que some (`CFG.waEtqOff`, ⚙️ "Esconder etiquetas do WhatsApp", padrão ligado). Linha do WhatsApp tem altura fixa → sem etiqueta do WhatsApp o tipo vai só no title da linha. "📄 cot. N" saiu. `badgesRender` acha as linhas pelo ancestral comum do nome (`ancComum`/`filhoQueTem`); simulador com linhas iguais às do WhatsApp. Não testado no WhatsApp real. 2) **☀️ Meu dia › Cotações pra cobrar com valor mínimo** (Vitor: "acima de 3K. Mas quero poder configurar. e o gestor tbm de cada vendedor"): `pfCobrarCfg_v1` {padrao 3000 (`PF_COBRAR_MIN_PADRAO`), vend:{email:valor}, ts} (3 listas da sync + rótulo); `pfCobrarMin(email)` usa o do vendedor da cotação; subtítulo "acima de R$ X · N abaixo · ⚙️ mudar" (`pfCobrarSubHtml`) → `pfCobrarCfgAbrir` (vendedor = o dele; gestor+ = padrão + cada vendedor). Adiar cotação (A/B da prévia) ainda não feito. Captura `docs/referencias/meudia-cobrar/feito-config.png`.
- v115.2664 + extensão **4.22** **💬 Conversa, mas não compra** (Vitor: "clientes q chamam no whats… não está sumido né? isso vai entrar na conta agora?" → "quero sim. Mas vamos manter os avisos de perfil… eu saber que mesmo que o cliente esteja falando comigo no whats, ele está mudando o perfil"): a extensão manda a `hora` da última mensagem de cada conversa da lista (10:02 / Ontem / quinta / dd/mm/aaaa) no `situacoes` → `pfWhatsHoraTs` → `pfWhatsContatoGravar` grava o último contato do cliente em **`pfWhatsContato_v1`** (lista por id = chave do cliente, {ts,tsMod}, 3 listas da sync; push com espera de 5 s). `pfContatoRecente(k)` = mais novo entre o WhatsApp e o CRM (whats/ligação/e-mail/nota/oferta). ☀️ Meu dia: cliente com motivo (sumindo, perfil…) e contato nos últimos `PF_CONVERSA_DIAS`=15 dias sai do "pra contatar" e vai pro bloco "💬 Conversa, mas não compra" (mesmo card, embaixo, com "💬 WhatsApp há N dias" + o motivo do perfil; KPI "conversando"). Os avisos de perfil (ficha, cotação, Órbita) não mudam. Junto: selo 📄 N do balão foi pro LADO DE FORA, à direita (`left:calc(100% + 6px); bottom:4px`) — embaixo do balão ficava cortado/estranho. Captura `docs/referencias/whatsapp-menu/feito-selo-fora.png`.
- v115.2665 BUG Alt+B ("pq aqui não encontrou a 5-515x? e alb5-515x"): a busca só achava o código ESCRITO IGUAL (e no Cardan diferenciava maiúscula). Agora, sem achar, `pfAltbAchados(cod)` procura só letras+números em Produtos (código + conversões), Componentes Cardan (código, similar, substitui, conversões, equivalentes) e planilha; com 4+ caracteres também o que COMEÇA com o digitado (5-515 → 5-515X); 1 achado = abre, vários = lista `pfAltbAchadosHtml` ("achado por …"). `pfInfoItemPorCodigo` sem maiúscula e com o código PRÓPRIO antes do similar de outro item (5-515X abria a HCZ274). Capturas `docs/referencias/altb-solto/`.
- v115.2666 + extensão **4.23** BUG (print "Não consegui carregar este áudio" — "ruim hein"): no WhatsApp Web de verdade o áudio toca num player FORA da página (`new Audio()`), o `#main audio` nunca existe. Arquivo novo **`audio-main.js`** (manifest `"world": "MAIN"`, document_start): troca o `HTMLMediaElement.prototype.play` e avisa o endereço blob: de todo áudio que toca (evento `pfwa-aud`); `pfwa-aud-pausar` pausa. `audDoBalao` aperta o ▶ do balão, espera o aviso (8 s) e pausa; o 🎤 da coluna usa o último que tocou (10 min). Simulador agora toca com `new Audio` (igual ao real) e carrega o audio-main.js. Arquivo novo da extensão → entra no zip.
- v115.2667 + extensão **4.24** (print do Tiago - Maximus no WhatsApp real: "você me mostra uma coisa e faz outra… ainda está aparecendo a etiqueta do whats… a cor da localização ainda está fraca… no salvar pela extensão coloca o campo REVENDA, CONSUMO, CONCESSIONÁRIA, SERVIÇO… e já salva no cadastro do PF"): 1) no WhatsApp REAL a etiqueta não tem aria-label "Etiqueta…" — a linha 3 agora é toda linha que vem DEPOIS da linha da mensagem no bloco do nome (`badgesRender`, `L3s`), escondida pra cliente do PF. 2) grupo/cidade e tipo com a COR do nome/da mensagem do próprio WhatsApp (`getComputedStyle`, vale tema claro e escuro), peso 600; cidade em letra normal ("Itupeva-SP", no `pfExtSituacaoDe`). 3) 👤 Salvar contato ganhou TIPO DO CLIENTE (`SV_TIPOS`, `svTipo`, já vem com o do cadastro `R.tipoCli`) → arg `tipoCli` → `pfExtTipoAplicar` (cad.tipo REVENDEDOR/CONSUMIDOR/SERVIÇO; concessionária = REVENDEDOR + `revPerfil` 'concessionaria') no cliente ligado, no criado e no pré-cadastro pelo CNPJ. Simulador: etiqueta sem aria-label (igual ao real). Capturas `docs/referencias/whatsapp-etiquetas-lista/feito-2.png`, `docs/referencias/whatsapp-menu/feito-salvar-tipo.png`.
- v115.2671 **🔗 Monta com no card do Alt+B** ("e se colocar um botão já monta com?" → prévia `docs/referencias/altb-solto/previa-montacom.png` → "deixa a A"): botão "🔗 Monta com (N)" embaixo do 🔩 Abrir no catálogo (`pfItemCardMcBtnHtml`, só aparece com N>0) → janela `pfMcJan` (z 100060, Esc/✕ fecham SÓ ela, `pfItemCardMcFechar`) com as peças por família, 📋 copiar e saldo (`pfCatEnvSaldo`); lista = `ccMontaComBuscar` do código digitado + do código achado no Cardan (`pfItemCardMcLista`); clique = abre nos Componentes Cardan (`pfItemCardMcIr` → `ccAbrirDoLink`).
- v115.2672 + extensão **4.27** (print do 👤 Salvar contato do "Fabio - Equip - 8333": "já identificou que é da Equip… mas não puxou as etiquetas que já tinha de outro contato — o certo seria já vir preenchido"): `pfExtSvInfo(cad)` {tipoCli, grupos (cad.grupos ou cad.grupo), concMarcas} vai em cada sugestão da empresa (`pfExtSugItem`) e no cartão (`R.grupos`); na extensão `svAplicarCad` (ao escolher a empresa na lista) e o `svAbrir` já marcam tipo/grupos/marcas do cadastro, somando com o que estiver marcado (grupo criado = `svGrupoIdDoNome`).
- v115.2673 + extensão **4.28** **🏷️ Pedido do WhatsApp com marca e quantidade** (print do pedido da Maximus: "o cliente já informou as marcas e quantidades… montar a cotação com as marcas que ele quer… caso algum item não tenha a marca, sugere uma embaixo" + "se vier de uma cotação que eu já tenha feito… entrar na mesma cotação, ajustar as quantidades e deixar os itens selecionados pra PV"; decisões: Albarus que não temos = "oferece as marcas que tiver", "c/graxeira" MUDA o código, cotação de até 3 dias; prévia `docs/referencias/whatsapp-pedido-marca/`, capturas `feito-pergunta.png`/`feito-sugestao.png`): `pfExtLerPedido` junta "5 515x" = 5-515X e lê pares QUANTIDADE+MARCA por linha (`pfExtMarcasDaLinha`, "01pc spicer 01pc TX" = 2 itens, stopwords `PF_EXT_MARCA_STOP`, "TX COMPONENTES") + `grax` (c/ grax = true, s/ grax = false). `pfExtCotar` → `pfExtFichaPedida`: fichas do código (+ código+S quando c/graxeira e termina em X — no catálogo Spicer as XS são as com graxeira; `pfExtFichasDo`), marca por `pfExtMarcaBate` (igual ou começo: TX = TX COMPONENTES), graxeira pela descrição GRAX/XS (`pfExtGraxOk`; TX 5-273X já é "C/ GRAXEIRA"); sem a marca = entra a que tem saldo + `o.marcaOk=false` + `o.sug` (outras marcas com saldo e preço). Extensão: "✔/✖ pediu MARCA" + chips "↳ temos:" (`marcaPedHtml`/`sugMarcaUsar`, acao `sugMarca`), marca na resposta e na janelinha do selo; `abrirCot` manda marcaPed/marcaOk/codCli. `pfExtAbrirCot`: ficha da MARCA pedida mesmo sem saldo; `pfExtCotRecente` (cotação do mesmo cliente — código ou razão — de até `PF_EXT_ATU_DIAS`=3 dias com algum dos códigos, nem toda já em PV) → `pfExtAtuPerguntar` (janela `pfExtAtuJan`: ✔ Atualizar a nº X / Criar cotação nova) → `pfExtAtualizarCot`: 1º mesmo código+marca = quantidade nova (`qtdAntesWa`), 2º mesmo código com outra marca = troca a ficha da linha e o preço volta pela margem (`marcaTrocadaWa`), resto = linha nova (`waNovo`); `window._vendasSelPV` = só os itens do pedido; desfazer funciona. Etiquetas na cotação: ⚠ pediu X (falta) / ✔ pediu X / 🆕 veio no pedido / ↺ era TX / qtd era 1. Testado com a cotação 37 da Maximus copiada (estoque de mentira).
- v115.2674 (prints do ▾ PDF e do PDF da cotação 37: "uma opção de visualizar pré-pedido, mais pra conferência… só os que estão selecionados PV" + "quando eu puxar o pedido, preciso que venha na mesma ordem que o cliente mandou… vindo pela extensão ou pedido que chegue por imagem ou PDF"): 📋 **Ver pré-pedido** no ▾ do PDF (`vendasPrePedidoVer`: `window._vendasDocPre` → `pfVendasPdfClienteDados` pega só `_vendasSelPV` sem `pvNumero`; doc com título "Pré-pedido · conferência", nº da linha, "cliente pediu X" quando o código mudou, "⚠ pediu MARCA" e faixa "ainda NÃO é pedido… condição ____ entrega ____"; arquivo `pre-pedido-<nº>.pdf`). `pfExtAtualizarCot` reordena a cotação: itens do pedido na ORDEM DA MENSAGEM (`ordPed`), os não pedidos embaixo desmarcados (`_vendasSelPV` remapeado, `_vendasSel` zerado). Print/PDF lido pela IA (`vendasLerArquivo`) pede "na mesma ordem do documento".
- v115.2675 ("se eu lesse o pedido na cotação e me arrependesse e quisesse ver como era a cotação no início?" → "cria um botão de reset"): o `pfExtAtualizarCot` guarda a cotação de ANTES do pedido em `v.antesPedidoWa` {ts,itens} (só a 1ª vez; vai junto no abrir/salvar da cotação) → botão "↩ Como era antes do pedido" na barra dos itens (`vendasAntesPedidoBtnHtml`) → `vendasAntesPedidoVoltar` (confirma, volta os itens, tira a marca do PV e apaga a cópia; entra na pilha do Desfazer, então ↶ Desfazer traz o pedido de volta). Vale depois de F5/fechar.
- v115.2676 + extensão **4.29** BUG ("classifiquei como serviço esse Rogerio… digitei o CNPJ… não classificou no PF" — Rogerio - Pecas ZF = TRACKMAX 000206): 1) o pedido da extensão chegava 2x no PF (2 pontes vivas na aba: a do manifesto + a reinjetada pelo `reinjetar` do fundo.js) → o Salvar contato com CNPJ criou o cliente 2x (000205 sem tipo / 000206 SERVIÇO) e os contatos 2x. ponte.js agora não se instala 2x (`window.__pfPonteOk`); o PF reaproveita a resposta de pedido igual em < 4 s (`_pfExtReqDup`); `pfExtSalvarContatoCnpj` confere o CNPJ de novo depois da Receita. Acerto 1x `pfExtDuplicadosArrumar` (fim do pull, flag `pf_extdup_2676`): cliente do WhatsApp com mesmo CNPJ criado < 2 min = fica o mais completo, o outro vai pro `cad_clientes_deletados` e os contatos passam pra ele; contato repetido (nome+cliente, < 3 s) vira lápide. 2) a etiqueta da lista não achava o cliente pelo nome ("PECAS ZF" ≠ TRACKMAX e a conversa não mostra o telefone): `pfExtAcharK` usa antes o nome salvo no 👤 Salvar contato (`pfExtContNomeIdx`: nome exato → clienteK, o mais novo vence).
- v115.2677 ("ignorar esse CAR antes do número… alguns clientes mandam com ele, mas o código é 47700, que é Carraro"): `PF_COD_PREFIXOS` [{p:'CAR',marca:'CARRARO'}] + `pfCodPrefixo(cod)` (prefixo + 4+ dígitos, com ou sem espaço/traço/ponto). Cotação (`vendasAdicionarItem`: só tira quando o código COM o CAR não existe no estoque; codigoOriginal fica o do cliente), WhatsApp (`pfExtLerPedido`: código 47700 + codCli CAR47700 + marcaPed CARRARO → ✔/✖ pediu CARRARO) e Leitor de Peças (`lpApplyRuleCase`). Prefixo novo = linha no PF_COD_PREFIXOS.
- v115.2678 + extensão **4.30** (Vitor, da saudação automática do WhatsApp: "preciso configurar para primeira msg do cliente ou algum cliente que eu ja tenha falado no dia tbm" + "chamar pelo nome ou não, e incluir na minha saudação" + "deixar a conversa meio q não lida qnd eu responder automatico, pra eu saber q preciso dar retorno" + "E deixa sempre mesmo"; prévia `docs/referencias/whatsapp-menu/` feito-saudacao2): 4 campos novos no `AUTO`/`AUTO_PADRAO` da saudação de espera: **`quando`** sempre (padrão) × primeira (`autoQuando`; 'primeira' = `autoFaleiHoje()` = já tem message-out hoje no `#main` → não manda; gate só no `autoNaAberta`, pega tanto a conversa aberta quanto a aberta pelo `autoTick`), **`chamarNome`**/**`comSaud`** (padrão true; no `autoTextoMinhas`, frase sem `{nome}`/`{saudacao}` ganha "Boa tarde, João! " na frente — sem o Vitor digitar marcador; `autoAbertura` do Natural também respeita `chamarNome`), **`naoLida`** (padrão true; depois do envio, `autoMarcarNaoLida(nome)` abre o menu ▾ da linha e clica "Marcar como não lida" — `autoMenuItem` pelo texto; fallback Esc). UI nova no `htmlAuto` (2 toggles + seletor QUANDO MANDAR + toggle NÃO LIDA); dispatcher `autoQuando`. Os seletores de menu/não lida **não validados no WhatsApp real** (padrão dos outros da extensão). `PF_EXT_VER_NOVA`='4.30', zip refeito.
- v115.2679 + extensão **4.31** (Vitor, print da lista: "esses contatos que inseri por último o grupo ficou do lado comendo a prévia da msg; quero que fique igual da Nathalia, embaixo" + "esse Rogerio coloquei serviço mas acho que não gravou"): no `badgesRender` (whatsapp.js), conversa de cliente **sem 3ª linha nativa** (os que não têm etiqueta do WhatsApp) caía no fallback da 2669 que jogava o grupo na linha da MENSAGEM (`txtFull`) e o tipo só no `title` (tooltip invisível — por isso o "serviço" do Rogerio "sumia"). Agora cria a NOSSA linha própria embaixo (`.pfwa-rowown`, CSS novo: grupo à esquerda + tipo à direita `margin-left:auto`), igual às conversas com 3ª linha; a 📍 cidade continua na linha da mensagem. `rowLimpar` tira `.pfwa-rowown`. **O tipo do cliente provavelmente já estava salvo — só não aparecia sem a 3ª linha; agora aparece.** Testado na cópia do simulador (cliente sem `etq`): `own:true`, grupo+tipo embaixo, linha da msg só com a cidade. `PF_EXT_VER_NOVA`='4.31', zip refeito.
- v115.2680 (Vitor, pedido do WhatsApp "Cruzeta 5-12213x 04pcs albarus" marcando "⚠ pediu ALBARUS — não temos": "nas cruzetas, Albarus é a mesma coisa que Spicer" + "5-515X = ALB5-515X = ALB5-515, e se tiver XS no fim tbm é a mesma coisa" + "vale pra outras cruzetas tbm, no formato com dash"): no caminho do pedido do WhatsApp (só `index.html`, extensão não muda), **`pfExtMarcaFam`** (ALBARUS/ALBARUS-R → SPICER) usada no `pfExtMarcaBate` — marca ALBARUS pedida casa com a ficha SPICER (não avisa "não temos"; TX continua diferente, vira sugestão); e **`pfExtFichasDo`** agora procura as variações do código da cruzeta no estoque (código terminando em X/XS ou começando com ALB): tira/põe o prefixo ALB e troca X↔XS↔sem-X (`5-12213X` acha `ALB5-12213`, `5-12213XS`; garfo/Perkins sem dash-X não ganham variantes). Resolve `o.marcaOk`/`marcaPedidaFalta` → some o "⚠ pediu ALBARUS" da cotação. Regra geral pra qualquer cruzeta.
- v115.2681 + extensão **4.32** (Vitor: "toda vez q atualizar quero que venha no modo discreto e com a janela oculta"): no `whatsapp.js` os PADRÕES (quando o chrome.storage.local vem vazio — instalação/reload novo) mudaram: **`menuCor='discreta'`** (era 'azul') e **`aberto=false`** = o painel do PF vem OCULTO (só a aba "PF" na borda; clica pra abrir). O `painelAberto` guardado não reabre sozinho (o load só trata `===false`), então toda vez que recarrega vem oculto; `menuCor` guardado ('azul') ainda é respeitado (quem tem azul salvo troca 1x; instalação limpa = discreta). **Nota do bug do v2679 que "arrumou sozinho":** no WhatsApp real a `.pfwa-rowown` (3ª linha) pode transbordar por um instante na virtualização (linha de altura fixa, posição absoluta) — o WhatsApp reposiciona e some; se voltar a sobrepor de vez, reverter a `else if (s.tipo==='cliente' && (gh||tp))` do `badgesRender` pro fallback `txtFull` da 2669. `PF_EXT_VER_NOVA`='4.32', zip refeito.
- v115.2682 + extensão **4.33** BUG (print do Vitor: "L. AMARELA" caindo em cima do nome do Paulo; "apesar q não arrumou não" + "ta amultuado"): a `.pfwa-rowown` da 2679
  transbordava MESMO (não "arrumou sozinho"). No WhatsApp real a linha da lista tem ALTURA FIXA e só tem 3ª linha quando a conversa tem ETIQUETA do WhatsApp (por isso Nathalia, com
  etiqueta, mostra "PORTUÁRIO" na linha de baixo, mas Paulo/ZF, sem etiqueta, não têm onde). Revertida a `.pfwa-rowown`: o `else` do `badgesRender` (conversa cliente SEM 3ª linha
  nativa) agora faz `ln.innerHTML = gh` — só o GRUPO como etiqueta curta na linha da mensagem (antes era `txtFull` = grupo+cidade, que amontoava), cidade e tipo vão pro `title`.
  Conversa COM etiqueta continua com o grupo na linha de baixo (`.pfwa-rowgp`). **Lição: NÃO criar 3ª linha própria em linha de lista do WhatsApp — a altura é fixa e transborda.**
  `PF_EXT_VER_NOVA`='4.33', zip refeito. (Não dá pra testar fiel no sandbox; o simulador aproxima. Falta o Vitor conferir no WhatsApp real.)
- **Combinado em 09/11/2026 (revisão das ferramentas do Watidy, uma por uma):**
  · ~~**Menu em volta do WhatsApp Web = versão A**~~ **FEITO v115.2603** (ver nota acima).
  · ~~**1 Quadro (Kanban) AUTOMÁTICO**~~ **FEITO v115.2610**: colunas Novo contato → Cotando → Proposta enviada → Negociando → Fechou/Perdeu montadas pelo PF (cotação/PDF/pedido/vendas perdidas);
    arrastar só pra corrigir; cartão abre a conversa.
  · ~~**2 Disparo em massa**~~ **FEITO v115.2611** com lista montada pelo PF (📣 Chegou, promoção/marca, etiqueta/grupo, clientes sumidos), {nome}, foto opcional, limite por hora, parar; cada envio = oferta
    registrada (💡) e pula quem já recebeu a mesma oferta. Motor = fila da extensão (`pfExtEnviarLote`). O Vitor já usa disparo no Watidy e funciona.
  · ~~**❓ Ajuda "Como funciona"** na extensão~~ **FEITO v115.2608** explicando cada função em linguagem simples (pros outros usuários) — ir montando a cada função nova.
  · ~~**📌 "Vou verificar depois" → pendência AUTOMÁTICA**~~ **FEITO v115.2605** (extensão 2.2): quando a ÚLTIMA mensagem que o vendedor mandou bate `VERIF_RE` ("deixa eu ver no
    catálogo", "vou verificar/conferir/checar", "já te retorno"…), a extensão chama `verificar` → `pfExtVerificar`: cria pendência pessoal (`pp_wa_<hash>` em `pfPendenciasPessoais`,
    tela inicial) + CRM próxima ação amanhã (`crm_wa_<hash>`, ☀️ Meu dia + ficha) com o cliente + o que ele pediu (`pfExtVerifResumo` = última msg do cliente com código/"?") + os
    códigos (`pfExtVerifCods`). Dedup por hash (não duplica). Cartão verde "📌 Anotei — desfazer" (`#pfwa-vf`) → `verificarDesfazer` tira a pendência + marca o prox como feito.
    FALTA (quando o Vitor pedir): lista de frases editável + "amanhã cedo/até sexta" virando a data.
  · ~~**🤖 Avisos do cliente + Assistente de Vendas no painel**~~ **FEITO v115.2607**: a mesma caixa de avisos da cotação (`vendasAvisosCliente`: anotações, regras do Assistente, inativo, vencido, frota,
    perfil, concorrência, já ofereceu) na aba Cliente + botão 🤖 na coluna; "Abrir as regras do Assistente" no cliente.
  · ~~**Código entre parênteses = código do cliente no JBoss**, aviso quando não existe no PF~~ **FEITO v115.2604** (extensão 2.1): `pfExtQuem` calcula `codFalta` (código em parênteses no
    nome do WhatsApp que NENHUM cliente do PF tem, só quando não casou como cliente) → banner laranja no painel "📇 Código X não está no PF — cadastrar" + botão "➕ Cadastrar no PF"
    (`data-acao="cadcli"` → `pfExtAcao`/`pfExtIrTela({tela:'cadcli',cod})` → `cadFormCliente({codigo:cod},-1)`, já com o código).
  · ~~**💰 Crédito do cliente**~~ **FEITO v115.2609** (prévia `docs/referencias/credito-cliente/` aprovada "top"): o próprio vendedor lança (+ valor + motivo) e usa; **nunca vence**; extrato só-acrescenta
    (corrigir = lançamento novo / desfazer). Fluxo dele: manda a cotação com preço cheio → cliente aprova → **💰 Usar crédito** na cotação (ou no painel, cotação aberta do cliente)
    mostra o saldo e "dá pra abater até R$ X sem ficar abaixo do mínimo" (conta da liberação de preço / margem mínima da marca) → ele digita quanto → baixa ligada à cotação + texto
    pronto na conversa (padrão; print/imagem é opção): "Crédito: R$ 119,38 / Desconto neste pedido: − R$ 49,60 / Resta de crédito: R$ 69,78 / (linha em branco) / Total do pedido:
    R$ 1.714,03". Cotação que não virou pedido em alguns dias = pergunta se o crédito volta. Mostrar saldo no painel do WhatsApp, cotação e ficha do CRM. Hoje ele faz isso numa
    mensagem fixada "RESTA: 119,38" que some em 30 dias + calculadora.
  · Próximo da revisão: **3 IA** (resumir pra ficha, entender pedido solto, melhorar texto, ler resposta do fornecedor) — falta decidir; depois os outros ícones do Watidy
    (agendar, fluxos/chatbot, filtros, respostas rápidas, follow-up, variáveis, +4 apps).
- v115.2595 BUG (conferência das mudanças de 07/11 feitas de outra conta): o "✅ Lançar no mapa" da 📥 Resposta do fornecedor (`pfRespFornLancar`) SUBSTITUÍA o que já estava digitado pro fornecedor (item com 2 marcas virava 1; IPI/ICMS/ST sumiam). Agora mesma marca = atualiza só preço/prazo (impostos ficam), marca nova = mais uma linha, "não tem" só marca sem preço digitado (senão avisa); a prévia mostra "já no mapa: R$ … MARCA" (`pfRfCasar` → `r.antes`). Testado com IA simulada (Playwright). Resto da 2592–2594 conferido: sintaxe ok, zip 1.7 = arquivos da pasta, simulador sem erro.
- v115.2596 **💡 Ofertas e respostas + 📢 Status do WhatsApp** (Vitor: "às vezes esqueço se já ofereci algo pro cliente… não quero falar a mesma coisa" + "salvar a resposta do
  cliente daquele item ou linha" + "a questão do status também, amanhã quero começar a usar"; prévia `docs/referencias/whatsapp-crm/`). Extensão **1.8** (zip refeito).
  · Ofertas (PF, bloco perto do pfExtAcao): `pfOfAlvos(texto)` = peças (código que existe no estoque, `vendasBuscaIndiceGet`; ks c:/f:/m:), famílias (`PF_NC_FAMILIAS` testadas a partir de
    cada palavra, sem FERRAMENTAS DE CORTE/FIXAÇÃO) e marcas (`pfOfMarcas`: marcas que aparecem 3+ vezes em cotações/pedidos). `pfOfConversa(k,msgs)`: mensagem SUA com `PF_OF_RE`
    (aproveita/leva também/temos/promoção/chegou…), alvo que o cliente NÃO pediu antes, já respondida e não salva (`of.h` = hash) → cartão na extensão com a resposta sugerida
    (`pfOfSugResp`, `PF_OF_RESP_RE`). `pfOfSalvar` = evento **`oferta`** no pfCrmEventos {of:{h,alvos,resp,motivo,msg,canal}} (+ `nc` pro 🚫 Não compra quando é família/marca;
    "vai pensar"/lembrar = `prox`). `pfOfDoCliente(k,c)` junta: ofertas, 📣 Chegou (origem chegou + refs), 💬 Perguntei (nc), itens `it.oferta` das cotações; código comprado em até 90 dias
    = ✔ comprou. `pfOfChecar(k,texto)` = ⚠ "você já ofereceu" enquanto digita (180 dias). Onde: extensão (cartão `#pfwa-of`, aviso `#pfwa-ja` em cima da caixa, bloco "💡 Já ofereci"
    no Cliente/Histórico), ficha do CRM (`pfOfBlocoHtml` + registrar à mão `pfOfManualSalvar`; linha do tempo com pílula), cotação (`pfOfAvisoCotacao` na caixa de avisos, etiqueta
    `pfOfEtqItem` no item e no 💡 Ofereça também). "Não é oferta" na extensão = ignorado só neste navegador (`ofIgn`).
  · Status (`pfStAbrir(tipo)`, Ferramentas → 📢 Status do WhatsApp e botão no 📣 Chegou): imagem 1080×1920 em canvas (`pfStDesenhar`: 📣 chegou 3 dias / ⭐ destaque com códigos e preço
    opcional / ✍ texto; cor e rodapé em `pf_st_prefs`), ⬇ Baixar / 📋 Copiar / 📢 Postar → postMessage 'status' → ponte → fundo (`statusPend`, abre o WhatsApp Web) → whatsapp.js
    `postarStatus`: botão Status → ＋ → coloca o arquivo no input[type=file] → legenda → PARA (o Vitor aperta enviar). Falhou = baixa a imagem e explica o caminho à mão. **Seletores do Status
    só testados no simulador** (botão "📢 Status" e conversa "💡 Oferta" no `simulador.html`) — se o WhatsApp real não achar, ajustar `botaoStatus`/`botaoAddStatus`/`inputImagem`/`caixaLegenda`.
- v115.2694 + extensão 4.36: 🧪 **Testar na conversa aberta** na config da Saudação automática (`autoTestar`/`autoDiag`/`autoNaAberta(force)`): diz qual regra barra o envio (ligada, horário, última msg do cliente, min de espera, 1ª vez do dia, é cliente do PF, caixa vazia…) e manda a msg de teste forçando. "📥 Importar contatos" e "📞 Buscar números" saíram do rodapé → ⚙️ Configurações → 📇 Contatos.
- v115.2695 + extensão 4.37 (etiquetas da lista de conversas): **grupo = opção D** (`pfwa-gdot` pontinho da cor + `pfwa-gnm` nome cinza; `badgesRender`). **Esconde a etiqueta NATIVA do WhatsApp de vez** (`CFG.waEtqOff`): além da linha 3 (via principal), rede de segurança que varre a linha e esconde o chip com `background` inline, depois do nome, curto, que não é avatar/não-lidas. **Selo "Gueri"** (`pfwa-gueri`, cliente que compra com NF baixa) ao lado do nome: `cad.gueri` (`pfExtGueriAplicar`), vai em `pfExtSituacaoDe`/`pfExtSvInfo`/`pfExtSugItem`, toggle "💳 Gueri" no 👤 Salvar contato (`svGueri`). Prévias `docs/referencias/whatsapp-etiquetas-lista/` (5 opções em `scratchpad/etiquetas`). FALTA (prévia aprovada, próxima entrega): **⚡ resposta rápida automática** — a extensão lê a msg do cliente, bate com os Atalhos de Texto do PF (gatilhos "quando o cliente disser…"), põe um selo só com o raio ⚡ no balão (igual ao 📄 de código) e clicar envia; preview em `scratchpad/msgrapida` (modo claro).
- v115.2696 + extensão 4.38 **⚡ Resposta rápida no balão** (Vitor: "quando o cliente pedir algo q tiver na msg rapida, a extensão identifique, apareça a etiqueta parecida com a q identifica código, pra eu clicar e já enviar" + "só com o raio" + "totalmente interligado com os atalhos do PF" + "pensando se seria bom conferir antes de enviar"; prévia `scratchpad/msgrapida` modo claro): a extensão manda a ÚLTIMA msg do cliente (`respRapidaAchar`) e o PF acha os **Atalhos de Texto** que combinam. Matcher `pfRrAchar`/`pfRrGatilhosDe`/`pfRrBate`: gatilhos = `atalho.gatilhos` (se tiver) senão palavras do NOME (≥4, menos `PF_RR_STOP`) + sinônimos `PF_RR_SIN` (endereço, pix/banco, horário, prazo, frete, catálogo, garantia) quando a chave aparece no nome; `pfRrAplicar` aplica as variáveis do cliente; score ≥3. Extensão (`rrVigiar`/`rr2Abrir`, CFG `rrselo`): selo roxo só com ⚡ (`.pfwa-rrselo`, à direita do balão, acima do 📄) no ÚLTIMO balão do cliente que casa; clicar abre popover `#pfwa-rr2` com cada resposta (texto inteiro pra conferir) + "✍️ Pôr na caixa (conferir)" (principal) e "📤 Enviar" (`rr2Enviar` escreve e clica enviar; `rrUsou`→`pfRrUsou`). Cache por msg. Atalho novo com gatilho → o próprio nome já casa; gatilho explícito = campo `gatilhos` no atalho (editor ainda sem o campo). Testado no simulador. PF_FUNCOES: pendente.
- v115.2697 + extensão 4.39 (etiquetas da lista — print real do Vitor: "único q tá certo é o da Geisa/Valdir; Alisson o grupo tá no lugar errado; Celso não grava"): **3ª linha própria pra TODO cliente** (`badgesRender`): grupo + tipo numa linha embaixo da mensagem DENTRO da coluna de conteúdo (`ancComum(tit, prev||unr)`), reaproveitando a linha da etiqueta nativa quando existe (`.pfwa-row3u`) ou criando uma nova (`.pfwa-row3`, cresce a conversa como a Geisa) — não joga mais o grupo na linha da mensagem (a 📍 cidade fica na linha da mensagem). **BUG "não grava" (Celso)**: a lista só re-perguntava as situações quando a lista de NOMES mudava; agora o `svSalvar` zera `sitSig` e chama `carregarSituacoes()` depois de salvar. **Selo "Fat. SP"** (`pfwa-fatsp`, azul, faturar por SP/matriz): `cad.fatSp` (`pfExtFatSpAplicar`, em `pfExtSituacaoDe`/`pfExtSvInfo`/`pfExtSugItem`), toggle "🧾 Faturar por SP" no 👤 Salvar contato (`svFatSp`), ao lado do Gueri. Testado no simulador (João sem etiqueta nativa = 3ª linha criada, igual à Geisa).
- v115.2699 + extensão **4.40** BUG (print do WhatsApp real: "nomes montoados" — CARDAN CAXIAS em cima do RS Tork): a `.pfwa-row3` criada pela 2697 transbordava, igual à 2679/2682.
  Conversa SEM a linha da etiqueta nativa NÃO ganha linha nova: grupo curto na linha da mensagem (`ln.innerHTML = gh`), cidade + tipo no title. Com etiqueta nativa continua
  reaproveitando a linha dela (`.pfwa-row3u`). **2ª vez: NUNCA criar linha na lista de conversas do WhatsApp.**
- v115.2700 BUG (print: "rogerio e celso. não está salvando os grupos… entenda o motivo"): o grupo ERA gravado, mas no cadastro escolhido no 👤 Salvar contato; a lista
  achava o cliente por outro caminho e mostrava outro cadastro. Causas: 1) o "(636)" do nome do WhatsApp batia também com o CÓDIGO DO PF 000636 (outra empresa) antes do
  Código JBoss — `pfExtPorCodigo` procura o codJboss em TODOS os clientes e só depois o código do PF; 2) telefone/nome ligado antes a outro cadastro ganhava da ligação
  gravada — `pfExtLigadoK` (pfContatosWhats_v1: telefone, senão nome exato, mais novo) agora vem PRIMEIRO no `pfExtAcharK` e no `pfExtQuem`; 3) grupo CRIADO na extensão
  ("➕ grupo", guardado como texto) não aparecia na etiqueta (`gcs` só aceitava os 6 grupos base) — agora entra em cinza. Etiqueta na linha da mensagem sem etiqueta nativa = limitação da 2699.
- v115.2701 + extensão **4.41** BUG ("de novo essa merda não fica gravado as msg q coloco… não sei se é qnd atualiza" — Minhas frases da saudação): 1) o `autoGravar` podia rodar ANTES de a
  config do chrome.storage carregar e gravava o PADRÃO por cima (navegador e PF) — agora espera (`autoCarregado`/`autoGravarDepois`, declarados ANTES do `get`: no simulador o callback volta na hora); 2) toda
  gravação interna (conversa enviada, etiqueta) mudava o `AUTO.ts` e subia pro PF — agora o ts só muda quando a CONFIG muda (`autoJ`/`autoUltJ`) e só sobe pro PF depois de ler a do PF (`autoCfgPend`);
  3) comparação usa a data da config (`r.cfg.ts`), não a hora em que o PF gravou; o PF não troca por uma mais velha; 4) textarea grava enquanto digita (input, 700 ms). PF: `pfWhatsAutoCfg_v1` junta
  usuário por usuário na sync (`pfMergeSyncValue` + cópia do worker), o mais novo de cada um vence.
- v115.2702 + extensão **4.42**: 1) BUG ("veja pq não foi a msg" — 🧪 Testar: "não achei a última mensagem na tela" com o "Bom dia 10:28" aparecendo): `ultimaMsg` só achava `.message-in/.message-out`;
  agora `msgLinhas` cai pras linhas `[data-id]` (true_ = sua, false_ = do cliente, `msgEhMinha`), a hora aceita caracteres invisíveis (`horaFolha`) e o 🧪 mostra o que achou (`_ultDiag`). Testado no simulador
  com e sem as classes. 2) ("tente. quero sempre a etiqueta do whats escondida"): `CFG.waEtqOff` sempre true (saiu do ⚙️). Ao salvar cliente pelo 👤, depois do `waSalvarNome`, `waEtiquetar` põe a
  etiqueta do WhatsApp Business `WA_ETQ` (padrão "Cliente PF", chrome.storage `waEtqNome`) — menu da conversa → "Etiquetar conversa" → marca → Salvar — pra o WhatsApp abrir a 3ª linha (grupo + tipo).
  Sem a etiqueta criada no WhatsApp = avisa pra criar 1x. **Seletores do menu/diálogo de etiqueta NÃO testados no WhatsApp real** (o simulador não tem).
- v115.2703 + extensão **4.43** BUG (print do 🧪 Testar com a 4.42 instalada: "nenhuma mensagem achada na conversa"; e o selo 📄 aparecia nas mensagens DO VITOR): o WhatsApp
  de hoje não tem `.message-in/.message-out` nem `data-id` true_/false_ nas mensagens — a extensão achava que tudo era do cliente. Agora `msgLinhas` cai pras linhas
  `#main [role="row"]` com hora/texto e `minhaEl(el)` (usado no lerMensagens/msgsPedido, selo 📄, ⚡ resposta rápida, resposta do fornecedor, "1ª vez do dia") decide
  "é minha" por: classe > data-id de MENSAGEM (`true_…@…_id`; o id da CONVERSA no cabeçalho, sem o _final, era pego por engano) > ✓/✓✓ (`MSG_TICK`) > balão do lado
  direito do `#main`. Antes (print do mesmo dia): o Vitor estava rodando uma extensão ANTIGA (cabeçalho sem v/⚙️/❓, painel aberto, etiqueta do WhatsApp aparecendo,
  botões por cima do PDF) — remover todas em chrome://extensions e carregar a pasta nova.
- v115.2704 + extensão **4.44** BUGs (prints do 🧪 Testar no WhatsApp real: "veio para a caixa isso e não enviou… a msg está errada" — texto 2x na caixa): 1) `escreverNaCaixa`
  colava (paste) e, como o WhatsApp novo trata o colar DEPOIS, achava que não tinha entrado e escrevia de novo com insertText → agora insertText PRIMEIRO e só cola se não entrou
  (nunca os dois). 2) não achava o botão de enviar → `botaoEnviar` procura também aria-label/ícone com "enviar/send" e `enviarAgora()` (botão ou Enter na caixa) na saudação, ⚡ resposta
  rápida e respostas dos comandos. 3) ("cliente falou pix e apareceu endereço… onde eu configuro?"): editor do Atalho de Texto ganhou **"⚡ Quando o cliente disser no WhatsApp"**
  (`atalhoNovoGatilhos` → `gatilhos[]`; com palavras escritas, `pfRrGatilhosDe` usa SÓ elas); sinônimos do endereço sem "retirar/onde é" ("vai retirar" puxava o endereço).
- v115.2705 BUG ("do Celso ainda não tá salvando" — conversa "Celso Durante - MG da Costa (636) SP", etiqueta só "cliente do PF"): o 👤 Salvar contato gravava o nome NOVO montado
  e, quando o WhatsApp não renomeava, a lista (com o nome antigo) não achava a ligação gravada e caía no "(636)" de outro cadastro (sem grupo/cidade). O contato agora guarda
  também `nomeWa` (o nome que o WhatsApp mostra) e `pfExtLigadoK`/o salvar comparam por `pfExtNomeAN` (só letras+números). Vale pra salvar de novo — o que já foi salvo antes não tem nomeWa.
- v115.2706 + extensão **4.45** BUG ("Bom dia, Fabio! Ja te chamoBom dia, Fabio! Ja te chamo" — a mesma frase 2x, não eram as 2 frases juntas): no WhatsApp de hoje o insertText também
  entra na caixa só um instante DEPOIS; a 4.44 achava que não tinha entrado e colava (paste) na hora → 2x. `escreverNaCaixa` agora espera 400 ms e só cola se a caixa continuar sem o
  texto. O 🧪 Testar usa a mesma trava da automática (`autoOcup`), pra não rodarem juntos. Testado no simulador imitando a demora (80 ms): frase 1x.
- v115.2707 + extensão **4.46** BUG ("só mandou pra esse contato quando eu abri a msg… pq eu tava com a janela aberta"): o "📂 Também nas outras conversas" só abria a conversa
  esperando depois de 1 min SEM MEXER o mouse no WhatsApp (mousemove contava) — trabalhando nele, nunca acontecia. Agora `autoLivre()`: 20 s sem digitar/clicar (`autoUltAcao`:
  keydown/mousedown/paste/input; mouse e rolar não contam) + caixa vazia, ou WhatsApp em outra aba (`document.hidden`). Não testado no WhatsApp real.
- v115.2708 + extensão **4.47** (prévia `docs/referencias/whatsapp-automaticas/previa.png` aprovada): **mensagens automáticas** — ⏰ AVISOS PROGRAMADOS `AUTO.avisos`
  [{id,ic,nome,on,dias semana|sabado|fds|todos,ini,fim,txt}] (padrão Almoço 12–13 / Fora do expediente 18–08 / Fim de semana, todos desligados; `autoAvisoAtual`: com 2 valendo
  ganha o de horário MAIS CURTO; status manual (reunião/ausente/férias) passa na frente; `autoAusente` devolve 'av:<id>', `autoInfo`/`autoDesde`/`autoPer` = ícone/nome/período;
  1 mensagem por conversa por período); ☀️ `saud1a` (sem "bom dia" se já falou hoje — `autoVars`/`autoAbertura(nm,sOk,tom)`); ✋ `trava30` (não manda se você escreveu nos
  últimos 30 min, `autoEscreviRecente`, só na saudação de espera); 🎩 INTIMIDADE formal/normal/próximo por PESSOA (`pfContatosWhats_v1.intim`, `pfExtIntimDe`/`pfExtIntimSet`; vem
  no `quem` e no `situacoes`; marca no 👤 Salvar contato `svIntim` com sugestão pela conversa `svIntSug` ou no botão direito) → `autoTom`/`autoContexto(u,tom)`, frases por tom
  `AUTO.frasesTom`; `AUTO.nunca` = conversas que nunca recebem automática. **🖱️ BOTÃO DIREITO** (permissão `contextMenus`, `fundo.js` `cmCriar`/`cmVis`; o whatsapp.js avisa
  onde foi o clique `cmAvisar`/`cmQual` e faz a ação `cmExec`): seleção = 🔎 Ver no PF (Alt+B) / ➕ Pôr na cotação de hoje / 📄 Cotar só esse; mensagem = Cotar / Lembrete /
  Salvar como resposta rápida / Anotar na ficha / Lançar no mapa (fornecedor); imagem = 🤖 Ler com IA e cotar (`pfExtCotarImg`, PF_PED_PROMPT) / Lançar no mapa; conversa = Abrir
  ficha (`fichaNome`) / Trocar grupo/tipo / Intimidade / 🔕 liga-desliga automática. **🔎 Alt+B no WhatsApp** (`abAbrir`/`#pfwa-ab` → `pfExtAltB`: códigos do texto selecionado
  pelo `pfExtLerPedido`, marcas com saldo e preço do cliente, Componentes Cardan, 🔗 Monta com clicável → `ccAbrirDoLink`; Abrir no PF = Alt+B do PF). **➕ Pôr na cotação de hoje**
  (`pfExtCotHoje`): cotação do cliente aberta na tela > a dele criada HOJE > nova. Simulador: `window.__pfOnMsg` simula o clique do menu.
- v115.2709 + extensão **4.48** (prévia `docs/referencias/cotacao-ideias-1211/` aprovada: "manda bala q vou testar"; bloco antes do `vendasAbrirMenuLinha`):
  **⚙️ Regras só desta cotação** — botão na barra azul (amarelo quando tem regra ligada) → `pfCotRegrasAbrir` (`pfCotRegJan`): só marca(s) / não cotar marca / só com saldo /
  sempre a mais barata / margem desta cotação (`v.margem` troca e volta pra `margemAntes` ao desligar). Guardadas em `v.regrasCot` (vai no salvar/abrir da cotação) e aplicadas
  DENTRO do `pfVR2Aplicar` (antes da cotação enxuta) — valem onde o Assistente vale. Faixa amarela `#vendasRegrasCotBox` (`pfCotRegrasFaixaHtml`: mudar / desligar /
  reaplicar `pfCotRegrasReaplicar`, que tira com confirmação os itens que não seguem). **🔀 Trazer outras marcas** — botão direito no item (`vendasOutrasMarcasMenuHtml`) →
  `vendasTrazerOutrasMarcas(i)`: fichas do MESMO código (só letras+números) de marcas que não estão na cotação, com saldo primeiro, tirando bloqueio do Assistente e regras
  da cotação; entram logo abaixo (`it.outraMarca`, etiqueta "↳ outra marca"); `pfCotSelRemap` acerta as marcações de Selecionar/PV. **⇄ Trazer de outra cotação** — botão
  na barra dos itens (`vendasTrazerBtnHtml`) → `pfTrazAbrir`/`pfTrazRender` (`pfTrazJan`; mesmo cliente primeiro, busca por nº/cliente; item já em pedido não sai) →
  `pfTrazTrazer`: mesmo código+marca aqui = soma qtd; preço diferente = "usar o de lá" (vendaOverride) / "manter o daqui"; salva esta (pra ter o nº) e tira da origem
  gravando `c.transferidos` [{cod,marca,qtd,para,em}] (faixa "⇄ N itens foram pra #X" na de origem) + aba aberta da origem. Etiqueta "⇄ veio da #N" (`it.veioDe`).
  **🏭 Fornecedores por tipo de produto** — cadastro do fornecedor ganhou "🏭 Trabalha com" (`tiposProd`, chips = `PF_NC_FAMILIAS`); Mapa: tipo do item `pfMapaTipoItem`
  (descrição → família), `pfMapaTipoAutoLigar` (no `mapaStep1`, 1x por item `it.tipoAuto`) liga os fornecedores do tipo; painel "SUGERIDOS PELO TIPO DE PRODUTO"
  (`pfMapaTipoPainelHtml`, toggle `pfMapaTipoToggle` só nos itens daquele tipo); etiqueta do tipo na coluna Fornecedores. **🔍 Códigos parecidos** — botão na busca geral
  dos Componentes Cardan (`pfParecidosBtnHtml`, azul com contorno amarelo quando não achou nada) → `pfParecidosAbrir` (`ccParecJan`): `pfParecidos(cod)` procura no Cardan
  (código, similar, substitui, conversões, equivalentes) e no cadastro de produtos (`pfParecidosIdx`, 60 s) — 1 caractere trocado/a mais/a menos, 2 invertidos, X/XS/sem X,
  ALB (`pfParecidosComo`); "é esse" = busca geral com o código (ou Alt+B fora do Cardan). WhatsApp: item não achado no 📄 Cotar traz `o.parecidos` → chips "🔍 seria:"
  (`parecHtml`/`parecUsar`) e a resposta vira "não localizei, não seria o X?".
- v115.2710 BUG (pedido no WhatsApp "3-40-1571tx / 250-53-11tx / 3-28-537 tx / 3-28-537 albarus": "TX puxou no código, mas é a marca"): 1) sufixo da MARCA grudado no fim de código
  de cardan com traço = marca (`PF_COD_SUFIXOS` [{s:'TX'}] + `pfCodSufixo`: base com traço, começando com número, 3+ dígitos — 5-280X/3-3-1601KX1 não mudam). No WhatsApp
  (`pfExtLerPedido`: código sem o TX + `codCli` + `marcaPed` TX) e na cotação (`vendasAdicionarItem`: só quando o código COM o TX não existe no estoque; fica só a ficha da marca TX
  se tiver). 2) marca escrita logo DEPOIS do código sem quantidade ("3-28-537 tx" e "3-28-537 albarus") vira `marcaPed` e cada marca é um item (`pfExtMarcaConhecida`:
  `PF_EXT_MARCAS_FIXAS` + `pfOfMarcas`; antes o 2º era jogado fora como repetido). Sufixo novo → linha no `PF_COD_SUFIXOS`.
- v115.2711 + extensão **4.49** (prints do WhatsApp real): 1) ("não ficou bom ali, quando vou clicar abre os emojis") o selo ⚡ da resposta rápida ficava em cima do balão,
  onde o WhatsApp mostra o botão de reagir — agora fica do lado de FORA, embaixo (`bottom:4px`, z 30), logo depois do selo 📄 quando tem (`left` pela largura dele), e
  pointerdown/mousedown/mouseover param nele (não chegam no WhatsApp). 2) ("está com as etiquetas do whats" — RS Tork, cliente sem grupo/tipo, com "CARDAN"): a linha da
  etiqueta nativa só era escondida em cliente com grupo ou tipo; agora o `badgesRender` esconde a linha que vem depois da mensagem em TODA conversa (cliente, fornecedor
  e contato fora do PF), logo depois do `rowLimpar`.
- v115.2712 **📈 Relatório de quantidade de cotações — IDEIA ANOTADA** (Vitor, 12/11: "anota aí… relatório de quantidades de cotações, horários que tem mais cotações,
  dias, meses… não sei onde vai ainda, mas precisa ter"): linha no `PF_FUNC_IDEIAS` (💡 Ideias pro futuro). NÃO feito. Base já existe: cotações em `partsflow_cotacoes_v1`
  (`data` = criação, `atendenteEmail`, `clienteObj`, `tempoAtivoSeg`). Lugar a decidir (Gestão / Ferramentas / Painel de Clientes) → mostrar prévia antes.
- v115.2713 + extensão **4.50** BUG (print do Juninho - Adipel: "ainda não está salvando" — marcou Revenda + L. Amarela e na lista só aparecia o grupo): conversa SEM a linha
  da etiqueta nativa (a `waEtiquetar` não conseguiu pôr a "Cliente PF") mostrava só o grupo e o TIPO ia pro title (invisível). Agora a linha da mensagem mostra
  "● L. Amarela · 🏪 Revenda" (só tipo = cidade · tipo); cidade continua no title. Os dados já estavam gravados no PF.
- v115.2714 (Vitor: "testa direito isso aí, pra eu não perder tempo"): simulador ganhou o caso do Juninho - Adipel (266) — cliente do PF sem etiqueta do WhatsApp e
  sem grupo/tipo —, o PF de mentira GUARDA o que o 👤 Salvar contato manda (`SIT_DIN`, a lista passa a mostrar) e o menu do WhatsApp Business (setinha ⌄ da conversa →
  "Etiquetar conversa" → janela com as etiquetas → Salvar, `simMenuEtq`/`simDlgEtq`). Teste de ponta a ponta (`t2713.js` no scratchpad): antes "🤝 cliente do PF";
  depois de salvar Revenda + L. Amarela a extensão põe a etiqueta "Cliente PF" e a 3ª linha mostra "● L. Amarela · 🏪 Revenda". No WhatsApp REAL o menu pode ser diferente.
- v115.2715 BUGs (prints da RS Tork: "tá exibindo uma que excluí" + "2 cotações 45" + "leu TX no código" SPL250-1TX + "mandei o pedido e não atualizou as quantidades"):
  1) excluir cotação na lista tirava pelo NÚMERO (apagava as duas #45) e sem marca → a sync trazia de volta. Agora `pfCotExcluir(c)` grava o id em
  **`pfCotacoesApagadas_v1`** (lista que só cresce, 3 listas da sync) e a LEITURA esconde (`pfCotSemExcluidas`, dentro do `pfDemoCotSemApagados` no pfRawGetItem).
  2) número repetido (2 aparelhos pegam o mesmo nº): `pfCotNumDupArrumar` (no começo do `vendasAtualizarLista`) dá o próximo nº pra mais NOVA (`numAntes` guarda o antigo).
  3) `pfCodSufixo` aceita base começando com SPL (SPL250-1TX = TX SPL250-1) e `pfExtFichasDo` procura SPL250-1X / SPL-250-1X. 4) `pfExtLerPedido`: quantidade solta
  na linha com 1 código só ("02 2055005", "2055005 - 2", "2055005 (2)"); "dia 14", horas, R$ e decimais não contam. "04pcs albarus" sozinho na linha de baixo continua sem código (já era assim).
- v115.2716 + extensão **4.51** ("não mostra endereço" — print da lista: Juninho - Adipel com "● L. Amarela · 🏪 Revenda" mas SEM a cidade): na lista de conversas, conversa de cliente SEM etiqueta nativa do WhatsApp (sem 3ª linha) mostrava só grupo+tipo na linha da mensagem e jogava a cidade pro title (invisível). Agora a cidade vai JUNTO na frente ("📍 Dourados-MS · ● L. Amarela · 🏪 Revenda"), nos 2 ramos sem 3ª linha do `badgesRender` (`cityHtml` prependado); `.pfwa-rowln` corta com reticências (NÃO aumenta a altura da linha — lição das v2679/2682). Conversa COM etiqueta nativa continua com cidade na linha da mensagem e grupo/tipo na 3ª linha (Nathalia). `PF_EXT_VER_NOVA`='4.51', zip refeito.
- v115.2717 BUG (print de conversa do WhatsApp colado no "Subir lista / colar print" da cotação: "carregou errado" — "GARFO 90-28-27", "CRUZETA 5 515X" sem achar nada): o
  `vendasLerArquivo` usava o código da IA cru. Agora `vendasCodDoPrint` tira o nome da peça na frente (GARFO/CRUZETA/PONTEIRA/LUVA/TERMINAL/FLANGE/ROLAMENTO/RETENTOR/FILTRO…),
  junta "5 515X" = 5-515X; sem achar tenta o TX/CAR (`pfCodSufixo`/`pfCodPrefixo`) e as variações de cruzeta (`pfExtFichasDo`: X/XS/ALB); `codigoOriginal` = código do cliente.
  O pedido à IA diz pra mandar só o código. Teste com os 12 itens do print (IA e estoque de mentira, `t2717.js`): todos achados.
- v115.2718 + extensão **4.52**: 1) BUG ("pq está mandando eu instalar a extensão de novo, pra enviar pelo whats?" — Mapa, etapa 2, no 🖥️ modo monitor): no modo monitor o PF roda
  DENTRO de um iframe e a ponte (`ponte.js`) só entrava na página de fora → o PF nunca via o `data-pf-ext`. Manifest: ponte com **`all_frames: true`**; o `fundo.js` reinjeta com
  `allFrames`; na ponte só o quadro que É o PF (`data-pf-app="1"`) responde ping/quem/acao (a moldura `#pfMonFrame` fica quieta). Testado com a extensão carregada (`t2718.js`): no
  monitor o iframe tem ext=4.52 e `pfExtTem()` = true, e o `acharPF` do fundo acha a aba. 2) ("quando eu fizer uma cotação pelo whats, quero que puxe o nome do comprador e coloque
  na cotação"): a extensão manda `pessoa` (`pessoaComprador()`: só quando o nome da conversa é "Pessoa - Empresa", = `svNomeBase`) no abrirCot e no cotHoje → `pfExtCompradorGuardar`
  (3 min) → `pfExtCompradorAplicar` põe no COMPRADOR (maiúscula) da cotação DESSE cliente que abrir/atualizar (pfExtAbrirCot/pfExtAtualizarCot/pfExtCotHoje), só se estiver vazio.
- v115.2719 (print da janela 🧩 dizendo "não está instalada" no 🖥️ modo monitor, PF já na 2718 mas a extensão ainda era a antiga): extensão até a 4.51 só entra na página de FORA
  da moldura. `pfExtVersaoTopo()` lê o `data-pf-ext` da moldura (mesmo endereço) → a janela diz "⚠ A extensão 4.51 está instalada, mas no modo monitor só funciona a partir da 4.52…"
  e o link do Mapa vira "⚠ Atualizar a extensão pra 4.52". Com a 4.52 instalada, nada disso aparece.
- v115.2720 (Vitor: "se uma empresa tiver mais de um contato, vai pra quem?" → "o ideal é quem estiver como vendedor no cadastro do fornecedor" + "se pegar o primeiro e-mail,
  vai que é o e-mail da NF"): o mapa (e-mail e WhatsApp) vai pros contatos do fornecedor com cargo VENDEDOR/VENDAS (`pfFornVendedores`: /vend/ no cargo). E-mail = os dos vendedores
  juntos (`pfFornEmailCot`, usado nos 4 lugares que montam o `cotFornecedores` e no `mapaEmail`); WhatsApp = 1 mensagem por vendedor com número, chamado pelo nome
  (`pfMapaEnvDestinos`, `pfMapaEnvTexto(fid,nome)`); 2+ vendedores no e-mail = "pessoal do Comercial" (`pfFornNomeCot`). Sem vendedor marcado = e-mail/telefone principal, como antes.
  A confirmação do "Mandar pra todos" lista "fornecedor → pessoa número". O estado da linha do mapa = o melhor entre os vendedores dele.
- v115.2721 + extensão **4.53** BUG ("essa merda nunca responde certo. só manda se eu abrir a conversa" + "quero que mande se eu estiver falando com outra pessoa, ou se estiver em outra
  tela"): 1) o 📂 "Também nas outras conversas" esperava 20 s sem tecla/clique — conversando com outra pessoa nunca mandava. Agora `autoLivre`: WhatsApp em outra aba/janela/programa
  (`document.hidden` / `!document.hasFocus()`) = manda; na tela = no 1º respiro (3 s sem tecla/clique; 8 s com texto na caixa — o WhatsApp guarda o rascunho); clicou/digitou no meio = para
  e volta pra sua conversa (`t0`), 'input' saiu da contagem (o próprio envio contava). 2) Em outra tela o Chrome segura os relógios da aba (1x/min) e o `esperar` desistia de abrir a
  conversa: `dormir` com a aba escondida espera pelo fundo da extensão (`{t:'dormir'}` no fundo.js) e `esperar` usa `dormir`. 3) Registro "📂 Outras conversas — o que aconteceu"
  (`autoLog`) na tela da saudação: nenhuma esperando (com motivo por conversa: hora não achada, chegou agora, já mandei), esperando o respiro, mandei/não mandei, parei. Testado no
  simulador (`t2721.js`/`t2721b.js`: digitando = espera; parou = manda pro Tork e volta pra BR Rolamentos; aba escondida = manda). Alt+B do WhatsApp: resposta sem lista de itens = "aba do
  PF antiga, dê F5" (antes dizia "Não achei código" — o PF de hoje acha 5 515x = 5-515X, testado).
- v115.2722 + extensão **4.54** ("faz o que tiver nas pendências"): 1) **💬 Mandar o mapa pelo WhatsApp com conferência e andamento** (prévia `docs/referencias/mapa-whats-todos/`
  A+B; capturas `feito-conferencia.png`/`feito-andamento.png`): `pfMapaEnvWhatsTodos` abre a janela `pfMwJan` (`window._pfMw` {fase conf|prog, L:[{fid,fn,nome,tel,n,texto,sel,ja,sem,go,st}]},
  `pfMwRender`): 1 linha por vendedor (`pfMapaEnvDestinos`) com caixinha, nº de itens (`pfRfItensDoForn`), telefone e "▸ ver mensagem"; quem já recebeu vem desmarcado, sem WhatsApp = aviso.
  "💬 Mandar pra N" (`pfMwMandar` → `pfExtEnviarLote`, mais de 5 = `pausaSeg` 20) vira o andamento (barra, ✔ enviado / ⏳ mandando / na fila / ✖ não foi, ⏹ Parar `pfMwParar`,
  Fechar continua). O 💬 de cada linha continua pelo `pfMapaEnvWhatsExt`. 2) **📥 resposta do fornecedor**: conversa de fornecedor com mapa esperando e a última mensagem DELE = selo azul
  "📥 lançar no mapa N" no balão (`rfVigiar`, `.pfwa-rfselo`, clique = `respFornIr` → acao `respForn`, o mesmo do botão do cartão) + aviso na barra 🗂️ (acao `fornRespondeu` →
  `pfFornRespAviso` → `pfMapaCotEventoAdd` tipo `whats`, id 'wa|mapa|fid|dia', porEmail vazio; também pela LISTA: fornecedor com mapa e mensagem não lida, `sitCache.mapaId/fid` vindos do
  `pfExtSituacaoDe`). Liga/desliga ⚙️ `rfselo`. BUG junto: no `pfMapaCotEventoAdd` a conferência de aviso repetido estava DENTRO do comentário da v115.2510. 3) PF_FUNCOES: "Resposta rápida no
  balão do WhatsApp" e "Mapa pelo WhatsApp". 4) Prévia do 📈 relatório de quantidade de cotações (aba nova da Gestão) em `docs/referencias/relatorio-cotacoes/previa.png` — esperando o Vitor.
- v115.2723 ("vasculhe erros e procure ideias… me apresente amanhã"): varredura de código "engolido" por comentário na mesma linha + ~40 telas/janelas abertas com a demo
  (script `varre.js` no scratchpad). BUG: em Máquinas → Peças de manutenção o `if(!its.length&&tid==='outros')return;` estava dentro do comentário da v115.2314 (bloco "Outros (0)"
  vazio). Relatório com erros e 10 ideias em `docs/referencias/varredura-1311/relatorio.md`. **Ao comentar uma linha minificada, pular linha antes do código seguinte.**
- v115.2724 + extensão **4.55** BUG (print do 👤 Salvar contato do Juninho - Adipel: "entrei, desmarquei, salvei, mas ainda continua aqui"): desmarcar TODOS os grupos mandava
  `grupos:[]` e o `pfExtSalvarContato` só gravava grupos com a lista cheia (`gs.length`). Agora a extensão manda `gruposMexeu` (`svGrpMexeu`, ligado no `svGrupoSet`, zerado no `svAbrir`)
  e o PF grava a lista vazia (tira os grupos) quando ele vem. Testado (`t2724.js`): L. Amarela → desmarcado = grupo vazio no cadastro e na etiqueta. Posição: a conversa SEM etiqueta
  nativa do WhatsApp não tem 3ª linha (altura fixa) → grupo/tipo ficam na linha da mensagem; a 3ª linha só aparece com a etiqueta "Cliente PF" criada no WhatsApp Business (`waEtiquetar`).
- v115.2725 + extensão **4.56** (print do "Adicionar à lista" do WhatsApp: "agora na vdd é listas né?"): o WhatsApp Business trocou Etiquetas por LISTAS (botão "Adicionar à lista"
  no cabeçalho da conversa, caixinhas + "Nova lista"). `waEtiquetar` tenta primeiro `waListaPeloCabecalho`: abre o botão, marca a lista "Cliente PF" (`waTxtExato` + `waCaixaDe`); sem
  a lista, cria pelo "Nova lista" (campo dentro do `[role=dialog]`, botão "Criar lista") e marca. Sem o botão = jeito antigo (`waEtiquetarAntigo`, menu "Etiquetar conversa").
  Simulador ganhou o "Adicionar à lista ▾" (`simListaPop`, `SIM_LISTAS`). Testado no simulador (cria a lista e a 3ª linha aparece); seletores do WhatsApp real não testados.
- v115.2726 + extensão **4.57** (Vitor: "vamos no 2… só nos que não estão em lista?" + "na msg automática selecionar grupo pra responder ou não… pra testar antes de ativar… criar um grupo, ex.: Triex"
  + print "salvar só no whats ainda não está salvando"): 1) ⚙️ → 📇 Contatos → **🏷️ Pôr os clientes na lista Cliente PF** (`listaMassa`): rola a lista e abre só as conversas de cliente (ou contato
  com grupo) SEM a linha da lista (`temLinhaLista`) e já lidas (abrir tira o "não lida"), usa `waListaPeloCabecalho`, volta pra conversa de antes; clique de novo = para. 2) **Grupos na mensagem
  automática**: `AUTO.grpModo` todos/so/menos + `AUTO.grpSel` (nomes), `autoGrpHtml` na tela da saudação, regra no `autoEhCliente` (vale saudação, status e avisos; "Só estes grupos" manda mesmo
  pra quem não é cliente) + linha no 🧪 Testar. 3) **Grupo em contato que não é cliente** (ex.: Triex): `pfContatosWhats_v1` item ganha `grupos` (`pfExtSalvarContato`), `pfExtContGrupos`
  → `pfExtSituacaoDe` devolve `tipo:'contato'` com grupos (lista, barra de grupos, filtro) e `pfExtQuem` traz os grupos pro 👤. Falta: Disparo por esses grupos de contato. 4) BUG "📱 Só no WhatsApp":
  escrevia num campo errado — agora espera a janela "Novo/Editar contato" (`waPainelContato`), acha Nome/Sobrenome pelo rótulo (`waCamposDe`), escreve e confere (`waEscreverConf`, cola se não
  pegou), liga o Sincronizar mesmo sem atributo (chave cinza à direita do texto) e aperta o ✓ redondo (`waSalvarBotao`). Simulador: ⋮ → Adicionar aos contatos → "Novo contato" igual ao print.
- v115.2727 + extensão **4.58** **⚙️ MOTOR por dentro do WhatsApp** (Vitor: "no Watidy fazia em segundo plano… pq a msg automática não é feita assim?… puxar os números pro PF… vamos
  nas que citei" + "não dá nem pra ver como está o processo… mostrar o percentual, a quantidade que falta"): `extensao-whatsapp/wppconnect-wa.js` (biblioteca pública WA-JS 4.7.2,
  Apache-2.0, licença junto) + `motor.js`, os dois no mundo da página (manifest `world: MAIN`). O whatsapp.js fala com o motor por postMessage (`motor(op,arg)`, `motorChecar` a cada 30 s,
  `motorOk`, selo `motorSeloHtml` em ⚙️ Contatos e nas Mensagens automáticas). Ops: ping, contatos (salvos no celular COM número, inclusive @lid via getPnLidEntry), chats (não lidas),
  chatsTodos (com nº de listas), msgs, enviar (com "digitando"), naoLida, labelGarantir/labelAdd (lista "Cliente PF"). Usam o motor (sem abrir conversa), com o jeito antigo de reserva:
  **mensagem automática** nas outras conversas (`autoMotorRodada`: mesmas regras; `_autoCtx` dá o "já falei hoje/escrevi há pouco" lido pelo motor), **🏷️ pôr na lista** (`listaMassaMotor`:
  todas as conversas sem lista que o PF diz ser cliente/contato com grupo, inclusive não lidas), **📞 números** (`numerosMotor` → acao `contatosTelLote` → `pfExtContTelLote`, 1 gravação só)
  e **📥 importar** (junta os números). **Barra de andamento padrão** `progSet(st,tit,feito,total,extra)` (% + "N de M · faltam X") / `progPct` (quando o total não se sabe = quanto da lista
  já foi olhado), CSS `.pfwa-prog`. **Tarefa nova demorada na extensão → usar progSet.** Simulador tem um motor de mentira (`?motor=0` = sem motor). Testado só no simulador; o WA-JS no
  WhatsApp real depende da versão do WhatsApp — se quebrar, o selo fica "Motor desligado" e tudo volta pro jeito antigo.
- v115.2728 + extensão **4.59** BUG (print do ⚙️ com a 4.57: "some o resumo do trabalho e nem dava pra ver direito, estava aparecendo cortado"): o andamento/resumo de Importar /
  Pôr na lista / Buscar números ficava no rodapé do painel (cortado embaixo e apagado quando o painel era redesenhado). Agora é uma caixa só (`TAREFA_EL`, `tarefaEl`/`tarefaPor`) que
  fica em ⚙️ → 📇 Contatos logo embaixo dos botões (`.pfwa-tarefa-lugar`, presa embaixo da área que rola — sticky — sempre à vista), sobrevive aos redesenhos e o resumo final fica.
  Fora das Configurações ela volta pro rodapé. O Vitor ainda estava na 4.57 (sem o motor da 4.58).
- v115.2729 BUG (print da cotação: "excluí uma marca da SPL 250 que estava em cima, e a TX estava selecionada… a seleção de PV foi para o 3-28-537"): as marcações de Sel./PV
  (`_vendasSel`/`_vendasSelPV`) são guardadas pelo NÚMERO da linha e tirar um item não renumerava — a marca ia pra linha de baixo. Agora todo jeito de tirar item (✕ da linha nas
  2 visões, tecla Delete, 🗑 Excluir selecionados) passa por `vendasItemTirar(i)` / remapeia com `pfCotSelRemap`: o item tirado perde a marca, os de baixo sobem com a deles.
- v115.2730 + extensão **4.60** **👤 Salvar contato como FORNECEDOR** (Vitor: "esse cliente é um fornecedor, como cadastro nos fornecedores? pro pessoal de compras… pra testes integrado com compras" + "deixa Cliente selecionado, se eu quiser coloco Fornecedor; aí seleciono linha ou produto pra já ficar gravado; CNPJ e Código JBoss eu coloco" + "sou de vendas, cadastro cliente; compras cadastra fornecedor" + "financeiro, contato de financeiro"): seletor **🤝 Cliente | 🏭 Fornecedor** no topo do 👤 Salvar contato (`svModo`, Cliente é o padrão; se a conversa já é fornecedor começa em Fornecedor). No modo fornecedor o campo vira FORNECEDOR (sugere os que já existem, `fornSugerir`/`pfExtFornSugerir` — não duplica), CARGO já vem "Vendedor" (é o que o Mapa alcança; dá pra pôr Financeiro/Compras), + **🏭 Trabalha com** (`SV_FORN_TIPOS` = PF_NC_FAMILIAS → `tiposProd`, o Mapa de Compras já sugere o fornecedor nos itens do tipo) + **🏷️ Linhas/marcas** (`SV_FORN_LINHAS` = getLinhasOpts → `linhasEsp`/`linhas`, ➕ linha) + CNPJ + Código JBoss; os campos de cliente (tipo, grupo, intimidade, marca conc., Gueri, Fat.SP) somem (`.sv-so-cli`/`.sv-so-forn`). Salvar = acao `salvarFornecedor` → `pfExtSalvarFornecedor`: acha o fornecedor por fornId/CNPJ/razão/Código JBoss ou cria novo em `cad_fornecedores_v1` (`cadProximoCodigoForn`, ou mesmo código do cliente de mesmo CNPJ via `cadVinculoCnpjChecar`); grava o telefone em `f.whatsapp`/`tel` + um contato {nome, cargo, tel, whatsapp} (o Mapa alcança os de cargo Vendedor via `pfFornVendedores`/`pfMapaEnvDestinos`); une `tiposProd`/`linhasEsp`; guarda o contato também em `pfContatosWhats_v1` (fornId, sem clienteK). A conversa passa a ser reconhecida como 🏭 fornecedor (o `pfExtAcharK` já casa por telefone em FORN_KEY). "abrir o cadastro ›" = `pfExtIrTela({tela:'cadforn',cod:id})` (novo). Simulador com mocks `fornSugerir`/`salvarFornecedor`. Captura `docs/referencias/whatsapp-menu/` (prévia do simulador). Vendas segue cadastrando cliente; compras cadastra fornecedor pelo mesmo botão.
- v115.2731 + extensão **4.61** (Vitor: "quero opção de incluir produto q não tenha na lista tbm"): no 🏭 Trabalha com do 👤 Salvar contato como fornecedor, botão "➕ produto" (`svFTipoNova`, igual ao "➕ linha") pra incluir um tipo de produto fora da lista `SV_FORN_TIPOS` (entra marcado, vai pro `tiposProd`).
- v115.2732 + extensão **4.62** ("aqui só mostra os que têm msg sem ler?… é que não tá aparecendo agrícola"): a barra de GRUPOS do Menu do PF contava só as conversas que o WhatsApp
  tinha desenhado na tela (~20, a lista é virtualizada). Agora TODOS os grupos (`svGruposTodos`: base + criados) aparecem sempre (zerado = apagado) e, com o motor ligado, o número
  é da lista INTEIRA (`grpContarTudo`: motor chatsTodos → acao `situacoes` em lotes de 150 → `grpTot` {n,semg,ts}, 9 s depois de abrir e a cada 5 min; "· todas as conversas" na barra).
  Sem motor = conta o que está carregado (title avisa). O filtro continua mostrando/escondendo só as conversas carregadas (o WhatsApp não desenha as outras).
  Obs.: esta ia ser a 2730/4.60, mas outra sessão publicou 2730/2731 ao mesmo tempo — **antes de publicar, `git fetch` e conferir a versão da `main`; NUNCA `merge -s ours` com a main que andou (apaga o trabalho dela).**
- v115.2733 ("como eu altero a quantidade aqui no RMA? ao invés de 1 pç são 2"): no detalhe do RMA (`rmaVerDetalhe`) a Qtd de cada item virou campo → `rmaItemQtdSalvar(id,i,v)` (grava com ts novo, atualiza a lista).
- v115.2734 BUG (Kauê - MD Power salvo como fornecedor, mapa 0025 com a MD POWER, e o painel mostrava "TRIEX (pelo nome)" sem o 📥): o fornecedor escolhido no 👤 Salvar contato
  (`pfContatosWhats_v1.fornId`) não era usado pra reconhecer a conversa — sem número (@lid) caía na busca pelo nome. `pfExtLigadoForn(nome,tel)` (telefone, senão nome/nomeWa) agora manda no
  `pfExtQuem` e no `pfExtAcharK`; salvar como cliente apaga o fornId do contato e salvar como fornecedor apaga o clienteK. Mapas esperando o fornecedor casam pelo id (`pfMsMapas().faltaIds`), não só pelo nome.
- v115.2735 + extensão **4.63** BUG (print do botão direito com texto selecionado na resposta do Kauê: "não aparece" o 📥 Lançar no mapa): o item só existia no menu de mensagem SEM seleção
  (contexts page/link) e só aparecia quando a conversa já era reconhecida como fornecedor. Agora vale também com texto selecionado (`selection`) e aparece em toda mensagem; sem fornecedor ou sem
  mapa esperando, o clique explica o que falta (salvar como 🏭 Fornecedor no 👤 / mapa criado com ele).
- v115.2736 + extensão **4.64** BUG ("tá certo 2 tarjas laranjas?" — mensagem com lista "• 4212047 ou 1624393" com 2 selos 📄 2): o WhatsApp põe um `[data-pre-plain-text]` dentro do
  outro em mensagem com lista/formatação e o `selosVigiar` punha selo nos dois. Agora só o de FORA ganha selo (o de dentro é tirado) e o texto lido junta todas as partes (`.selectable-text`) da mensagem.
- v115.2737 + extensão **4.65** (prints do Kauê - MD Power: "botão direito aqui não abre nada, só quando seleciona" + "chegou a ler mas não lançou o prazo… o preço eu pego do JBoss"):
  1) sem texto selecionado o WhatsApp abre o MENU DELE (Responder/Copiar…) e o do Chrome não aparece → `wmProcurar`/`wmPor` (whatsapp.js) acham esse menu (item Responder/Copiar/Encaminhar)
  logo depois do botão direito numa mensagem e acrescentam as opções do PF clonando o item: 📥 Lançar no mapa (conversa de fornecedor), 📄 Cotar no PF, 📝 Anotar na ficha / ⏰ Lembrete (cliente),
  ⚡ Salvar como resposta rápida → `cmExec`. Testado com um menu de mentira no simulador; falta o WhatsApp real. 2) `pfRespFornLancar`: linha SEM preço mas com prazo lança só o prazo (entrada preco 0).
- v115.2738 + extensão **4.66** (print da foto "Segue pedido" da Geisa - Newton Cardans: "imagem, eu consigo tbm já mandar para a cotação?"): no menu do WhatsApp de uma mensagem com FOTO
  entra "🤖 Ler a foto com IA e cotar (PF)" (`wmPor` pega o blob da foto do balão → `cmExec('img_ia')` → `pfExtCotarImg`, o resultado cai na aba Cotação do painel com "📄 Abrir a cotação no PF").
  BUG junto: o `wmMenu` pulava o menu do WhatsApp quando ele ficava dentro do `#main` (por isso nada aparecia no print) — agora só pula o que é mensagem/lista/rodapé.
- v115.2739 + extensão **4.67** **📦 Pedido a emitir (lembrete automático) + card de ajustes no PF** (Vitor: "pra eu não esquecer de emitir… palavras como MANDA PRA MIM… coisas configuráveis… ligado pros 2" + "não dá pra no PF configurar tudo da extensão? Tipo um card lá tbm, que eu mexo no PF como na extensão"): nos moldes do 📌 Verificar. Quando o CLIENTE pede ("manda pra mim / pode faturar / segue o pedido") ou VOCÊ promete ("mando hoje / emito hoje / mando amanhã"), o PF cria sozinho um lembrete pra HOJE (ou amanhã se falar "amanhã") → Pendências (`pp_emit_<hash>`) + ☀️ Meu dia (CRM prox `crm_emit_<hash>`, data hoje). Cartão âmbar `#pfwa-pe` "📦 Anotei pra você emitir — desfazer" na conversa + contador/filtro "📦 a emitir N" na barra de cima do Menu do PF (`pfExtSituacaoDe` devolve `emitir` via `pfPeAbertasPorK`; `aplicarFiltro` 'emitir'). **Config compartilhada `pfWhatsExtCfg_v1`** {pedido:{ligado,deMim,doCliente,palavrasMim[],palavrasCliente[]},ts} (3 listas da sync + labels) — defaults `PF_PE_MIM_PADRAO`/`PF_PE_CLI_PADRAO`; `pfExtCfg`/`pfExtCfgSet`. **Card "🧩 Ajustes da extensão do WhatsApp"** (Ferramentas → ⚙️, `pfExtCfgAbrir`/`pfExtCfgRender`, exceção no `ferrAbrirTab`): liga/desliga, de quem (os 2 ligados), e as palavras editáveis (uma por linha + ↺ padrão) — mesma config que a extensão lê (acao `extCfg`). Extensão: `pedidoVigiar` (lê a config via `extCfg`, cache 60 s, `peMontaRe`), chamado junto do `verificarVigiar`; linha "📦 Pedido a emitir — ajustar no PF ›" no ⚙️ (acao `extCfgAbrir`). Dedup por cliente+códigos. Simulador: contato "Paulo - Dieselpar" + mocks `extCfg`/`pedidoEmitir`. (A v115.2732/4.62 do histórico acima foi outra mudança — a main andou; renumerado pra 2739/4.67.) **Vitor quer depois: mudar os ícones da extensão pelo botão direito (anotado).**
- v115.2740 + extensão **4.68** (prints: Alt+B "W130" só com W13004…; "componente, qnd eu coloco modelo não aparece nada"; "tudo que tiver no Alt+B do PF quero na extensão";
  Monta com da extensão "prefiro dar prioridade ver os códigos Spicer"): 1) Alt+B (`pfItemCardBuscar`) com códigos parecidos mostra JUNTO as máquinas/componentes (`pfAltbMaqHtml`,
  em cima) — 1 parecido só abre direto quando não tem máquina. 2) componente escrito só na FICHA técnica (sem série ligada) entra no Alt+B (`pfAltbFichaComps(T,I)`: linhas
  sem gk do `maqCompLinhas`, só letras+números, "vai em" + abrir a máquina). 3) Extensão: `pfExtAltB` devolve `extras` (`pfAltbExtras`: máquinas + séries + componentes da ficha) e
  `parec` (vários parecidos); o `abPinta` mostra 🚜 Máquinas / ⚙️ Componentes / parecidos (acoes `altbMaq`/`altbSerie`, parecido = nova busca). 4) Monta com (`pfItemCardMcLista`):
  cada peça vira o código SPICER do mesmo card (`ccPontChave` + `ccPrioSpicer`), o código de outra marca vai em "também …"; Spicer primeiro dentro da família (PF e extensão).
- v115.2741 + extensão **4.69**: 1) **💰 Crédito** ("como faz pra ver aquele resumo do crédito?" + "mudar a descrição aqui no extrato"): no extrato cada uso tem "resumo" (`pfCredVerResumo(id)`: o mesmo texto/imagem
  de quando abateu, com o saldo de antes `e._antes` calculado no `pfCredDe`) e embaixo "📄 Resumo do saldo pra mandar pro cliente" (`pfCredVerResumo()`, `S.ult.soSaldo`: texto e imagem só com o saldo);
  ✏️ = `pfCredEditar`/`pfCredEdGravar` → evento `ed` {ref,motivo} no `pfCreditoEventos` (só acrescenta, o último vale; `e._ed`). 2) BUG filtro de GRUPO no Menu do PF ("quando eu mexo nos grupos fica bugado"):
  a lista do WhatsApp é virtual e esconder linhas deixava buracos/lista vazia. O filtro NÃO esconde mais linhas: abre lista própria `#pfwa-fl` por cima do `#pane-side` (`aplicarFiltro`/`filtroBate`,
  conversas do grupo carregadas + todas do motor via `grpLista` guardada no `grpContarTudo`; "✕ ver todas"); clique = `flAbrir` (motor op nova `abrir` = `chat.openChatBottom`, senão a linha ou a pesquisa).
  3) **📦 Pedido a emitir** ("falei que segunda de manhã tirava o pedido e não foi nada pro PF" + cliente que manda "favor confirmar o pedidp / 3-r271123 50,62 / total 151,86"): palavras novas
  `PF_PE_MIM_2741` (tiro o pedido, emito o pedido…) e `PF_PE_CLI_2741` (confirmar o pedido, favor confirmar…), somadas 1x em quem já tinha lista salva (`o.v2741`); mensagem do cliente com cara de
  pedido (`peCaraDePedido`: PEDIDO/"pedidp" + código com valor, ou TOTAL com valor) também conta; dia da semana dito vira a data do lembrete (`pfPeData`: amanhã/segunda…sábado = próximo), texto "(segunda 16/11)".
- v115.2742 BUG ("tem alguma coisa nesse Celso que não deixa salvar no PF as etiquetas… dá até uma bugada" — "Celso Durante - MG da Costa (636) SP", etiqueta só "cliente do PF"):
  o cliente achado pelo nome vinha só dos pedidos/cotações (`pcMontarDados` com chave `r:RAZÃO`, SEM ficha no cadastro — ex.: pedidos importados do ERP) → grupo/tipo/contato não tinham
  onde gravar. `pfExtCadDoCli(cli,a,gPrim,gs)` (no `pfExtSalvarContato`): acha a ficha por chave / id / razão-fantasia (só letras+números) e, sem ficha, cria uma mínima (razão + Código JBoss
  do campo ou do "(636)" do nome, grupos, `criadoDe:'whatsapp'`); o contato passa a apontar pra chave da ficha (`c:<código>`).
- v115.2743 + extensão **4.70** BUG ("esse filtro não tá funcionando" — barra de grupos do Menu do PF): a lista própria do filtro (`#pfwa-fl`, v4.69) tinha z-index 40 e no WhatsApp real ficava
  POR BAIXO da lista dele; agora z-index 9990 (mesma camada do menu do PF, 9996+). Junto: prévia dos avisos discretos (📦/📌) em `docs/referencias/whatsapp-avisos-discretos/` — esperando o Vitor escolher A/B/C/D.
- v115.2744 **🔁 Listas de conversão — Carraro OM** (Vitor: "listas de conversões de números Carraro… jogar nos itens… a conversão precisa estar na ficha, pra na cotação aparecer
  e do lado o código principal Carraro" + linhas: "case nas que tiverem letra no código; as outras New Holland"): PDF "Conversão Carraro OM" (código Carraro | nº da montadora | montadora) lido por
  `scripts/catalogo-carraro/gerar_conversao_om.py` → `data/catalogos/carraro-conversao-om.json` {itens:{carraro:[[oem,linha]]}, cods:[todos os nº Carraro]} (+ PDF da parte 1). Linha = montadora
  normalizada (`LINHA` no script; CASE/CNH com letra = CASE, só números = NEW HOLLAND; Claas-Renault → CLAAS; O&K que só repete o nº Carraro não vira conversão; célula com 2+ códigos separa).
  Parte nova = rodar o script com TODOS os PDFs juntos. Cadastros → Importar Produtos → "🔁 Listas de conversão" (`PF_CONV_PRONTAS`, `pfConvProntasHtml`) → `pfConvImpAbrir` (`pfConvJan`,
  `pfConvPlano`: ✅ ficha Carraro (marca contém CARRARO) ganha conversões / ⚠️ ficha em OUTRA marca desmarcada / 📦 no estoque sem ficha = cria ficha com a descrição da planilha (marcada se a
  marca do estoque é Carraro) / ♻️ já tinha / ⬜ não temos) → `pfConvGravar` ({ref, linha, desc 'conversão Carraro OM'}, ficha Carraro com linha CARRARO, tsMod, pfSyncPush). `idLinha`: nº que está
  na lista (`window._pfCarraroCods`, carregado 4 s depois de abrir) = CARRARO (a regra de formato não pega Carraro começando com 2/3). Cotação: conversão também bate só letras+números.
- v115.2745 + extensão **4.71** BUG ("pq não aparece dados do cliente aqui?" — painel "Abra o PartsFlow numa aba deste Chrome" com o selo ● Conectado, PF no 🖥️ modo monitor): o painel
  perguntava "quem é" ao PF UMA vez só, ao abrir a conversa; resposta vazia (PF ainda carregando) virava "semPF" e ficava presa até trocar de conversa. Agora resposta vazia = `semResposta`
  ("O PF não respondeu") e, com erro na tela, o tick pergunta de novo a cada 5 s (`window._pfwaQuemTent`, zera o `ultimo`). Testado no simulador com a 1ª resposta vazia.
- v115.2746 + extensão **4.72** **avisos discretos 📦/📌** (Vitor: "algo mais discreto para esses avisos" → prévia `docs/referencias/whatsapp-avisos-discretos/previa2.png` → "b e d"; capturas `feito-selo.png`/`feito-contador.png`):
  a faixa larga do 📦 Anotei pra emitir (`#pfwa-pe`) e do 📌 Anotei pra verificar (`#pfwa-vf`) SAIU. `pintaPe`/`pintaVf` agora chamam `anAdd(tipo,r,texto)` → lista por conversa `AN[ultimo]` (sessionStorage `pfwa_an`).
  **B** = selo `.pfwa-anselo` (laranja 📦 emitir / verde 📌 verificar) na mensagem que gerou o lembrete (acha pelo texto `anNorm`, fica depois dos selos 📄/⚡/📥 na mesma linha);
  **D** = contador `#pfwa-ancnt` (📦 N / 📌 N) logo depois do nome da conversa (depois do 👤+). Clique em qualquer um = `#pfwa-anpop` com o lembrete + desfazer (`pedidoEmitirDesfazer`/`verificarDesfazer`) / ok, entendi
  (some da tela, o lembrete fica). `anVigiar` a cada 1,2 s. O lembrete continua indo pras Pendências da tela inicial e pro ☀️ Meu dia (Retornos combinados, data do dia). AJUDA ganhou a linha.
- v115.2747 (Vitor mandou a Parte 2 da conversão Carraro OM, 963 páginas soltas: "se vira"): páginas juntadas em `data/catalogos/carraro-conversao-om-parte2.pdf` (pdfunite) e o json refeito com as 2 partes
  (`gerar_conversao_om.py saída.json parte1.pdf parte2.pdf`): 31.852 nº Carraro, 28.018 com conversão, 54.415 conversões. Nomes do PDF → nome do PF no `LINHA` (AGCO - MASSEY FERGUSON/MF INDUSTRIAL → MASSEY,
  DAIMLER - BENZ → MERCEDES-BENZ, CIMM (MANITOU) → MANITOU…); o resto entra com o nome do PDF (BOBCAT, MANITOU, HYDREMA, SANDERSON…). O json grande ficou com 1,9 MB → o script grava também
  `carraro-conversao-om-codigos.json` (só os nº, 270 KB), que é o que o PF baixa ao abrir (`pfCarraroCodsCarregar`); o grande só no 🔁 Ver o que entra. Gravar nas fichas continua manual (Cadastros → Importar Produtos).
- v115.2748 BUG ("pq na conversão nada dá número Carraro? se está em uma das listas" — 20G-22-31250 Komatsu / ER200402 John Deere na cotação sem nada): a conversão só
  ia pra ficha no "Gravar nas fichas" e só em peça COM ficha — 248167/200402 não têm ficha nem estoque. Agora a cotação consulta a lista direto: `pfCarraroRevCarregar` (8 s depois de
  abrir, índice reverso `window._pfCarraroRev` nº da montadora só letras+números → nº Carraro) + `pfCarraroDe`. No `vendasAdicionarItem`, sem estoque e sem conversão de ficha, o código vira o
  nº Carraro (`it.carraroConv` {de,c,l,outros}, marca CARRARO; sem estoque = "PEÇA CARRARO (nº KOMATSU …)") e etiqueta "🔁 KOMATSU 20G-22-31250 = CARRARO 248167" (`pfCarraroEtqHtml`);
  item que já estava na cotação sem saldo ganha "🔁 = CARRARO X · trocar" (`pfCarraroTrocar`).
- v115.2749 ("qnd eu clicar fora dessas caixas de pesquisa, quero que elas fechem… todas do sistema"): regra GERAL (IIFE antes do v115.2136): guarda o último campo de texto (focusin) e, no
  pointerdown FORA dele e da lista, esconde (display none) a lista de sugestões logo embaixo dele — posição absoluta/fixa, topo até 40 px abaixo do campo, mesma faixa, com filhos, até 90% da tela;
  procura nos 4 ancestrais do campo + filhos do body. Lista que não pode fechar → `data-pf-dd-fica`. Lista nova de busca já entra sozinha.
- v115.2750 BUG ("mandei a cotação pela extensão e não foi com o nome do comprador" — José Vitor - Ricambi): o comprador da conversa só era posto na cotação em 0,9 s e 2,5 s
  depois do pedido; cotação que demorava pra abrir/escolher o cliente perdia o nome. `pfExtCompradorAgendar` (no pfExtAbrirCot/pfExtAtualizarCot/pfExtCotHoje) tenta a cada 0,6 s por até 20 s.
- v115.2751 BUG (foto do pedido da Geisa - Newton Cardans: "pq leu errado?" + "SPL o pessoal nunca coloca -1X no final, mas tem — sempre pode considerar"): no `pfExtLerPedido`
  a marca escrita no FIM da linha, depois da quantidade ("5-263 - 06 alb." / "4-28-307 - 02 spicer"), agora vale (antes só logo depois do código); "ALB" = ALBARUS (= SPICER no
  `pfExtMarcaFam`); "SPL 250" junta em SPL250 e entra mesmo com 3 dígitos, e o `pfExtFichasDo` procura SPL250-1X / SPL-250-1X / SPL250-1XS / SPL250-1.
- v115.2752 ✏️ Corrigir código / 🔍 Procurar parecidos (botão direito no item da cotação; print do 100522A1: "esse item tem A1 no final, preciso corrigir… checar novamente se tem com o código correto e subir a marca"):
  `vendasCorrigirCodigo(i)` (janela `vendasCorrJan`, já sugere sem o A1/R1 do fim) → `vendasItemTrocarCodigo(i,novo,marca)`: procura no estoque (`vendasFichasDoCod` = vendasBuscarItem sem equivalência, senão `pfExtFichasDo`), escolhe a marca pedida > com saldo > mais barata e
  troca código/descrição/marca/saldo/custo (preço volta pela margem; código do cliente fica em codigoOriginal; desfazer funciona); não achou = troca o código e abre os parecidos. `vendasParecidosItem(i)` (`vendasParecJan`):
  variantes `vendasCodVariantes` (sem A1/R1 ou letra no fim, zero na frente, sem traço, X/XS/ALB, SPL→-1X) + `pfParecidos` + o código do cliente — só os que existem no estoque, cada marca vira botão (saldo). Menu = `vendasCorrMenuHtml`.
- v115.2753 BUG ("a lógica está errada. o cliente passou 043132R1, já tem que automaticamente abrir o 130466. por isso tem código do cliente e código" + "essa é a lógica da conversão"): item que entrou por print/lista/WhatsApp
  (sem passar pelo vendasAdicionarItem) ou antes de a lista Carraro carregar ficava só com a tarja "trocar". `pfCarraroAutoTodos` (começo do `vendasRefresh`): item sem ficha no estoque (saldo vazio e sem marcaInterna) cujo código está na
  lista vira o nº Carraro sozinho (CÓDIGO = Carraro, CÓD. CLIENTE = o do cliente, etiqueta 🔁), 1x por item (`_carAuto`). **Regra geral da conversão: o código do cliente vai pro CÓD. CLIENTE e o nosso entra sozinho no CÓDIGO.**
- v115.2754 ("quando eu colocar corrigir tem que só corrigir. se eu ver que não tem ficha, aí eu vou nos parecidos"): o ✏️ Corrigir código (`vendasCorrigirCodigoOk`) NÃO abre mais os parecidos sozinho quando o código não está no estoque — só troca e avisa.
- v115.2755 **🔁 Conversões do item** ("um atalho pra mostrar as conversões do item. e com botão direito também"): Alt+X (keydown em captura, item ativo) / botão direito → `pfConvItemAbrir(i)` (`pfConvJan`):
  `pfConvItemLista(it)` junta conversões das fichas (do código e do código do cliente), fichas que têm o código como conversão, Componentes Cardan e lista Carraro OM nos 2 sentidos
  (`window._pfCarraroFwd` = inverso do `_pfCarraroRev`), com saldo, 📋 e "usar" (`vendasItemTrocarCodigo`). E ("esse tem conversão mas não aparece aqui na ficha" — 123726): a ficha do produto
  (os 2 formulários) mostra embaixo das conversões as da lista Carraro ainda não gravadas (`pfConvFichaListaHtml`) com "➕ pôr na ficha" (`pfConvFichaPor`: preenche uma linha de conversão; grava no Salvar).
- v115.2756 + extensão **4.73** (print do Celso - MG da Costa: "N7134" sozinho e nada marcou — "preciso que leia a mesma regra que tem no leitor de peças"): o PF já lia
  N7134 = N007134 (letra + até 5 dígitos completa com zeros até 6, igual ao `lpApplyRuleCase`), mas a extensão só dava como pedido 2+ códigos ou 1 código + "cota/preço/tem".
  Agora mensagem que é SÓ código (`soCodigo`: 1–3 palavras, todas letra+números ou 5+ dígitos) conta como pedido no `pareceCotacao` (bolinha do 📄) e no `spContaCods` (selo 📄 no balão).
- v115.2757 + extensão **4.74** (print do menu do WhatsApp num PDF "Peças para cotocao atualizada.pdf" da RS Tork: "não consegui mandar o PDF pra já ler e fazer a cotação no PF"): no menu do
  WhatsApp (botão direito numa mensagem com PDF — `wmPor` acha "nome.pdf" ou "PDF •" no balão) entra "🤖 Ler o PDF com IA e cotar (PF)" → `cmExec('doc_ia')` → motor op nova **`midia`**
  (`WPP.chat.getActiveChat` + `getMessages` + `downloadMedia`, acha pelo nome do arquivo, senão o último documento) → acao `cotarImg` com `nome`/`mime` → `pfExtCotarImg` lê como PDF
  (`_anthropicReadDoc`) → aba Cotação do painel com "📄 Abrir a cotação no PF". Precisa do ⚙️ motor ligado; sem ele, avisa pra baixar e usar 📥 Subir lista. Não testado no WhatsApp real.
- v115.2758 BUG (print de Vendas → Contas a Receber: "dei um esc, e não voltou pra tela anterior… revise mais lugares"): o Esc só voltava em tela com botão "← Voltar".
  Esc geral (handler de teclado, antes do bloco Compras/Ferramentas/Cadastros): em Vendas, aba (Contas a Receber, Meu dia, Pesquisas, Portal, Vendas perdidas…) → cards de Vendas;
  cards → tela inicial (com a cotação aberta não mexe). O ← de Pedido de Venda e Painel de Clientes (`vendasVerCotacoes`) ia pra Cotações — agora pros cards. Gestão: o Esc não
  fechava porque o dock (z 60) contava como "janela por cima" (`_pfGeEsc` agora só conta z ≥ 9990 ou id …Ov/Jan/Modal). Varredura (Playwright): todas as abas de Vendas, Compras,
  Logística, Cadastros, Ferramentas, Área Técnica, Mapa Comercial, Dashboard, Solicitações, Mapa, Mesa, Gestão, Chamados e Quadro de vendas voltam/fecham com Esc.
- v115.2759 BUG ("quando está com algum filtro na órbita não mostra a janelinha sobre o cliente quando coloca o cursor em cima?"): planeta apagado pelo filtro não respondia ao mouse
  (2D: `alfa<0.5` fora do `pfOrbHover`; 3D: `pfOrb3DAcertar` só sprites com opacidade > 0,2) — e inativo pouco relevante fica clarinho, parece igual. Agora todos mostram o balão; com 2 encostados
  o que passa no filtro ganha. Pedido junto (ainda NÃO feito, proposta): no balão, linha 💬 WhatsApp com quantas vezes o cliente chamou — hoje `pfWhatsContato_v1` só guarda o ÚLTIMO contato.
- v115.2760 + extensão **4.75** **💬 WhatsApp no balão da Órbita, na ficha e no Perfil** (prévia `docs/referencias/orbita-whatsapp/` → "coloca o C" + "com o nome do contato" + "isso irá incluir no Perfil?";
  capturas `feito-*.png`): a extensão manda `minha` (✓/✓✓ na prévia da conversa = última mensagem foi sua) no `situacoes`; o PF grava cada DIA de conversa de cliente em **`pfWhatsDias_v1`**
  (lista por id `k|dia|pessoa`, 3 listas da sync; `pfWdGravar`: pessoa = 1º pedaço do nome "Rodrigo - Empresa (123)" `pfWdPessoa`, cargo do contato salvo `pfWdCargo`, `cli`=1 quando a última era do
  cliente). `pfWdResumo(k,90)`: dias que chamou 30/90, último, 13 semanas, por pessoa. Órbita (`pfWdTipHtml` depois da Tendência), ficha do CRM (`pfWdFichaHtml`, antes do 💰 Crédito, lista
  completa) e Perfil (`pfWdPerfil`: dias que chamou no período × normal dele, só depois de ter histórico; ▲/▼ quando 1,5× / metade). Só conta a partir de 16/11/2026 ("contando desde").
- v115.2761 ("coloca para ler excel também, caso a ficha do cliente esteja em excel" — 🧾 Preencher atalho com ficha do cliente dava "Could not process image"): o "📎 Escolher arquivo da ficha"
  aceita .xlsx/.xls/.csv/.ods; planilha (`pfFichaEhPlanilha`) vira texto de todas as abas (`pfFichaPlanilhaTexto`, colunas " | ") e vai pro `_anthropicAsk` (não como imagem). PDF/foto continuam no `_anthropicReadDoc`.

- v115.2762 BUG ("cadê os cards da Área Técnica?" — tela em branco, só o título): fechar a aba Máquinas com uma máquina aberta (`pfAtFechar` → `ftVoltarCards` → `maqVoltar`)
  redesenhava DENTRO da aba e em seguida apagava a aba, que era o próprio `#areaTecnicaBody` → a Área Técnica ficava sem corpo até recarregar. Agora `pfAtFechar` troca o corpo
  por um vazio antes e chama `areaTecnicaRender`; `areaTecnicaRender` recria o `#areaTecnicaBody` se ele sumiu.
- v115.2763 + extensão **4.76** **📥 Cotação do JBoss** (prévia `docs/referencias/cotacao-jboss/`, opções recomendadas): print/PDF/planilha → IA (`PF_JB_PROMPT`) → conferência `pfJbAbrir`/`pfJbRender` (cliente pelo Código JBoss/CNPJ/nome, item sem código com parecidos `pfOfertaBuscarProdutos`) → `pfJbCriar`: cotação do PF com o preço do JBoss (`vendaOverride`), `jboss` {num,data,obs,arq,difal,st} + `cobrarEm` (vão no vendasAbrirModal/salvar/reabrir); Meu dia mostra a partir do cobrarEm sem mínimo, ✔ Fechou/✖ Perdeu (`pfJbMarcar`), selo `pfJbSeloHtml` na lista. Extensão 4.76 (NÃO testada): botão "🤖 Ler o PDF/foto com IA" quando o cliente mandou documento (`docCliAchar`) e `PE_PROMESSA_RE` ("te mando na quarta" vira 📦 lembrete). Pendências em `docs/CONTINUAR-AQUI-2763.md`.
- v115.2764 + extensão **4.77** **💡 Ofertas, materiais e o retorno dos clientes + 📨 lembrete automático** (prévia `docs/referencias/ofertas-feedback/previa.png` → "faz tudo"; captura `feito-relatorio.png`):
  A) a extensão lê as mensagens COM arquivo (`lerMensagensDoc`, nome .pdf/.docx/.xlsx… do balão) → `pfOfConversa`: arquivo que não é cotação/pedido/NF/boleto (`PF_MAT_FORA_RE`) = MATERIAL (`pfOfMatAlvo`, tipo `pfOfMatTipo`: Portfólio/Catálogo/Tabela de preço/Folheto/Lançamentos/Material técnico) gravado na hora como oferta `of.mat`.
  Quando o cliente responde, a IA (`pfOfIaPedir` → `pfOfIaRodar`, até 2 por conversa, só com `anthropic_key`; desliga em `pfWhatsExtCfg_v1.oferta.ia=false`) confirma se era oferta (não = `pf_of_ianao`), classifica (`PF_OF_RESP`), resume em 1 linha (`of.resumo`), guarda o concorrente (`of.conc`) e marca quando perguntar de novo (`pfOfLembrete`, "vai pensar" = 30 dias).
  Oferta nova = salva já classificada (`of.ia`); oferta/material que estava sem resposta = evento NOVO `ofret` {ofr:{h,resp,resumo,conc}} (só-acrescenta) aplicado no `pfOfIdxCrm`. Sem chave da IA continua o cartão "Salvar na ficha". Painel do WhatsApp: linha "💡 Última oferta" em cima; Alt+B: "💡 Já ofereci pra N clientes" (`pfOfQuemHtml`, peça ou marca, 12 meses).
  B) Vendas → card **💡 Ofertas e retorno** (`_ofertas`, `pfOfRelAbrir`, janela `pfOfRelJan`): período, agrupar por marca/família/material/vendedor/cliente (`PF_OF_REL_AGRUP`, `pfOfRelGrupos`), vendedor (não-gestor vê só as dele), busca, KPIs, tabela com barra do retorno, clique = motivos + concorrentes + frases + cada oferta (`pfOfRelDetalheHtml`).
  "Virou cotação/pedido" = cotação/pedido do cliente com a peça/marca/família até 60/90 dias (material: 30) — `pfOfItBate`. 📄 PDF pro fabricante (`pfOfRelPdf`, aba nova + html2pdf, "esconder nomes" = Cliente A, B…), 📺 Apresentar (fullscreen), ⬇ Excel (`pfOfRelExcel`).
  C) extensão: VOCÊ promete mandar ("já te mando / te envio a tabela / te mando na quarta", `PROM_MIM_RE`/`PE_PROMESSA_RE`, sem falar de pedido/nota `PE_EMIT_RE`) ou o cliente pede material ("me manda a tabela/foto/catálogo", `PROM_CLI_RE`) → acao `promessa` → `pfExtPromessa`: pendência `pp_prom_<id>` {ate} (sem dia = hoje 17h, `pfPromAte`) + CRM prox; selo/contador 📨 na conversa (`anAdd('pr')`).
  FECHA SOZINHO: você manda arquivo, cotação (2+ R$) ou link na conversa → `cumpridoVigiar` → `pfExtPromessaCumprida` (fecha também o 📦 emitir se o arquivo é pedido/NF). Passou da hora = aviso 📨 `prom` na barra (log `pfPromEventos`, `pfPromAtrasoVerificar` 90 s + 10 min, `pfPromPainelHtml` com ✔ Já mandei). Simulador da extensão responde promessa/promessaCumprida e guarda as ações em `window.__acoes`.
  **Não testado no WhatsApp real:** o nome do arquivo no balão (seletor do documento) e a resposta da IA real (testado com IA simulada).
- v115.2765 ("não to vendo o relatório"): o 💡 Ofertas e retorno também virou aba **💡 Ofertas** da Gestão (`PF_GE_ABAS` 'ofertas' → `<div id="pfOfRelBody">` + `pfOfRelRender` no fim do `pfGeRender`;
  o 📺 Apresentar sem janela põe a caixa da aba em tela cheia). Continua o card em Vendas. O relatório começa vazio — enche com o que for oferecido/mandado pelo WhatsApp (extensão 4.77) daqui pra frente.
- v115.2766 + extensão **4.78** (Vitor: "quero uns botões aqui: NEGATIVO, SEM CADASTRO, ZEROU… botão direito inclusive em msg q eu mando… botão de avise-me… cliente consumidor me passar o modelo
  de uma máquina ou componente, já perguntar se quero pôr na frota… falar que vou mandar um portfólio, já perguntar se pode mandar… agilidade"): 1) **🏷️ Resposta curta** — botão na coluna do PF
  (`BOTOES` 'curta') abre `#pfwa-qk` (`qkAbrir`/`qkPinta`/`qkUsar`) com NEGATIVO / SEM CADASTRO / ZEROU (✏️ troca, `chrome.storage.local.qkPal`); texto selecionado antes do clique (`qkSelAntes`, mousedown
  em captura no B) ou botão direito numa mensagem (acao `lerCods` → `pfExtLerCods`) = uma linha por código "5-515X - NEGATIVO" no fim da caixa. 2) **🔔 Avise-me** — botão 'avise' / botão direito
  (`msg_avise`, `sel_avise`) → acao `aviseMe` → `pfExtAviseMe`: códigos do texto (seleção, mensagem ou o que o cliente mandou depois da sua última) → `meAvise_lista` no formato do `vendasEnviarAviseMe`,
  ficha pela marca pedida senão a sem saldo, `origem:'whatsapp'`, nota no CRM; repetido = "já estava". 3) **Botão direito nas SUAS mensagens**: `wmMenu` reconhece também os itens do menu das suas
  mensagens (Dados da mensagem, Reagir, Fixar, Apagar, Editar…); itens novos 🏷️/🔔 no menu do WhatsApp e no do Chrome (`fundo.js`). 4) **🚜 Máquina citada → frota**: `frotaVigiar` manda as mensagens
  do cliente → `pfExtFrotaDetectar` (só quem NÃO é revenda/concessionária): modelo de máquina do `maqIndice().M` (com a marca no texto, ou modelo com letra+número único — só número precisa da marca;
  `MAQ_MARCA_ALIAS` CAT/JD/MF…) ou componente do `.G` (com a marca ou palavra transmissão/eixo/motor… `PF_FR_COMP_RE`); código que existe no estoque não conta; já na frota ou "não é dele"
  (`pf_frota_nao`, por navegador) fora. Cartão `#pfwa-ask` (`askPinta`/`askAcao`, fila) "✔ Pôr na frota" → `pfExtFrotaPor` (frotaLista + contador do tipo `frotaTipoAuto`, nota no CRM). 5) **📎 Portfólio
  na hora**: `materialVigiar` — sua mensagem com portfólio/catálogo/tabela/folheto… + mandar/enviar/segue (ou o cliente pedindo) → `pfExtMaterialDe` acha nos **Atalhos de Texto tipo arquivo** (nome/arquivo/
  gatilhos, `PF_MAT_SIN`) → "📎 Mandar X" → `pfExtMaterialArq` (baixa o arquivo, até 30 MB) → motor op **`enviarArq`** (`sendFileMessage`, documento/imagem) ou, sem motor, cola o arquivo na caixa (o
  WhatsApp abre a prévia). Sem arquivo cadastrado = botão "Abrir Atalhos de Texto" (acao `atalhosAbrir`). Config `frota`/`mat` no ⚙️. Testado no simulador e com as funções do PF (`t4.js`/`t5.js`/`t6.js`).
- v115.2767 **📈 Relatório de cotações** (prévia `docs/referencias/relatorio-cotacoes/previa.png` → "faz o que tiver que fazer"; captura `feito.png`): aba nova **📈 Cotações** da Gestão
  (`PF_GE_ABAS` 'cotacoes' → `pfGeCotHtml(d)`): conta as cotações pela data de criação no período de cima (`pfGeCotDados`: pcMontarDados; filtros vendedor `_pfGe.cotV` = atendenteEmail e tipo
  `_pfGe.cotT` = `pfGeCotTipo` revenda/consumo/servico/conc, `pfGeCotFiltro`), KPIs (total × período anterior, por dia útil, hora de pico, dia e mês mais cheios, % que virou pedido), mapa hora × dia
  da semana, por mês e dia do mês (sempre últimos 12 meses), por vendedor (cotações, % fecha, tempo médio) e por tipo de cliente. BUG junto: o `pfExtLerPedido` juntava "5-515X e 1333715" em
  E1333715 — "e" + número só junta quando E+número existe no estoque (E158960 continua).
- v115.2768 **📈 Cotações: por estado/cidade, mapa e gráfico** (Vitor: "coloca por estado e cidade também, talvez com um mapa" + "cria um gráfico também, por dia, mês, vendedor, onde"):
  `pfGeCotDados` conta por UF e cidade do cadastro do cliente (`pfGeCotUfCid`: estado/uf + cidade normalizada `pfNormalizarCidade`) e guarda as listas `R.l` (período) / `R.l12` (12 meses);
  filtro de estado `_pfGe.cotUF` (clique no estado, chip "📍 MT ✕"). `pfGeCotGrafHtml`: barras SVG por dia (período de cima) ou por mês (12 meses), separadas por vendedor ou estado
  (`_pfGe.grafM`/`grafS`, cores `PF_GE_GRAF_CORES`, até 7 + Outros). `pfGeCotGeoHtml`: mapa sem biblioteca — os 5.571 municípios (`pfMunicipiosBrCarregar`) em pontinhos cinza desenham o país
  (ou só o estado filtrado) e cada cidade com cotação é uma bolinha (tamanho = nº, cor = % que virou pedido `pfGeCotFechaCor`) — desenhado depois pelo `pfGeCotMapaDesenhar`; + Por estado e
  Por cidade (top 15). Capturas `docs/referencias/relatorio-cotacoes/feito-grafico.png`/`feito-mapa*.png`.
- v115.2769 ("não esqueça filtros por período e por usuário"): `pfGePer` ganhou `hoje`, `mes` (este mês, comparado com os mesmos dias do anterior), `mesAnt` e datas
  escolhidas `c:AAAA-MM-DD:AAAA-MM-DD` (o "até" entra inteiro) — valem pra Gestão toda (seletor do topo tem Hoje/7 dias/Este mês/Mês passado). Na aba 📈 Cotações: barra
  "📅 Período" (chips + de/até + OK `pfGeCotDatas`) e "👤 Usuário" virou select com os nomes (`pfGeCotFiltro('V',…)`). Gráfico com largura mínima 1200 (poucos dias não ficam gigantes).
- v115.2770 **🧾 Faturar por Matriz SP / Filial SC** (Vitor: "a maioria dos clientes de SP, geralmente os de cardan… só a nota sai de SC, as peças seguem por SP, transferidas só no fiscal"
  → "vamos na sua"): ICMS de venda pela ORIGEM da nota `pfIcmsVenda(orig,uf)` (mesmo estado = interna SP 18% / SC 17% `PF_ICMS_INTERNO_ORIG`; SC→SP 12%; resto = `ICMS_SAIDA`) em
  `vendasCalcVenda(custo,uf,margem,orig)` e `vendasPctDaVenda`. Origem `pfFatOrigem(v)` = `v.fatPor` (na cotação, salvo/aberto junto) > cadastro `pfFatDoCad` (`cad.fatPor` 'SC'/'SP';
  `cad.fatSp` = SP, o selo da extensão acompanha) > SP. Faixa `#vendasFatBox` (`pfFatFaixaHtml`: Matriz SP | Filial SC, total por cada uma `pfFatTotais`, "usar" a mais barata; preço digitado
  não muda) e `pfFatSet`. Cadastro: select "🧾 Faturar por" (`clieFatPor`). PDF: linha "Faturamento: Triex Filial SC · CNPJ 00.609.213/0002-04" (`pfFatDocLinha`, `PF_FAT_ORIGENS`).
  Consumidor final dá o mesmo preço (DIFAL pela interna do destino). 2045005 (701,45) SP 21%: Matriz R$ 1.230,08 · Filial R$ 1.102,28. Captura `docs/referencias/faturar-por/feito.png`.
- v115.2771 (Vitor: "esse Data Sheet, pra eu não esquecer"): ideia **📄 Data Sheet do produto** no `PF_FUNC_IDEIAS` (bloco na ficha do produto com especificações + o que vem junto + PDF
  do fabricante, no Alt+B e na cotação com "mandar o PDF pro cliente"; IA preenche pelo PDF; "é um componente também" = liga no componente motor 1104A-44 em 🚜 Máquinas). 1º exemplo guardado: `data/datasheets/RR60131.pdf` (motor Perkins 1104A-44, MD Power — 56 kW/75 hp
  @2200, aspirado, 4,4 L, 4 cil. em linha, 12 V, injeção mecânica Delphi, ordem 1-3-4-2, 768×597,6×769,6 mm, 291 kg, carcaça SAE 3, volante SAE 11,5, garantia 1 ano / 3 anos componentes principais).
  Também anotada a **🗂️ Mesa de cada setor** (prévia `docs/referencias/mesa-setor/`, esperando ok + setor inicial). O "Relatório de quantidade de cotações" saiu das ideias (feito na 2767–2769).
- v115.2772 **📄 Data Sheet do produto** (Vitor: "esse Data Sheet… é um componente também… já vamos colocar hoje" + "vamos aproveitar as fotos pra colocar na ficha também"): lista compartilhada
  **`pfDataSheets_v1`** (3 listas da sync, por id, lápide `del`) + `PF_DS_PADRAO` (RR60131 = motor Perkins 1104A-44 MD Power, PDF `data/datasheets/RR60131.pdf`, 7 fotos tiradas do PDF em
  `data/datasheets/RR60131-fotos/`). Data sheet = {titulo, cods[], marca, comp (modelo do componente), tipo, specs[[nome,valor]], vem[], garantia, pdf, pdfNome, fotos[]}. Acha por código (`pfDsDoCod`,
  só letras+números) e por componente (`pfDsDoComp`: o modelo contido no texto). Janela `pfDsAbrir` (fotos, especificações, vem com, garantia; 📄 Abrir PDF, 💬 Mandar pro cliente `pfDsMandar` via
  pfWhatsAbrir, 🔗 link, 📋 especificações, 📷 Pôr as fotos na ficha `pfDsFotosNaFicha` — sem ficha do código pergunta se cria; ✏️). Editor `pfDsEditar` (📋 Colar print / ⬆ arquivo / Ctrl+V → IA
  `PF_DS_PROMPT` preenche os vazios; arquivo sobe em `ferramentas-arquivos/datasheets/`). Onde aparece: ficha do produto (`pfDsFormBtnHtml`), Alt+B (`pfDsAltbHtml`; sem data sheet = "📄 Pôr o Data Sheet"),
  cotação (etiqueta 📄 data sheet em `vendasEtiquetasHtml`), 🚜 Máquinas no componente (`pfDsCompBtnHtml`) e Ferramentas → 📄 Data Sheets dos fabricantes (`pfDsListaAbrir`). 1x por navegador
  `pfDsFotosAuto` põe as fotos dos prontos na ficha se ela existir. Capturas `docs/referencias/data-sheet/`. PENDENTE (Vitor, 17/11): pra quais MÁQUINAS o 1104A-44 vai.
- v115.2773 (print das 4 colunas da 🛒 Mesa: "era bom ter uns filtros: fornecedor, família, marca, curva, mais urgentes"): barra "Filtrar:" em cima das 4 colunas (`pfMsGfBarraHtml`,
  estado `window._pfMs.gf` {forn,fam,marca,curva,urg}, `pfMsGfSet`; os números de cima continuam contando tudo). Cada item vira atributos (`pfMsGfSol`/`pfMsGfRep`/`pfMsGfMapa`/`pfMsGfOc`) e passa
  no `pfMsGfPassa`: família = `pfNcFamilia` pela descrição (`pfMsFamDe`), curva = a da planilha (`pfMsCurvaDe`, índice `pfMsCurvaIdx`), mapa só por fornecedor/urgente (`soForn`; `pfMsMapas` agora
  devolve `forns`). 🔥 urgente = casada/urgente · zerado/perdeu venda/Avise-me/acaba antes de chegar · mapa casado ou parado 3+ dias · ordem atrasada ou com item casado. O ⛶ de ampliar coluna (Mesa e
  Chamados) virou ícone desenhado `pfIcAmpliar()` — em alguns computadores aparecia um quadradinho vazio. Captura `docs/referencias/mesa-filtros/feito-geral.png`.
- v115.2774 BUG ("aqui não tem foto?" — Alt+B do RR60131): o card vinha da planilha do estoque, que não tem foto. Sem foto, o `pfItemCardAbrir` usa a da ficha do produto no cadastro
  (mesmo código, só letras+números) e, sem ela, a 1ª foto do 📄 Data Sheet (`pfDsDoCod` + `pfDsAbs`). Captura `docs/referencias/data-sheet/feito-altb.png`.
- v115.2775 (print da ficha do RR60131 vazia: "não deveria vir mais informações do Data Sheet para a ficha? vamos aproveitar"): o Data Sheet preenche SÓ os campos VAZIOS da ficha do produto
  (`pfDsFichaValores`/`pfDsFichaCompletar`): descrição resumida (TIPO + componente), descrição completa (tipo, marca, componente + cilindros, cilindrada, admissão, potência, tensão), unidade PÇ,
  NCM (se o data sheet tiver; "00000000" conta como vazio), grupo pelo tipo (`PF_DS_GRUPO_TIPO`) e as observações (especificações, vem com, garantia — 1x, marca "DATA SHEET DO FABRICANTE"), +
  `especificacoes`/`dsId`. Ao abrir a ficha (`pfDsFormBtnHtml` → `pfDsFormPuxar(true)`) os campos vazios já vêm em amarelo + aviso, o 💾 Salvar grava; botão "📥 Puxar dados do Data Sheet".
  O "📷 Pôr as fotos na ficha", a ficha criada pelo Data Sheet e o automático 1x por navegador (flag `pf_ds_fotos_2775`) gravam os dados juntos. Captura `docs/referencias/data-sheet/feito-ficha.png`.
- v115.2776 (print da janela do Data Sheet: "opção de mandar só as fotos pro cliente" + "botão pra incluir o Data Sheet" + "um pra colocar fotos e também vídeos"): botões novos no `pfDsHtml`:
  📷 Mandar só as fotos (`pfDsFotosEnviar`, janela `pfDsFotJan`: marca fotos/vídeos, 💬 WhatsApp com os LINKS `pfDsEnvWhats`, 🔗 copiar links, ⬇ Baixar as marcadas `pfDsEnvBaixar`, 📋 Copiar a foto `pfDsFotoCopiar`
  = PNG na área de transferência pra colar na conversa), 🎞️ Fotos e vídeos (`pfDsMidiaAbrir`, janela `pfDsMidJan`: Colar print / Carregar arquivo (vários, imagem e vídeo até 50 MB) / Ctrl+V / arrastar →
  `pfDsMidiaSubir` em `ferramentas-arquivos/datasheets/<id>/`; link do YouTube `pfDsMidiaLinkAdd`; ✕ tira) e ➕ Novo Data Sheet. Vídeos em `d.videos` [{u|yt,nome}] (`pfDsVideosHtml`). Gravar = `pfDsGravarD`.
  Capturas `docs/referencias/data-sheet/feito-mandar-fotos.png` / `feito-fotos-videos.png`.
- v115.2777 **📋 Aplicação pelo print** (prints do CAT SIS 416E/CBD05534/3054C·C4.4 + ficha do RR60131: "já coloca uma IA pra ler o print e já add na ficha… e cadastra nas máquinas" → "quero um sistema MONSTRO"):
  📋 Colar print / ⬆ Carregar arquivo em 🔧 Aplicações da ficha do produto (`pfAplOrigemForm`) e no cabeçalho da página da máquina (`{maq:chave}`) → IA `PF_APL_PROMPT` (`pfAplPrintLer`: máquina marca/modelo/tipo_en→`ftTipoTraduzir`/nº série/ano +
  componentes grupo/fabricante/modelo/nº) → janela `pfAplPrintJan` (editável, ✅ já existe / 🆕 nova, caixinha por componente, rádio "a peça vai aqui", Ctrl+V cola outro print) → `pfAplGravar`:
  ficha técnica (cria mínima `criadoDe:'print'` se não existe; série = PREFIXO `pfAplPfx` CBD05534→CBD; ano, categoria e componentes só nos campos VAZIOS de `MAQ_FT_COMPS`, 2 modelos do mesmo grupo = "3054C / C4.4";
  nº inteiro em `rec.doPrint`, mostrado na página da máquina "Nº do print") + aplicação em APLIC_KEY {codigo, equip, marca, modelo, veiculo, marcaVeiculo, deprint} (liga a peça na máquina; não duplica) + linha
  na tela da ficha (amarela, grava no 💾 Salvar). Capturas `docs/referencias/aplicacao-print/feito-*.png`.
- v115.2778 **🔧 Troca de motor — periféricos** (Vitor: "nessas ocasiões de motor, um lugar pra marcar as peças que o cliente precisará usar do motor antigo… alguns periféricos podem não ser
  compatíveis… adaptações" + "cada aplicação dos motores tem essas peculiaridades"): lista compartilhada **`pfMotorTroca_v1`** (3 listas da sync + rótulo) [{id 'mt:<motor>|<maqChave>' ('' = 🌐 geral do motor),
  motor (modelo do Data Sheet, ex. 1104A-44), cod, maq, maqNome, itens:[{n,st reap|adapt|novo,obs,cod}],tsMod,del}]. Janela `pfMtAbrir(motor,cod,maq,nome)`/`pfMtRender` (`pfMtJan`): chips Geral + máquinas onde o
  motor tem aplicação (`pfMtMaqsDoMotor` pelos códigos do Data Sheet em APLIC_KEY) + "+ outra máquina"; itens com ♻️/🔧/✅ (`PF_MT_ST`), observação, código; sugestões `PF_MT_PERIF`; na máquina mostra os da geral
  que valem ali ("marcar nesta máquina" troca). Lista final = máquina + geral (`pfMtItensEfetivos`) → 📋 Copiar / 💬 Mandar pro cliente (`pfMtTexto`, pfWhatsAbrir). Onde: bloco no Data Sheet do motor (`pfMtDsBlocoHtml`),
  botão "🔧 troca de motor (N)" na linha do MOTOR da página da máquina (`pfMtMaqBtnHtml` → `pfMtDaMaq`: escolhe o motor novo se tiver mais de um), etiqueta "🔧 troca de motor · N a adaptar · confirmar" na
  cotação e no Alt+B (embrulha `pfDsEtqHtml`/`pfDsAltbHtml`). Capturas `docs/referencias/troca-motor/`.
- v115.2779 ("essas coisas podemos colocar também na cotação, pra já sair pro cliente nas observações"): com a cotação aberta (`pfMtCotAberta`) a janela 🔧 Troca de motor tem
  "📝 Pôr nas observações da cotação" (`pfMtPorNaCot`): 1 linha `pfMtObsTexto` ("TROCA DE MOTOR PERKINS 1104A-44 NA CATERPILLAR 416E — PRECISA ADAPTAÇÃO: … [obs]. REAPROVEITA…", rótulo `pfMtObsRot`
  = marca + modelo do Data Sheet, sem distribuidor) no `v.obsCli` (sai no PDF/WhatsApp/pré-pedido); pôr de novo troca a linha. **`offsetParent` é null em elemento fixed — não usar pra saber se está visível.**
- v115.2780 (pendências da varredura, feito à noite): 1) tela de 1280 px — a tabela da cotação (~1.340 px) passava da área e VENDA/MARGEM/AÇÕES ficavam atrás da rolagem lateral:
  `vendasItemColsFixar` (chamado no `vendasItemDistribuirLarguraSobra`) prende as últimas colunas (data-col 11/12/13, se forem as últimas) à direita com sticky quando a tabela não cabe; larguras do Vitor
  não mudam. 2) resumo "Itens 7 · Imediatos 10": `vendasResumoNums(v)` conta tudo por PEÇA (código do cliente, senão o nosso; imediata = alguma marca com saldo), total com o preço digitado e
  `vendasMoedaBR`; botões de negativos continuam pelas linhas sem saldo (`_negLinhas`). Varredura de ~90 telas com a demonstração: nenhum erro de JavaScript.
- v115.2781 BUG (iPad em pé / tela estreita): a barra azul da cotação rola de lado e minimizar/maximizar/FECHAR ficavam fora da tela; a aba encolhia até 25 px (nome em cima do ↶ ↷).
  Os 3 botões da janela + separador agora ficam num grupo PRESO à direita (`janGrupo`, sticky right:0, fundo azul) e as abas não encolhem (flex-shrink 0). Capturas no scratchpad.
- v115.2782 + extensão **4.79** BUG ("não tinha que ir pro meu dia?" — Mauri - Usicana: cliente "Despachar hoje ok", você "Claro. mando sim", depois "Ótimo dia" + 🙏):
  o 📦 Pedido a emitir só olhava a ÚLTIMA mensagem sua e as 4 últimas da conversa, e não tinha "despachar". Agora `pedidoVigiar` olha as suas 4 últimas do fim da conversa e as
  4 últimas do cliente nas 12 últimas mensagens; palavras novas `PF_PE_MIM_2782` (mando sim, despacho hoje…) / `PF_PE_CLI_2782` (despachar hoje, pode despachar, manda hoje…),
  somadas 1x em quem já tinha lista salva (`o.v2782`). `PF_EXT_VER_NOVA`='4.79', zip refeito.
- v115.2783 + extensão **4.80** ("se tem 2 separados, qual a melhor maneira de mandar já os 2 pra cotação de uma vez?" — "2244536 - 01" e "1946725 - 01" em balões separados):
  no `selosVigiar`, mensagens SEGUIDAS do cliente (sem mensagem sua no meio) com código viram UM selo só no último balão com código, lendo todas (+ as dele logo depois,
  ex.: "Original Caterpillar") — "Criar cotação no PF" leva tudo. Uma só mensagem com código continua com o selo dela. `PF_EXT_VER_NOVA`='4.80', zip refeito.
- v115.2784 BUG (print do 📄 Cotar no WhatsApp: 181199A4 "não achei" — está na lista Carraro OM = 134725): o `pfExtCotar` não consultava a lista de conversão Carraro (só a cotação,
  `vendasAdicionarItem`). Agora, sem achar no estoque nem nas conversões das fichas, procura no `pfCarraroDe`: nº Carraro com estoque = usa a ficha (código do cliente em `codCli`); sem estoque =
  `o.carConv` e a resposta diz "= CARRARO 134725, vou verificar o prazo"; marca pedida CARRARO conta como ✔. 87524409 não está em nenhuma das listas (continua "não localizei").
- v115.2785 + extensão **4.81** BUG ("pq só achou um" — cliente mandou "PL-249=50pcs / PL-241=50pcs / JF-0026=15pcs", Tecfil/Wega): o `pfExtLerPedido` só aceitava código com 4+ números
  e a quantidade grudada depois do "=" não era lida. Agora letras + traço + 3 números (PL-249) também é código (PF e extensão `ehCodTk`, selo 📄) e "=50pcs" / "=50" no fim da linha = quantidade.
  Testado: PL-249 ×50, PL-241 ×50, JF-0026 ×15, selo 📄 3. `PF_EXT_VER_NOVA`='4.81', zip refeito.
- v115.2786 BUG ("pq não acha Sotreq aqui?" — Mapa → Fornecedores do mapa → + Adicionar): a janela "Incluir fornecedor(es) em todos os itens" (`mapaAbrirFornecedoresEmTodos`) e a de remover
  mostravam e buscavam só pela RAZÃO SOCIAL — fornecedor cadastrado só com nome/fantasia aparecia "(sem nome)" e a busca não achava. Agora mostra razão > fantasia > nome e busca nos três + código.
  A Sotreq (forn_1786130489075_b226c, 000053, CNPJ 34.151.100/0001-30, razão vazia) também está na lista `cad_fornecedores_deletados` — foi apagada do cadastro (perguntei ao Vitor se restaura).
- v115.2787 + extensão **4.82** ("aqui não manda pro PF com o preço da Triex?" — PDF/print da cotação do JBoss lido pelo 🤖 Ler com IA do WhatsApp virava pedido e o preço era recalculado): o `pfExtCotarImg`
  pede à IA pra dizer se é COTAÇÃO DA TRIEX (1ª linha TRIEX_JBOSS + JSON do `PF_JB_PROMPT`); se for, guarda em `window._pfExtJbPend` e devolve {jboss:true}; a extensão chama a acao `jbAbrir` (com foco no PF)
  → `pfExtJbAbrir` abre o 📥 Cotação do JBoss já lido (cliente da conversa, preço da Triex, entra no ☀️ Meu dia). Pedido de cliente continua igual.
- v115.2788 + extensão **4.83**: 1) **sufixos dos rolamentos explicados** ("tô na dúvida se são de bronze mesmo… tenho medo de cotar errado" → opção B da prévia `docs/referencias/rolamento-variacoes/previa-sufixos.png`, captura
  `feito-sufixos.png`): no 🔧 Quero com… cada código vem DESMONTADO (`rolVarPartes`/`rolVarPartesHtml`, dicionário por marca `ROL_VAR_SUF` — entrada com 4º item = pedaço que se divide em 2, ex. SKF ECM = EC + M;
  cores `ROL_VAR_COR`: laranja gaiola, verde folga/precisão, azul interno, roxo vedação/trava/furo, cinza "?" = sem explicação) + coluna CERTEZA (✔ `ROL_VAR_FONTE` da marca / ❔ conferir) + caixa "✅ Confirmar antes
  de cotar" (`rolVarConfirmarHtml`, pergunta `rolVarPerguntaTxt` escolhendo a marca, 📋/💬). Item posto pelo ➕ ganha `it.rolConfirmar` {txt,ok} → etiqueta de alerta "⚠ … confirmar com o fornecedor" (clique = ✔, `rolVarConfOk`).
  Sufixo novo descoberto → linha no `ROL_VAR_SUF`. 2) WhatsApp ("um botãozinho pra só criar a cotação e deixar minimizada" + "deixa as 2 opções"): no selo 📄 do balão, "⬇ Criar minimizada" ao lado do "Criar cotação no PF"
  → abrirCot com `minimizar` e sem foco → `pfExtAbrirCot` cria, salva e minimiza (`_vendasMinimized` + `vendasRenderTabs`). Captura `docs/referencias/whatsapp-menu/feito-criar-minimizada.png`.
- v115.2789 ("sem precisar trazer o PF para frente, sabe?"): o "⬇ Criar minimizada" não faz mais a pergunta "atualizar a cotação recente?" (ela ficaria escondida no PF) — sempre cria uma nova, minimizada (`!a.minimizar` no `pfExtAbrirCot`).
- v115.2790 + extensão **4.84** BUG ("Mas agora puxa até o que eu ja tinha cotado né?" — selo 📄 da Meire - S.O.S Cardans juntava o 3-4-3091-1 de antes da sua resposta):
  sua resposta sem texto (foto/PDF da cotação do JBoss) não tem `[data-pre-plain-text]` e não separava os pedidos da 4.80. O `selosVigiar` agora monta a sequência pelas
  LINHAS da conversa (`msgLinhas`): linha sua corta, e 1 h+ entre mensagens do cliente também corta. E "o 927" virava O000927: a regra "letra sozinha + número" trata
  o/a/e como palavra (só junta se o código existe no estoque).
- v115.2791 ("aqui pode exibir o numero da cotação e nome fantasia… nas abas tbm" — lista "Cotações abertas" do dock e abas da cotação com "Nova #Nova"): a aba guardava o nome/nº de
  quando abriu. `pfCotTabRot(t)` lê da cotação na hora (nº + fantasia, senão razão; "sem cliente") nas abas (`data-pfcottab`) e no flyout do dock; um relógio de 1,5 s atualiza o texto
  da aba quando a cotação ganha número no salvar automático (sem redesenhar a janela).
- v115.2792 BUGs ("li esse print como novo, mas já tinha um cadastro… não pegou nenhuma informação" + "fui pelo botão de aplicação, mas também não pegou nada" — print do site da REI,
  S671 GARFO, lista com 2 peças): 1) ➕ Cadastrar item com código que já existe só avisava "use o Colar print" e jogava tudo fora — agora pergunta "✔ Juntar no que já existe" → `ccNovoJuntar`
  (preenche descrição/medidas vazias, soma especificações, aplicações, monta com e equivalentes sem repetir, foto se não tem; tsMod + pfSyncPush). 2) 📋 Colar print de aplicação: o pedido à IA diz
  o código do card e explica o layout da REI (Nº Conversão/Substitui = equivalente, Aplicação "DAF Garfos" = montadora DAF, Especificações); resposta em LISTA de peças → fica a do código do card;
  leitura vazia mostra "⚠ ver o que a IA respondeu" (`window._ccPrintAplBruto`).
- v115.2793 + extensão **4.85** ("vamos colocar no botão direito. opção de já enviar lá para o leitor de peça"): botão direito numa mensagem (menu do WhatsApp e do Chrome, também com texto
  selecionado) → "📝 Mandar pro Leitor de Peças" (`msg_leitor`/`sel_leitor` → acao `leitor` com foco → `pfExtLeitor`: abre Ferramentas → Leitor de Peças, põe o texto no `#lpTexto` sem a hora do fim e chama `lpLerTexto`).
- v115.2794 BUG ("pq apareceu 3 itens?" — WhatsApp "219000645 BOMBA CARRARO 135190"): o WhatsApp pinta o número como telefone e o texto vinha 2x (sozinho e na linha) → código repetido
  sem marca não entra de novo (com marca completa o que entrou sem). E linha com 2 códigos em que o 2º vem logo depois de uma MARCA ("… CARRARO 135190") ou é o nº Carraro do 1º na lista
  de conversão (`pfCarraroDe`) = a MESMA peça: fica o 2º com a marca, o 1º vira `codCli` (pós-passada no fim de cada linha do `pfExtLerPedido`).
- v115.2795 + extensão **4.86** ("cadê o sem cadastro" — print do menu do botão direito com só "Resposta curta (NEGATIVO, ZEROU…)"): no menu do WhatsApp cada palavra da resposta curta
  (`qkPal`: NEGATIVO / SEM CADASTRO / ZEROU, editáveis no ✏️ da janelinha) vira item direto `msg_qk` → escreve "CÓDIGO - PALAVRA" pra cada código da mensagem (`lerCods`), sem abrir a janelinha.
- v115.2796 + extensão **4.87** ("isso foi uma confirmação de pedido. na descrição do áudio" — áudio "deixa esse pedido lá no balcão… vou retirar"): o texto do 📝 Descrever este áudio
  (`audDescrever` → `audPedido`) passa pelas mesmas regras do 📦 Pedido a emitir (palavras do cliente/suas, `peCaraDePedido`) + jeito falado novo `peConfirmaFalado` ("pedido" + deixa/separa/
  retira/busca/fecha/fatura/emite/despacha, ou "vou retirar/buscar", "pode separar/fechar/faturar…", "confirmo" + pedido/peças/isso…) — vale também nas mensagens de texto. Lembrete com "🎤 " na frente.
- v115.2797 + extensão **4.88** (print do Ricambi: PDF "Pedido_014224triex.pdf" + "segue pedido" — "cliente me mandou um pedido. o PF já deveria fazer algo?"): 1) PDF com nome de pedido
  (`PE_DOC_PED_RE`: pedid / ordem de compra / OC 123 / PC 123) que o cliente mandou DEPOIS da sua última mensagem (`peDocPedidoCli`) = 📦 Pedido a emitir (`pedidoVigiar`, gat "📎 nome.pdf").
  2) Aba Cotação do painel: com PDF/foto do cliente, o "🤖 Ler o pedido/PDF com IA e montar a cotação" (acao `lerDocCli`) já aparece em cima, sem precisar clicar em Cotar antes.
- v115.2798 BUG ("a cotação foi aberta. mas ficou com isso na frente" — cotação aberta pela extensão com a tela inicial atrás): o painel Timer/Pendências/Lembretes da tela inicial
  ficava por cima da cotação (a cotação é janela sobre a home, `currentView` continua 'home'). `pfPainelTarefasAtualizarVisibilidade` (roda a cada 1 s no `pfAvisosWatch`) esconde o painel
  com o `#vendasModal` aberto e não minimizado.
- v115.2799 ("mandei uma cotação da Triex… bastante coisa poderia já ter preenchido, como forma de pgto, número de cotação"): no 🧾 Preencher atalho com ficha do cliente, o documento pode ser
  uma COTAÇÃO/PEDIDO (Triex/JBoss ou do cliente): o pedido à IA pega os dados do CLIENTE dela (nunca os da Triex) e devolve `pedido` {cotacao,valor = Total Geral,condicao} → vai pro
  `window._ferrCred` e já preenche Nº da cotação / Valor do pedido / Condição do "💳 Pedido pra análise de crédito" (`ferrAtalhosTextoPreencherAnalisar`).
- v115.2800 **⚙️ Quem recebe os e-mails** (Vitor: "nos cards que geram e-mail vamos colocar uma engrenagem… definir quem recebe… incluir ou excluir alguém"): ⚙️ no canto de baixo
  dos cards (`pfEmailDestCardBtn` nos 2 `mkCard`, mapa título→id `PF_EMAIL_DEST_CARD`; só gestor+/admin `pfEmailDestPode`) → `pfEmailDestAbrir(id)` (janela `pfEmailDestJan`: PARA e CC com
  ✕ / ➕ e-mail + nome, ↺ padrão). Config compartilhada **`pfEmailDest_v1`** {por:{id:{para:[{e,n}],cc:[{e,n}]}},ts} (3 listas da sync); padrão `PF_EMAIL_DEST_PADRAO`: trf Transferência,
  ccc Carta de Correção (`pfCccDestAplicar` reescreve os CCC_*), cond Condição de Pgto, ajuste Ajuste de Saldo (EmailJS, 1 envio por destinatário), solic Solicitação de compra (as 2 janelas
  do compras@), snf Solicitação de NF (continua no `__cfg` dela). Uso: `pfEmailDest(id)` / `pfEmailDestMailto(id,assunto)`. E-mail novo com destinatário fixo → entrada no PADRAO + no CARD.
- v115.2801 (pedido de compra da Geomaq 261079: "número de pedido é importante. E me mostrar o que está diferente da cotação para o pedido" + Cálculo NF: "aumenta os campos dos valores… fica cortado" + "segurar o item com o cursor e ele mudar de posição"):
  1) 🧾 Ler pedido do cliente: arquivo (PDF/print) vai pela IA em JSON (`PF_PED_JSON_PROMPT` → `pfPedJsonLer`: numero, data, condicao, transportadora, obs, itens {codigo = NOSSO — coluna Cod.Forn / "(Cod.Cliente: X)" —,
  codCliente, descricao, qtd, marca, preco}; falhou = jeito antigo `PF_PED_PROMPT`, que também ganhou a regra da coluna do nosso código) → texto pro motor `pfPedJsonTexto` (mesmo código repetido = 1 linha com a
  qtd somada). Campo "Nº DO PEDIDO DO CLIENTE" na janela (`#pfPedNum`, manda sobre o lido). Pedido gravado na cotação **`v.pedidoCli`** {num,data,condicao,transp,obs,itens,em} (salvo/aberto/reaberto junto) por
  `pfPedAnexar` (gancho no fim do `pfExtAtualizarCot`; cotação nova = espera a cotação abrir, 25 s). Comparação `pfPedDiff` / janela `pfPedDiffAbrir` (`pfPedDifJan`): qtd, preço (±0,5%), 2 preços no pedido, marca trocada,
  não estava na cotação, não achei, condição ≠, "na cotação mas NÃO no pedido", totais; botões `pfPedUsarCond` / `pfPedUsarPrecos` (vendaOverride, desfazer volta). Aviso 🧾 na caixa de avisos (`pfPedAvisoCot`).
  Pedido de Venda: `pedidoCliente` = nº; observação "PEDIDO DO CLIENTE Nº …" e transportadora pedida já escritas. **BUG junto:** "Atualizar esta cotação" passava só {num} e cotação criada na sessão (aba `nova_…`)
  abria uma aba VAZIA — agora passa `_tabId`. Captura `docs/referencias/pedido-cliente/feito.png`. Ainda NÃO: o caminho do WhatsApp (pfExtCotarImg) não guarda o nº/preço.
  2) Cálculo NF (`nfRenderTabela`): valores `white-space:nowrap` + min-width 96, campos de edição 100 px; linha arrastável (alça ⋮⋮, `nfArrIni`/`nfArrSobre`/`nfArrSoltar`/`nfArrFim`; as edições moram no item).
- v115.2802 ("quero. Mas coloque o nome intuitivo de pedido, pra eu não pensar que é de venda"): na tela vira **"Pedido de compra do cliente"** (botão "🧾 Pedido de compra do cliente" na barra dos itens,
  janela, aviso, comparação "× cotação", obs do PV "PEDIDO DE COMPRA DO CLIENTE Nº…", PF_FUNCOES). **WhatsApp também**: `pfExtCotarImg` (botão direito no PDF/foto → Ler com IA) pede `PEDIDO_JSON` + o
  `PF_PED_JSON_PROMPT` quando não é cotação da Triex → `pfPedJsonLer`/`pfPedJsonTexto`; com nº/preço/condição/transportadora guarda `window._pfPedPend` {P,wa:1,k} por 15 min → "📄 Abrir a cotação no PF"
  (`pfExtAbrirCot` → `pfPedAnexarQuandoAbrir`, ou o gancho do `pfExtAtualizarCot`) põe o pedido na cotação e abre a comparação. `R.pedCompra` = nº (a extensão ainda não mostra).

- v115.2803 + extensão **4.89** BUG (painel do WhatsApp, "2-40-2521 · 🔍 seria: 2-40-1521": "o código estava errado. Selecionei, mas abriu a cotação com a errada"): o chip escolhido
  (`o.perg`) só mudava a resposta. Agora `itensPF` (whatsapp.js) manda pro PF o código escolhido (marca dele, o digitado vira código do cliente) no "📄 Abrir a cotação no PF", no PDF e no selo;
  chip escolhido mostra "✔" + "na cotação vai o X". Chips sem repetir o mesmo código (`pfExtCotar` junta por código, aparecia 4x). Botão "⬇ Criar minimizada" também no painel (acao `abrirCotMin`).
- v115.2804 ("deixa sempre visível o 28 dias também" — 💳 Pedido pra análise de crédito do Preencher atalho): os botões de condição (`ferrPreencherCredChipsHtml`) sempre têm "28 dias" logo depois do À vista, qualquer que seja a faixa da tabela Triex.
- v115.2805 + extensão **4.90** ("pq esse logo feio aqui? … e não nosso logo original"): o botão da coluna do PF MINIMIZADA mostrava só o texto "PF" num quadrado azul (feito assim na 4.5, nunca usou o logo). Agora é o logo do PartsFlow (`logoSvg(f,l,px)` ganhou o tamanho; `.pfwa-botspf` sem fundo). Junto: prévias do 🎯 Acompanhar cliente em `docs/referencias/acompanhar/` (`previa.png` + `orbita.png`) — Vitor escolheu a **B (anel tracejado)** na Órbita; falta confirmar faixa de prospecção e os 7 dias.
- v115.2806 BUG GRAVE ("ícones antigos na barra" + "Ferramentas sem nada"): na v115.2803 um comentário `//` no MEIO de uma linha minificada engoliu o `}catch(e){}}` do resto da linha → SyntaxError no bloco de script da linha ~75874 (25 mil linhas mortas: ícones escolhidos, Ferramentas…). Virou `/* */`. **Antes de publicar SEMPRE rodar a checagem de sintaxe (`new Function` em cada `<script>`); comentário no meio de linha = `/* */`, nunca `//`.**
- v115.2807 + extensão **4.91** (Vitor: "onde coloco se o contato for aqui da empresa?" → "quero o colega da empresa" + "marcar que tem um pedido pro cliente pra ser enviado, botão direito no contato" + "botão direito na imagem, mandar a plaqueta pro PF, pra Máquinas"):
  1) **👔 Colega** no 👤 Salvar contato (3º modo `svModo='colega'`, classe `sv-iscol` esconde cliente/fornecedor/código/CNPJ, empresa padrão Triex) → acao `salvarColega` → `pfExtSalvarColega` (pfContatosWhats_v1 `colega:true`, empresa, pessoa, cargo; salvar como cliente/fornecedor tira). `pfExtLigadoColega` vem PRIMEIRO no `pfExtAcharK`/`pfExtQuem` → tipo 'colega' (painel "👔 é colega da empresa", botão 👤 roxo `.col`, lista "👔 colega · cargo"); `autoEhCliente` = nunca recebe automática.
  2) **📦 Tem pedido pra enviar**: o menu do WhatsApp na CONVERSA da lista (Arquivar/Fixar/Marcar como não lida…) ganha itens do PF (`cvMenu`/`cvProcurar`; `wmPor(lista,modelo,fixos)`): 📦 Tem pedido pra enviar / ✔ Pedido enviado, 🤝 Abrir ficha, 🔕 automática. `cv_ped` também no menu do Chrome. → `pfExtPedidoMarcar` (pendência `pp_emit_m…` com `k` se cliente ou `nomeWa`, + CRM prox hoje; obs opcional) / `pfExtPedidoEnviado` (fecha todos daquele contato). `pfPeAbertasPorK` indexa também `w:<nome>` → `emitir` em todo tipo de conversa; chip 📦 `.pfwa-emch` ao lado do nome.
  3) **🏷️ Plaqueta → Máquinas**: botão direito na FOTO (menu do WhatsApp `img_plaq` e do Chrome) → acao `plaqueta` → `pfExtPlaqueta` → `pfAplPrintLer(file,{wa:1,foto})` (o 📋 Aplicação pelo print da v115.2777); gravar põe a foto em `rec.fotoPlaqueta` se vazia (+ tsMod).
  Ideia anotada (lembrar o Vitor): **🪪 Cadastro pelo WhatsApp (abrir/reativar)** no PF_FUNC_IDEIAS — cartão igual ao do portfólio quando o cliente manda CNPJ.
- v115.2808 BUG ("pq não mostra a luva aqui, sendo que está lá nos componentes?" — Alt+B/extensão do 5-515X, Monta com sem a luva 6-3-2651KX): o `ccMontaComBuscar` só achava o código
  gravado no "Monta com" escrito IGUAL (índice exato); o card usa o `pfInfoItemPorCodigo` (sem maiúscula/espaço). Agora `_acha(mc)` = índice exato > só letras+números (`ccNormCod`) > `pfInfoItemPorCodigo`.
- v115.2809 ("se a ponteira é fixa ou deslizante deve estar na descrição"): a tabela MONTA COM do card dos Componentes Cardan e a lista 🔗 Monta com do Alt+B/extensão mostram
  "PONTEIRA FIXA"/"PONTEIRA DESLIZANTE" no lugar de "PONTEIRA" (`ccPontRotulo` no card e no `pfItemCardMcLista`).
- v115.2810 + extensão **4.92** **🔗 Monta com no botão direito do WhatsApp** (prévia `docs/referencias/whatsapp-montacom/previa.png` → "top. pode ser!"): `sel_mc` (seleção) / `msg_mc`
  (mensagem, também no menu do próprio WhatsApp) / botão "🔗 Marcar peças do Monta com ›" no Alt+B → `mcAbrir` (`#pfwa-mc`) → acao `montaCom` → `pfExtMontaCom`: códigos do texto
  (`pfExtLerPedido`, sem achar = `pfAltbAchados`) → `pfItemCardMcLista` de todos sem repetir, por tipo (Spicer na frente), cada peça com as marcas do estoque (do código e dos "também", `esc` =
  Spicer com saldo > com saldo > Spicer > 1ª). Marca as peças (marca/qtd, "incluir também" a peça base) → ➕ Pôr na cotação de hoje (`cotHoje` com itens), 💬 Pôr na conversa
  (`escreverNaCaixa`), 📋 Copiar. Simulador com exemplo. E ("quando eu mandar do whats pro leitor, o que eu mandar de novo, inclua na mesma leitura e vá acrescentando"):
  `pfExtLeitor` com a lista já com itens e envio anterior pelo WhatsApp em até 4 h (`window._lpWaTs`) chama `lpLerTextoReal` direto = soma sem perguntar (antes, com a lista em revisão,
  a caixa `#lpTexto` não existia e nada acontecia); 1º envio com lista antiga continua perguntando Substituir/Adicionar.

- v115.2811 + extensão **4.93** **💲 Preço do concorrente** (Vitor: "como está nossa parte de colocar o preço do concorrente?" → "bora. coloca data e quem foi o cliente" + "botão de subir
  arquivo, caso o cliente envie a cotação"; capturas `docs/referencias/preco-concorrente/`): lista compartilhada **`pfPrecoConc_v1`** (3 listas da sync + rótulo, lápide `del`)
  {id,cod,desc,marca,conc,preco,qtd,cliente,k,cot,data,obs,msg,de cot|whats|arquivo|altb,arq{path,nome},por,porNome,tsMod}. Janela `pfPcAbrir(o)`/`pfPcRender` (`pfPcJan`, z 100062, Esc/✕
  perguntam se mexeu): CONCORRENTE (datalist `pfPcConcNomes`), CLIENTE QUE PASSOU, DATA, COTAÇÃO Nº, peças (código/descrição/marca dele/preço/qtd), observação; 📋 Colar print / ⬆ Carregar
  arquivo / Ctrl+V = cotação do concorrente → IA `PF_PC_PROMPT` (`pfPcLerArquivo`, arquivo guardado em `cadastro-clientes/interno/precos-conc/`); chips com as peças da cotação (`pfPcChip`).
  Entradas: botão direito no item da cotação (`pfPcDaCot`), Alt+B (`pfPcAltbHtml` → `pfPcDoAltb`), WhatsApp (acao `precoConc` → `pfExtPrecoConc`: texto lido por `pfPcLerTexto` — preço,
  concorrente depois de na/no/da/pela…, marca, códigos sem confundir o preço —, peças da última cotação do cliente em 30 dias `pfPcUltCotDe`; foto/PDF → IA). Aparece: etiqueta de alerta
  na cotação `pfPcEtqHtml` ("⚔️ ODAPEL R$ 2.200 · SPICER · data · cliente · cobrindo: margem X%") → `pfPcVer` (todos, com data, cliente, quem guardou, arquivo, 🗑). Extensão: `sel_pc`/`msg_pc`/
  `img_pc`/`doc_pc` (menu do Chrome e do WhatsApp) → `pcMandar`. Junto ("se já mandei o portfólio, vai me avisar com data?"): o cartão 📎 do material mostra "⚠ Você já mandou X pra ele
  em dd/mm (há N dias)" (`pfMatJaMandou` pelas ofertas/materiais do CRM; acao `materialDe` recebe `k`); o botão Mandar registra o envio (acao `materialEnviado` → `pfExtMaterialEnviado`, 1 por dia).
- v115.2812 ("o preço do concorrente vai aparecer parecido com a tabela de mapa?"): a janela 💰 Preços dos fornecedores (coluna FORN. / Alt+F, `pfFpCorpoHtml`) ganhou embaixo o bloco
  **⚔️ Preços dos concorrentes** (`pfFpConcHtml`: CONCORRENTES / MENOR / MAIOR / MÉDIA / ÚLTIMO + tabela DATA / CONCORRENTE / MARCA / PREÇO / CLIENTE QUE PASSOU / QUEM GUARDOU, mesmo filtro de
  período; "➕ Guardar preço do concorrente" = `pfFpConcNovo` → `pfPcDaCot`). Item sem preço de mapa mas com concorrente = botão ⚔️ N vermelho na coluna FORN. Captura `docs/referencias/preco-concorrente/feito-na-tabela-forn.png`.
- v115.2813 + extensão **4.94** BUG ("aqui foi anotado para o meu dia? seria bom deixar um sinalzinho" — "E segunda faturo e te mando"): o 📦 Pedido a emitir só pegava a promessa com o
  dia DEPOIS do verbo ("faturo segunda"). `PE_PROMESSA2_RE` (dia antes do verbo: "segunda faturo", "amanhã cedo te mando") + `pePromessa(n)` no `pedidoVigiar` e no 📦 do balão; o sinal
  já existia (selo "📦 emitir" na mensagem + 📦 N ao lado do nome, v4.72). Simulador: contato "Rafael - Cardans Meira". Captura `docs/referencias/whatsapp-avisos-discretos/feito-segunda-faturo.png`.
  Obs.: pedido a emitir NÃO vai pra 🛒 Mesa (é do comprador) — fica em Pendências e ☀️ Meu dia › Retornos combinados.
- v115.2814 **📦 Meus pedidos** (Vitor: "uma parte só pra pedidos… visualizar de forma dinâmica em qual etapa está… e pra não esquecer de faturar" → opção A da prévia `docs/referencias/meus-pedidos/`, capturas `feito-*.png`):
  card em Vendas (`_meuspv`) → `pfMpAbrir` (tela `#pfMeusPed` z 10040, Esc; ▦ Quadro | ☰ Lista `pf_mp_modo`). `pfMpDados(vend)`: pedidos do `pvLoad` do vendedor (`vendedorEmail`; gestor escolhe, padrão = os dele) por `status`
  (`PF_MP_COLS` emitir/aberto/separado/conferido/faturado/despachado — despachado só `PF_MP_DESP_DIAS`=7) + coluna 📝 A emitir = pendências `pp_emit_*` (só as do próprio usuário). Vermelho (`x.al`): lembrete de outro dia,
  emitido parado > 48 h, separado > 24 h sem conferir, conferido > 4 h sem faturar. Faturado = "💬 avisar cliente" (`pfMpAvisar`: pfWhatsAbrir com o texto, grava `p.avisadoEm`+tsMod). Menu do cartão `pfMpMenu`
  (ver pedido, ficha, cotação, `pfMpCobrarFat` copia o texto, `pfMpEmitido`). Faixa no ☀️ Meu dia `pfMpFaixaHtml(fv)` (só quando tem algo).
- v115.2815 + extensão **4.95** **📦 Meus pedidos na coluna da esquerda do WhatsApp** (prévia `docs/referencias/meus-pedidos/previa-extensao.png` → "gostei mais da esquerda"; capturas `feito-extensao*.png`):
  embaixo dos ícones do `#pfwa-rail`, um anel por pedido (`.pfwa-mpw`/`.pfwa-mpr`, conic-gradient `--p` = etapa 0/20/40/60/80/100, `--c` = cor da etapa, vermelho piscando `.pfwa-mpal` = `x.al`), nº do pedido embaixo,
  📝 = lembrete a emitir. A extensão pede `meusPedidos` a cada 60 s (`mpCarregar`) → `pfMpExt()` (cartões do `pfMpDados(eu)`, despachado só do último dia, vermelhos primeiro, `wa` = nome da conversa ligada ao
  cliente no `pfContatosWhats_v1`). Mouse = cartão `#pfwa-mppop` (barra das etapas, aviso); clique = abre a conversa (`flAbrir` pelo `wa`, senão pela razão); 💬 Avisar o cliente (faturado) = `mpTexto` →
  `pfMpTexto` (marca `avisadoEm`) e escreve na caixa (NÃO envia); 📄 Ver no PF (`mpVer`), 📋 Cobrar faturamento (copia), ✔ Já emiti (`mpEmitido`). Até 14 anéis + "+N" (irTela `meuspv`). Desliga em ⚙️ (`CFG.mp`).
- v115.2816 ("deveria estar mais organizado isso aqui" — cartão do lembrete 📦 Emitir o pedido no anel do WhatsApp e no 📦 Meus pedidos): título = só o CLIENTE e embaixo
  "desde 16/11 · 4 peças: 254686A2 ×5 · 2852161 ×3…" (`pfMpEmitParse`: cliente = texto entre " — " e ": "/" ["; peças = códigos da mensagem do cliente com a qtd "05 UND"/"PÇ"/"X",
  sem valores; sem código na mensagem = o `cod` da pendência; `pfMpPecasTxt`). Só no PF (`pfMpDados`/`pfMpExt`), a extensão não mudou.
- v115.2817 + extensão **4.96** **🎨 Ícones dos botões da coluna do PF no WhatsApp** (prévias `scratchpad` A/B/C/D → "gostei do A" → A1/A2/A3 → "os 3 fica legal" + "quando eu mudar o ícone lá, muda aqui também?"):
  quadrado branco (A) com 3 jeitos de ícone, escolha POR NAVEGADOR em ⚙️ → 🎨 Ícones dos botões (`ICO_EST` em chrome.storage `icoEst`, padrão **azul**): `azul` = ícones redondos azul-marinho do PF,
  `traco` = traço fino estilo WhatsApp (`ICO_SVG`), `cor` = ícones 3D coloridos do PF, `emoji` = o antigo (`icoHtml(k,emoji)`). Os PNG padrão moram na extensão (`extensao-whatsapp/icones/<estilo>-<botão>.png`,
  64 px, `web_accessible_resources` — o WhatsApp não carrega imagem de outro site). Trocar o ícone de um botão = botão direito nele (menos o 📄, que liga/desliga o aviso) ou clicar na lista do ⚙️ →
  acao `iconeEscolher` (com foco) → `pfExtIconeEscolher` → seletor de ícones do PF (`pfIconPickerAbrir('wa_<botão>')`, só admin) → fica no `pfIconOverrides` (compartilhado, vale pra todos) → a extensão
  puxa (`icoPuxar`: 5 s depois de abrir, a cada 2 min e quando a janela volta ao foco) pela acao `extIcones` → `pfExtIcones` (cada troca vira data: 64 px, `pfExtIcoDataUrl`). Lista dos botões no PF = `PF_EXT_BOTOES`
  (mesma ordem do `BOTOES` da extensão — botão novo, acrescentar nos dois + ícones nos 3 estilos). Visual D (barra) continua emoji + texto.
- v115.2818 **🪐 Órbita mais limpa + logo do WhatsApp** (Vitor: "nossa órbita. precisamos melhorar. urgente" + "cor quero deixar por linhas mesmo" + "algo de acordo com o logo do whats";
  prévia `scratchpad/orbcontato/previa2.png`): 2D mais alta (380–600 px + extra, era 200–380) e mais redonda (rx = ry×1,75, era 2,6); "30/60/90/180+ dias" em cima de cada faixa;
  enfeites (anéis, placas da marca/concessionária, rastros, pontinho do "cotando", halo, ▲▼) só com **✨ Enfeites** ligado no 🔍 Filtros (`pfOrbEnfeites`/`pfOrbEnfeitesSet`, localStorage
  `pf_orb_enfeites`; rastro ainda aparece no mouse); sem enfeites os nomes são dos 10 maiores em 12 meses. **`x.wa`** (no `pfOrbDados`): sit ≠ verde e último contato do `pfContatoRecente`
  = WhatsApp nos últimos `PF_ORB_WA_DIAS`=30 → logo do WhatsApp no canto do planeta (`pfOrbWaImg` = pack 384; 3D `pfOrb3DTexWa`, sprite sem transparência) e chip "em contato" (filtro 'wa';
  o chip 🔴 / filtro 'r' tiram os x.wa). Cor continua pela linha (grupo). Pendente combinado: lembrete semanal do relatório do JBoss e ler ~90 dias de conversa (pra x.wa valer antes de 16/11).
- v115.2819 **Órbita por LINHA + botão WhatsApp** (plano `docs/referencias/orbita-linhas/COMO-FAZER.md`, A+B+C+D): botão "WhatsApp" no cabeçalho liga/desliga o logo (`pfOrbWaLogo`/`pfOrbWaLogoSet`, `pfOrbPrefs_v1.wa`, por usuário) e o chip "só em contato" filtra; legenda das linhas embaixo (`pfOrbLinhaLegHtml`, clique = `_pfOrbLinha`, 'sem' = sem linha; entra no ↺ Ver tudo); `x.grupos` = `pfOrbLinhasDe(cad)` (cad.grupos/grupo, também por rótulo) → planeta dividido (2D `pfOrbPlaneta2D`, 3D `pfOrb3DTexPlaneta(array)`); sem linha = sugerida `pfOrbLinhaSug` (`pfGrupoSugerido` do cadastro ou 60%+ do valor comprado por `PF_ORB_LINHA_RE`) com contorno tracejado, nada gravado; balão "🏷️ marcar linha no cadastro ›" (`pfOrbMarcarLinha`). Cor pela situação continua no 🔍 Filtros. Altura desconta 44 px da legenda.
- v115.2820 (Vitor: opção 2 dos contadores + "opção de mostrar os clientes que não estão em contato nem por whats" + "não está claro o que está filtrando" + "o 2d tbm"): contadores do tempo sem comprar em TEXTO sem cor ("SEM COMPRAR HÁ até 30 d · 30–60 d · 60–90 d · +90 d"), grupo "WHATSAPP" (botão do logo, só em contato, 📵 sem contato = filtro 'semwa': sit ≠ verde e sem x.wa), legenda "LINHA (clique pra ver só ela)", faixa amarela `pfOrbMostrandoHtml` ("🔎 Mostrando só N clientes:" + cada filtro com ✕ + ver todos). 2D agora também deixa fraco quem compra/cota pouco (`x.opac` calculado no fim do `pfOrbDados`, mesma conta do 3D; ⭐/🌫️ mandam).
- v115.2821 BUG (print da Órbita com zoom: "não quero que a janela seja exibida com zoom" + "dei um zoom e fiquei preso na órbita, tive que atualizar"): a rodinha comum em cima da
  Órbita era sempre zoom dela (a página não rolava = preso) e a pinça do trackpad em cima do BALÃO dava zoom na página inteira. `pfOrbWheelZoomOk(e)` (2D `cv.onwheel` e 3D `el.onwheel`):
  rodinha comum = rola a página; pinça (Ctrl/⌘ + rodinha) = zoom da órbita; órbita ampliada (⛶) = rodinha também; página já com zoom do navegador (`visualViewport.scale>1`) = deixa o navegador
  tirar o zoom. Listener de wheel em captura no document: pinça sobre o balão/cabeçalho dentro do `#pfOrbitaWrap` não dá zoom na página.
- v115.2822 BUG ("o filtro das linhas está atrás da barra inferior. não consigo filtrar"): a legenda LINHA (`pfOrbLinhaLegHtml`) saiu de baixo do quadro da órbita (ficava atrás do dock) e foi pra cima, logo antes da faixa "Mostrando só"; o `pfOrbAjustarAltura` não desconta mais os 44 px dela.
- v115.2823 **cabeçalho da Órbita no padrão (opção A)** (prévias `docs/referencias/orbita-padrao/` → "deixa o A mesmo" + "caixa de texto explicando o que são as informações" + "tudo bem claro e simples";
  captura `feito.png`): tudo pílula branca igual (`pfOrbPil`, ligado = azul #1F4E79), botões quadrados iguais (`pfOrbBt`: 🔍 Filtros / 📊 Resumo / ampliar desenhado `pfIcAmpliar` / 2D|3D / ?),
  rótulos `pfOrbRot` (SEM COMPRAR HÁ · WHATSAPP · OUTROS · LINHA); chips com nome ("↳ ainda cotando", "🔵 só cotam", "◎ potencial", "mostrar logo"); linhas = bolinha da cor; "↺ Ver tudo" saiu do
  cabeçalho (fica na faixa "Mostrando só" e no 🔍 Filtros). Faixa do resumo com o nome escrito em cada número e CAIXA ESCURA explicando ao passar o mouse/tocar (`pfOrbInf`, CSS `pfOrbInfoCss`).
  Info nova na Órbita → usar `pfOrbInf(texto, título, explicação)`.
- v115.2824 ("não dá pra otimizar esses espaços vazios?" — cabeçalho da Órbita numa tela de ~950 px): saiu a quebra de linha forçada antes do WHATSAPP (o grupo WhatsApp/Outros é
  `display:contents`) e os botões (Filtros/Resumo/⛶/2D-3D/?) foram pro FIM da fila (`order:9`, `margin-left:auto`, sem quebrar entre eles) — os chips correm juntos e os botões ocupam o fim
  da última linha, em vez de ficarem sozinhos numa linha com o lado esquerdo vazio. Captura `docs/referencias/orbita-espaco/feito.png`.
- v115.2825 **🧭 Classificar linha e tipo dos clientes** (Vitor: "como classificar a linha dos meus clientes automaticamente?" → opção B da prévia `docs/referencias/classificar-linhas/`
  + "o que tiver cardan no nome, pode colocar como rodoviário e serviço" + "tem a questão do tipo também"; captura `feito.png`): `pfClsAbrir` (janela `pfClsJan`) lista os clientes REAIS sem linha
  ou sem tipo, com sugestão, certeza e porquê (`pfClsPistas`: CARDAN no nome = Rodoviário + Serviço 95% · Receita `cad.cnaeDesc` · `pfGrupoSugerido` · concessionária/distribui = Revenda ·
  frota · % das compras pelo `PF_ORB_LINHA_RE` (menos de 5 pedidos pesa menos) · nome `PF_CLS_NOME_LINHA`/`PF_CLS_NOME_TIPO`); 2 linhas fortes = "as duas". Certeza alta (80%+) vem ✔;
  `pfClsGravar` grava `grupos`/`grupo` e o tipo (`pfExtTipoAplicar`), só no que estava vazio (não troca o que já tem). 🏛 `pfClsReceita` busca o CNAE na BrasilAPI/cnpj.ws (até 60, 1,3 s cada,
  `cnaeDesc`/`cnaeTentou`). Entradas: Órbita (botão depois do "Sem linha") e Cadastros → Clientes. Regra nova de nome → `PF_CLS_NOME_LINHA`/`PF_CLS_NOME_TIPO`.
- v115.2826 + extensão **4.97** **🧭 Conhecer o cliente** (Vitor: "quando um cliente chamar, o sistema dar sugestão ao vendedor de coisas que ele pode perguntar… ele mesmo já preencher" →
  prévias `docs/referencias/conhecer-cliente/` (`previa.png` A+B, `lembrete.png` → "gostei da A e da C, mas gostei da parte de selecionar da B") + "revenda: se trabalha com estoque ou só venda casada,
  se tem oficina" + "o gestor incluir algo, tipo perguntar se o cliente consome tal produto"; capturas `feito-*.png`). PF: perguntas `PF_CC_PERG` (p 1 essencial / 2 pelo tipo / 3 bom ter, `tipos`
  revenda/consumo/servico/conc) + as do gestor `pfConhecerCfg_v1.extras` (3 listas da sync; janela `pfCcCfgAbrir`, também no 🧩 Ajustes da extensão). `pfCcFalta(c,msgs)` = o que falta (`pfCcRespondida`:
  tipo/linhas/concMarcas/frota/transp/prazo olham os campos de sempre, o resto `cad.conhecer[id]`) com sugestão (tipo/linha pelo `pfClsPistas`, frota pelo `pfExtFrotaDetectar` da conversa).
  `pfCcResponder` grava (tipo → `pfExtTipoAplicar`, linhas → grupos, concessionária → concMarcas, frota → `pfExtFrotaPor`, resto `cad.conhecer` {v,em,por}) + nota no CRM; `pfCcAdiar` (hoje) / `pfCcOff`
  (`cad.conhecerOff`). Acoes `conhecer`/`conhecerResp`/`conhecerAdiar`/`conhecerOff`/`conhecerCfg`. Ficha do CRM: `pfCcFichaHtml` (depois do 💰 Crédito). Extensão: selo `#pfwa-ccb` "🧭 N" depois do
  nome/👤+/📦 (`ccVigiar`, 2 s), pisca 4x quando a conversa acalma (`ccCalma`: última mensagem há 2 min–3 h e cliente falou) 1x por cliente por dia (`pfwa_cc_dia`) + dica amarela `#pfwa-ccn` em cima da caixa
  (acima dos cartões `#pfwa-ask`/`#pfwa-of`); clique = `#pfwa-ccp` UMA pergunta por vez (chips, sugestão tracejada, multi com ✔ Gravar, campo texto/frota, 💬 Perguntar = `escreverNaCaixa(pg)`,
  pular/depois/não mostrar mais). Aba Cliente: bloco `ccBlocoHtml` com % e "Responder ›". Config `cc` no CFG_LISTA, AJUDA ganhou a seção. Pergunta fixa nova → linha no `PF_CC_PERG`.
- v115.2827 BUG ("o que tinha cardan no nome… eu não disse pra colocar rodoviário e serviço? nem era pra estarem aqui"): a regra do CARDAN virou AUTOMÁTICA (`pfClsCardanAuto`, roda ao abrir o 🧭 Classificar e 45 s depois de abrir o PF pra gestor+/Vitor, fora do modo demonstração):
  cliente real com CARDAN na razão/fantasia = linha Rodoviário (só se não tem linha) + tipo SERVIÇO (troca Revenda/Consumidor, antigo em `tipoAntesCardan`; concessionária fica) — não aparece mais na lista pra conferir.
- v115.2828 **🧭 Cadastros completos por vendedor** (Vitor: "quero" — a % de cadastros completos na Gestão): card na aba 🛒 Vendas da Gestão (`pfGeCcHtml`, `id pfGeF_cc`, logo depois dos Vendedores).
  Foto de HOJE: clientes reais com compra/cotação em 12 meses (sem `conhecerOff`), por `vendEmail` do `pcMontarDados`; % = perguntas do 🧭 respondidas ÷ as que valem pro tipo (`pfCcPctCad`, leve, sem sugestões);
  colunas clientes / média / 100% / abaixo de 50% / o que mais falta; clique no vendedor abre os clientes (`pfGeCcAbrirV`, `_pfGeCcV`) → ficha do CRM. Cache 60 s `_pfGeCcCache`. Captura `docs/referencias/conhecer-cliente/feito-gestao.png`.
- v115.2829 + extensão **4.98** ("preciso criar um grupo de clientes que chama retífica" + "onde crio mesmo?"): grupo novo **Retífica** (laranja `#E67E22`, 🟠) no `PF_GRUPOS`
  (cadastro do cliente, Órbita, Gestão, Classificar) e no `SV_GRUPOS` da extensão (👤 Salvar contato e barra de grupos). 🧭 Classificar: RETIFIC no nome sugere Retífica (`PF_CLS_NOME_LINHA`).
  Grupo base novo = linha no PF_GRUPOS + no SV_GRUPOS (o "➕ grupo" da extensão só guarda no navegador, sem cor no PF).
- v115.2830 + extensão **4.99** ("bom colocar um + lá no cadastro de clientes, pra poder criar por lá também, como tem nas linhas principais"): campo "+ Outro grupo… / + Adicionar"
  embaixo dos chips de GRUPO do cadastro do cliente (`cadGrupoChipsHtml` → `cadGrupoNovoAdd`, Enter também; `cadGrupoBtnsHtml`) → `pfGrupoNovo(nome)` (nome igual = usa o que já existe; cor livre de
  `PF_GRUPO_CORES`, k `g_<nome>`) na lista compartilhada **`pfGruposExtra_v1`** {lista:[{k,label,cor,txt,em,por,criadoEm,del}],ts} (3 listas da sync + rótulo) → `pfGruposExtraAplicar` põe no PRÓPRIO
  `PF_GRUPOS` (vale em todo lugar: cadastro, Órbita, Gestão, Classificar; confere a cada 5 s). Extensão: grupos do PF chegam no `quem` (`gruposPF`) e na acao `gruposPF` (`SV_GRUPOS_PF`); o "➕ grupo" do
  👤 Salvar contato agora cria no PF (acao `grupoNovo`) — sem PF, cai no jeito antigo só do navegador (`svGrupoNovoLocal`). Captura `docs/referencias/grupo-novo-feito.png`.
- v115.2831 **🌌 Órbita visual Espaço** (modelo do Gemini → prévia `docs/referencias/orbita-gemini/previa-b.png`, cores "B" vivas, "coloca lá. vamo ver se melhora"; capturas `feito-2d.png`/`feito-3d.png`):
  estilo **N** = novo padrão (`pfOrbEspaco`; `pfOrb3DEstilo` passa 1x por navegador pro N, flag `pf_orb_n2831`; A/B/C continuam no seletor "Visual", que agora aparece também no 2D).
  Fundo = imagem gerada 1x por tema (`pfOrbFundoUrl`: degradê, estrelas, constelações, 2 satélites) no quadro (`pfOrbFundoAplicar`, chamado no `pfOrbIniciar` e `pfOrb3DIniciar`).
  2D: faixas com banda suave + nome na curva (`pfOrbTextoCurva`), sol com coroa dourada e bola azul TRIEX (`pfOrbSol2D`), planeta na cor VIVA da linha (`PF_ORB_VIVO`/`pfOrbVivo`) com brilho
  (`pfOrbPlanetaVivo2D`), anel de Saturno dourado nos maiores clientes (`x.top`, `pfOrbSaturno2D`), nome em plaquinha branca em cima (`pfOrbPlaca2D`). 3D: textura `pfOrb3DTexPlanetaVivo` (sprite r3*2.67,
  transparente), sol `pfOrb3DTexSol` (sprite 56), banda + tracejado + nome `pfOrb3DTexFaixa` por faixa, anel dourado em `x.top`, rótulos em plaquinha acima (`st.esp`). Cor nova de linha → `PF_ORB_VIVO`.
- v115.2832 BUG (print do planeta da RS Tork no 3D: "o arco não passa por trás do planeta?"): no visual Espaço o planeta era sprite TRANSPARENTE (pro brilho) e não escondia a metade de trás do anel. Agora o planeta é sólido (alphaTest 0.5, depthWrite quando inteiro) e o brilho é uma 2ª camada (`grp.userData.glow`, renderOrder -1, opacidade acompanha o planeta). Captura `docs/referencias/orbita-gemini/feito-anel-atras.png`.
- v115.2833 + extensão **5.0** ("o 2. mas preciso tbm limpar, já que os pedidos são emitidos no JBoss e um ou outro eu emito no PF" — coluna 📦 Meus pedidos do WhatsApp cheia de 📝 "!"):
  os 📝 são lembretes "📦 emitir o pedido" (`pp_emit_*`) vencidos, não pedidos. 1) **fecha sozinho**: `pfMpAutoFechar(ps)` (dentro do `pfMpDados`, 1x a cada 30 s) — pedido do MESMO cliente
  (`pfCrmChaveDe` da razão) com data no dia do lembrete ou depois, feito no PF ou importado do JBoss (📥 Importar vendas do ERP) → `pfExtPedidoEmitirDesfazer`. 2) **🧹 Limpar**: link "🧹 limpar" na coluna
  📝 A emitir do 📦 Meus pedidos (`pfMpLimpar` → menu os de outros dias / todos, `pfMpLimparContar`/`pfMpLimparFazer`) e 🧹 no fim dos anéis da coluna do WhatsApp (`mpLimparPop`/`mpLimpar` → acao
  `mpLimpar` {modo contar|antigos|todos}). `PF_EXT_VER_NOVA`='5.0', zip refeito.
- v115.2834 + extensão **5.1** BUG (print do cabeçalho da conversa: 👤+ e 🧭 8 em cima da lista "LINHA AMARELA ▾" e o chip "Menu do PF" em cima do título "WhatsApp" — "vamos evitar esses bugs"):
  os selos do cabeçalho (👤+ `#pfwa-svb`, 📦/📌 `#pfwa-ancnt`, 🧭 `#pfwa-ccb`) agora procuram um lugar LIVRE (`pfwaLugar`/`pfwaPorNoLugar`: `pfwaCaixaLivre` testa pontos com
  elementsFromPoint — botão, texto, ícone, foto do WhatsApp ou outro selo = ocupado; o botão do nome `[role=button]` não conta), andando pra direita a partir do nome; sem lugar
  na linha, logo abaixo do cabeçalho. Menu desligado = chip menor "🧩 PF ▸" num canto livre da faixa de cima da lista (senão embaixo dela, `pfwaChipOffPos`, a cada 3 s).
  **Selo novo posto por cima do WhatsApp → usar `pfwaPorNoLugar`, nunca posição fixa "logo depois do nome".** Testado no simulador com uma lista de mentira no cabeçalho.
- v115.2835 ("ali não é pra lembrete, é pra pedidos emitidos já" — coluna de anéis do WhatsApp cheia de 📝 "!"): o `pfMpExt` (o que vai pra coluna 📦 Meus pedidos da extensão)
  tira os lembretes 📝 a emitir (`x.tipo==='emit'`) — lá só pedidos de verdade. Os lembretes continuam no 📦 Meus pedidos do PF (coluna 📝 A emitir, com 🧹 limpar). Extensão não mudou.
- v115.2836 + extensão **5.2** ("meus colegas precisam ter outros cargos, pra depois eu ir colocando do pessoal" — 👤 Salvar contato em 👔 Colega só mostrava "Vendedor"): o CARGO é campo
  com lista (datalist) e o Chrome só mostra as opções que batem com o texto escrito. No modo Colega a lista é `pfwa-sv-cargos-col` (Vendedor, Vendedor externo, Compras, Estoque, Expedição,
  Recebimento, Logística, Motorista, Faturamento, Fiscal, Financeiro, Contas a Pagar/Receber, Cadastro, Gerência, Diretoria, RH, T.I., Marketing, Recepção, Facilities, Jurídico, Área técnica);
  clicar no campo já preenchido esvazia e mostra TODAS (o valor vai pro placeholder; sair sem escolher volta, listeners focusin/focusout em `.sv-cargo`). Ir de Fornecedor pra Colega tira o "Vendedor" padrão.
  Cargo novo: é só digitar — ao salvar o colega ele entra na lista (`svCargoGuardar`, `chrome.storage.local.svCargosExtra`, por navegador). `PF_EXT_VER_NOVA`='5.2', zip refeito.
- v115.2837 + extensão **5.3** BUG (print do Aloisio: "dá pra evitar esses bugs?" — 👤+ e 🧭 6 em cima da pílula da lista "CARDAN ▾" do cabeçalho, mesmo com a 5.1): a pílula tem fundo/borda e o
  texto fica num span de dentro, então o ponto testado caía no FUNDO dela e o `pfwaOcupado` dava livre. `pfwaObstaculos()` (cache 400 ms): todo elemento DENTRO do `#main header` (menos os que
  contêm o nome) que tem texto próprio, é ícone/botão/role, ou tem fundo/borda/imagem de fundo vira obstáculo pelo retângulo inteiro; o `pfwaCaixaLivre` confere esses antes dos pontos. Testado no
  simulador com uma pílula igual: selos foram pra depois dela, sem encostar.
- v115.2838 + extensão **5.4** **🪞 Seu jeito com cada cliente nas mensagens automáticas** (Vitor: "as respostas automáticas são criadas de acordo com como eu trato o cliente? tipo apelidos, termos usados?" → "quero"):
  a extensão lê as SUAS mensagens da conversa aberta (`jeitoVigiar` no tick, `jeitoAnalisar`; pula as automáticas `autoUlt`/`autoPend`) e conta como você ABRE (`JEITO_AB`: Bom dia/Opa/Fala/E aí/Oi/Olá/Salve/Prezado),
  como FECHA (`JEITO_FE`: tmj/abraço/valeu/Att./👍/🙏/🤝), o APELIDO depois da abertura (palavra com maiúscula ou vocativo `JEITO_VOC`: meu velho, chefe, patrão…; `JEITO_NAO` fora) e o tom
  (`intimAuto` próximo/formal com 5+ mensagens). Vai pro PF por acao `jeitoSet` → `pfExtJeitoSet` (`pfContatosWhats_v1` .jeito; volta no `quem`/`situacoes` por `pfExtJeitoDe`). Uso (`autoJeitoDe`, só expressão
  usada 2+ vezes, `jeitoTop`): `autoAbertura(nm,sOk,tom,jj)` abre com o seu jeito, `autoNatural` fecha com o seu fecho (e não inventa emoji que você não usa), `autoChamar` = apelido confirmado > 1º nome
  (saudação, status/ausência e minhas frases), `autoTomDe` = intimidade marcada > tom aprendido > normal. 👤 Salvar contato: campo "COMO VOCÊ CHAMA ELE" (`.sv-apel` → `salvarContato.apelido` → contato `.apelido`),
  sugestão "💡 Você costuma chamar ele de X — usar" (`jeitoApSug`, `svApel`) e linha "🪞 Seu jeito com ele…" (`jeitoResumoHtml`). Liga/desliga: Mensagens automáticas → 🪞 Imitar o meu jeito (`AUTO.jeito`, padrão ligado).
  Testado no simulador: "Fala Lói, …, tmj" depois de 5 mensagens suas com "Fala Lói"/"tmj".
- v115.2839 **➕ Incluir como conversão** (print do RLV-616 negativo: "coloque opção no botão direito de incluir como conversão. pq aí eu digito o código que eu quero incluir"; prévia
  `docs/referencias/conversao-incluir/previa.png` → "manda bala"): botão direito no item da cotação (`vendasCorrMenuHtml`) → `vendasConvIncluir(i)` (janela `vendasConvIncJan`): código do cliente
  (codigoOriginal||codigo) + campo NOSSO CÓDIGO com conferência ao digitar (`vendasConvIncPrevia`: fichas do cadastro + estoque `vendasFichasDoCod`, marcas/saldo/descrição) + LINHA opcional (sugere pelo `idLinha`).
  `vendasConvIncluirOk`: conversão {ref, linha, desc "incluída na cotação N — cliente", por, em} em TODAS as fichas do nosso código (`vendasConvIncFichas`, só letras+números); sem ficha mas no estoque = cria a
  ficha da marca com saldo (`criadoDe:'conversao-cotacao'`); não existe em lugar nenhum = avisa e não grava. cadSave + pfSyncPush, linha nova vai pro `pfAdicionarLinhaCustom`, e a linha da cotação troca
  (`vendasItemTrocarCodigo`, código do cliente fica no CÓD. CLIENTE). Da próxima vez a cotação/WhatsApp já acha pela conversão da ficha.
- v115.2840 ("qnd ele já altera o código qnd inclui como conversão, ele puxa uma única ficha. quero que puxe todas"): depois que a conversão troca o código
  (➕ Incluir como conversão / ✏️ Corrigir código → `vendasItemTrocarCodigo`, lista Carraro OM → `pfCarraroTrocar` e `pfCarraroAutoTodos`), `vendasConvTrazerTodas(i)` põe as OUTRAS
  marcas do código novo logo embaixo (1 linha por ficha, mesma qtd, CÓD. CLIENTE e tarja 🔁; usa o `vendasOutrasMarcasDe` = sem repetir marca e respeitando Assistente/regras da cotação; remapeia Sel/PV).
- v115.2840 (print do Confirmar Pedido de Venda: "deixa o botão de 28 dias sempre, que é o prazo mínimo" + lista de cotações: "vamos colocar o dia da semana embaixo da data"):
  `pvCondSugestoes` sempre acrescenta o chip "28" (prazo mínimo) depois das sugestões (sem repetir); a coluna DT. COT. da lista de cotações mostra o dia da semana pequeno embaixo da data.
- v115.2841 ("eu falei para deixar 28 dias tbm, e não para tirar as outras opções de acordo com o valor da compra. quero os botões lá" — Confirmar Pedido de Venda): o `pvCondSugestoes`
  mostra SEMPRE todas as condições da Tabela Triex (À VISTA, 28 e todas as do `PF_COND_FAIXAS`); as da faixa do valor ficam com ⭐ e contorno verde (`sug`, `data-sug`). O campo já vem com
  a do cadastro/Assistente ou a 1ª ⭐ (não "À VISTA").
- v115.2842 LENTIDÃO ("to sentindo umas travadas"): o diagnóstico do Vitor (21/11 à noite) só tinha longtasks de 100–1.500 ms sem autor; perfilando a tela inicial parada, a Órbita
  (visual Espaço da 2831) gastava CPU sem parar — cada planeta com 4–5 degradês redesenhados 30x/s. Agora `pfOrbPlanetaVivo2D` desenha o planeta 1x num canvas guardado (`_pfOrbPlSpr`,
  chave cores|tamanho|brilho|resolução; o desenho antigo virou `pfOrbPlanetaVivo2DReal`) e só cola com drawImage (mesma imagem, diferença 0,02/255); e a Órbita parada (sem mouse em
  cima nem arrastando) desenha ~18x/s em vez de 30 (2D e 3D). Tela inicial parada, 40 s: Órbita 3,6 s → 1,2 s de JavaScript e desenho do navegador 12,4 s → 5 s.
- v115.2843 (📦 Meus pedidos: "quero abrir com 2 clicks… botão de cancelar o pedido, janela pro motivo, e quando cancelar precisa sair na tela de estoque" + "sem as barras inferior e de notificações, parecendo que tô trancado"):
  `#pfMeusPed` agora z 58 + `pfTelaCheiaEsq` (dock e barra de notificações aparecem; clicar no dock fecha). Cartão: 1 clique = opções (`pfMpClique`, espera 260 ms), 2 cliques = abre o pedido
  (`pfMpDbl` → `pvAbrirEdicao`); lista de Pedidos de Venda: 2 cliques na linha abre. **✖ Cancelar pedido** (menu do cartão e botão na lista) → `pvCancelarAbrir` (janela `pfNcPvCanc`, motivo obrigatório
  com sugestões) → `pvCancelarGravar`: status `cancelado` + `canceladoEm/canceladoPor/motivoCancel/statusAntesCancel`, logHistorico; aguardando separação devolve o saldo (`pvDevolverAbatimento`); itens da
  cotação de origem perdem o `pvNumero`. Separação (Logística): etapa "✖ Cancelado" 7 dias, vermelho "NÃO SEPARAR" + motivo. Fora do `pcMontarDados` (Painel/Órbita/Gestão) e do Meus pedidos.
  De Faturado em diante só gestor/admin. `pvEtapaInfo('cancelado')` responde (não está no PV_ETAPAS, pra não virar "próxima etapa").
- v115.2844 ("pedidos antigos vamos precisar acessar no futuro… o card abre isso mesmo, meus pedidos"): o card **Pedido de Venda** abre o 📦 Meus pedidos (o card "Meus pedidos" saiu;
  o atalho antigo dele continua registrado). Botão "☰ Todos os pedidos" no Meus pedidos (`pfMpTodos`) → a lista completa (`pvRenderLista`, aba `pedidos`), agora com busca por nº/cliente/cotação/código
  (`pvListaBuscar`, `_pvLsBusca`) e filtro clicando na etapa (`pvListaEtapa`, `_pvLsEt`, inclui "✖ Cancelado") + botão "📦 Meus pedidos" pra voltar.
- v115.2853 + extensão **5.5** (print do MacBook: "não está cabendo as paradas aqui na extensão… ficando estranho" — 👤+ 📦4 📨1 🧭7 em cima da lista "Oficina / Serviço ▾"):
  os 3 selos do cabeçalho da conversa (👤+ `#pfwa-svb`, 📦📨📌 `#pfwa-ancnt`, 🧭 `#pfwa-ccb`) andam JUNTOS num bloco só (`pfwaCabLayout`, ordem fixa, gap 4, `_pfwaCabPos`
  guarda o lugar por conversa) e ficaram menores (📦/📨 24 px). A lista do cabeçalho do WhatsApp nem sempre fica dentro do `#main header` → `pfwaObsLinha` varre a linha do
  nome ponto a ponto (elementsFromPoint) e todo elemento com texto/ícone/fundo/borda vira obstáculo. Sem lugar na linha = bloco embaixo do cabeçalho, à DIREITA. Selo novo do cabeçalho → entrar no `pfwaCabLayout`.
- v115.2858 **📥 Minha mesa + 💰 confirmação de pagamento** (prévias `docs/referencias/mesa-setor/` 2–5 aprovadas: "gestor e diretor" liberam diferença em aberto; até R$ 1,00 = bate
  mas avisa o vendedor; setor = A+C): a Mesa é uma tela por cima do MESMO log dos 📨 Chamados (`pfChamadosEventos`) — ícone `navChamados` do dock agora abre `pfMsaAbrir` (o quadro antigo
  fica no botão "📨 Chamados"). Tela `#pfMsa` (z 58, Esc, `pfMsaRender`): abas = setores da pessoa (`pfChMeusSetores`; gestor+ vê os setores com demanda), filtros, colunas Aguardando /
  🙋 Comigo (+ concluídos hoje, + com outros do setor pro gestor), painel da direita `pfMsaDetHtml` (andamento, conversa, arquivos, botões Assumir/Resolver/⏸ Esperando/↩ Devolver/➡ Passar),
  números do dia `pfMsaStats`. Eventos novos no `pfChTodos`: `atrib` {para} (`pfMsaAtribuirAbrir`: pessoas do setor pelo setorDe), `soltar`, `esperar` {ate}, `pgres`; 'novo' carrega `pg`.
  1ª vez sem setor = `pfChSetorEscolher` já marcado pelo cargo (`pfMsaSetorDoCargo`). **Pagamento**: Confirmar Pedido de Venda com condição à vista (`pfPgEhVista`) mostra Forma de pagamento
  (`pvPgBoxHtml`, `PF_PG_FORMAS`; PIX/boleto/depósito precisam de confirmação, cartão/dinheiro no balcão não) + 📎 comprovante → `pedido.pgto` {st:'aguardando',forma,valor} + chamado
  `pg_<pedId>` pro financeiro/receber (prazo `PF_PG_PRAZO_MIN`=30, `pfPgPedirConfirmacao`). Separação mostra "⏳ AGUARDANDO PAGAMENTO" no lugar do Imprimir (`pfPgAguardando`/`pfPgSelo`).
  Painel do pagamento `pfPgPainelHtml`/`pfPgCalc`/`pfPgConcluir`: valor(es) que caiu (+ outro PIX), pagador bate, hora; ±`PF_PG_TOL` = libera e avisa o vendedor; a menos = esperar complemento
  (mensagem pronta) / usar 💰 crédito / liberar em aberto (gestor+) / tirar item; a mais = crédito (`pfCredAdd lanc`) / devolver (chamado financeiro›pagar) / abater; pagador diferente = pergunta
  pro vendedor; ✖ Não identificado (`pfPgNaoIdent`). Liberar (`pfPgLiberar`) = `pgto.st='ok'` + logHistorico "pagamento confirmado" + chamado resolvido (o vendedor é avisado pela barra 📨).
  Título no Contas a Receber NÃO é baixado (pedidos reais não geram título no PF). Falta: as outras demandas dos setores (NF de entrada, entrada de material, faturar…) e a Gestão por pessoa.
- v115.2859 ("cada gestor vê o seu setor. em pouquíssimos casos vê outros"): na 📥 Minha mesa o gestor vê só os setores marcados pra ele no setorDe dos Chamados (o caso raro = marcar
  mais um setor pra ele no ⚙️ dos Chamados); diretor e o Vitor veem todos (`pfMsaVeTodos`; `pfMsaEhGestor` = gestor+). Aba **👥 Equipe** (`pfMsaEquipeHtml`, `_pfMsa.aba='eq'`): fila sem dono
  com Atribuir + "Seu setor agora" (aguardando/em atendimento/vencidos/espera média por setor) + "Cada pessoa" (com ela agora, sem demanda, concluídos/pra assumir/pra resolver/% no prazo,
  período Hoje/7/30 `_pfMsa.eqPer`). Captura `docs/referencias/mesa-setor/feito-equipe.png`.
- v115.2856 ("se não tiver, vamo pensar em um jeito de cadastrar e criar ficha de acordo com a cotação" → "pode"): na conferência do 📥 Cotação do JBoss, item sem ficha que fica com o código
  do JBoss ganha "📝 Criar ficha no PF" (vem marcado) → `pfJbCriarFichas` (no `pfJbCriar`): ficha em PROD_KEY com código, marca, descrição, NCM e unidade PÇ, `criadoDe:'jboss'`, `jbossNum`, obs "conferir";
  o código que o JBoss tinha antes da conversão vira conversão da ficha; código+marca que já existe não duplica. Prévia do pagamento à vista/PIX + 🗂️ Mesa do setor em `docs/referencias/mesa-setor/previa.png` (esperando o Vitor).
- v115.2855 BUG (cotação JBoss 396294 da Bravus pela extensão: "esse item foi como se não tivesse ficha… algo relacionado a conversão"): 87429970 SPICER SELECT e CARRARO viraram MEDAL
  (a 1ª ficha do código). `pfJbPrepItem`: marca do JBoss comparada de forma tolerante (`pfJbFichaDaMarca`: igual > `pfExtMarcaBate` > só letras+números); sem ela no código, procura nas
  conversões (`pfConvItemLista`: fichas, Cardan, lista Carraro OM — 87429970 = CARRARO 135190) uma ficha da marca (`o.codCli`/`o.conv`); sem achar, NÃO troca de marca: o item entra com o código,
  marca, descrição e preço do JBoss (`jbSemFicha`, conferência mostra "⚠ sem ficha X no PF · tem: MEDAL"). Em 22/11 nem 87429970 nem 135190 tinham ficha no cadastro do PF.
- v115.2860 **📦 Edição do pedido organizada** ("a impressão que tenho é que está desorganizado. itens, financeiro, logística" → prévia B de `docs/referencias/pedido-organizar/` → "vamos na sua sugestão"; captura `feito.png`): o pedido continua abrindo na tela da cotação (`pvAbrirEdicao`, mesma tabela de itens), mas em modo pedido: `vendasCabecalhoCompactoHtml` (e o Antigo) devolve `pvEdicaoTopoHtml` = cabeçalho escuro (nº, cliente numa linha, Ficha/Cadastro/Cotação #) + barra das etapas (Emitido + `PV_ETAPAS`, data/nome pelo `logHistorico`, atual laranja "há N min"); à direita, no lugar do Painel, `pvEdicaoLadoHtml` = TOTAL (com a origem do `p.origem`), 💰 Financeiro (condição + chips do `pvCondSugestoes` → `pvEdCond`, forma/situação do `p.pgto`) e 🚚 Logística (entrega, transportadora, **pedido de compra do cliente** — agora editável e salvo em `p.pedidoCliente` —, observação) + itens da cotação fora do pedido; `pvEdicaoRodapeHtml` = rodapé preso com ✖ Cancelar pedido / Descartar / 💾 Salvar. Classe `pfPvEditOn` no conteúdo (CSS `pvEdCssGarantir`) esconde Série/modelo, Pedido de compra (botão), faixas de faturamento/regras/ofertas, resumo, observações do PDF e Negativos→Mapa; a barra azul não mostra Assistente/PDF/Tour/Atalhos/Regras (`_pvEdBar`). Item sem preço ou sem descrição = aviso vermelho em cima dos itens (`pvEdicaoAvisoItensHtml`, atualizado pelo `vendasAtualizarResumo` → `pvEdicaoAtualizarNums`) e `pvSalvarEdicao(motivo,forcar)` pergunta antes. **Botão da cotação que precisa sumir no pedido: uma regra geral força display nos botões — esconder com `style="display:none!important"` ANTES do style do botão.** A faixa laranja antiga (`pvEdicaoFaixaHtml`) ficou sem uso. Próximo (Vitor pediu): ver se a cotação ganha algo parecido — prévia antes.
- v115.2861 **🏢 Cabeçalho do cliente C1/C2 + Unidades e grupo** ("o cabeçalho está muito azul, não dá a impressão que pode ser alterado" + "se eu quiser mudar de um cliente pra outro, ou de uma filial" + "tem empresas do mesmo grupo, que não muda só o final do CNPJ" → prévia `docs/referencias/cotacao-organizar/previa-B3-cabecalho.png` → "vamos deixar C1 e C2"; capturas `feito-c1.png`/`feito-c2.png`/`feito-unidades.png`): o seletor A|B do cabeçalho da cotação virou **C1** (valor 'b': claro, faixa azul fininha em cima, campos com borda = dá pra mudar, `roSt` cinza = vem do cadastro, Detalhes/Ficha/Cadastro em cima à direita) e **C2** (valor 'a': o escuro, mas código e cliente em campo BRANCO — CSS do `#vendasClienteInput`/`#vendasClienteCodInput` no visual a agora com letra escura). 🔍 virou "🔍 trocar"; campo CRÉDITO (`limiteCredito` do `pfEntDe`). **🏢 Unidades e grupo** (`pfCliUniBtnHtml` → `pfCliUniAbrir`/`pfCliUniRender`, popover `#pfCliUniPop` z 100070, Esc/clique fora fecham): FILIAIS = clientes com a mesma raiz de CNPJ (`pfCliRaiz`, 8 dígitos); EMPRESAS DO MESMO GRUPO = `cad.grupoEmp` (id 'ge_…') + `grupoEmpNome`, ligadas à mão ("➕ Ligar outra empresa" busca `pfCliUniBuscar` → `pfCliUniLigar`: o grupo vale também pras filiais das duas; empresa já em outro grupo = junta os grupos), tirar (`pfCliUniTirar`), nome do grupo (`pfCliUniNomeSet`), tudo com tsMod + pfSyncPush. Clicar = `pfCliUniTrocar` → `vendasSelecionarCliente` (UF/margem/condição do novo) e avisa se o estado mudou. Sugestão automática pelo sócio da Receita: ainda NÃO feita. O resto da prévia B (avisos numa faixa, barra presa embaixo com total/Gerar pedido) ainda NÃO — esperando o Vitor confirmar.
- v115.2871 LENTIDÃO ("tô sentindo lentidão" — diagnóstico de 22/11 22h: cada clique nos filtros da 🛒 Mesa travava 2–3 s): `pfMsMemoFn` guarda 15 s o `pfMsSolItens`/`pfMsMapas`/`pfMsMapasDecididos`/`pfMsEmOcIdx`/`pfMsAviseIdx` (limpo pelo `pfMsMemoLimpar` no solicSave/ocSalvarUma/pfMsMapaOk), `pfMsFamDe` memoizado por descrição, contadores dos cards e listas grupo/marca do Repor num passe só (`pfMsRepAux`, só refaz quando muda filtro que não é o card), filtro do Repor redesenha só `#pfMsRepWrap` (não a Mesa toda) e a tabela mostra 200 + "⬇ mostrar mais 400" (`_pfMsRepN`). Teste com 60 mil itens: clique no filtro 240 → 95 ms.
- v115.2870 ("dei um command+B, digitei dash e não apareceu nada"): o Alt+B, com 3+ letras digitadas, mostra em cima também as TELAS E FUNÇÕES do PF que batem (`pfAltbFuncoesHtml`: a mesma lista/pontuação do Alt+S `pfBuscaFIndice`/`pfBuscaFFiltrar`, cache 30 s; clique = `pfAltbFuncIr` fecha o Alt+B e abre).
- v115.2869 ("tô meio perdido. nem sei para que servem esses cards. coloque explicação de todos os cards"): o "?" de cada card aparece SEMPRE (antes só no 🎓 Modo Apresentação) e todo card/porta da barra tem texto próprio no `PF_AJUDA_TEXTOS` (bloco `Object.assign` antes do v115.1994, refez os desatualizados); card sem texto cai na linha do `PF_FUNCOES` de mesmo nome (`pfAjudaDoFuncoes`). **Card novo → texto no PF_AJUDA_TEXTOS.**
- v115.2868 BUG ("tentei mover para vendas mas não vai"): no menu do botão direito do card, o submenu (📦 Mover pra outro setor ›, 📂 Pôr num grupo ›) fechava no mousedown — o listener de "clique fora" do 1º menu continuava vivo e não reconhecia o menu novo. `pfCardMenuMostrar`: listener de menu que já saiu da tela (`!m.isConnected`) se desliga sozinho.
- v115.2867 BUG ("pq não consigo trocar o ícone?" — botão direito no 💰 Financeiro da barra abria "Trocar este ícone 💰 em todo o sistema"): o 🎨 trocar emoji (contextmenu em captura) pegava o emoji dos ícones novos da barra antes do seletor de ícones; agora ignora `#pfNav .pf-nav-item` (o seletor `pfIconPickerAbrir` abre, como nos outros ícones da barra).
- v115.2862 **🧾 Barra da cotação + avisos em etiquetas** (resto da prévia B de `docs/referencias/cotacao-organizar/` → "sim"; captura `feito-b.png`): `pfCotBarraHtml(v)` (só fora do pedido em edição, `pfCotBarOn`) presa embaixo do conteúdo da cotação (sticky, como o rodapé do pedido): TOTAL = `pfFatTotais(v)[pfFatOrigem(v)]` (todas as linhas com preço; o resumo antigo só somava as com saldo), peças/imediatas/sem saldo (`vendasResumoNums`), Condição (campo, `v.condicao`), Faturar Matriz SP | Filial SC (`pfFatSet`, '−X% SC' quando a outra é mais barata), ⚠️ Mapa (N) = `vendasEnviarTodosNeg`, 📄 PDF + ▾ (`vendasPdfMenu`), 📦 Gerar pedido (N marcados em PV) = `pfCotBarGerarPedido` → `pvCriarPedido`. Atualiza sem redesenhar (`pfCotBarAtualizar`, chamado no `vendasAtualizarResumo` e no `vendasAtualizarPVBtn`). Classe `pfCotBOn` no conteúdo (CSS `pfCotBarCssGarantir`) esconde a faixa Faturar por (`#vendasFatBox`) e a linha de resumo; o botão Negativos→Mapa de baixo e o verde do Pedido de Venda (`#vendasEnviarPVBtn`, fica no DOM escondido) saíram. Avisos do cliente (`vendasAvisosHtml`): FECHADO = etiquetas numa linha (`.pfAvPill`, texto curto, cor pelo tipo) + "ver tudo ›"; aberto = a lista de sempre (`window._vendasAvisosAbertos`, `vendasAvisosAlternar`). Observações/informação do PDF atrás de um link (`pfCotObsWrap`, `window._vendasObsAberto`, o `#vendasPdfInfoBox` continua no DOM). Faixas de liberação de preço/regras/ofertas continuam no meio (têm botão de ação).
- v115.2872 **❓ Como usar as mesas** (Vitor: "quero um como usar para cada um. e a do compras acho bem complexa… deve ter uma boa explicação" + "considero o meu dia como a mesa do vendedor" + "mesa do contas a pagar é uma, do contas a receber é outra, do fiscal é outra… Triex tem mais de uma pessoa em cada setor; empresa pequena 1 pessoa faz tudo = 2 versões"): botão ❓ Como usar (`pfComoUsarBtnHtml(ids,claro)` → `pfComoUsarAbrir('a,b')`, janela `#pfComoUsarJan` z 100070 — id termina em Jan pro Esc da Mesa não fechar junto; abas quando tem vários textos) no ☀️ Meu dia, na 🛒 Mesa do comprador (explicação completa: 5 passos, 4 colunas, pedir direto, cotar no Mapa, Repor estoque, depois de mandar a ordem, ajustes, rotina + 🎓 aula `mesa`) e na 📥 Minha mesa (`pfComoUsarDaMsa(aba)`: financeiro = Contas a Receber + Contas a Pagar + Cadastro de Clientes; fiscal; compras; logística/estoque; aba Equipe = gestor; sempre + "Como a mesa funciona"). Textos em `PF_COMO_USAR`. Mesa/tela nova → texto aqui + botão. PENDENTE (aprovado em conversa, prévia ainda não feita): separar o Financeiro em 3 mesas de verdade (Contas a Receber / Contas a Pagar / Fiscal, cada uma com a equipe dela) + opção "uma pessoa faz tudo" pra empresa pequena.
- v115.2873: 1) BUG ("qnd eu dou zoom na órbita não está dando, está apenas rolando a página"): desde a v115.2821 a rodinha comum rola a página. Agora CLICAR na órbita liga o zoom pela rodinha (`window._pfOrbZoomAtivo`, pointerdown no canvas do `#pfOrbitaWrap`; desliga quando o mouse sai dela ou clica fora) e rodando sem ter clicado aparece a dica `#pfOrbZoomDica` "🔍 Clique na órbita pra dar zoom…". Ctrl/⌘ + rodinha e a pinça continuam direto. 2) BUG (WhatsApp "7300410401 retentor do pinhão Dana Spicer": "não entendeu que é código DANA?"): 10 dígitos tinha cara de telefone e o `pfExtLerPedido` jogava fora; agora número que existe no estoque (`pfExtNumEhPeca`, sem pontos = 730.04.104.01) fica como código. Junto (pedido do Vitor, direto no banco): as 8 cotações de sáb/dom 21–22/11 (nº 82–88) passaram pra quinta 19/11 com a mesma hora (`data`, `inicioEm`, `tsMod` novo, `dataAntes` guarda a original); cópia antes em `backup_cotacoes_20261123`.
- v115.2874 + extensão **5.6** (print do menu do WhatsApp numa foto: "coloca opção de criar minimizado tbm. às vezes atrapalha já abrir direto na tela"): no botão direito da FOTO e do PDF entra "⬇ Ler a foto/o PDF e criar a cotação minimizada (PF)" (`img_iamin`/`doc_iamin`, também no menu do Chrome) → mesma leitura do `img_ia`/`doc_ia` e, com peças, `abrirCot(false,true)` (cria e minimiza sem trazer o PF pra frente); cotação da Triex (JBoss) abre a conferência sem focar.
- v115.2875 BUG ("mandei essa cotação da triex. pq veio tudo zerado?" — JBoss 396380 da R V de Aguiar: 40-1408/5-153X "TX (IMPORTADO)" e 41-006 SPICER entraram NEGATIVO sem custo/margem):
  o JBoss escreve a marca com o tipo entre parênteses e no PF a ficha é "TX COMPONENTES" → `pfJbFichaDaMarca` não casava e o item entrava sem ficha. Agora, sem achar, tira o "(…)"
  e IMPORTADO/NACIONAL/ORIGINAL (`pfJbFichaDaMarca1` de novo) e, ainda sem achar, vale a ficha cuja 1ª palavra da marca é a mesma (se só uma marca bate; a de maior saldo).
- v115.2876 BUG ("essas medidas não estão no lugar certo… diâmetro maior da estria nunca que é 172. veja o desenho da 4-53-61" — busca geral: 4-53-61 "Ø maior estria 216,5 · compr. total 45"):
  1) nas tabelas b/c/fixa do catálogo Spicer de medidas as 2 colunas de Ø são o Ø do PESCOÇO (D) e o Ø maior das estrias (B) — só a tabela "a" é Ø maior (B) / Ø menor (A); `ccSpMedCampos` troca o mapa pelo `L.grupo`.
  2) 📋 Colar print com a especificação só com a LETRA: print da Spicer/Dana passa pelo `CC_SPMED_MAPA` (ponteira K = compr. total, L = compr. das estrias) em vez de ir direto pro campo do PF (era daí o 216,5 no B).
  3) `ccPontMedidasArrumar` (1x por sessão no ccRender): ponteira com B > 120 ou B > E (`ccPontMedRuim`) volta pelos números do catálogo Spicer (A–F); fora do catálogo o B errado sai; o antigo fica em `medAntesFix` (+ tsMod, pfSyncPush). 4-53-61 = B 44,4 · D 45 · C 150,9 · E 217,4 (desenho: 44,4 / 45 / 151 / 218,5).
- v115.2877 + extensão **5.7** (print do Juninho - Adipel: 👤+ e 🧭 8 embaixo do cabeçalho, em cima das mensagens, com o cabeçalho vazio depois do nome → "acho que 1 mesmo… só tomar cuidado pra não bugar quando puxar a barra lateral do PF"):
  na procura do lugar dos selos do cabeçalho, o que está DENTRO do botão do contato (área clicável em volta do nome) só conta como obstáculo se for foto/ícone ou texto curto (`pfwaNoContato`) — os pedaços vazios largos empurravam tudo pra baixo.
  Limite da direita = fim do cabeçalho ou a borda do painel do PF aberto (`pfwaDireita`); a posição guardada vale só pra mesma largura; ResizeObserver no `#main header` e no `#pfwa` + resize da janela recalculam na hora. Tela apertada = logo depois do nome antes de ir pra baixo.
  Prévia do 🚚 saída do carro × liberação do pedido em `docs/referencias/saida-carro/previa.png` (Guarulhos 14:00, Centro/Bairro 17:00 pela região da transportadora) — esperando o ok.
- v115.2878 **🚚 Saída do carro × liberação do pedido** (prévia `docs/referencias/saida-carro/previa.png` aprovada: "vai pela região da transportadora — Guarulhos o carro sai às 14:00, centro e bairro 17:00" · alertas "só pro vendedor" · 1h30 antes "até separar, faturar"):
  config compartilhada **`pfSaidaCfg_v1`** {regioes:[{id,nome,hora}],lib 90,transp:{nomeSóLetrasNúmeros:idRegião},pedidos,ts} (3 listas da sync + rótulo; padrão `PF_SAIDA_PADRAO`) → janela `pfSaidaCfgAbrir` (botão "🚚 Horários do carro" na Separação de Pedidos, "⚙️ horários" no chamado e no painel). Chamado novo ganhou "🚚 Precisa sair no carro?" (`pfSaidaChamadoHtml`: já sugere a região pela transportadora do cliente ligado `pfSaidaTranspDoCli`; depois do horário = próximo dia útil `pfSaidaProxima`) → `ev.saida` {reg,nome,hora,lib,dia} (o `pfChTodos` guarda em `c.saida`).
  `pfSaidaItens` (só do vendedor): chamado com saída → etapa crédito (prazo = saída − lib) até resolvido, emitir (sem pedido), faturar (pedido do mesmo cliente/cotação até a hora da saída); pedido do dia com transportadora de região (`cfg.pedidos`) → faturar. `pfSaidaVerificar` (45 s + 1 min): 🟡 60 / 🟠 30 min antes / 🔴 passou → log só-acrescenta **`pfSaidaEventos`** (id sd|mid|etapa|nível|dia; tipo amanha = não avisa mais hoje). Barra 🚚 `saida` (`pfSaidaEvMeu`, painel `pfSaidaPainelHtml`: 💬 Cobrar o financeiro / ⚡ Pedir prioridade = mensagem no chamado `pfSaidaCobrar`, 💬 Avisar o cliente `pfSaidaAvisarCliente`, 🚚 Passar pra amanhã `pfSaidaAmanha`). Faixa `pfSaidaFaixaHtml` no chamado (Minha mesa e Chamados).
- v115.2879 BUG (Cotação do JBoss: "ainda tá mandando aquela no sem ficha" — 5-153X TX e 41-006 SPICER caíam nos "parecidos" pela descrição): o código escrito igual não existia no estoque.
  O `pfJbPrepItem` agora, antes, procura as variações do código (`pfExtFichasDo`: X/XS/ALB, SPL, zero na frente) e o mesmo código só com letras+números (`pfAltbAchados` nv 2: cadastro, Cardan,
  planilha); achou na marca = usa essa ficha e o código do JBoss vira código do cliente. Se o código não existir de jeito nenhum no PF, continua "sem ficha" (com o 📝 Criar ficha).
- v115.2880 + extensão **5.8** BUG ("não se ligou que era um pedido né?" — "Me envia 03 luvas 03-312 da TX amanhã por favor"): o 📦 Pedido a emitir só pegava frase da lista ("manda pra mim"…)
  ou a palavra PEDIDO. `pePedidoDireto` (whatsapp.js, dentro do `peCaraDePedido`): verbo envia/manda/separa/fatura/despacha/reserva/quero/levo + quantidade + código = pedido; pergunta
  ("?", quanto, valor, preço, cota, orçamento, "tem…?") não conta. "amanhã" já vira a data do lembrete.
- v115.2881: 1) ("aqui ele precisa entender ª como A… tem idiota que escreve assim" — pedido "04-190506ª1"): `pfCodOrdinal` troca ª→A e º→O antes de ler código no WhatsApp
  (`pfExtLerPedido`), na cotação (`vendasAdicionarItem`) e no Leitor de Peças (`lpApplyRuleCase`) — 190506A1 ×4, 358645A1 ×15. 2) ("coloca horário que foi aberta a cotação, e por onde também"):
  cabeçalho da cotação "#93 · 23/11/2026 10:18 · 💬 pelo WhatsApp" (`pfCotAbertaTxt`, `PF_COT_ORIGEM_TXT`): hora = `v.criadaEm` (= `cot.data`, posto no salvar e no reabrir), origem = `v.origem`
  gravada na cotação (`cot.origem`, vem do `vendasAbrirModal({origem})`: whatsapp/jboss…). Cotação antiga = só data e hora. 3) ("faz uma autorização geral"): `.claude/settings.json` com
  permissions.allow (Bash, Read, Edit, Write, Supabase SQL, GitHub PR) — vale nas próximas sessões.
- v115.2882 + extensão **5.9** ("não me parece um bom momento" — cliente mandou "eii / bom dia / tudo bem?" e apareceu a dica 🧭 "Bom momento pra perguntar"): o `ccCalma` só dá bom momento
  quando vocês já se falaram (mensagens suas e dele nas últimas 15) e a última é SUA (sem "?" no fim) ou do cliente só fechando o assunto (blz, valeu, obrigado, ok, 👍…). Cliente cumprimentando/perguntando = não.
- v115.2883 + extensão **6.0** ("mas minha extensão estava na 5.9 já" — Tiago - Maximus: "Me envia 03 luvas 03-312 da TX amanhã" depois da cotação, "quero atualizar a cotação… como facilitar?"): na 5.9 o 📦 lembrete já pegava, mas o selo 📄 do balão (que leva ao "Atualizar a cotação nº X") com UM código só exigia cota/preço/tem. `spContaCods`/`pareceCotacao` agora contam também envia/manda/separa/fatura/despacha/reserva/pedido/quero/preciso/levo → selo 📄 → Criar cotação no PF → pergunta atualizar a de até 3 dias (qtd 3, ficha TX, marcada pra PV).
- v115.2884 + extensão **6.1** (print do chrome://extensions: "pq esse logo aqui? e não o verdadeiro"): os ícones da extensão (`icone16/48/128.png`, do Chrome e da barra) eram um quadrado azul com "PF" e bolinha verde; agora são o logo do PartsFlow (o mesmo do favicon do PF: fundo #0F1F35, P branco, traço laranja), gerados do SVG pelo Playwright.
- v115.2885 BUG ("onde ficou o botão de mandar negativos para o mapa?"): a barra presa embaixo da cotação (v115.2862: Total, ⚠️ Mapa (N), PDF, Gerar pedido) ficava ATRÁS do dock — a área
  que rola termina embaixo dele. `pfCotBarAjustar` (depois de desenhar, no `pfCotBarAtualizar` e no resize) mede quanto o dock cobre o fim da área que rola e sobe a barra (bottom) + deixa o mesmo espaço no fim (margin-bottom).
- v115.2886 BUG (Leitor de Peças, lista encaminhada do WhatsApp "quando tiver tempo dá uma olhada nesses daqui tambem: / 332/H5798 / …": "Erro: Unexpected non-whitespace character after JSON"):
  1) a 1ª linha (recado, sem número) fazia a lista INTEIRA ir pra IA — no `lpLerTextoReal` linha sem nenhum número é ignorada (os 20 códigos JCB entram sem IA). 2) a IA escrevia algo DEPOIS
  da lista e o JSON.parse quebrava — `lpJsonLista(res)` pega só a 1ª lista [...] (contando colchetes, fora de aspas) e, cortada no meio, recupera os itens completos.
- v115.2887 BUG ("não reconheceu esse padrão aqui no leitor. Provavelmente são itens JCB" — Leitor lia 332/H5798 como "332"): código JCB = 2–4 dígitos + / + 4–6 letras/números
  (`lpEhCodJcb`) fica inteiro no `lpApplyRuleCase`; o pedido à IA ganhou `PF_LP_JCB_PROMPT` DEPOIS das regras salvas (manda sobre elas) e, se a IA cortar mesmo assim, o código inteiro
  que está no texto volta. Causa: 7 regras salvas em `lp_regras_v1` "DESCONSIDERE CARACTERES DA / PARA FRENTE" (feitas pra prints específicos — 2247/V, 100561A1/0) valiam pra qualquer lista.
- v115.2888 + extensão **6.2** (print do menu da conversa: "vamos colocar no botão direito aqui no contato. para eu marcar q estou com pendencia com o contato… às vezes eu abro a cotação e fica como lida e eu esqueço"):
  botão direito na conversa da lista (menu do WhatsApp e do Chrome) → "⏳ Tenho pendência com esse contato (PF)" (`cv_pend`, pergunta o que ficou pendente, opcional) → acao `pendMarcar` → `pfExtPendMarcar`: pendência `pp_pend_<id>`
  {k (cliente), nomeWa, obs} + CRM prox hoje (☀️ Meu dia) se for cliente; mesmo contato = atualiza a observação. ⏳ ao lado do nome na lista (`.pfwa-pdch`, title com o que ficou pendente; `pfExtSituacaoDe` devolve `pend` via
  `pfPendAbertasPorK`), pílula "⏳ pendência N" na barra de cima do Menu do PF (filtro `pend`). "✔ Resolvi a pendência" (`cv_pendok`) → `pfExtPendTirar` (tira a pendência + CRM feito). Junto: `badgesRender` não quebra mais quando o WhatsApp troca a linha no meio (prev sem parentNode). Captura `docs/referencias/whatsapp-menu/feito-pendencia.png`.
- v115.2889 + extensão **6.3** **🗂️ Mandar pro mapa pelo WhatsApp** (prévia `docs/referencias/whatsapp-mapa-criar/` → opção A + "quero opção de copiar a msg tbm, além de já enviar direto" + "a questão da saudação, fica estranho
  se eu já tiver falado no dia"; capturas `feito-*.png`): pedido do cliente com peça sem saldo/sem cadastro → botão "🗂️ Mandar pro mapa (N sem saldo)" no selo 📄 do balão e na aba Cotação do painel →
  janela `#pfwa-mp` (`mqAbrir`/`mqPinta`, prefixo **mq** — `mp*` já é do 📦 Meus pedidos): peças (marcar, qtd), fornecedores (acao `mapaPrep` → `pfExtMapaPrep`: vendedores com WhatsApp `pfMapaEnvDestinos`,
  marcados os do tipo `pfMapaTipoItem`/`tiposProd` ou da linha/marca; "＋ outro fornecedor" com busca), "▸ mensagem" com 📋 Copiar e "com saudação", ligado à cotação de hoje do cliente
  (`pfExtMapaCotHoje`) ou a uma criada minimizada. Botões: Só criar o mapa / 📋 Criar e copiar / 💬 Criar e mandar pra N → acao `mapaCriar` → `pfExtMapaCriar` (mapa gravado direto na etapa 2 com
  `mapaProximoNumeroServidor`, `fornSel` por item, `mapaSalvarNaLista` com o rascunho desligado, aviso `pfMapaCotEventoAdd`; sem cotação de hoje chama `pfExtAbrirCot({minimizar})` com o pedido todo e liga
  depois `pfExtMapaLigarCot`). Envio pelo motor (`motor('enviar')`, número@c.us) e, antes, `mqFaleiHoje` (motor `msgs`): já mandou mensagem hoje pra esse número = vai SEM "Bom dia, Fulano!". Sem motor =
  fila antiga com o texto começando em `[[SAUD:…]]` (fundo.js abre a conversa sem texto e o `processarEnvio` decide pela `autoFaleiHoje`). Cada envio → acao `mapaEnviado` → `pfExtMapaEnviado`
  (✔ enviado na etapa 2 do mapa). Junto: selo 📄 não conta mais o mesmo código 2x (texto do número pintado de telefone vinha repetido). Simulador: contatos "Rafael - Fernanda Chiquetto" e "Kauê - MD Power".
- v115.2890 BUG (📦 Meus pedidos com 4 cartões "Ozias - Imperial Pecas": "é um pedido só. não pode ficar repetindo… descubra o motivo"): o lembrete 📦 emitir (`pfExtPedidoEmitir`) era separado
  pelo cliente + os CÓDIGOS lidos na conversa — cada mensagem nova mudava os códigos (ou vinha sem) e nascia outro lembrete do mesmo contato. Agora 1 lembrete aberto por contato (`pfPeChave`: k do
  cliente, senão nome do WhatsApp `nomeWa`, senão o cliente do texto): o novo junta os códigos no que já existe; `pfPeJuntarDup` (no pfExtPedidoEmitir e no pfMpDados) junta os repetidos já gravados
  (fica o mais antigo, códigos somados, o CRM dos outros vira feito). O lembrete agora grava `nomeWa`.
- v115.2891 **📦 Meus pedidos por dia** ("separarmos por dia… igual a tabela de cotações… hoje, ontem, sábado" + "com data e hora de emissão"; prévia `docs/referencias/meus-pedidos-dia/`, capturas `feito-quadro.png`/`feito-lista.png`):
  no Quadro (cada coluna) e na Lista os cartões ficam em faixas pelo dia da EMISSÃO do pedido (`p.data`; lembrete 📝 = dia em que foi anotado) — `pfMpPorDia`/`pfMpDiaInfo`/`pfMpFaixaDiaHtml`:
  "HOJE · terça 24/11" (azul), "ONTEM · segunda 23/11", "sábado 21/11" (âmbar), do mais novo pro mais velho, com a quantidade; cada cartão ganha "🕒 emitido 24/11 10:32" (`pfMpEmitTxt`). Na Lista, dentro do dia, o vermelho vem primeiro.
- v115.2892 BUG ("cliquei aqui do lado esquerdo, foi parar lá no meio da tela o botão de já emiti" — 📦 Meus pedidos, lembrete 📝 A emitir): o duplo clique (`pfMpDbl`) num lembrete (não é pedido) abria o menu no CENTRO da tela; agora usa o lugar do último clique (`window._pfMpUltXY`, guardado no `pfMpClique`).
- v115.2893 ("esse do Tuta não era emitir pedido… coloca opção pra eu excluir"): o lembrete 📦 emitir guarda a frase que o criou (`gat`) e de quem (`gatDe` mim/cliente) — o menu do cartão no 📦 Meus pedidos mostra "Anotado por causa de uma mensagem sua/do cliente: “…”" — e ganhou "🗑 Excluir — não era pedido" (`pfMpExcluir`: tira e grava em localStorage `pf_pe_naoera` o contato+frase, que o `pfExtPedidoEmitir` não recria por 30 dias). O do Tuta (23/11 17:07) veio com a mensagem do cliente "???" — foi alguma frase SUA que bateu nas palavras (lembretes antigos não guardavam qual).
- v115.2894 BUG ("cliente fala 'manda pra mim' e eu falo 'te mando hoje/amanhã', é só uma confirmação. NÃO É PRA DUPLICAR"): a frase do cliente criava o 📦 emitir e a sua resposta criava um 📨 Mandar pro cliente. Agora `pfExtPromessa` não cria 📨 quando o contato já tem 📦 emitir aberto (`pfPeMesmoContatoAberto`: mesmo k ou nome só letras+números) e o `pfExtPedidoEmitir` fecha o 📨 aberto do mesmo contato ("virou 📦 emitir"). Fica um lembrete só.
- v115.2895 BUG ("tô excluindo mas não está excluindo, e tá subindo lá pra cima quando eu excluo" — 📦 Meus pedidos): 1) `pfPendenciasPessoais` era lista sincronizada SEM lápide — tirar da lista e a sync (junta por id) trazia de volta. Agora `pfPendenciasPessoaisSave` transforma o que saiu em `{id,del:true,tsMod}` (60 dias), `pfPendenciasPessoaisLoad` esconde, `pfPendenciasPessoaisRaw` lê tudo, `pfPendenciaApagada(id)`; o `pfExtPedidoEmitir` não recria lembrete apagado. Vale pra todas as pendências pessoais (Concluir, ✔ Já emiti, 🗑 Excluir, ⏳/📨/📌). 2) `pfMpRender` guarda e devolve a rolagem das colunas (o desenho virou `pfMpRenderReal`).
- v115.2896 ("quero que a coluna fique da largura que o usuário deixou, mesmo quando atualizar a página ou sair" + "a coluna de número de cotação tá ficando muito larga"): lista de Cotações — larguras (`vendas_cols_widths`) e ordem (`vendas_cols_order_v2`) também vão pro `pfCotCabPrefs_v1` (`lstW`/`lstOrd`, `pfLstPrefGravar`; por usuário, sincronizado) e voltam de lá quando o localStorage está vazio (depois do Sair/outro aparelho). Coluna #: os selos (🗂️ mapa, JBoss) vão numa linha EMBAIXO do nº e o do JBoss ficou curto "JB 396403" + 📄 (`pfJbSeloHtml(q,true)`).
- v115.2897 BUG ("pq essa merda não vai a marca certa?" — JBoss 396380: 5-153X TX (IMPORTADO) e 41-006 SPICER caíam nos "parecidos" de outra marca): as fichas existem no CADASTRO de produtos, mas não estão na planilha do estoque (saldo zero) e o `pfJbPrepItem` só procurava na planilha (`vendasBuscarItem`). Agora, sem achar, procura no `cadLoad(PROD_KEY)` (código só letras+números + marca do JBoss por `pfJbFichaDaMarca`) e usa essa ficha com saldo 0.
- v115.2898 ("vamo aumentar esses quadradinhos de tick"): caixinhas Sel./PV dos itens da cotação com 20 px (cabeçalho 18 px) — CSS `<style id="pfCotChkMaior">` no fim do `<head>` (`#vendasModal table input[type=checkbox]`), vale nas 3 visões.
- v115.2899 (1) "botão direito no preço… opção de desconto no item": menu do botão direito do item → "🏷️ Dar desconto no item" (`vendasDescontoAbrir`, janela `vendasDescJan`: % ou preço novo, atalhos 2/3/5/8/10%, mostra quanto sai por peça/total, a margem que fica e ⛔ se fica abaixo do mínimo da marca). Grava `vendaOverride` + `descontoDe` (preço de antes) + `descontoPct`; "↩ Tirar desconto" volta. (2) "caso o financeiro não confirme em 20 min preciso ser avisado, ou em 5 min caso seja cliente no balcão": `pfPgAvisoVerificar` (a cada 30 s): pedido à vista do PRÓPRIO vendedor esperando confirmação há `PF_PG_AVISO_MIN`=20 min (`PF_PG_AVISO_BALCAO_MIN`=5 quando a entrega é "Retirado") = aviso vermelho na tela (`pfPgAvisoMostrar`, 📨 Abrir o chamado) + notificação do navegador + mensagem "⏰ o vendedor está esperando…" no chamado do Financeiro; avisa de novo com 3× o tempo (localStorage `pf_pg_aviso_<id>`).
- v115.2900 (1) BUG ("ainda não está salvando a largura da coluna que eu ajusto" — lista de Cotações, coluna # larga de novo): só a coluna arrastada era guardada e, ao redesenhar, a tabela (100%, layout automático) espalhava a sobra por todas. Agora o arrastar grava a largura de TODAS (`vendas_cols_widths` com `_todas`, `th[data-lcol]`) e, com elas, a tabela usa layout fixo com essas larguras (min-width = soma); só a NOME FANTASIA estica com a sobra. (2) **🎯 Filtros do 📣 Disparo** (Vitor: "filtros pra todas essas informações do contato — tipo, grupo, cidade e estado… campanha só pra rodoviário, só cliente final, só oficina"): origem nova "🎯 Todos os clientes" (`PF_DISP_FONTES` 'todos') + caixa "FILTRAR QUEM RECEBE" (`pfDispFiltroHtml`, vale em qualquer origem): LINHA (grupos do cadastro + Sem linha), TIPO (`PF_DISP_TIPOS`: Revenda/Concessionária/Cliente final/Serviço/Sem tipo), ESTADO (os do cadastro, com a contagem) e CIDADE (texto, várias com vírgula) — `window._pfDisp.f` {g,t,uf,cid}, `pfDispFTog`/`pfDispFCid`/`pfDispFLimpar`, `pfDispCadInfo`/`pfDispFiltroPassa` (entre filtros = E, dentro de um = OU).
- v115.2901 ("puxei o pedido e não perguntou se eu queria atualizar a cotação. pq?" — 📥 Cotação do JBoss da Imperial pelo WhatsApp): o `pfJbCriar` sempre criava cotação NOVA. Agora, com o cliente achado, procura cotação recente dele com algum dos itens (`pfExtCotsRecentes`, mesma janela do pedido do WhatsApp) e pergunta (`pfJbAtuPerguntar`, janela `pfJbAtuJan`): "✔ Atualizar a nº X" → `pfJbAtualizarCot` (itens e preços do JBoss entram no lugar, o que já virou pedido fica, itens de antes em `itensAntesJb`, jboss/cobrarEm/comprador, abre a cotação) ou "Criar cotação nova" (`_pfJb.forcarNova`).
- v115.2902 + extensão **6.4** (prévias `docs/referencias/whatsapp-pedidos-config/` → "prefiro o A" + "com essa guia ficou bem melhor… pra começarmos a montar a tela de disparos, status, msg agendadas, tudo"):
  1) **📦 Meus pedidos no topo da coluna do PF** (`.pfwa-railped`, laranja, nº de pedidos em aberto + atrasados no title, `mpPintar`) → irTela `meuspv`. PF fechado: o `fundo.js` abre o PF numa aba nova com `?pftela=meuspv`
  (`abrirPFNaTela`, endereço = o último PF que respondeu `pfUrl`, padrão GitHub Pages); no PF um IIFE antes do `pfExtVerifHash` espera o login e chama `pfExtIrTela` (e tira o parâmetro). Vale pra todos os atalhos da coluna.
  2) **⚙️ Configurações em aba própria**: `extensao-whatsapp/config.html/.js/.css` (`options_page` do manifest = botão direito no ícone → Opções; botão "🗂️ Abrir as configurações numa aba própria" no ⚙️ do painel → `cfgTela` → fundo `abrirConfig`).
  A página só MOSTRA: pede ao whatsapp.js o HTML de cada seção (`cfgRemoto`/`cfgSecHtml`: aparencia, barra, auto = `htmlAuto`, avisos, contatos, audio, motor, ajuda) e manda cliques (`clique` com elemento falso; confirmação feita na página, `PERGUNTA`) e campos (`autoCampo`) pra lá — nada duplicado. Sem o WhatsApp Web aberto = aviso com botão.
  **Seção nova (disparos, status, mensagens agendadas…) → item no `SECS` do config.js + caso no `cfgSecHtml`.**
  3) ("botão de colar print aqui, pra subir aplicações rapidamente") ➕ Cadastrar item dos Componentes Cardan: 📋 Colar print / ⬆ Carregar arquivo / Ctrl+V com o cursor no campo APLICAÇÕES → `ccNovoAplPrint` (IA lê só as aplicações, formata como o print inteiro `ccPrintAplFormatar` e ACRESCENTA sem repetir — dá pra colar vários prints).
- v115.2903 ("aqui preciso já também colar a foto, quando ele puxar a foto errada do print"): no ➕ Cadastrar item a caixa da foto (`ccNovoFotoRender`) aparece SEMPRE, com 📋 Colar print / ⬆ Carregar arquivo / Ctrl+V com o mouse em cima (`window._ccNovoFotoHover`) → `ccNovoFotoTrocar` (480 px, troca a foto recortada pela IA ou põe uma).
- v115.2904 BUG (WhatsApp da Tratorlin Distribuidora de Peças: "se for uma revenda não precisa fazer essa pergunta, a máquina não é dele" — cartão 🚜 "Máquina citada… pôr na frota?"): o `pfExtFrotaDetectar`
  só pulava cliente marcado como revenda/concessionária; a Tratorlin estava sem tipo. Agora, sem tipo no cadastro, nome com cara de revenda (DISTRIBUIDORA, PEÇAS, AUTOPEÇAS, ROLAMENTOS, COMÉRCIO DE, IMPORTADORA…) também não pergunta.
  Prévia 2 do 📨 link pro cliente preencher (pergunta 1 = tipo da empresa, depois perguntas por tipo; frota só pra quem usa as máquinas) em `docs/referencias/cliente-preenche/previa2.png` — esperando o Vitor.
- v115.2905 ("se eu subi a cotação da Triex com mais de uma marca, e não é pedido, no PF tem que ir exatamente igual" — JBoss 396603, 11992882 PARALELO/VITON/DANA com "parecidos"):
  no 📥 Cotação do JBoss, item COM código não ganha mais "parecidos" (`pfJbPrepItem`, só pra item sem código); no `pfJbCriar` cada item fica com a marca e a descrição do JBoss
  (a ficha do PF vai só na marca interna — ALBARUS mostra ALBARUS, saldo/custo da SPICER), preço do JBoss mesmo 0 (`vendaOverride` 0 nos "NÃO IM."), `_dr` (sem regra de descrição) e `_carAuto` (sem troca Carraro).
- v115.2906 + extensão **6.5** ("Pq não deu?" — Edge, WhatsApp de um colega, toast "Não deu — abra o PF"): a extensão só fala com o PartsFlow aberto no MESMO navegador; o aviso
  genérico não dizia o motivo. `naoDeu()` (whatsapp.js, lê a última resposta `ultimaResp` guardada no `msg`) troca as 13 "Não deu — abra o PF": sem resposta / `semPF` = "O PartsFlow não está aberto
  neste navegador — abra numa aba (e faça o login)", `pfF5` = "Dê F5 na aba do PartsFlow", `recarregar` = "dê F5 nesta aba do WhatsApp", `r.msg` = o motivo do PF. `PF_EXT_VER_NOVA`='6.5', zip refeito.
- v115.2907 BUG ("pq não perguntou se quero atualizar? aqui seria pedido, eu já tinha enviado como cotação" — JBoss da CARDAN JR com a cotação nº 111 de hoje): a pergunta "atualizar a nº X?"
  do 📥 Cotação do JBoss só aparecia DEPOIS do "Criar a cotação no PF". Agora a conferência já mostra a caixa âmbar "🔁 Esse cliente já tem a cotação nº X (hoje 14:43, N itens — M iguais)"
  com Cancelar / Criar cotação nova / ✔ Atualizar a nº X no lugar do rodapé (`pfJbRecenteHtml`, guarda `S.recente`; o `pfJbCriar` com a mesma cotação atualiza direto `pfJbAtualizarCot`).
- v115.2908 **📈 O tamanho do PF** (Vitor: "cria um relatório lá no pf sobre esses números… atualização semanal… visual legal… comparativos" + "gráficos. comparações com outros sistemas. pra eu ver quando estiver desanimado"; captura `docs/referencias/tamanho-pf/feito.png`):
  Ferramentas → card 📈 O tamanho do PF (só `pfEhAdminTela`) → `pfTamAbrir` (tela `#pfTam` z 10040, Esc). Lê `data/pf-numeros.json`, gerado do histórico do GitHub por **`scripts/pf-numeros.py`** (versões = assuntos de commit `v1NN.N` distintos, linhas = index.html + c/ajuste/foto.html + extensão (sem wppconnect) + portal/scripts/supabase/demo — sem cópias antigas e prévias; série semanal de segunda em segunda; funções = linhas do PF_FUNCOES; pedidos = "A pedido do Vitor").
  **A tarefa semanal de segunda ("Resumo semanal do projeto") roda o script e publica o json junto com a linha do histórico.** Comparação `PF_TAM_COMP` (aproximados), conta de "tempo de gente" `PF_TAM_DIA_MIN/MAX`, `PF_TAM_CUSTO_MES`. Frase do topo `pfTamFrase` diz o que já passou e quanto falta pro próximo.
- v115.2909 (Vitor: "anota aí… registro de tempo em que o cliente é atendido no whats, para fazermos depois. me lembra"): ideia **⏱️ Tempo de atendimento no WhatsApp** no `PF_FUNC_IDEIAS`
  (hora que o cliente mandou × 1ª resposta do vendedor, duração da conversa; por vendedor/cliente/horário, na Gestão e no Meu dia). NÃO feito. Lembrete marcado na sessão pra 25/11 de manhã.
  Base possível: a extensão já lê a hora das mensagens (`msgQuando`/`ultimaMsg`) e o motor (`msgs`) traz as conversas inteiras; o PF já guarda os dias de conversa em `pfWhatsDias_v1`.
- v115.2910 (Vitor mandou o "Vendas por Vendedor" do JBoss em .xls — 01/01/2025 a 24/11/2026, só VITOR LIMA: 3.948 vendas + 37 devoluções, 410 clientes, R$ 8.941.477,72 = Total Geral): o 📥 Importar vendas do ERP
  (`pfVErpArquivo`) aceita .xls/.xlsx/.csv — SheetJS (`raw:false`, células da linha juntas com espaço) → o mesmo `pfVErpParse` do PDF.
- v115.2911 BUG ("ainda não tá dando zoom na órbita pela bolinha do mouse" — 3D): o zoom da v115.2873 dependia de clicar antes e o `mouseout` desligava quando o balão do cliente
  aparecia. Agora `pfOrbWheelZoomOk` = rodinha em cima da órbita dá zoom DIRETO (2D e 3D); pra não ficar preso, no zoom mínimo (2D z=1, 3D z=0,6) rodar pra trás rola a página. A dica "clique na órbita" saiu.
- v115.2912 ("como escondo o card todo? pra outros usuários não ver" — Órbita da tela inicial): botão 👁 no cabeçalho da Órbita, só pro vitoregee (`pfEhVitorGmail`) → `pfCardOlhoToggle('home_orbita')`
  (a mesma lista compartilhada do 👁 ocultar card, `pfCardsOcultosTodos`). Escondida = os outros não veem a Órbita (o `pfOrbitaRender` não desenha); pro Vitor o botão fica "🙈 Escondida dos outros".
- v115.2913 ("não é a órbita que queria esconder, são os cards que têm outros cards dentro"): card de GRUPO (`pfCardGruposAplicar`) ganhou o 👁/🚧 de sempre (`pfCardOlhoHtml('grp:'+area+'|'+nome)`,
  mesma lista `pfCardsOcultosTodos`) e o botão direito no grupo (`pfCardMenuDoGrupo`) tem "🙈 Esconder o grupo dos outros" pro vitoregee. Escondido = o grupo inteiro some pros outros (os cards de dentro já ficam escondidos no grupo).
- v115.2914 (prévia `docs/referencias/cards-construcao/` → "B e A"): card 🚧 em construção, pros OUTROS = capa `.pfCcCapa` (barreira grande `icons/obra-construcao.png` = `PF_CARD_CONSTR_BIG`
  + nome do card + "em construção"; `pfCcCapasAcertar` a cada 1,2 s põe o nome e só liga em card com 80+ px — aba baixa fica como antes) e clicar só avisa "em construção. Em breve!" (listener de click em captura).
  Pro Vitor continua normal com a etiqueta. Card 🙈 oculto pro Vitor: sem transparência nem tracejado, só o selo vermelho "🙈 só você vê".
- v115.2915 ("acho que os outros estão vendo o que está marcado só pra mim ver" — print com "👁 Vendo como os outros" e cards "só você vê"): os outros NÃO viam; era o modo
  "ver como os outros" que continuava mostrando as coisas só-do-dono. `pfCardDonoVe()` = vitoregee e SEM o ver-como-outros → usado no `pfCardOlhoHtml`, Alt+S, barra de baixo e Órbita escondida:
  nesse modo o card oculto some e o em construção vira a barreira, igual aos outros.
- v115.2916 ("depois que dei como emitido, melhor ir andando sozinho até faturar… pra não ficar acumulando nessa simulação, já que não estou simulando os outros setores"):
  `PF_MP_ANDA_SOZINHO=true` — no 📦 Meus pedidos (e nos anéis do WhatsApp, que usam o `pfMpDados`) o pedido ANDA pelo tempo desde a emissão (`PF_MP_ANDA_MIN`: 30 min separado,
  1 h conferido, 2 h faturado, 24 h despachado → some em 7 dias), só na TELA — o pedido gravado e a Logística não mudam; etapa marcada de verdade mais adiante vale. Cartão "⏩ andando
  sozinho (simulação)", sem vermelho e sem "avisar cliente". Quando a Logística começar a marcar no PF → `false`.
- v115.2917 + extensão **6.6** **🔑 Rental + 📨 Link pro cliente preencher** (prévia `docs/referencias/cliente-preenche/previa2.png` com os ajustes do Vitor → "manda bala" + "o mais simples possível… não tomar tempo nem encher o saco";
  capturas `conh-*.png` no scratchpad): 1) tipo **RENTAL** (`cad.tipo='RENTAL'`): `pfTipoCli` continua devolvendo 'consumo' (impostos/DIFAL de consumidor final), `pfTipoCliX` diferencia → cadastro (select),
  👤 Salvar contato da extensão (`SV_TIPOS`), `pfExtTipoAplicar` (rental), etiqueta da lista "🔑 Rental", 🧭 Conhecer o cliente (frota/manutenção valem pra rental), 🧭 Classificar (`PF_CLS_NOME_TIPO` RENTAL/LOCADORA),
  Disparo (`PF_DISP_TIPOS`) e Gestão › Cotações. 2) **link** `formulario_links` tipo `conhecer` (cliente_ref = id do cadastro, 30 dias; prefill {cli, tipo, ja = o que o PF já sabe `pfConhJa`}) — botões
  "💬 Mandar link pelo WhatsApp / 📋 Copiar link" no bloco 🧭 da ficha do CRM (`pfConhBotoesHtml` → `pfConhEnviar`). Página pública `pfConhFormRender` (telas de toque, só o nome é obrigatório): 1 Sobre você
  (nome, função `PF_CONH_FUNCOES`, aniversário) · 2 Sua empresa (`PF_CONH_TIPOS`, toque = avança; pula se o tipo já é conhecido) · 3 Sobre o seu negócio SÓ com o que falta (`pfConhPassos`): revenda = linhas
  `PF_CONH_LINHAS` (+ Construção/Mineração dentro da amarela, + outra) + marcas por linha `PF_CONH_MARCAS` na ordem do toque + estoque + oficina; concessionária = marca; oficina = o que conserta `PF_CONH_REPARA`;
  frota/rental = setor `PF_CONH_SETORES` + máquinas/componentes (texto, um por linha, "(3)" = quantidade). A última tela tem "mais alguma coisa?" + Enviar. Chegada `pfConhReceber` (no
  `pfFormClienteChecarSubmissoes`): contato (nome/cargo/aniversário; compras/almoxarife/financeiro preenche o do setor), tipo (só se vazio), grupos (linha nova = `pfGrupoNovo`), `cad.conhecer`
  (amarelaSub/marcas/revMarcas/revEstoque/revOficina/setor/servRepara/frota), frotaLista + contadores, nota no CRM e pendência "📨 … respondeu". Ainda NÃO: mandar o link pela extensão do WhatsApp e o quadro do relatório.
- v115.2918 ("cadê as marcas da linha verde?" + "não é possível abrir as marcas somente depois que o cliente selecionar, ex.: linha amarela"): no link 📨 Conhecer, cada linha vira uma linha própria e, ao tocar, abre LOGO EMBAIXO dela (faixa laranja) o "Qual?" (amarela) e as marcas daquela linha (`mkHtml`, ordem do toque) — antes vinham num bloco separado no fim. Agrícola ganhou Jacto, Stara, Agrale, Kuhn, Jumil, Baldan, Yanmar. Serviço também responde as marcas (passos contam `ja.marcas`). Linhas já conhecidas e marcas faltando = bloco por linha como antes.
- v115.2919 **📊 Gestão vira menu de cards + 👥 Equipe** (prévia `docs/referencias/gestao-cards/previa3.png` → "OK"; capturas `feito-menu.png`/`feito-equipe.png`/`feito-pessoa.png`): o ícone 📊 do dock, o card de Vendas e o Alt+S abrem `pfGeMenuAbrir` (`#pfGeMenu` z 58): 📊 Painel da empresa (= `pfGeAbrir`, a tela de antes), 👥 Equipe (`pfEqAbrir`), 🎯 Metas (`pfGeMenuMetas`), ⚙️ Regras (`pfGeAbrir('regras')`), 📺 Modo TV (`pfGeMenuTv`). **👥 Equipe** (`#pfEquipe`, `pfEqRender`): lista por equipe `PF_EQ_EQUIPES` (eixos/motores/filtros/externo; equipe = `pfGeGrupoVend` — padrão ganhou VITOR LIMA em eixos, CEZAR em filtros e ROBERTO = externo; externo NÃO vira grupo de produto no `pfGeGrupoItem`), coordenador = `pfGestaoGrupos_v1.coord[equipe]` (padrão Mineiro em eixos `PF_EQ_COORD_PADRAO`), outros setores por cargo (perfis `pfTrUsuarios`). Clicar na equipe = números somados + tabela das pessoas (`pfEqEquipeHtml`); na pessoa = ficha (`pfEqFichaHtml`) com abas Desempenho (cotações, % fecha, vendido × meta, DEVOLUÇÕES, líquido, margem média, % acima da margem PADRÃO `mAc` (novo no `pfGeMargemCalc`), % acima do PREÇO DE TELA (`ac` = acima da margem da cotação), abaixo do mínimo, tempo/cotação), Chamados (`pfChTodos`), Uso do sistema (`pf_sessoes`), Modificações (→ `pfAuditAbrir`), Treinamento (`pfTrProg`), Cargo. Gestor+ troca a equipe e marca ⭐ coordenador na ficha (`pfEqEquipeSet`/`pfEqCoordSet`). Coordenador que não é gestor (`pfEqEuCoord`) vê o card Gestão só com a Equipe dele (`pfEqAcesso`).
- v115.2920 + extensão **6.7** ("to procurando a função de responder a msg, mas está ficando escondido lá em cima" — menu da mensagem do WhatsApp comprido com ~12 itens do PF): no menu da MENSAGEM
  só ficam "📄 Cotar no PF" e "🧩 PartsFlow ›"; o resto (Monta com, Preço do concorrente, Leitor, NEGATIVO/SEM CADASTRO/ZEROU, Avise-me, foto/PDF com IA, ficha, lembrete, resposta rápida…) abre AO LADO
  (`wmSubAbrir`, `#pfwa-wmsub`, passar o mouse ou clicar; fecha no Esc, clique fora ou quando o menu some). Menu da conversa não mudou. Item novo do menu da mensagem → entra sozinho no submenu. Captura `docs/referencias/whatsapp-menu/feito-submenu-pf.png`.
- v115.2921 + extensão **6.8** **📎 O que já mandei pra ele** (Vitor: "qual melhor maneira de eu consultar se já mandei o portfólio para esse cliente e quando?" → "as duas" — esta + o tempo de atendimento):
  botão direito na conversa da lista (menu do WhatsApp `cvProcurar` e do Chrome `cv_mat` no fundo.js) ou na mensagem (submenu 🧩 PartsFlow) → `matMandadosAbrir` (janela `#pfwa-mm`, Esc/✕) → acao
  `matMandados` (cliente por `resp.k` ou `pfExtAcharK(nome)`) → materiais (alvos `tp:'mat'`) do `pfOfDoCliente` com data, há quantos dias, quem mandou e a resposta do cliente. Só conta o que foi
  registrado depois da extensão 4.77. Captura `docs/referencias/whatsapp-menu/feito-o-que-ja-mandei.png`. `PF_EXT_VER_NOVA`='6.8', zip refeito.
- v115.2922 + extensão **6.9** **⏱️ Tempo de atendimento no WhatsApp** (Vitor, 24/11: "registro de tempo em que o cliente é atendido no whats" → 25/11 "as duas… pode fz"; capturas
  `docs/referencias/tempo-atendimento/feito-*.png`): a extensão, pelo ⚙️ motor (op nova `recentes` = conversas com mensagem nova desde X), a cada 5 min (`atdTick`, `chrome.storage.atdUlt`) lê até
  80 mensagens de cada conversa nova e monta as SESSÕES (`atdCalcular`: separadas por 3 h de silêncio `ATD_PAUSA`; ini, quem começou, fim, `esp` [[quando o cliente mandou, segundos até a sua resposta]],
  `aberta` = cliente mandou e ainda não teve resposta — só "ok/valeu/👍…" no fim NÃO conta como esperando; mensagem automática da extensão `atdAutoTxts` não conta como resposta) → acao `atendGravar` →
  `pfAtGravar`: **`pfWhatsAtend_v1`** (lista por id = cliente|ini, 3 listas da sync, 200 dias; colega/fornecedor fora; vendedor = quem está logado no PF daquele WhatsApp). Tempo conta só o horário de
  atendimento (`pfAtUteis`, `PF_AT_HORARIO` seg–sex 8h–18h). Gestão → aba **⏱️ Atendimento** (`pfGeAtHtml`: atendimentos, 1ª resposta e toda resposta (medianas × período anterior), % até 5/15 min,
  duração, esperando agora, por hora do dia, por dia da semana, por usuário `_pfGe.atV`, 🐢 clientes que mais esperaram, ⏳ esperando agora → ficha) e faixa "⏱️ WhatsApp hoje" no ☀️ Meu dia
  (`pfAtMeuDiaHtml`). Só funciona com o motor ligado; começa a contar a partir da instalação da 6.9 (lê até 2 dias pra trás na 1ª vez). `PF_EXT_VER_NOVA`='6.9', zip refeito.
- v115.2923 + extensão **7.0** (print do 📦 Meus pedidos aberto numa janela só dele: "pedi para abrir o pedido, mas abriu em outra janela… não dá pra ser na mesma guia?" + "quando atualizar, se eu
  tiver na cotação ele volta pra cotação… prefiro que volte pra tela inicial, com as cotações minimizadas"): 1) `abrirPFNaTela` (fundo.js) reaproveita a aba do PF que já existe (mesmo sem responder,
  vai pra `?pftela=`) e, sem aba, abre a nova numa janela NORMAL do Chrome que já existe (antes o Chrome criava uma janela nova quando o clique vinha do WhatsApp aberto como app); o irTela com PF que
  não responde também cai aí. 2) Ao recarregar, as cotações guardadas (`pfCotAbertas_v1`) voltam MINIMIZADAS e o PF fica na tela inicial (`_vendasMinimized` + `pfIrParaHome`, com `_pfVoltaCot` zerado).
- v115.2924 ("aqui no PV acho que é bom poder selecionar todos"): caixinha no título da coluna PV da cotação (Tabela e 2 linhas, `#vendasChkAllPV`) → `vendasToggleAllPV` marca/desmarca
  todos pro Pedido de Venda, menos os que já viraram pedido (`pvNumero`); `vendasTodosPV` diz se está tudo marcado. Captura `docs/referencias/cotacao-pv-todos-feito.png`.
- v115.2925 BUG ("pq já abriu na compacta? se estava na tabela"): o modo Tabela / 2 linhas / Compacta da cotação ficava SÓ no navegador (`pf_vendas_view_modo`) — outra aba, outro computador ou o Sair trazia outro. Agora `vendasViewModoSet` grava também `pfCotCabPrefs_v1.modo` (por usuário, sincronizado) e o `vendasViewModo` lê ele primeiro.
- v115.2926 ("bom já deixar ajustar o preço aqui mesmo, sem ter que voltar na cotação" — janela 🔓 Liberação de preço): o preço de cada item virou campo (`pfLibPrecoCampoHtml`) com atalhos "= mínimo" / "= tela" → `pfLibPrecoSet(i,val)` grava `vendaOverride` na cotação (desfazer funciona, autosave) e refaz a janela (`window._pfLibOpcUlt`, a observação digitada fica): item dentro da regra sai; sem nenhum fora e vindo do Gerar pedido = botão "📦 Gerar o pedido" (`opc.depois`).
- v115.2927 ("vamo colocar um aviso PEDIDO EMITIDO aqui em algum lugar, pro usuário ter a certeza que emitiu"): cotação com item que virou pedido (`it.pvNumero`) mostra faixa verde "✅ PEDIDO EMITIDO" em cima dos itens (`pfCotPedEmitidoHtml`: N de M itens + 1 botão por pedido com nº, data/hora, nº de itens e a etapa do `pvLoad` — cancelado em vermelho; clique = `pvAbrirEdicao`) e selo verde "✅ PEDIDO EMITIDO" ao lado do nº no cabeçalho (`pfCotPedSeloHtml`). Não aparece no pedido em edição.
- v115.2928 ("pode deixar até maior, pra ficar bem visível"): a faixa ✅ PEDIDO EMITIDO da cotação ficou bem maior (título 22 px, ✅ 30 px, borda verde grossa, botões dos pedidos 15–17 px) e o selo do cabeçalho 13 px.
- v115.2929 + extensão **7.1** ("vamos deixar os mesmos ícones do PF, qnd colocar alguma função aqui na extensão" — print do submenu 🧩 PartsFlow › com emojis): os itens do menu do botão direito
  (mensagem, submenu e conversa da lista) mostram ícone no lugar do emoji (`WM_ICO` item → chave, `wmItemHtml`, CSS `.pfwa-wmico`; estilo dos ícones = o escolhido em 🎨 Ícones dos botões, emoji = como antes).
  Ícone = o do CARD do PF da mesma função (`PF_EXT_ICO_CARD` no PF: Me Avise, Atalhos de Texto, Leitor de Peças, Componentes Cardan, Mapa de Compras, Máquinas — o escolhido pelo Vitor no card,
  senão o padrão) mandado no `pfExtIcones` → `ICO_TROCA`; sem card = ícone do banco do PF copiado na extensão (`icones/<azul|cor>-<chave>.png`: mc, pc, leitor, nota, mat, mapa, plaq, min, pend, ped,
  ok, nunca, pf = logo). **Função nova no menu da extensão → chave no `WM_ICO` + ícone azul/cor em `icones/` (e, se tem card no PF, linha no `PF_EXT_ICO_CARD`).** Captura `docs/referencias/whatsapp-menu/feito-icones-menu.png`.

- v115.2930 + extensão **7.2**: 1) ("esse card dá pra abrir se o mouse ficar uns 2 segundos em cima… pra não ficar abrindo toda hora quando passo"): o cartão do anel de pedido na coluna do PF
  no WhatsApp só abre com o mouse PARADO 2 s em cima (`MP_HOVER_MS`, `mpHovTmr`/`mpHovEl`); com um cartão já aberto, ir pra outro anel troca na hora. 2) ("faz um atalho para o meu dia também" +
  "no caso do comprador ou outro usuário, ir para a mesa dele"): botão amarelo `.pfwa-raildia` logo embaixo do 📦 (irTela `minhamesa`) → `pfExtMinhaMesa()` decide pelo setor de quem está logado
  (`pfChMeusSetores` > `pfMsaSetorDoCargo`): vendas/diretoria/sem setor = ☀️ Meu dia, compras = 🛒 Mesa do comprador (`pfMesaAbrir`), outros = 📥 Minha mesa (`pfMsaAbrir`). O ícone/nome vêm
  no `meusPedidos` (`r.mesa` → `mesaPintar`). `PF_EXT_VER_NOVA`='7.2', zip refeito.
- v115.2931 **🪐 Planetas com imagem na Órbita** (Vitor mandou 5 planetas: "coloca na órbita pra eu ver como fica" → prévia `docs/referencias/orbita-planetas/previa-2d*.png` → "coloca pra eu testar lá… no 3D";
  capturas `feito-2d.png`/`feito-3d.png`): `icons/orbita-planetas/<linha>.png` (256 px, fundo transparente, recortados da imagem dele) — verde = agrícola, amarelo = amarela, preto = energia, azul = portuário,
  vermelho = rodoviário (`PF_ORB_PL_IMG` cor da linha → arquivo, `pfOrbPlImg` carrega e devolve só quando pronto). Visual Espaço: planeta de UMA linha usa a imagem no 2D (`pfOrbPlanetaVivo2DReal`, chave do
  sprite com '|i') e no 3D (`pfOrb3DTexPlanetaVivo`, brilho + imagem); 2 linhas, Marítimo e Retífica continuam a bolinha lisa. Linha nova com imagem → arquivo + linha no PF_ORB_PL_IMG.
- v115.2932 + extensão **7.3** ("como consigo o link para o cliente preencher?" → "vamos colocar aqui na extensão" + Condição de Pgto: "pq esse é diferente? o jeito de copiar e colar pra enviar no e-mail"):
  aba Cliente do painel do WhatsApp ganhou **🔗 Link de cadastro pro cliente preencher** (`clHtml`/`clGerar`: 💵 Novo à vista / 📅 Novo a prazo / ⛔ Reanálise → acao `cadLink` → `pfExtCadLink`:
  cadastro pelo k (`pfExtCadDoCli`), contexto igual ao `pfInatAbrir` (`pfCadLinkCtx`), `pfCadLinkGerar` grava o formulario_links e devolve a mensagem (com o nome da pessoa da conversa) → 💬 Pôr na conversa / 📋 Copiar;
  nota no CRM). Contato sem cadastro = avisa pra salvar pelo 👤. Condição de Pgto: os 2 botões viraram o padrão do Frete — **📋 Copiar e abrir e-mail** (`condPgtoCopiarEAbrir`: copia formatado e abre o
  e-mail com Para/Cc/Assunto, é só colar) + "✉️ Só abrir (texto simples)". Captura `docs/referencias/whatsapp-menu/feito-link-cadastro.png`.
- v115.2933 + extensão **7.4** BUG ("mandei para o leitor. mas não foi. continuou na tela que estava aberta" — botão direito numa FOTO de lista escrita à mão → 📝 Mandar pro Leitor de Peças):
  foto não tem texto e o `pfExtLeitor` devolvia "mensagem vazia" sem trocar de tela. Agora a extensão manda a foto (dataURL) junto e o PF abre o Leitor e lê com IA (`lpLerArquivo`, o mesmo do 📋 Colar print).
- v115.2934 + extensão **7.5** LENTIDÃO ("tô achando que a extensão está fazendo o sistema travar" + "travou em 2 navegadores" — Chrome "WhatsApp Business (Não está respondendo)"): perfil no simulador com 400 mensagens e 120 conversas = 8,5 s de travada a cada 20 s, ~40% no `elementsFromPoint` do `pfwaObsLinha`
  (procura de lugar dos selos 👤+/📦/🧭 no cabeçalho, chamada várias vezes por segundo, a cada 5 px). Agora o `pfwaCabLayout` só refaz a conta quando muda conversa/tamanho/selos (assinatura `sig`) ou a cada 15 s — no resto recoloca no lugar guardado; varredura a cada 12 px com Set. Mesmo teste: 0,25 s. **Rotina que roda em intervalo na extensão: nunca varrer a tela com elementsFromPoint sem guardar o resultado.**
- v115.2935 BUG ("tinha uma cotação de hoje, pedi pra atualizar, mas deu 'Cotação não encontrada neste aparelho'" — 📥 Cotação do JBoss → ✔ Atualizar a nº X): a cotação ERA atualizada, mas o abrir depois (`pfCrmAbrirCot(String(x.num))`) comparava texto × número com ===. `pfCrmAbrirCot` compara String × String (vale pra todos que chamam com texto: Meus pedidos, Separação…) e o `pfJbAtualizarCot` abre a própria cotação (`vendasAbrirModal(x)`).
- v115.2936 + extensão **7.6** BUG ("não tá abrindo o cardizinho qnd fico com o mouse parado em cima" — anéis do 📦 Meus pedidos na coluna do WhatsApp, v7.2): a coluna é redesenhada sozinha e o anel embaixo
  do mouse virava OUTRO elemento — o cartão abria preso ao anel velho (fora da tela) ou o tempo recomeçava. Agora o hover guarda o ID do pedido (`mpHovEl` = id) e, na hora de abrir, pega o anel que está na tela
  (`elementFromPoint` na posição do mouse `mpMouse`, senão pelo `data-mp`). Testado no simulador redesenhando a coluna durante os 2 s.
- v115.2937 + extensão **7.7** BUG (prints do botão direito na foto da cotação Triex: "normal não dar para ler?" + "clickei com o direito para ler no pf e não leu"): 1) o submenu 🧩 PartsFlow › no tema escuro saía com fundo branco e letra clara — `wmSubAbrir` escolhe fundo/letra pela claridade da letra do menu do WhatsApp. 2) a extensão pegava a 1ª imagem da mensagem, que pode ser a MINIATURA borrada que o WhatsApp põe por baixo da foto → a IA não lia. `fotoMelhor(b)` = maior imagem (blob primeiro) e `fotoDados(b,src)` baixa a foto ORIGINAL pelo id da mensagem (`msgIdDe` = data-id, motor `midia` com `id` → downloadMedia), senão a da tela. Usado no Ler a foto com IA, Leitor, plaqueta, cotação do concorrente e no 🤖 do painel (`docCliAchar`).
- v115.2938 + extensão **7.8** ("muda para 1. para eu ver como fica"): o cartão do anel do 📦 Meus pedidos na coluna do WhatsApp abre com o mouse parado **1 s** em cima (`MP_HOVER_MS`=1000, era 2000).
- v115.2939 + extensão **7.9** ("esse cotar no pf faz exatamente o que?" → "pode ser"): no menu da mensagem do WhatsApp, mensagem com FOTO/PDF = o próprio "📄 Cotar no PF" lê o arquivo com IA (`img_ia`/`doc_ia`, rótulo "(lê a foto/o PDF com IA)"); o item separado "🤖 Ler a foto/PDF com IA e cotar" saiu do submenu (a versão minimizada continua). Só texto = lê os códigos sem IA, como antes.
- v115.2940 BUG ("qnd faço uma cotação e fecho, tenho que ir pra outra tela pra aparecer na tabela?"): fechar a cotação (✕/Esc/fechar tudo, ou uma aba quando sobram outras) não redesenhava a lista de Cotações. `pfCotListaRefrescar()` (60 ms depois, só com `#vendasListaFiltros` na tela) no `vendasFecharModal` e no `vendasFecharTab`.
- v115.2941 ("todas cotações eu fiz pelo whats, pq nem todos estão marcando?" + "coloca o horário aqui na tabela"): o "WhatsApp" embaixo do CONTATO era o CARGO padrão do contato salvo pela extensão, não a origem — saiu (`/^whats/i` no `_cargo`). A origem gravada na cotação (`c.origem`, desde v115.2881) virou selo na coluna # (💬 WhatsApp, 📖 catálogo, 🌐 portal, 📝 Leitor, 🧾 pedido; JBoss continua o "JB"). DT. COT. mostra "quarta · 10:18" (hora do `c.data`). Cotação de antes de 23/11 não tem origem gravada.
- v115.2942 + extensão **8.0**: 1) ("algo para marcar, para cotar todas as fichas que tiver?") caixinha **"Cotar todas as marcas"** no painel Cotação e no selo 📄 do WhatsApp (`TODAS`, chrome.storage `todasFichas`, `todasHtml`) → `todas:true` no abrirCot → `window._pfTodasPend` → `pfCotTodasAplicarPend` (no `pfExtAbrirCot` e no fim do `pfExtAtualizarCot`): cada código pedido ganha uma linha por OUTRA marca (`vendasConvTrazerTodas`, regras do Assistente/da cotação valem, etiqueta "↳ outra marca", não marcadas pro PV).
  2) **🧾 Ler como pedido de compra** (botão direito na foto/PDF, submenu 🧩 PartsFlow e menu do Chrome `img_ped`/`doc_ped`) → acao `pedLer` → `pfExtPedLer`: IA com `PF_PED_JSON_PROMPT` → janela `pfPedWaJan` (`pfPedWaRender`): Nº DO PEDIDO/OC editável, itens com o preço do pedido × o nosso, e as cotações em aberto do cliente de `PF_PEDWA_DIAS`=30 dias (`pfPedWaCots`: códigos em comum + resumo do `pfPedDiff`: preço/qtd diferente, fora do pedido, condição, totais) → "✔ Atualizar a nº X" (`pfPedWaAtualizar` → `pfExtAtualizarCot` + pedido gravado e comparação aberta) / "➕ Criar cotação nova" (`pfPedWaNova`).
  3) ("aqui é bom colocar o banco que o cliente fez o PIX — ITAU TRIEX… pro financeiro confirmar na conta certa"): Confirmar Pedido de Venda à vista → **🏦 CONTA ONDE O CLIENTE PAGOU** (`pvPgContaHtml`, `PF_PG_CONTAS`=['ITAÚ TRIEX'] + as já usadas nos pedidos + "outra conta"; última usada em localStorage `pf_pg_conta`) → `pedido.pgto.conta` → assunto/descrição do chamado do Financeiro, `pg.conta` e linha "🏦 Conta onde caiu" no painel do pagamento (`pfPgPainelHtml`). Conta nova fixa → `PF_PG_CONTAS`.
- v115.2943 BUG ("QND EU CLICAR NO ÍCONE DE VENDAS, QUERO QUE VÁ PARA VENDAS. E NÃO QUE ABRA UMA COTAÇÃO"): com cotação minimizada o ícone Vendas do dock virava "restaurar a cotação"
  (`pfRenderTaskbar` → `pfRestaurarTela('__vendas__')`). Agora todo clique no ícone = `pfDockVendasIr()`: cotação aberta na tela é minimizada e vai pros cards de Vendas (`_vendasIrMenu`);
  abrir uma cotação = pela lista "Cotações abertas" ao passar o mouse no ícone (ou a aba de baixo).
- v115.2944 BUG (prints: a lista "Cotações abertas" do ícone Vendas ficava PRESA por cima da tela, até no Leitor de Peças): o redesenho do dock (`pfDockResetNativos`) tirava o
  `onmouseleave` que fechava a lista. Agora o reset fecha a lista (`pfDockFecharFlyout`) e, de reserva, mexer o mouse fora do ícone/lista ou clicar fora fecha (listeners no document).
- v115.2945 + extensão **8.1** BUG (foto de caderno no WhatsApp → 📝 Mandar pro Leitor: veio "5-153X / 5131 / 81300…" tudo "manuscrito borrado", códigos que nem estão na foto): 1) sem o ⚙️ motor a extensão
  manda a MINIATURA da conversa e a IA inventa — agora mede a foto e, com menos de 800 px, avisa (liga o motor ou manda o print pelo 📋 Colar print do Leitor). 2) pedido à IA do Leitor ganhou
  `PF_LP_MANUSCRITO_PROMPT`: lista à mão "CODIGO-QTD" (último "-N" = quantidade, ponto vira traço: 2.40.1521-2 = 2-40-1521 ×2, R.1006-6 = R-1006 ×6, lê as 2 colunas).
- v115.2946 + extensão **8.2** BUG (foto do caderno no Leitor de novo: "olha o que o leitor entendeu" — 2-40-1521 certo e o resto inventado: 3-31-1021, W001041, 96-133…): 1) os exemplos do
  `PF_LP_MANUSCRITO_PROMPT` eram os códigos DESTA foto (a IA copiava 2 deles e inventava o resto) → exemplos neutros + "PROIBIDO INVENTAR" (dígito ilegível = "?", foto borrada = "IMAGEM ILEGIVEL").
  **Exemplo em pedido à IA: nunca usar dados reais do caso que está sendo testado.** 2) extensão: `fotoDados` com a foto pequena (< 1000 px, sem motor) abre o visualizador do próprio WhatsApp
  (clica na foto), pega a imagem GRANDE (`fotoDoVisualizador`: maior blob fora da conversa/lista) e fecha com Esc (`fotoGrandeVisualizador`); botão direito com o visualizador aberto usa a foto dele. Vale pra tudo que lê foto.
- v115.2947 ("como colocar na regra do leitor que quando for componentes de cardan pode trocar . por -"): no Leitor de Peças, `lpCardanPonto` (começo do `lpApplyRuleCase`, vale pra
  IA, planilha e texto) troca ponto por traço no formato de cardan: 2.40.1521 = 2-40-1521, 41.667 = 41-667, 41.093C = 41-093C, R.1006 = R-1006. DANA com ponto (001.05.1037, 730.04.104.01)
  e 6.5-40-191 ficam como estão (1º grupo precisa ter 1–2 números e sem traço). Não precisa de regra salva no Leitor.
- v115.2948 BUG ("ainda leu como ponto" — foto do caderno pelo 🤖 do WhatsApp veio "2.40.1521-2" com o -2 colado e ponto): a 2947 só valia no Leitor de Peças. `pfManuscritoArrumar`
  (no `pfPedJsonLer` = WhatsApp e 🧾 Pedido de compra do cliente): com 2+ itens "código com ponto-N", o último "-N" vira a QUANTIDADE (também em 101040-12, R.1006-6, 41-487-2) e o ponto
  vira traço (`lpCardanPonto`). O pedido à IA do WhatsApp ganhou o `PF_LP_MANUSCRITO_PROMPT`. 2-70-59 / 5-280X normais não mudam.
- v115.2949 BUG ("no leitor leu certo. na extensão, não" — foto do caderno pelo 🤖 Ler com IA do WhatsApp): se a IA devolvia o JSON sem a 1ª linha "PEDIDO_JSON", o `pfExtCotarImg` usava o texto
  cru e a 2948 não valia. Agora JSON com "itens" sem o prefixo é tratado como pedido, e o texto final passa pelo `pfManuscritoTexto` (2+ tokens "código.com.ponto-N" = lista à mão: cada item numa
  linha "2-40-1521 - 2", ponto vira traço, 101040-12 / 41-487-2 também) antes do `pfExtCotar`.
- v115.2950 + extensão **8.3** **🗓 Disparos agendados + ⏰ Status automático** (Vitor: "aqui não configura status automático" + "os disparos em massa também, por classificação" + "vamos deixar aqui e lá também"):
  PF: no 📣 Disparo, "🗓 Agendar" (`pfDispAgNovo`/`pfDispAgNovoGravar`) guarda a configuração da tela (origem + filtros linha/tipo/estado/cidade + mensagem + assunto + por hora) com quando = uma vez (data+hora) ou toda semana
  (dias+hora) em **`pfDispAgendas_v1`** (lista por id, lápide `del`, 3 listas da sync + rótulo); "🗓 Agendados (N)" → `pfDispAgAbrir` (liga/desliga, ▶ Mandar agora, 🗑, próxima/última). Roda no PF de QUEM AGENDOU (`porEmail`) com a extensão:
  `pfDispAgVerificar` (60 s) → `pfDispAgRodar` monta a lista NA HORA (`pfDispComCfg` troca o `window._pfDisp` só durante a conta), quem já recebeu o assunto fica de fora, manda pelo `pfExtEnviarLote` e registra como o disparo normal;
  passou 12 h da hora (`PF_AG_ATRASO_MAX`) = pula e anota no `exec`. ⏰ Status automático (`pfStAutoAbrir`, botão no 📢 Status do WhatsApp): **`pfStatusAuto_v1`** {chegou:{on,hora,dias,max},agenda:[status programados texto/destaque com data/hora],
  publicar (false = prepara e você aperta enviar), porEmail, log} — `pfStAutoVerificar` (junto do verificar dos disparos): 📣 posta o que chegou desde o último (`pfChegouChegadas`, nada chegou = não posta); imagem pelo mesmo `pfStDesenhar` num canvas
  escondido (`pfStGerar`; com a tela do status aberta, espera). Extensão 8.3: seções novas nas ⚙️ Configurações (config.js `SECS` disparo/stauto → `dspDisparoHtml`/`dspStatusHtml` no whatsapp.js, dados pela acao `dispInfo`, ações `dspAcao` →
  dispAgTog/Del/Rodar, stAutoSet/Agora/AgDel; acompanhar/⏹ parar o lote do `chrome.storage.local.lote`); editar/agendar abre no PF (irTela disparo/dispAg/stAuto/status). "Publicar sozinho": ponte/fundo passam `auto` (não puxa a janela) e o
  `postarStatus` aperta o enviar e avisa o PF (acao `stAutoRes` → log). **Botão de enviar do Status no WhatsApp real NÃO testado.**
- v115.2951 + extensão **8.4**: 1) BUG ("pq não reconheceu os itens para cotar?" — "Luva 41007 / Ponteira 4 53 61"): código Spicer escrito com ESPAÇOS (4 53 61) não era código e 1 código só
  sem "cota/preço" não virava pedido. Extensão: `juntaCod` (4 53 61 = 4-53-61, 5 515x = 5-515X) antes de contar e nome de peça `PECA_RE` (luva, ponteira, cruzeta, rolamento…) junto do código = pedido
  (`spContaCods`, `pareceCotacao`, `cruN`). PF: `pfExtLerPedido` junta série Spicer + tipo + número separados por espaço. 2) ("cadê os X de fechar sem abrir"): a lista "Cotações abertas" do ícone Vendas
  tem ✕ em cada cotação (`pfDockVendasLinhas`/`pfDockFlyoutFecharVendaTab` → `vendasFecharTabUI`: salva antes, sem cliente pergunta; minimizada continua minimizada) e aparece com 1 cotação também.
- v115.2952 LENTIDÃO ("coloquei monta com aqui, tá procurando tem um tempo já" — SPL90 selecionado no WhatsApp): no `ccMontaComBuscar` cada código do Monta com que não estava no
  índice chamava `pfInfoItemPorCodigo`, que relia o cadastro inteiro (ccLoad) — com SPL90 milhares de vezes e o PF travava. Agora `_acha` guarda cada código 1x (`_achaMemo`) e usa o
  cadastro já lido (`_ccLoadMemo`); irmãos substitui/similar 1x por grupo (`_irmIdx`); `pfExtMontaCom` lê o cadastro 1x (`pfExtMontaComReal`) e guarda as fichas por código.
- v115.2953 ("o que quer dizer esse aviso?" — 90-4-11-1 SPICER com "⚠ mesmo nº em CHINA TX — outra peça"): o `pfCodTxSpicer` só reconhecia marca COMEÇANDO com TX; "CHINA TX" (e ALBARUS) agora
  contam como a mesma linha que usa o número da Spicer — o aviso não aparece mais pra eles. Outros casos (Meritor × LNG) continuam avisando.
- v115.2954 + extensão **8.5** **🏷️ Cliente pediu só uma marca** (print do Bermak: lista de filtros + "Só fleet" → "configurado somente nessa cotação e não no assistente do cliente, no cadastro" → opção C):
  A) `pfSoMarcaDoTexto` acha "só/somente/apenas/quero só MARCA (e/ou MARCA)" nas mensagens do cliente (`pfSoMarcaResolver`: apelido `PF_SO_MARCA_ALIAS` FLEET→FLEETGUARD, ALB, MANN→MANN-FILTER; marca do
  `pfOfMarcas`/`PF_EXT_MARCAS_FIXAS` igual ou que começa com a palavra; "só original/isso/hoje…" = `PF_SO_MARCA_NAO`) → `pfExtCotar` devolve `soMarcaDet`/`soMarca` e, com 1 marca, os itens sem marca pedida
  ganham `marcaPed` (✔/✖ pediu FLEETGUARD). Extensão: linha laranja "🏷️ Cliente pediu só X — cotar só essa marca" (`soMarcaHtml`, `.pfwa-som`) no selo 📄 e no painel Cotação; desmarcar refaz o cotar com
  `soMarca:''`. abrirCot manda `soMarca` → `window._pfSoMarcaPend` → `pfCotSoMarcaAplicarPend` (no `pfExtAbrirCot` e no `pfExtAtualizarCot`) liga a regra "Cotar só a(s) marca(s)" do ⚙️ Regras desta cotação
  (`v.regrasCot.so/soOn`). B) chip "🏷️ Só a marca…" na barra dos itens (`vendasSoMarcaBtnHtml` → `vendasSoMarcaAbrir`/`vendasSoMarcaOk`, marcas da cotação clicáveis; ligada = "🏷️ Só X ✕"; itens de outras marcas
  já na lista → pergunta se tira, `pfCotRegrasReaplicar`). Nada vai pro Assistente nem pro cadastro.
- v115.2955 ("acho melhor tirar. ta meio confuso" — imagem do 💰 Crédito com "Total do pedido"): a imagem (`pfCredCanvas`) e o texto (`pfCredTexto`) do crédito mostram só Crédito / Desconto / Ainda tem (Resta) de crédito — o Total do pedido saiu.
- v115.2956 + extensão **8.6** (print do "Novo contato" do WhatsApp: Nome "Douglas (9109)" + Sobrenome "Melo" = código no meio; "costumo deixar Vitor Lima - Triex (1226)"): o `waSalvarNome`
  lê o sobrenome que o WhatsApp já pôs e junta logo depois do nome da pessoa (se ainda não estiver no nome) e divide: Nome = 1ª palavra, Sobrenome = o resto ("Melo - Empresa (9109)") — o código fica sempre no FIM.
- v115.2957 ("no pedido dele está 30 dias. mas só trabalhamos com 28… o mais próximo de 30 seria 28"): a condição lida do 🧾 Pedido de compra do cliente vira a da Tabela Triex mais próxima
  (`pfCondTriex`: À VISTA, 28 e as do `PF_COND_FAIXAS`; mesmo nº de parcelas e menor diferença de dias — 030 = 28, 30/60 = 28/56, 30/60/90 = 28/56/84). Comparação, botão "Usar a condição do pedido (030 → 28)",
  aviso da cotação e janela do WhatsApp mostram "030 → 28" (`pfCondTriexTxt`). Prévia do 📦 emitir o pedido direto dessa janela em `docs/referencias/pedido-emitir/previa.png` (esperando o Vitor).
- v115.2958 **📦 Atualizar e emitir o pedido** (prévia `docs/referencias/pedido-emitir/previa.png` → "o nosso [preço], e se o dele estiver diferente… me informar… serve como conferência… tudo precisa
  bater" + parar na tela normal quando falta saldo → "Pode!"; captura `feito.png`): na janela 🧾 Pedido de compra do cliente (WhatsApp, `pfPedWaRender`) bloco verde `pfPedEmBlocoHtml` (condição = chips da
  Tabela Triex com a do pedido convertida `pfCondTriex`, entrega cliente retira/entrega/transportadora — "RETIRA" na observação já marca retira `pfPedEmEntregaAuto`; `S.em`, `pfPedEmSet`) + conferência
  `pfPedEmProblemas` (preço do pedido ≠ nosso, sem saldo, não está no PF, à vista, sem entrega = vermelho). Cada cotação ganhou "📦 Atualizar e emitir o pedido" (`pfPedWaEmitir` → `window._pfPedEmitir`
  → `pfPedWaAtualizar`; no fim do `pfExtAtualizarCot` o `pfPedEmitirPend` põe a condição, chama `pvCriarPedido` e preenche o Confirmar Pedido de Venda). Tudo bate = confirma sozinho (`pvConfirmarCriarPedido`);
  algo não bate = para no Confirmar já preenchido. Preço é sempre o nosso. A comparação pedido × cotação não abre nesse caminho. Ainda NÃO: emitir pela "Criar cotação nova" e o 💬 confirmar recebimento pro cliente.
- v115.2959 + extensão **8.7** BUG ("pq entendeu como pedido?" — Geisa - Newton Cardans: "pode me passar um orçamento de 17 peças…" virou 📦 emitir às 13:18): o gatilho gravado (`gat`) era uma
  mensagem ANTIGA dela, "ok garfo importado, pode fechar o pedido" (outro dia, ainda dentro das 12 últimas da tela); o resumo mostra a última mensagem com código. Agora `lerMensagens` guarda a hora (`q`
  = `msgQuando`) e o `pedidoVigiar` só olha mensagens do cliente de HOJE e para de procurar ao achar um pedido de orçamento/preço mais novo (`peEhPedidoOrc`: orçamento/cota/preço/valor/quanto/"?").
- v115.2960 ("na hora do transporte, coloca algo pra me lembrar o transporte que o cliente costuma usar"): no Confirmar Pedido de Venda a sugestão de entrega (`pvEntregaSugerida`, que só tracejava o
  botão) virou caixa amarela "🚚 Esse cliente costuma: transportadora X — pelos últimos pedidos (4 de 5)" com "✔ Usar" (`pvEntregaUsarSug`, `window._pvEntregaSugObj`); também pega a 1ª de
  `cad.transportadoras`. Ideia anotada no `PF_FUNC_IDEIAS`: **🔎 Varredura de preços fora do normal** (peça sempre vendida a R$ 100 aparecendo a 80/50/130 → mostrar a diferença e de onde veio).
- v115.2961 + extensão **8.8** ("aqui por via de regra já tem que cotar todas. Mas não vai ter campo pra eu falar pra cotar só alguma?"): a caixinha "Cotar todas as marcas" do selo 📄 e do
  painel Cotação vem MARCADA (`TODAS` padrão true; desmarcar continua guardado no navegador). Sem o cliente ter falado "só X", aparece o link "🏷️ Cotar só uma marca…" → campo (`data-pfsomtx`, Enter/OK →
  `soMarcaDigitada`) → acao `cotar` com `soMarcaTxt` → `pfExtCotar` resolve pelo `pfSoMarcaResolver` (vírgula, "/", "e", "ou" = várias; "fleet" = FLEETGUARD) e liga o mesmo "só essa marca" da 8.5.
- v115.2962 + extensão **8.9** (prints do WhatsApp: "abri a imagem e esses ícones ficaram aqui por cima" + "não dá para minimizar esse menu mais?" + faixa amarela "O PF achou um pedido de cotação" → "quero um detalhe pequeno igual estava antes"):
  1) o visualizador novo do WhatsApp abre a foto DENTRO do `#main` e o `telaPorCima` pulava tudo do #main → agora foto/vídeo/canvas grande (> 35% da largura e 50% da altura) no #main que NÃO está num balão
  (`[data-pre-plain-text]`/`[data-id]`/`role=row`) conta como coberto. 2) botão de esconder a coluna (`.pfwa-botsx`) azul e visível (▴) e minimizado = logo de 30 px. 3) a faixa amarela não existe desde a 3.3 (virou a
  bolinha laranja no 📄) — os prints eram de uma extensão ANTIGA ainda instalada (6 botões, sem ▴): remover as cópias antigas em chrome://extensions e carregar a 8.9.
- v115.2963 **🧬 Variações do modelo + 📚 Subir vários catálogos de uma vez** (Vitor: "26.28 é o modelo dos eixos, mas tem variações… mandar pra análise… o PF faz o comparativo do que muda… itens que
  podemos cotar com qualquer série… percentual de chance de ser igual" → prévia `docs/referencias/variacoes-modelo/previa.png` → "está bom. Mas aproveita a leitura para ficar gravado"; captura `feito.png`):
  `pfVarIdx` (cache 30 s) junta por marca + modelo-base (`pfVarBase`: "26.28M"/"26.28 (CM…)" = 26.28) todas as referências (série/PN) dos catálogos do 📖 (`pfCatEnv_v1`, com grupo + nº do desenho
  em `slots`) e das séries só com lista em APLIC_KEY (sem nº); referência com < 5 peças fica fora; modelo com 2+ referências entra. `pfVarCalc`: por peça em quantas está, chance numa referência nova
  `pfVarChance` = (k+1)/(n+2) (4 de 4 = 83%), célula ✔ / ✖ (com "ou …" = outro código no mesmo nº do desenho) / — (grupo não existe); por grupo % igual em todas + o que muda. Janela `pfVarAbrir`
  (`pfVarJan`; filtros O que muda / Iguais / Tudo, grupo, busca) e lista `pfVarListaAbrir`; com a cotação aberta: "➕ Pôr na cotação as de chance alta (≥75%)" / marcadas → `pfVarPorNaCot` (`it.varModelo`
  → etiqueta de alerta `pfVarEtqHtml` "⚠ N% · confirmar a referência" abaixo de 75%). Cotação: faixa `pfVarCotHtml` na busca Série/Modelo quando o termo tem o modelo. **📚 Subir vários de uma vez**
  (📖 Catálogos de peças, só quem sobe): pergunta a MARCA (padrão CARRARO) → `pfCatLoteArquivos`: cada PDF passa pelo `pfCatEnvImportar` + `pfCatEnvSalvarNovo` de sempre (`window._pfCatLoteAtivo`
  pula a tela, os avisos e o Arrumar) = GRAVADO como catálogo normal (desenhos, Aplicações, fichas); ref/modelo vazios saem do nome do arquivo (`pfCatLoteRefDoNome`: 6 dígitos, CA338939 = 338939;
  `pfCatLoteModeloDoNome`); referência já gravada = pulada; ZF/Dana/escaneado = pulado (subir sozinho). Testado com os 4 PDFs do 20.43 (`data/catalogos/eixos/`): 196 peças, 61 iguais em todas.
- v115.2964 ("faz uma parada para eu arrastar do windows"): a janela 📚 Subir vários catálogos de uma vez ganhou a área "📥 ou ARRASTE os PDFs aqui" — soltar os PDFs em qualquer lugar da janela (`pfCatLoteDropLigar`, fica verde ao passar) usa a MARCA do campo e chama o `pfCatLoteArquivos`; o que não é PDF é ignorado.
- v115.2965 BUGs ("cadê o x vermelho" + "clico no Vendas e não abre, só depois que fechei essas" + "não mostra mais que veio pelo whats") + ("botão direito na marca, dar a opção de mudar a marca"): 1) com cotação minimizada o `pfNavigate('vendas')` só chamava o `vendasRenderTabs` e a tela de Vendas ficava VAZIA — agora também `vendasRender()` quando minimizada. 2) a lista do dock (`pfDockFlyoutConteudoHtml`) usa o ✕ vermelho `pfXGlossyHtml(18)`. 3) selo da origem na lista de cotações = ícone do WhatsApp + "WhatsApp" (o 💬 sozinho quase não aparecia); outras origens com o nome. 4) botão direito no item → "🔄 Mudar a marca" (`vendasMudarMarcaAbrir`/`vendasMudarMarcaOk`, janela `vendasMudarMarcaJan`): marcas do MESMO código (`vendasFichasDoCod`) com saldo e preço pela margem; troca a ficha da linha (preço/desconto voltam pela margem, `it.marcaTrocada`), desfazer funciona.
- v115.2966 BUG ("mandei uns 4 ou 5… parece que vi só 2"): no lote, o 389752 tinha "172" no cabeçalho do PDF e foi gravado com modelo 172 (fora do 26.28). Agora o `pfCatLoteArquivos` usa o modelo do NOME do arquivo quando o do cabeçalho tem outra base (`pfVarBase`) e troca no título. Acerto direto no banco (cópia em `backup_catenv_aplic_20261126`): catálogo `cat_mwy1oc19yf6a` → 26.28 e as 153 aplicações da série 389752 → modelo 26.28 (tsMod novo). Do lote só 3 PDFs viraram catálogo (338939, 389753, 389752); os outros foram pulados (formato/sem referência) — a janela de resultado diz o motivo.
- v115.2967 BUG ("textos para fora dos cards. vc sempre dá dessas né?" — 📺 Modo TV › Estoque: "R$ 20.118 mil" passando da borda): o número grande do `pfGeTvK` tinha tamanho fixo (34 px). Agora o card é `container-type:inline-size` e o número usa `min(34px, 180/N cqi)` (N = nº de letras) — diminui sozinho pra caber; rótulo e número com reticências de reserva. Vale pra todas as telas do Modo TV. **Número grande em card novo: tamanho que se ajusta à largura (cqi) ou reticências, nunca px fixo sem limite.**
- v115.2968 ("não precisa ter data e hora nos retornos combinados? eu fico perdidão de quando que é"): no ☀️ Meu dia, cada retorno combinado mostra "atrasada 8 dias · qua 18/11" (dia da semana + data, e "às HH:MM" quando o retorno tem hora — `pfCrmRetQuando`) e embaixo, pequeno, "anotado seg 16/11 14:32" (quando foi criado, `pfCrmRetAnotado` pelo `ts` do evento).
- v115.2969 + extensão **9.0** (print da Gestão → ⏱️ Atendimento: "precisa explicar melhor esses dados… nem sei o que seria" + "não tá faltando coisa? com quantas pessoas falei, quantos arquivos compartilhei"): caixa "❓ Como ler estes números" (`_pfGe.atExp`, explica atendimento, mediana, 1ª resposta, toda resposta, até 5 min, duração, esperando, cores e horário), cada card com "?" e texto no title (`card(...,exp)`), nomes mais claros (Tempo da 1ª resposta, Respondi em até 5 min…). Linha nova: 👥 Pessoas que atendi (contatos diferentes), 💬 Mensagens (mandei/recebi = nEu/nCli), 📎 Arquivos que mandei (recebi) e 🎤 Áudios (`pfAtStats` pess/mEu/mCli/aEu/aCli/uEu/uCli); tabela por usuário ganhou Pessoas e Arquivos mandados. Extensão 9.0: `atdCalcular` conta por sessão `arqEu/arqCli` (image/document/video) e `audEu/audCli` (ptt/audio) pelo `tipo` do motor `msgs`; `pfAtGravar` grava e atualiza quando muda. Arquivos/áudios só contam a partir da 9.0.
- v115.2970 ("o planeta se movimenta… talvez seria bom deixar com clique"): na Órbita (2D e 3D) passar o mouse NÃO abre mais o balão do cliente (só muda o cursor); 1º clique no planeta = balão (`window._pfOrbTipFixo`, fica aberto mesmo com o mouse saindo e o planeta andando), 2º clique no mesmo planeta ou clique no balão = ficha do CRM, clique no vazio ou fora da órbita (pointerdown no document) = fecha. `pfOrbTipEsconder` sem `imediato` respeita o fixo. Toque (iPad) continua igual.
- v115.2971 (janela 💲 Preço do concorrente: "tenho que escrever item por item… marcar todos de uma vez, e deixar configurado que se for fabricante já vem como a marca dele"): faixa em cima da tabela com 🏭 "O concorrente é o FABRICANTE — a marca é ele" (`S.fab`/`S.fabMarca`, `pfPcFabSet`/`pfPcFabMarca`) e "MARCA PRA TODAS + Pôr em todas" (`pfPcMarcaTodas`). Fabricante: linha sem marca grava a marca dele (placeholder mostra); o registro guarda `fabMarca` ('' = não é) e o mesmo concorrente da próxima vez já vem marcado (`pfPcFabDe`/`pfPcFabAuto`, no abrir e ao sair do campo CONCORRENTE `pfPcConcMudou`); sem histórico, 1ª palavra que é marca conhecida (`PF_EXT_MARCAS_FIXAS` + `pfOfMarcas`, ex.: LNG IMP.EXP… = LNG) já liga.
- v115.2972 BUG ("mandei esses preços de concorrentes, só que não aparece lá" — PDF da Sorocard: ST27 "TERMINAL CÂMBIO - 500-3992 - CRUZETA SPL90" × cotação 5003992 SPICER): o preço só casava pelo código EXATO gravado (o da Sorocard). `pfPcIdx` agora indexa cada preço também pelos códigos escritos na descrição antes da cruzeta/rolamento/estrias que monta junto (`pfPcCodsDesc`: 500-3992, 5-3-2261KX, 90-53-11 / 5-53-271) e pelas conversões de cada um (`pfConvItemLista`: fichas e Componentes Cardan); cache 60 s. Vale na etiqueta ⚔️, no Alt+F e no Alt+B.
- v115.2973 ("já coloca para incluir conversão"): ao gravar o 💲 Preço do concorrente, o código dele vira CONVERSÃO da nossa peça (`pfPcConvGravar`): nossa peça = código escrito na descrição dele (`pfPcCodsDesc`) que existe no cadastro de produtos (ST27 "… 500-3992 …" → ficha 5003992 ganha {ref ST27, linha SOROCARD, desc 'preço do concorrente …'}); linha = marca da linha > fabricante > nome do concorrente casado com linha/marca conhecida (`pfPcLinhaDoConc`: SOROCARDANS → SOROCARD). Caixinha "🔁 Incluir o código dele como conversão da nossa peça" na janela (marcada, `S.conv`). Preços já gravados: 1x por navegador 40 s depois de abrir (flag `pf_pc_conv_2973`). Só ficha que existe no cadastro (não cria ficha).
- v115.2974 (print do Alt+B do 5003992 com o mesmo preço da Sorocard 2x: "não pode duplicar sendo do mesmo dia" + "tá escrito guardar o preço, mas já não está guardado?"): mesmo concorrente + mesmo código + mesma data = 1 preço só (`pfPcChaveDia`/`pfPcDedup`: vale o gravado por último, o outro vira lápide `del`; roda no gravar e 1x 45 s depois de abrir; `pfPcDoCod` também não mostra repetido). Com preço já guardado o botão vira "➕ Guardar outro preço (outro concorrente ou outra data)" no Alt+B e "➕ Guardar outro preço" no Alt+F.
- v115.2975 (print da cotação com a etiqueta ⚔️ de 3 linhas: "poluiu a cotação, arruma" + "se for de outra marca que o fornecedor passar, ok mostrar as 2"): etiqueta do preço do concorrente na cotação (`pfPcEtqHtml`) virou 1 linha curta "⚔️ SOROCARD R$ 302,50 -28% +1" (nome curto `pfPcLinhaDoConc`, margem que dá cobrindo em vermelho se negativa; concorrente inteiro, marca, data, cliente no title). `pfPcChaveDia` inclui a MARCA: mesmo concorrente/código/dia com marca diferente = 2 preços.
- v115.2976 ("muitos concorrentes têm mais de uma marca"): o 🏭 fabricante do 💲 Preço do concorrente NÃO liga mais sozinho pela 1ª palavra do nome (`pfPcFabDe` só pelo que já foi gravado desse concorrente com a caixinha marcada); a conversão gravada (`pfPcConvGravar`) usa a marca da linha ou do fabricante — sem nenhuma das duas fica sem linha (antes adivinhava pelo nome do concorrente).
- v115.2977: 1) BUG ("tô clicando aqui na cotação embaixo e não abre" — lista "Cotações abertas" do ícone Vendas na tela inicial): a cotação abria POR TRÁS do `#pfHomeSplash`. `pfRestaurarTelaVendaTab` fora de Vendas faz `pfNavigate('vendas')` antes e depois restaura (`pfRestaurarTelaVendaTabReal`). 2) ("exclui o sem marca"): mesmo concorrente/código/dia com uma linha COM marca = a sem marca sai (`pfPcChaveDiaSm` no `pfPcDedup` e no `pfPcDoCod`; limpeza 20 s depois de abrir). 3) ("pq isso tá visível na cotação? quero ver só quando eu quiser"): a etiqueta ⚔️ do preço do concorrente foi das alertas pras INFORMAÇÕES da cotação (🏷️ / Alt+V).
- v115.2978 **menu do botão direito do item da cotação com 2 visuais** (prévia `docs/referencias/menu-item-cotacao/` → "gosto mais do A e do C, mas tô na dúvida"): `vendasMenuLinhaEnfeitar(menu,i,ev)` (chamado no fim do `vendasAbrirMenuLinha`) remonta as MESMAS opções: cabeçalho escuro (código · marca + descrição), ícone em quadradinho colorido pelo grupo `PF_MENU_GRUPOS` (Item / Preço / Código / Mandar + Mover/Excluir no fim, pelo texto da opção). A = tudo separado por assunto com título; C = Ficha + Mudar a marca + Preço › / Código › / Mais › (submenu `#pfMnSub` ao passar o mouse, `vendasMenuSubAbrir`) + Mover/Excluir. Troca no rodapé (▤ Tudo | ▸ Curto, `vendasMenuItemModoSet`), por usuário em `pfCotCabPrefs_v1.menuItem`. Opção nova no menu → cai no grupo pelo texto (ajustar o `re` do PF_MENU_GRUPOS).
- v115.2979 BUG ("eu nem tenho 300 clientes. tem algo errado" — Órbita com 339 clientes): pedido importado do JBoss (📥 Importar vendas do ERP) só ligava no cadastro pela razão ESCRITA IGUAL —
  nome cortado/diferente ("MAXIMUS CARDANS MECANICA DE AUTO LT") virava OUTRO cliente (chave 'r:') na Órbita, Painel, CRM e Gestão. `pcMontarDadosReal` agora liga pelo código do cadastro
  (`clienteCodigo`), pelo Código JBoss (`erpCliCod`, gravado nas importações novas, `porJb`) e pelo nome só letras+números, aceitando um nome que começa com o outro (12+ letras e um cadastro só, `porAN`/`anLista`/`anMemo`).
  Clientes do JBoss sem cadastro no PF continuam aparecendo (são clientes de verdade — o relatório de 01/2025 a 11/2026 tinha 410).
- v115.2980 ("todos os clientes agora têm o código do JBoss?" → "1 vai"): o 📥 Importar vendas do ERP preenche o Código JBoss (`codJboss`) do cadastro achado pelo NOME que estava sem (`pfVErpCodPreencher`: só vazio, código que já está em outro cadastro não repete, cadastro com 2 códigos no relatório não mexe; tsMod + pfSyncPush). Importar o MESMO relatório de novo preenche (pedidos já importados não duplicam; o botão diz "Gravar N pedidos + M códigos JBoss"). Pré-cadastro dos clientes do relatório sem cadastro (opção 2) = esperando o Vitor.
- v115.2981 ("vamos deixar os que compraram dentro de 1 ano. mas coloque uma explicação na órbita"): na Órbita (`pfOrbDados`, `_naOrb`) só quem COMPROU nos últimos 365 dias + quem nunca comprou e cotou nos últimos 6 meses (só cotam); comprou há mais de 1 ano = sai (vai pro ⚪ Fora da órbita do Resumo), mesmo cotando. Etiqueta "ⓘ quem aparece" ao lado do título 🪐 Órbita (`pfOrbInf` com `PF_ORB_QUEM_TXT`).
- v115.2982 + extensão **9.1** ("vamos colocar um atalho melhor. aqui está muito escondido" — Configurações da extensão só pelo ⚙️ do painel ou ícone do Chrome → Opções): botão ⚙️ fixo na coluna do PF no WhatsApp (`.pfwa-railcfg`, depois do 🧩, `data-acao="cfgTela"`) abre a página das Configurações em aba própria. Pendente: no Mac do Vitor a página config.html abre EM BRANCO (nem a versão aparece = config.js não rodou); aqui com a 9.0 abre normal — pedi pra conferir se o config.js existe e a versão instalada.
- v115.2983 BUG ("ainda não aparece as outras marcas para eu mudar" — 🔄 Mudar a marca do 230857 só com ALLISON-IMP): a janela só listava fichas do MESMO código no estoque. `vendasMudarMarcaAbrir` agora junta também as marcas dos códigos de CONVERSÃO (`pfConvItemLista`: fichas, Cardan, lista Carraro; até 25 códigos, só os que existem no estoque, `f._mmCod`) com coluna CÓDIGO "conversão"; escolher uma (`vendasMudarMarcaOk`) troca o código e a ficha na mesma linha (código do cliente vai pro CÓD. CLIENTE, sem trazer outras marcas embaixo).
- v115.2984 (📦 Meus pedidos: "por enquanto tô usando como lembrete e teste. coloca botão de avançar etapa pra não ficarem parados aqui e também não serem excluídos"): botão "⏩ Avançar" no cartão do lembrete 📝 A emitir e no menu do clique → `pfMpAvancar`: o lembrete vira um cartão (tipo 'av') em 🧾 Emitido (sai das Pendências/Meu dia via `pfExtPedidoEmitirDesfazer`) e segue as colunas — sozinho pelo tempo (PF_MP_ANDA_MIN a partir do último avanço) ou um passo por clique; some 7 dias depois de Despachado. Lista por usuário **`pfMpAvanc_v1`** (PF_SYNC_KEYS, lápide `del`, apagado em 30 dias; `pfMpAvTirar`). A coluna de anéis do WhatsApp não mostra esses.
- v115.2985 ("quero poder excluir isso tbm. se eu quiser" + "faz padrão conforme tela de pedidos" — ☀️ Meu dia): cada cotação de 📄 Cotações pra cobrar e cada cliente de 📞 Clientes pra contatar ganhou
  "🗑 Tirar" (`pfMdTirarBtn`/`pfMdTirar`, botão de contorno como o ⏩ Avançar do 📦 Meus pedidos). Cotação tirada não volta (chave `pfMdQk` = id/nr/num); cliente volta sozinho em `PF_MD_TIRAR_CLI_DIAS`=60 dias se
  continuar na lista. "↩ N tiradas/tirados" no subtítulo traz de volta (`pfMdTiradosLink`/`pfMdTiradosVoltar`). Por usuário **`pfMeuDiaTirados_v1`** {q:{chave:ts},c:{k:ts},ts} (PF_SYNC_KEYS).
- v115.2986 BUG ("não atualizou a quantidade no pedido que já tinha" — Cardan Brasil: "4-28-307 ALBARUS.............06", "4-40-761.............06 TX", "3-28-97 TX......03"): os pontinhos
  entre código, marca e quantidade eram aceitos dentro do código e juntavam tudo num token só ("ALBARUS.............06", "4-40-761.............06") — a quantidade nunca era lida e o 4-40-761 virava código inexistente.
  No `pfExtLerPedido` 2+ pontos, reticências e "__" viram espaço antes de ler a linha. Testado com as 5 linhas do print: 6/6/6/3/2 com a marca certa.
- v115.2987 + extensão **9.2** **🤖 Assistente do WhatsApp** (Vitor, 27/11: "criar um agente do WhatsApp… eu encaminho a demanda pra esse WhatsApp e peço pra ele fazer, de repente uma cotação pro cliente tal… no futuro o cliente fala direto com ele"
  → chip novo, no Mac em OUTRO perfil do Chrome, resposta = resumo + PDF): no WhatsApp do assistente, ⚙️ → 🤖 Assistente (`htmlAss`, SECS `assist`) liga e põe o(s) número(s) que podem pedir — config SÓ no navegador
  (`chrome.storage.local.assCfg` {on,quem}, não vai pro PF). `assTick` (5 s, precisa do ⚙️ motor): `recentes` → conversa de número autorizado (`assAutorizado`) → `msgs` (motor agora devolve id/fw = encaminhada/arq/mime)
  → junta o que chegou depois do último visto (`assVisto`, 1ª vez = últimos 5 min) e espera `ASS_QUIETO`=12 s sem mensagem nova → `assFazer`: "⏳ Recebi!", baixa fotos/PDFs (`midia` por id), acao **`assistente`** (ponte 240 s)
  → responde o `texto` e manda o PDF (motor op nova `enviarArqPara` {id,data,nome,legenda}); "pf …" continua sendo comando de status; registro `assLog`. PF: `pfAssistente(a)` — `pfAssEntender` separa instrução (não encaminhada)
  do pedido (encaminhadas + o resto da linha depois de ":"/código): cotar ("cota/cotação/orçamento pro X"), saldo, "pdf da N", ajuda (`PF_ASS_AJUDA`); sem bater = IA (`pfAssIA`, só com a chave). Cliente `pfAssClientes`
  (pfExtClientesSugerir; vários = pergunta 1/2/3, estado `window._pfAssEst` por telefone, 1 h; sem cliente = pergunta). `pfAssCotar`: pfExtCotar no texto (vírgula/; separam) + pfExtCotarImg nas fotos/PDFs → `pfExtAbrirCot({minimizar,nova})`
  → espera o nº → resumo do `window._venda` (preço pela margem, ✔ / ⚠ sem saldo / ❓ não achei, total do que tem saldo) + PDF por `pfVendasPdfClienteGerarPDF('blob')` (modo novo devolve {blob,filename}) + nota no CRM.
  `pfAssPdfDaCot(num)` abre a cotação minimizada e manda o PDF. Simulador: `simChega(k,txt,fw)`, motor de mentira com `recentes`/`enviarArqPara`, `window.__simMem` pré-carrega o storage. FASE 2 (cliente falando direto, simples = resolve, complexo = passa pro Vitor) AINDA NÃO.
- v115.2988 **📜 Extrato completo do crédito** (print da imagem do 💰 Crédito: "faz uma parada dessa… o extrato de todo o crédito e desconto que já foram aplicados em outros pedidos. nesse formato"):
  link "📜 Extrato completo pra mandar pro cliente" embaixo do extrato da janela 💰 Crédito (`pfCredVerExtrato` → `S.ult={extrato,linhas,resta}`): cada crédito (+, com o motivo) e cada desconto usado (−, "Desconto na compra (cot. N)"),
  desfeitos fora, descrição editada (✏️) vale; texto (`pfCredTexto`) e imagem no mesmo visual (`pfCredCanvasExtrato`: descrição em cima, data embaixo, valor à direita, "Ainda tem de crédito" no fim). Captura `docs/referencias/credito-cliente/feito-extrato.png`.
- v115.2989 + extensão **9.3** **📒 CRM no WhatsApp** (prévia `docs/referencias/crm-whatsapp/previa.png` → "vamos na sua sugestão" + "relatório pra mostrar pro pessoal" + "varredura… desde o início" + "se eu mudar uma frase, sobe também?"):
  1A aba Cliente do painel = "📒 Foi pra ficha" (`crmFichaHtml`, `R.crm` = `pfCrmWaFicha(k)`: anotações do `pfCrmEventos` dos últimos 30 dias, desfazer nos 📦/📌/📨 → acao `crmDesfazer` → `pfCrmWaDesfazer('emit:'|'wa:'|'prom:'+id)`).
  1B botão 📒 roxo na coluna do PF (`.pfwa-railcrm`) → `#pfwa-crmp` (`crmHojeAbrir`/`crmHojePinta`): Hoje/7/30/Tudo, "da equipe toda", conta por tipo e clientes, filtro por tipo (acao `crmHoje` → `pfCrmWaHoje`).
  2 card "Ajustes da extensão do WhatsApp" virou **📒 O que vai pro CRM** (`pfExtCfgAbrir`/`pfExtCfgRender`, só gestor+ muda `pfCrmCfgPode`): 📦 Pedido a emitir (palavras + 🚫 NÃO contam `pedido.nao`), 📌 Vou verificar (`crm.verif` ligado/palavras a mais/nao), 📨 Promessa (`crm.prom` ligado/deMim/doCliente/nao), 💡 Ofertas (`crm.oferta.ligado` + IA = `oferta.ia`), 🧪 caixa de teste (`pfCrmDetectar` = mesmas regras da extensão). Tudo no `pfWhatsExtCfg_v1`; `pfExtCfg()` devolve `crm`, a extensão lê no `peConfig` (`crmLig`, `peReNao`/`vfReX`/`vfReNao`/`prReNao`).
  🔄 Varrer as conversas antigas (⚙️ da extensão → Contatos/Avisos, `crmVarrer`; precisa do motor): `recentes` (400 dias) → `msgs` 150 por conversa → acao `crmVarrer` → `pfCrmVarrer`: grava como HISTÓRICO (`varr:1`, ts da mensagem, tipo nota com "📦/📌/📨 … (você|cliente): …", material mandado via `pfOfSalvar({ts,varr})`), sem lembrete; id `crm_v_<hash(k|ts|tipo)>` + ±10 min = rodar de novo não duplica. Mudou frase → rodar de novo.
- v115.2990 + extensão **9.4** (o que ficou no `docs/CONTINUAR-AQUI-2990.md`, prévia `docs/referencias/whatsapp-aprende/previa.png` opção A; capturas `feito-tela.png`/`feito-gestao.png`):
  **A)** aba da Gestão "⏱️ Atendimento" virou **💬 WhatsApp** (chave `atend`) e ganhou o bloco **📒 O que foi pro CRM pelo WhatsApp** (`pfGeCrmWaHtml(P,G)` → `pfGeCrmWaDados`: eventos do `pfCrmEventos` no período com id
  crm_emit_/crm_wa_/crm_prom_/crm_v_, oferta/ofret ou origem whats, filtro de usuário `_pfGe.atV`; anotações, clientes, chips por tipo, **promessas cumpridas** = `crm_prom_*` com feito começando com "✔" — feito "desfeito"/"virou 📦"
  fica fora da conta; tabela por usuário; "📒 ver cada anotação ›" = `pfGeCrmWaLista`, janela `pfGeCrmJan`). Aparece também quando ainda não tem atendimento registrado.
  **B) 🧠 O que a extensão aprendeu** (passo 1: SÓ registra): extensão guarda as ações de resposta da conversa (`aprGuardar` no `msg()`, `APR_ACOES`) e `aprVigiar` (no tick) acha o último bloco do cliente → a sua 1ª
  resposta depois (`lerMensagensDoc`, sessionStorage `pfwa_apr` contra repetido) → acao `aprender` → `pfAprGravar`: log só-acrescenta **`pfAprendeEventos`** (lista de sync + logKeys; id = hash do usuário+cliente+pedido+resposta,
  até 6.000) {k,cli,porEmail,por,int = `pfAprInt` pelo `PF_APR_TIPOS` (💰 preço · 📎 portfólio · 📍 endereço/PIX · 🚚 prazo · 📦 faturar · 🔎 estoque · 📷 foto · 🧾 nota/boleto · 🙋 outro),fez/det = `pfAprFeito` (ações primeiro
  `PF_APR_ACAO_TXT`, arquivo, Atalho de Texto igual (`pfAprAtalhos`, só letras+números), NEGATIVO, R$, "vou verificar", texto),pedido,resposta,arq}. Tela `pfAprAbrir`/`pfAprHtml` (janela `pfAprJan`: 7/30/90 dias, da equipe toda pro gestor,
  KPIs, tabela "Quando o cliente pede… / Você costuma… / Vezes / Sempre igual?", clique = exemplos). Card Ferramentas → 💬 WhatsApp → 🧠 O que a extensão aprendeu; link "🧠 O que aprendi ›" no 📒 da extensão (acao `aprAbrir`);
  ⚙️ `apr` no CFG_LISTA; linha na AJUDA. Passo 2 ("faço igual?") e 3 (sozinho) ainda NÃO.
- v115.2991 + extensão **9.5** **📌 Conclusão do "vou verificar"** (print da ficha do CRM da Trakmaq: "isso veio pro CRM… mas a conclusão do assunto? minha resposta não vai?" → opção A + "faz a varredura"):
  extensão `vfRespVigiar` (no `verificarVigiar`): depois da SUA mensagem de "vou verificar" (`vfEhVerif` = VERIF_RE + palavras a mais), a 1ª mensagem sua depois com conteúdo (6+ letras, não "ok/blz/valeu…" `VF_CURTA_RE`,
  não automática) → acao `verificarResp` (dedup sessionStorage `pfwa_vfresp`) → `pfExtVerificarResp`: fecha a pendência `pp_wa_*` (por k ou `nomeWa`, gravado agora no `pfExtVerificar`) e o `crm_wa_*` aberto do cliente
  criados antes da resposta, com evento `feito` {resp:1, texto "✔ Respondido: “…”" (`pfVfRespTexto`), ts da mensagem} — na linha do tempo da ficha aparece "📌 Respondido ao cliente". **🔄 Varredura**: o `pfCrmVarrer` chama
  `pfVfRespVarrer(k,msgs)`: cada 📌 sem conclusão (crm_wa_ aberto ou nota 📌 do histórico) ganha a 1ª resposta sua até 7 dias depois (`tipos.resp`). Rodar de novo não duplica.
- v115.2992 BUG ("parece q não tá reconhecendo que tenho q emitir pedido" — Anderson - China Tratores: cliente "Mande pra mim", você "Mando. Só isso mesmo?"): a lista de palavras do cliente só tinha
  "manda pra mim". Palavras novas `PF_PE_CLI_2992` (mande/envie/envia pra/para mim, me envia/envie/mande, pode me mandar/enviar, manda/mande aí, separa pra mim, pode separar…) e `PF_PE_MIM_2992`
  (mando já/agora, já te envio…), somadas 1x na lista já salva (`o.v2992`, no `pfExtCfg`). Extensão não mudou (lê as palavras do PF).
- v115.2993 + extensão **9.6** BUG (print: "fui por aqui. foi todo errado para o cliente" — ⚡ Respostas rápidas → Dados Bancários saiu numa linha só no WhatsApp; "pelo PF chega assim" com as linhas):
  o `insertText` do WhatsApp novo JOGA FORA as quebras de linha. `escreverNaCaixa` com texto de várias linhas agora COLA (paste com DataTransfer — o WhatsApp mantém as linhas) e, se em 450 ms a 1ª linha
  não apareceu na caixa, escreve linha por linha com Shift+Enter/`insertLineBreak` entre elas. Vale pra tudo que escreve na caixa (respostas rápidas, ⚡ do balão, cotação, mensagens automáticas…).
  Testado no simulador (caminho linha por linha); o colar não dá pra testar fora do WhatsApp real.
- v115.2994 + extensão **9.7** **📋 Copiar pro JBoss pelo WhatsApp** (Vitor: "qnd for texto assim, vamos colocar a opção de já sair igual sai no esquema do leitor… pra eu já mandar pro JBoss" + "PDF tbm. imagem tbm"
  + "seguindo as regras de lá"; captura `docs/referencias/whatsapp-menu/feito-copiar-jboss.png`): botão "📋 Copiar pro JBoss" no selo 📄 do balão (aparece já no "Lendo no PF…") e item no botão direito da mensagem (menu do WhatsApp
  `msg_jb` — texto, FOTO ou PDF pelo motor `midia` — e do Chrome `sel_jb`/`msg_jb`) → janela `#pfwa-jb` (`jbLer`/`jbPinta`/`jbCopiar`: lista código × qtd, copia na hora e botão 📋 Copiar de novo) → acao `jbossLer` (ponte 150 s) →
  `pfLpLerSemTela`: roda o MESMO Leitor de Peças sem abrir a tela (`lpLerTextoReal` / `lpLerArquivoReal`, com as correções guardadas e a IA dele; troca o `lpRenderFerr`/`pfAlert` só durante a leitura e devolve a lista do
  Leitor como estava) → `pfLpJbossTxt` = o mesmo texto do Copiar do Leitor (modelo Conversão e Mudança, `LP_JBOSS_COLS`). Simulador com mock `jbossLer`.
- v115.2995 + extensão **9.8** (prévia `docs/referencias/whatsapp-aneis/previa.png` → "pode ser A mesmo" + "o de sexta só sai no fim da segunda"): coluna de anéis do WhatsApp (`pfMpExt`)
  volta a mostrar os lembretes 📝 a emitir na MESMA fila, anel tracejado (`.pfwa-mpem`; cinza = de hoje, vermelho piscando = de ontem pra trás; embaixo as 4 letras do cliente). Emitido/separado/conferido
  ficam até faturar; faturado/despachado até o FIM do próximo dia útil depois de faturar (`pfMpTFat` real ou simulado, `pfMpFimProxUtil`, `pfDiaUtil` = sem sábado/domingo e feriado nacional `pfFeriadosNac`, Páscoa calculada).
- v115.2996 BUG (WhatsApp da RS Tork "5-7177x SPICER / 5-7177tx" virou 5717789 CUMMINS — "qnd for cliente de rodoviário… os códigos têm traços, são componentes de cardan"): o `vendasBuscarItem`
  acha "variantes" (mesmo código + até 3 letras/números no fim) comparando só letras+números — 5-7177 casava com 5717789. Agora código digitado no formato de cardan (`_cardanTraco`: 1–3 dígitos [.d] + traço,
  ou ALB na frente) só aceita variante cujo código no estoque também tem traço (`_varOk`): 5-7177X sim, 5717789 não. Vale pra cotação, WhatsApp e tudo que usa o vendasBuscarItem.
- v115.2997 + extensão **9.9** ("cadê as outras opções e funções que tinha?" — selo 📄 de 33 códigos parado em "Lendo no PF…" só com o Copiar pro JBoss): os botões Criar cotação / ⬇ Criar minimizada aparecem
  já enquanto lê (clicou antes = `spQuer`, cria quando terminar); limite do `cotar` na ponte 10 s → 45 s (pedido grande dava "Abra o PartsFlow"). E "02--234141" (2 traços) = 2 × 234141 no `pfExtLerPedido`.
- v115.2998 + extensão **10.0** BUG (print do Anderson - China Tratores: cliente "Pode ser a paralela", você "blz. mando hoje pra voce" → "aqui entendeu como pedido? não apareceu pra eu emitir"): "mando hoje" é palavra
  de PEDIDO, mas o `pedidoVigiar` dava preferência ao 📨 Mandar pro cliente sempre que a frase era sua. Agora 📨 só quando fala de MATERIAL (`PE_MAT_RE`: tabela, foto, catálogo, link, orçamento…) ou é promessa sem
  palavra de pedido; o resto vira 📦 emitir (o 📨 aberto do contato fecha sozinho, v115.2894). `peNorm` lê "hj" = hoje, "amnh" = amanhã, "vc" = você ("despachar hj").
- v115.2999 + extensão **10.1** ("coloca uma opção pra eu tirar se quiser… tenho ctza q seguiu" + "aqui tem rolagem caso tenha muitos?"): cartão do anel do 📦 Meus pedidos na coluna do WhatsApp ganhou "✕ Tirar daqui"
  (`mpTirar` → `MP_OCULTOS`, chrome.storage.local `mpOcultos`, 30 dias, só neste navegador; o pedido continua no PF; `mpVisiveis`). A coluna mostra até 80 anéis (era 14) e rola com barrinha fina (CSS 10.1 no `#pfwa-rail`).
- v115.3000 + extensão **10.2** ("bom colocar um aviso que está lendo" — no 📋 Copiar pro JBoss colou antes de terminar e foi o print): enquanto lê, a janela `#pfwa-jb` mostra rodinha laranja, "⏳ Lendo… N s"
  contando e a faixa "Ainda NÃO cole no JBoss — aviso aqui quando copiar"; no fim, faixa verde "✔ Pronto — copiado, pode colar no JBoss" (`jbLer`).
- v115.3001 + extensão **10.3** (print do "manda pra mim por favor" com a foto da cotação: "algo para eu marcar que é pedido, caso o PF não leia, e eu esquecer de emitir… pra ir lá na coluna"):
  menu do botão direito da MENSAGEM no WhatsApp ganhou, logo embaixo do 📄 Cotar no PF, "📦 É pedido — anotar pra emitir" (`msg_pedm` → `pedMarcarMsg`: texto da mensagem, "📷 foto"/"📎 PDF" na frente
  quando é arquivo, de quem é) → acao `pedidoEmitir` com `manual:true` → `pfExtPedidoEmitir`: marcado à mão não olha o "não era pedido" e, se o lembrete igual já foi apagado/emitido, cria outro (id + 'm').
  Vai pro 📦 Meus pedidos › A emitir, anel tracejado da coluna, Pendências e ☀️ Meu dia; selo 📦 na mensagem. Mesmo contato com lembrete aberto = junta nele.
- v115.3002 + extensão **10.4** ("link de conhecer cliente mesmo. deixa mais fácil"): 1 clique no WhatsApp gera o link 📨 "Conhecer você melhor" e já põe a mensagem
  (com o nome da pessoa da conversa) na caixa — você só aperta enviar: botão verde "📨 Mandar o link pra ele responder" no bloco 🧭 da aba Cliente, link na janelinha das perguntas do 🧭
  e item "📨 Mandar o link Conhecer você" no botão direito da mensagem (submenu 🧩 PartsFlow) → `conhLinkPor` → acao `cadLink` com modo `conhecer` → `pfExtCadLink` (`pfConhCriarLink` + `pfConhMsg`, nota no CRM).
- v115.3003 + extensão **10.5** ("esse aviso. melhor colocar lá em cima" — dica amarela "💡 Bom momento pra perguntar" do 🧭 em cima da caixa de digitar): a dica `#pfwa-ccn` fica logo
  EMBAIXO do cabeçalho da conversa, centrada no selo 🧭 (dentro da largura do `#main`), não mais acima da caixa de digitar.
- v115.3004 ("no link esquecemos de colocar: como conheceu a Triex"): última tela do link 📨 Conhecer ganhou "Como conheceu a Triex? (opcional)" (`PF_CONH_COMO` chips + "Outro…" → `d.como`/`d.comoOutro`;
  some se já sabe, `pfConhJa().como`) → `pfConhReceber` grava `cad.comoConheceu` + `cad.conhecer.comoConheceu`. Também virou pergunta do 🧭 do vendedor (`PF_CC_PERG` id `comoConheceu`, p 3). Captura `docs/referencias/cliente-preenche/feito-como-conheceu.png`.
- v115.3005 + extensão **10.6** ("tem um atalho que vai direto para lá? no crm do PF" — 📒 O que foi pro CRM): no 📒 da coluna do WhatsApp o nome do cliente de cada anotação é clicável
  (`.pfwa-crmcli`, `data-crm="ficha"` → acao `ficha` → `pfCrmAbrir(k)`) e, com a conversa de um cliente aberta, aparece "🤝 Abrir a ficha de … no CRM do PF ›" em cima do rodapé (`fichaAtual`).
  Linha de relevância na linha do tempo (A importância 🔴🟡⚪ + B juntar o mesmo assunto, C marcar à mão) = proposta, esperando o Vitor.
- v115.3006 + extensão **10.7** **📷 Fotos do site da CNH pro PF** (Vitor: "site da CNH… pegar as fotos dos itens q tem lá… para irmos jogando no PF e ir alimentando"): o mycnhstore.com bloqueia servidor
  (Akamai "Access Denied" até pra navegador daqui) — só abre no Chrome dele, então é pela extensão. `extensao-whatsapp/cnh.js` (content script em www.mycnhstore.com, host_permissions novas): na página
  da peça (…/<loja>/cn/<nome>/p/<código>) botão "📷 Mandar pro PF" no canto; pega código (endereço), descrição (h1) e a foto GRANDE (só aparece no ampliar → clica no ampliar sozinho `botaoAmpliar`,
  maior imagem `fotoNaTela`, maior do srcset) → acao `fotoSite` → `pfExtFotoSite`: modo '' confere (sem ficha = "➕ Criar a ficha com a foto", com foto = Acrescentar / Trocar a 1ª), sobe em
  `ferramentas-arquivos/fotos-site/<cod>_<ts>.jpg` e põe em `p.fotos` de todas as fichas do código (só letras+números, `p.fotoSite` = página); ficha nova com marca pela loja `PF_FS_MARCAS` e descrição sem
  código/marca (`pfFsDesc`). Testado com página falsa (foto só no ampliar). Seletores do site real NÃO testados (não abre daqui). Próximo combinado: modo em lote (fichas NH/CASE sem foto).
- v115.3007 + extensão **10.8** (print da coluna do PF no WhatsApp com muitos anéis: "não sei se quero isso sendo espremido desse jeito" + "por aqui eu já não posso avisar que foi emitido? … pra não ficar tudo parado, já que é simulação"):
  1) BUG: os ícones de cima da coluna (`#pfwa-rail`) encolhiam pra 23 px quando entravam muitos pedidos — `flex-shrink:0` nos filhos; agora ficam com 40 px e a coluna rola. 2) "✔ Já emiti" do anel 📝 = `pfMpAvancar`
  (acao `mpEmitido` com id `pp_emit_`/`mpav_`): o lembrete vira cartão 🧾 Emitido que ANDA sozinho, e esses cartões ('av') agora aparecem na coluna (`pfMpExt`, até despachar) com barra das etapas e "⏩ Avançar".
- v115.3008 + extensão **10.9** (prints da coluna do PF no WhatsApp: "não gostei desses ícones com fundo colorido" + "tá meio apertado na coluna. tudo" + 📦 Meus pedidos: "vamos colocar opção de ocultar aqui também"):
  📦 ☀️ 📒 ⚙️ da coluna sem fundo colorido (iguais aos outros ícones); coluna 64 px (era 52; `#app` padding-left junto, `#pfwa-crmp` left 74), mais espaço entre ícones e anéis. No 📦 Meus pedidos, botão
  "🙈 Ocultar" em cada cartão de pedido (e no menu do clique) → `pfMpOcultar` → por usuário **`pfMpOcultos_v1`** {ids:{id:ts},ts} (PF_SYNC_KEYS, 60 dias); o `pfMpDados` pula (some também da coluna
  do WhatsApp, que usa o pfMpDados); "↩ N ocultos" no cabeçalho (`pfMpOcVoltar`). O pedido continua em ☰ Todos os pedidos.
- v115.3009 + extensão **11.0** ("já tirei daqui e continua" — ✕ Tirar daqui no cartão do anel do WhatsApp): o tirar ficava só no navegador (`chrome.storage.local.mpOcultos`);
  noutro navegador/perfil o anel voltava. Agora também manda a acao `mpTirar` pro PF → `pfMpOcultos_v1` (por usuário, sincronizado, o mesmo do 🙈 Ocultar do 📦 Meus pedidos) e
  o `pfMpDados` também esconde lembrete 📝 oculto. "↩ N ocultos" no 📦 Meus pedidos traz de volta.
- v115.3010 + extensão **11.1** (print do "📥 lançar no mapa 0012" numa lista que o Lima - Chai Tractor mandou pedindo cotação: "botão direito nesses avisos, opção de abrir as regras…
  ir calibrando o que a extensão entendeu errado"): botão direito em qualquer selo do PF no balão (📄 `.pfwa-selo`, 📥 `.pfwa-rfselo`, ⚡ `.pfwa-rrselo`, 📦/📌/📨 `.pfwa-anselo`) abre o menu `#pfwa-sm`
  (`smAbrir`/`smFazer`) com "⚙️ Abrir as regras no PF" (acao `extCfgAbrir` com a seção → `pfExtCfgAbrir(alvo)` rola e destaca `pfExtCfgSec_<alvo>`; a janela virou "📒 O que a extensão entende"); no 📥 também
  "📄 Não é resposta — é pedido de cotação" (esconde e `cotarTxt` do bloco), "🙈 Não é resposta pro mapa" (só nesta mensagem, sessionStorage `pfwa_rfign`) e "🙅 Esse contato não responde mapa" (acao `rfNao`).
  Regras novas do 📥 no PF = `o.rf` do `pfWhatsExtCfg_v1` (`pfRfCfg`/`pfRfCfgSet`, `pfExtCfg().rf`): liga/desliga, `semPreco` (bloco do cliente desde a sua última mensagem com 2+ códigos e SEM preço "R$"/",00" = pedido),
  frases de pedido `nao` (padrão `PF_RF_NAO_PADRAO`: cliente quer, consegue ver, cotação, orçamento…) e `contatos` que não respondem mapa (✕ tira). Extensão: `rfNaoEh(el)` no `rfVigiar` (lê `r.rf` no `peConfig`).
  **Aviso novo da extensão que pode errar → entrar no menu do botão direito com a seção dele nas regras.**
- v115.3011 + extensão **11.2** ("mudei o nome da empresa… não salvou" — Luiz Carlos Clemaq, 📱 Só no WhatsApp): no `waSalvarNome` o sobrenome que o WhatsApp já tinha era juntado de novo mesmo
  quando as palavras dele já estavam no nome novo ("Luiz Carlos - Clemaq" + sobrenome "Carlos Clemaq" virava "Luiz Carlos Carlos Clemaq - Clemaq"). Agora só junta se alguma palavra do sobrenome
  não estiver no nome novo. Se ainda não renomear, falta o print da mensagem embaixo dos botões (seletores do Editar contato não testados no WhatsApp real).
- v115.3012 + extensão **11.3** BUG ("o nome do cliente não é Paulo… nessa empresa falo com algumas pessoas" — mensagem automática pro José Vitor - Ricambi saiu "Opa Paulo!"): o `autoPrimeiroNome`
  usava o `resp.contato` do PF, que sem contato casado pelo telefone caía no contato de Compras do cadastro. Agora a PESSOA do nome da conversa ("José Vitor - Ricambi") vem primeiro; o cadastro só vale
  pelo contato que casou com o telefone (`R.contatoPessoa` no `pfExtCardCliente`).
- v115.3013 + extensão **11.4** (print do 📋 Copiar pro JBoss do Gabriel - Niagara com 561201P/9967993P ⚠: "quero poder já ajustar o código… eu tiraria o P"): na janela `#pfwa-jb` código e quantidade
  viram campos (`jbLinhaHtml`, `jbIts`); mexeu = o texto do JBoss é refeito na extensão (`jbMontar`, formato que o PF manda em `conv`/`cab` no `pfLpLerSemTela`) e copiado de novo sozinho; o código corrigido
  vai pro Leitor de Peças (acao `jbCorrigir` → `pfLpJbCorrigir` → `lp_exemplos_v1`, cada item leva `orig`) — da próxima vez já vem certo (`lpCorrecoesIdx`). Linha corrigida = amarela com 💾.
- v115.3014 + extensão **11.5** (print do botão direito na foto da cotação da Triex mandada pro Gabriel - Niagara: "quero botão direito, para enviar para o avise-me os que não estiverem como imediato"):
  item "🔔 Avise-me os que não são imediato (PF)" no submenu 🧩 PartsFlow da mensagem com FOTO (`img_avise`, fotoDados) ou PDF (`doc_avise`, motor `midia`) → acao `aviseMeDoc` → `pfExtAviseMeDoc`:
  IA com `PF_JB_PROMPT` (coluna Prazo), código = coluna de código ou começo da descrição "9968077 - PARAFUSO", IMEDIATO/IMEDIATO* ficam fora, "SEM CADASTRO" fica fora → `pfExtAviseMe({itens})`
  (aceita lista pronta, até 40) com o cliente da conversa (ou pelo "10828 - NIAGARA" da cotação). Aviso no WhatsApp: códigos que entraram, quantos já estavam e quantos imediato ficaram fora.
- v115.3015 (janela 💲 Preço do concorrente: "se não tiver o concorrente cadastrado, opção de colocar o CNPJ que busca na internet, pra já ficar cadastrado… o concorrente é um distribuidor" +
  "quando coloco o nome do cliente, não poderia já puxar o cliente? nome, código ou código do JBoss" + "se for com print de cotação do fornecedor pro cliente, deixar registrado que foi através de print"):
  1) embaixo do CONCORRENTE: "✔ cadastrado · tipo · cidade · CNPJ" ou "➕ não está cadastrado — cadastrar pelo CNPJ" (`pfPcConcInfoHtml`/`pfPcConcCadastrar`: CNPJ + tipo `PF_PC_CONC_TIPOS`, Distribuidor
  padrão → `pfExtCnpjDados` (Receita) + `pfGeocodificarCidade` → grava no cadastro de concorrentes do Mapa Comercial `pfMapaConcorrentes` {nome, razao, fantasia, cnpj, cidade, estado, tipo, lat/lng}; CNPJ que
  já existe só usa). Datalist com os cadastrados (`pfPcConcTodosNomes`), `pfPcConcCad(nome)` acha pelo nome. Mapa Comercial pula concorrente sem lat/lng. 2) CLIENTE QUE PASSOU busca no cadastro
  (`pfPcCliBusca` → `pfExtClientesSugerir`: nome, código do PF, Código JBoss) → lista `#pfPcCliSug`, escolher liga o `k` (✔ cód. / JBoss). 3) arquivo lido é IMAGEM = `print:1` (PDF = `pdf:1`) no preço gravado
  → "📷 pelo print da cotação dele" em ⚔️ Ver todos e no title da etiqueta da cotação. **Elemento com onclick embaixo de um campo que redesenha no change: usar onmousedown (o blur redesenha antes do clique).**
- v115.3016 BUGs (prints de 25/11 com a extensão 7.6): 1) "pedi para abrir no PF mas será que está abrindo atrás?" — a cotação aberta com o 📦 Meus pedidos / 🛒 Mesa / 📥 Minha mesa / Gestão / Chamados
  abertos ficava POR TRÁS (telas cheias z 58). `pfTelasCheiasFechar` (as mesmas do clique no dock + menu da Gestão, Equipe, Quadro de vendas) roda 0,9 s depois do `vendasAbrirModal` se a cotação está à vista e não minimizada.
  2) "99738-2800 qtd 44 não achei" no 📄 Cotar do WhatsApp: telefone "(44) 99738-2800" virava peça — `pfExtLerPedido` pula 9NNNN-NNNN e NNNN-NNNN logo depois de um DDD (menos se existir no estoque);
  "30-234336" com o inteiro fora do estoque e o 234336 no estoque = 30 × 234336. O submenu ilegível do botão direito já tinha sido corrigido na extensão 7.7.
- v115.3017 + extensão **11.6** **🚫 Não era pedido com motivo + regra guardada** (Vitor: "veio pra cá sem ser pedido. coloca uma opção de escolher não ser um pedido… entende o motivo… corrigir pra próxima vez… guarda em algum lugar, pra consultar a regra"):
  no lembrete 📦 (menu do 📦 Meus pedidos `pfPeNaoEraAbrir` → janela `pfNeJan`, e no cartão do anel do WhatsApp "🚫 Não era pedido" → `mpNeAbrir`/`mpNeOk` → acao `peNaoEra`) escolhe o MOTIVO (`PF_PE_NAOERA_MOT`) + trecho opcional
  → `pfPeNaoEraGravar`: regra em `pfWhatsExtCfg_v1.naoEra` [{id,frase,n = `pfPeNaoN` (sem acento/pontuação),gatDe,cli,k,motivo,motTxt,obs,trecho,por,porNome,em,del}] (compartilhada, vale pra todos e qualquer contato:
  `pfExtPedidoEmitir` → `pfPeNaoEraBate` não cria lembrete com a mesma frase); o trecho vai pro "🚫 NÃO contam" do Pedido a emitir (`o.pedido.nao`); o lembrete sai. Lista "🧠 Aprendido no Não era pedido" em
  📒 O que a extensão entende → 📦 (`pfPeNaoEraCfgHtml`, ✕ desfaz `pfPeNaoEraTirar`, só gestor). `pfMpExt` manda `gat`/`gatDe` pro cartão. Captura `docs/referencias/whatsapp-avisos-discretos/feito-nao-era-pedido.png`.
- v115.3018 + extensão **11.7** **📄 Ver os itens sem abrir + menu do botão direito organizado** (Vitor: "botão direito aqui na msg que eu nem abri ainda… já meio que cotar igual aquela etiquetinha laranja" + "dá uma conferida em todas opções que tem botão direito… para não ficar janela muito grande"):
  botão direito na CONVERSA da lista (menu do WhatsApp e do Chrome `cv_ver`) → `svaAbrir(nome,row)`: motor op nova **`idPorNome`** (acha a conversa pelo título, sem abrir) + `msgs` 40 → bloco do cliente depois da sua última mensagem (se a última é sua, o bloco de antes) → acao `cotar` com `k` do `sitCache` e `contato:''`;
  sem código no texto e com foto/PDF no bloco = `midia {id}` + `cotarImg` (cotação da Triex = jbAbrir); sem motor = texto da prévia da linha. Mostra a mesma janelinha do selo 📄 (`#pfwa-sp`) ao lado da lista (`spMsg` = objeto `{_sa,_nome,_k,_pessoa,_rr,_img/_pdf}`, `spPos` sem `document.body.contains` nesse caso); Criar cotação/minimizada usam o cliente e a pessoa DESSA conversa; a conversa continua NÃO lida.
  Menus: conversa = "📄 Ver os itens sem abrir" + "🧩 PartsFlow ›" (pendência, pedido, ficha, o que já mandei, 🏷️ trocar grupo/tipo — novo no menu do WhatsApp —, mensagem automática); submenu agrupado por assunto (`wmGrupo`/`WM_GRP_NOME`: Cotação e pedido · Responder · Cliente e lembretes · Concorrente·mapa·máquina · Marcar na conversa · Mensagem automática), NEGATIVO/SEM CADASTRO/ZEROU em botõezinhos numa linha, mais de 9 itens = 2 colunas. Menu do Chrome: 📄 Cotar primeiro. Item novo no menu → entra sozinho no grupo pelo id (acrescentar no `wmGrupo`).
  Simulador ganhou botão direito igual ao WhatsApp (menu da conversa e da mensagem) e o mock do `idPorNome`. Capturas `docs/referencias/whatsapp-menu/feito-ver-sem-abrir.png` / `feito-submenu-grupos.png`.
- v115.3019 + extensão **11.8** BUG (print do 📋 Copiar pro JBoss numa planilha Itens_Destacados_W130B.xlsx do WhatsApp: "pq não leu?" — 1 item vazio): a extensão só baixava foto ou PDF; com planilha mandava
  o texto do balão. Agora o nome do arquivo do balão aceita .pdf/.xlsx/.xlsm/.xls/.csv/.ods (`DOC_RE`, `ehPlanilhaNome`) no Copiar pro JBoss, no 📄 Cotar no PF ("lê a planilha") e no 🤖 do painel; o PF lê a planilha sem IA:
  `pfArqEhPlanilha`, `pfLpLerSemTela` → `lpLerExcelReal` com `window._lpSemTela` (a janela de confirmar colunas não abre, usa as achadas) e `pfExtCotarImg` → `pfPlanilhaLinhasTexto` (colunas CÓD/QUANT → "COD - QTD") → `pfExtCotar`.
  Testado com a planilha dele: 11 peças com as quantidades. Precisa do ⚙️ motor (baixa o arquivo pelo `midia`).
- v115.3020 + extensão **12.0** ("se eu tiro a opção de cotar todas as marcas, não posso colocar a marca que eu quero cotar?" — selo 📄): o "Cotar todas as marcas" veio pra cima
  e, DESMARCADO, abre logo embaixo a caixa "🏷️ Qual marca cotar?" (`soMarcaHtml` com `!TODAS`) com as marcas que apareceram nos códigos (marca de cada item + as sugeridas `o.sug`) em
  etiquetas clicáveis (`data-pfsomchip` → `soMarcaDigitada`) + "ou outra:" pra digitar; trocar a caixinha redesenha o selo e o painel. Vale no selo do balão e na aba Cotação do painel.
- v115.3021 + extensão **12.1** ("nessa tela aqui. do alt+b q digitei na extensão. coloca o ícone do preço dos concorrentes tbm"): o 🔎 Alt+B da extensão mostra o bloco
  "⚔️ Preço do concorrente (N)" (até 3: concorrente curto, marca, data, preço e % contra o nosso 1º preço — vermelho = ele mais barato) — `pfExtAltB` devolve `pc`/`nPc` do `pfPcDoCod`;
  "ver todos ›" = acao `pcVer` → `pfPcVer`; botão 💲 no rodapé = `pcMandar({texto:cod})` (guardar preço do concorrente). Captura `docs/referencias/whatsapp-menu/feito-altb-concorrente.png`.
  Junto ("coloca isso aqui oculto. mas se eu quiser puxar eu vejo" — card do Alt+B do PF): período/Kardex, saldo/consumo/trânsito/pedido/cotações/curva, custo/venda, qtd mínima e vincular ficam
  num `<details class="pfIcNum">` "📊 Estoque, consumo e custo · saldo N · custo R$" fechado; abrir/fechar fica lembrado neste navegador (`pf_ic_num`). Captura `docs/referencias/altb-solto/feito-numeros-fechados.png`.
- v115.3022 **🧩 Componentes da máquina em cartões por série + 🎨 padrão visual único** ("ESSA TELA ESTÁ CONFUSA. Fui ver qual eixo vai aqui na máquina e não entendi nada" → opção B
  `docs/referencias/maquina-componentes/previa-b-altb.png` + "precisamos padronizar o sistema e a extensão" + "gostei das fontes verdes, insinuando coisas positivas"): `maqCompHtml` = um cartão por SÉRIE
  (série da ficha técnica, `compsFicha[].fs`; ficha sem série = "Sem série informada"; série ligada vale em todos os cartões ou só nos marcados `maqCompSeries`), linha por componente (verde = ligado à série
  ou confirmado; ⚠ laranja = só a ficha cita; transmissão/eixos/motor vazios = "—"), aviso vermelho quando o MESMO modelo aparece em posições diferentes (DL-200: 176/324 dianteiro numa ficha e traseiro na outra).
  Clique na linha = menu `maqCompMenu` (pfCardMenuMostrar) com as opções que antes eram 3–5 botões por linha. Confirmar agora é por componente+modelo (`maqCompConfDe`: chave g, ou g|modelo quando o g já
  tem outro confirmado). O desenho antigo ficou em `maqCompHtmlAntigo`. **PADRÃO VISUAL (PF e extensão) = o card do Alt+B da extensão**: `pfUiCss()` → `.pfUiCard` (branco, cantos 14, sombra leve) / `.pfUiHd`
  (faixa escura) / `.pfUiRow` (linha cinza clara; `.ok` verde) / `.pfUiOk` (VERDE = positivo, certo, confirmado) / `.pfUiWarn` (laranja = conferir) / `.pfUiAviso` (vermelho = problema) / `.pfUiFt`; no máximo
  2 botões embaixo, o resto no clique da linha. **Tela/janela nova ou refeita → usar essas classes.** Próximas a passar pro padrão: cotação, Meu dia, Mesa, painel da extensão (uma por vez, com prévia).
- v115.3023 ("pq está com 2 cores aqui?" — lista de Cotações: painel de cima azul-escuro e cabeçalho da tabela azul #1F4E79 da v115.2857 → prévias `docs/referencias/cotacoes-cabecalho-cor/` → "o A"):
  o cabeçalho da tabela usa a mesma cor do painel (`var(--pf-painel-bg,#1c2940)`, `headGrad` no `vendasAtualizarLista`) — um bloco só, no padrão pfUi.
- v115.3024 **🔎 Busca na Órbita** ("vamos colocar uma busca na órbita, qnd digitar o cliente já exibe só ele" → prévia `docs/referencias/busca-orbita-resumo-whats/previa.png` → "ok"; captura `feito-orbita.png`):
  campo "🔎 Buscar cliente…" no cabeçalho da Órbita (`pfOrbBuscaHtml`, logo depois do título): sugestões enquanto digita (`pfOrbBuscaSug`/`pfOrbBuscaLista`: nome, fantasia, cidade por `pfBuscaPalavras`;
  código do PF/Código JBoss com número), ↑ ↓ Enter, Esc. Escolher (`pfOrbBuscaEscolher`) = `window._pfOrbBusca`/`_pfOrbBuscaNome` → `pfOrbPassa` deixa só ele aceso, só ele ganha o nome em cima (`querRot`)
  e o balão abre sozinho (2D, `pfOrbHover` + `_pfOrbTipFixo`). Faixa "Mostrando só: cliente: X ✕"; ✕ / ver todos (`pfOrbBuscaLimpar`, `pfOrbFiltrosLimpar`). As sugestões não redesenham a órbita.
  Resumo do cliente no WhatsApp (A etiqueta + B cartão, opção "só quando preocupa") = esperando, junto da ideia de básico × analítico.
- v115.3025 **🎯 Calibração do PF + 📋 Básico × 📊 Completo na linha do tempo do CRM** (prévias `docs/referencias/calibracao/previa.png` e `previa-tarefas.png` → "por enquanto eu decido para todos" + "manda tarefas pra eu ir fazendo" + "bora… conforme vou testando vou entender"):
  cada evento do `pfCrmTimeline` ganhou `id` e ASSUNTO `a` (`pfImpAssunto` → `PF_IMP_ASSUNTOS` [ícone, nome, importância padrão 3 🔴 / 2 🟡 / 1 ⚪]: pedido a emitir/RMA aberta/título vencido = 🔴; automática, varredura, "vou verificar" respondido, título pago… = ⚪).
  Importância `pfImpNivel`: só esta anotação (item) > este assunto deste cliente (cli) > o assunto (tipos) > padrão. Config COMPARTILHADA **`pfCalib_v1`** {tipos,cli,item,conf,feitas,ts} (3 listas da sync + rótulo); só o Vitor calibra (`pfCalibPode`), vale pra todos.
  Linha do tempo (`pfCrmTlListaHtml`): 📋 Básico = 🔴 IMPORTANTE em cima, 🟡 NORMAL com o mesmo assunto do mês junto ("× 3 este mês"; anotação à mão/contato/retorno nunca juntam), ⚪ escondidos num link → Completo; 📊 Completo = tudo com a cor (`pfCrmEvHtml`).
  Escolha por usuário `pfCotCabPrefs_v1.crmModo` (padrão Básico). Botão direito numa anotação (`pfImpMenu`: importância + "vale pra" só esta / todo o assunto / esse assunto deste cliente, "↺ tirar o que decidi aqui"); a troca de emoji do botão direito ignora `[oncontextmenu]`.
  "🤔 Isso é importante?" em cima da lista pro assunto ainda não decidido (máx. 2 por dia, `pf_calib_perg`). **🎯 Central** `pfCalibAbrir` (janela `pfCalibJan`; 🎯 Calibrar na linha do tempo e ícone 🎯 `calib` na barra de notificações, só o Vitor, `pfCalibPendContar`):
  % calibrado, tarefas do dia T1 "Diga o que é importante" (1 exemplo real de cada assunto sem decisão, `pfCalibT1Lista` dos 60 clientes mais recentes) e T5 "O PF acertou?" (o que ele classificou sozinho na semana; ✖ corrige pra todo o assunto / só o cliente / só esta), feitas, tabela de todos os assuntos (clique muda) e exceções.
  Assunto novo → `PF_IMP_ASSUNTOS` + `pfImpAssunto`. Próximo: Básico/Completo e tarefas "Monte o Básico da tela" / "limite com exemplos" pro painel do WhatsApp, cotação, Meu dia, Alt+B e Gestão.
- v115.3026 + extensão **12.2** BUG (print do 👤 Salvar contato da "Rg Equipamentos": "salvei o contato aqui. mas não ficou certo. não veio o código JBoss, nem nome, nem nada") + ("o negócio do link não
  deveria já ficar aqui? bem na minha cara… na hora que eu for salvar o contato pro cliente, já posso mandar pra ele e ele mesmo já preenche" + "não quero ter que ficar procurando nada"):
  1) o contato salvo (`pfContatosWhats_v1`) não guardava pessoa nem cargo → agora guarda (`pessoa`, `cargo`) e o `pfExtQuem` devolve `salvo` {pessoa,cargo,cod,apelido} (por telefone, senão nome/nomeWa)
  e `cod` = Código JBoss do cadastro do cliente achado; o `svAbrir` reabre com isso. 2) a lista de empresas punha o CÓDIGO DO PF no campo Código JBoss → `pfExtSugItem` manda `codJb` e o `svUsar` usa ele.
  3) conversa com o nome só da empresa ("Rg Equipamentos", 1 pedaço, cliente achado sem contato pelo telefone) não vira mais o nome da pessoa (campo vem vazio). 4) botão laranja
  **"📨 Salvar e mandar o link pro cliente preencher"** logo embaixo de Cliente/Fornecedor/Colega (só no modo Cliente, `svSalvarLink` → `svSalvar(b,false,true)`): salva e põe na caixa a mensagem do link
  📨 Conhecer (`conhLinkPor(k)` aceita a chave). Empresa fora do PF = avisa pra escolher/criar o cliente. `PF_EXT_VER_NOVA`='12.2', zip refeito.
- v115.3027 ("se vira, já faz algo pra salvar os antigos, que já deveriam estar salvos corretamente"): `pfExtContAntigosArrumar` (4 s depois de cada pull, junto do `pfExtContResgatarSombra`)
  completa os contatos do `pfContatosWhats_v1` salvos antes da v115.3026 — só o que está VAZIO: pessoa = 1º pedaço do nome "Fulano - Empresa (123)" (mesma regra do `svNomeBase` da extensão) ou,
  com nome só da empresa, o contato do cadastro do cliente com o mesmo telefone; cargo = o do contato do cadastro (menos "WhatsApp"); Código JBoss = "(123)" do nome ou o do cadastro ligado.
  No banco em 01/12: 502 contatos, 500 sem pessoa. Nome sozinho sem cliente/telefone no cadastro (ex.: "Joana") continua vazio.
- v115.3028 BUG URGENTE ("cliente duplicado. ainda… isso não pode ficar acontecendo" — RS TORK 000109 e 000016 na busca da Órbita): a volta dos clientes do backup (v115.2614) trouxe 2 cadastros
  antigos da MESMA empresa com códigos diferentes (10 pares em 01/12: RS Tork, Loja dos Cardans, Cardan CV, Cardan Paulista, Cardans Rio, Cardans do Vale, TS Cardans Limeira, Cardan Diesel, Juntas Cardans,
  Alan Batista — o antigo 0000xx sem CNPJ). `pfCliJuntarDuplicados` (3 s depois de cada pull, só no navegador do vitoregee, onde os soDono aparecem): junta mesmo nome (pfBuscaAN, 10+) ou mesmo CNPJ,
  sem 2 CNPJs diferentes (filial fica: Mercadão, Alta Paulista); fica o com CNPJ > Código JBoss > mais preenchido, recebe os campos vazios e soma listas (contatos, grupos…), o outro vai pro
  `cad_clientes_deletados` e o código dele pra `codigosAntigos` → `pcMontarDadosReal` (porCod) e `pfCrmDoCliente` (`pfCliAliasDe`) continuam achando cotações/pedidos/CRM antigos; contatos do WhatsApp
  passam pro que ficou. Prevenção: `cadSalvarClienteV2` não deixa criar cliente NOVO com o mesmo nome de outro (CNPJ diferente = filial, deixa). Roda sempre → duplicado novo é juntado sozinho.
- v115.3029 + extensão **12.3** (print do 👤 Salvar contato da Rg Equipamentos: "ainda não salvou no whats conforme eu preenchi" + "esse botão laranja deste tamanho tá horrível, deixa mais discreto"
  + "cadê aquele padrão que combinamos ontem igual o Alt+B"): 1) salvar/renomear o contato no WhatsApp agora vai pelo ⚙️ motor — op nova **`salvarContato`** no motor.js (`WPP.contact.save(id, Nome = 1ª palavra,
  {lastName: resto, syncAddressBook:true})`, conversa aberta; vale pra conversa sem número/@lid) chamada no começo do `waSalvarNome`; sem motor ou erro = o jeito antigo clicando na tela. 2) formulário no
  padrão do card do Alt+B (CSS 12.3 no fim do whatsapp.css): Cliente/Fornecedor/Colega em seletor cinza com o escolhido branco, campos cinza clarinho, seleção em verde, botões presos embaixo (💾 Salvar no PF verde
  + 📱 Só no WhatsApp branco), "📨 Salvar e mandar o link…" virou pílula pequena laranja-clara. Simulador ganhou o mock do `salvarContato`. Captura `docs/referencias/whatsapp-menu/feito-salvar-padrao.png`.
- v115.3030 + extensão **12.4** BUG (print do "🚫 Não era pedido — por quê?" no anel da coluna do WhatsApp: "tá cortando aqui. não consigo ver"): o cartão `#pfwa-mppop` era posto pela altura do cartão ANTES de virar o "Não era pedido" (maior) e passava do fim da tela. `mpPopCaber()` (fim do `mpNeAbrir`) sobe o cartão até caber; CSS `max-height: calc(100vh - 16px)` + rolagem por dentro.
- v115.3031 + extensão **12.5** BUG (cartão do lembrete 📝 "Edilson - Loja Edilson Tratores (3288)": "clickei no abrir conversa e não abre a conversa"): o lembrete não levava o nome da conversa (`wa` vazio sem contato ligado ao cliente) e o `flAbrir` dependia da busca na tela. Agora o cartão manda o `nomeWa` gravado no lembrete e o `flAbrir` sem id acha a conversa pelo motor (`idPorNome`, que também compara sem acento/pontuação); sem achar avisa. Não testado no WhatsApp real.
- v115.3032 + extensão **12.6** ("o nome da empresa não ficar a razão social… melhor o nome fantasia ou uma abreviação, pq dependendo do que tiver aberto o código não aparece"): no 👤 Salvar contato
  a EMPRESA vem curta — `pfEmpCurto(cad,razão)`: fantasia (senão razão) sem LTDA/ME/EIRELI/COMÉRCIO/IMPORTAÇÃO… (`PF_EMP_TIRA`), DE/DA/E só no meio (`PF_EMP_LIGA`), até 3 palavras e ~22 letras, sigla em maiúscula
  (RG EQUIPAMENTOS LTDA = RG Equipamentos, COMERCIO DE CARDAN BRASIL LTDA = Cardan Brasil, MG DA COSTA COMERCIO E IMPORTACAO LTDA - ME = MG da Costa). Vale na lista de empresas (`pfExtSugItem.curto`) e ao abrir (`R.curto`).
- v115.3033 + extensão **12.7** BUG ("como leu só 1 item? veja o arquivo" — pedido do cliente num Word K467.docx, 📋 Copiar pro JBoss deu só K000467 ×1) + ("tem q ler tudo. imagem"):
  a extensão só reconhecia PDF/planilha (`DOC_RE` da linha ~4232) e lia o NOME do arquivo como código. Agora .docx também: o motor baixa e o PF abre o Word (`pfArqEhWord`, `pfDocxTexto` = parágrafos/linhas
  de tabela via JSZip; `pfDocxImagens` = fotos/prints de dentro do Word, até 12, lidos pela IA do Leitor) em `pfLpLerSemTela` e `pfExtCotarImg`. Leitor (`lpLerTextoReal`): traço solto no fim da linha ("02 - K467 -")
  e código com até 4 letras na frente (MU1209V, BL209ZNR) entram pelas regras, sem IA. Testado com o arquivo: 41 de 41.
- v115.3034 (print da janela 💲 Custo dos itens da Solicitação: "vamos colocar um colar print e subir arquivo aqui caso eu queira subir a cotação do fornecedor"): 📋 Colar print / ⬆ Carregar arquivo (imagem, PDF ou planilha) / Ctrl+V no cabeçalho da janela (`pfSolicCustoModal`) → `pfSolicCustoLer`: IA lê preço unitário, IPI e ST em R$ por unidade (% vira R$, total da linha ÷ qtd; planilha vai em CSV pro `_anthropicAsk`) e preenche os campos dos códigos que batem (só letras+números, ou contido; linha verde), aviso "Preenchi N de M". Gerar e-mail continua manual.
- v115.3035 (e-mail da Solicitação de compra — venda casada: "vamos lembrar de colocar transportadora aqui, pq dá noção de tempo pro compras, pra entender a urgência"): a janela 💲 Custo dos itens ganhou a faixa "🚚 COMO O PEDIDO SAI" (`#pfSolicTransp`, datalist RETIRA NO BALCÃO + transportadoras dos pedidos), já preenchida por `pfSolicTranspSug(cliente,numeroPedido)` (pedido de venda do nº > `pfSaidaTranspDoCli`); vai em `window._pfSolicTransp` → e-mail: frase "O pedido sai pela transportadora X (carro <região> sai às HH:MM)" / "O cliente vai retirar no balcão" + campo 🚚 Entrega no quadro (`pfSolicTranspInfo`, horário do 🚚 Horários do carro); gravado em `solicitacao.transportadora`.
- v115.3036 + extensão **12.8** (WhatsApp da Automotiva Agrícola "CAR-126628-A carraro 02 peças / 061274 R1 carraro 04 p" virou NEGATIVO + "bom colocar no pedido quem cotou e quem confirmou" + "peso e medidas… o estoque preenche lá no pedido e depois aparece pra mandar pra ela" + "emitir simulado… só pra termos dados" + "onde ele viu 'mando sim'? cotação é cotação"):
  1) leitura: `pfCodPrefixo` aceita letra de revisão no fim (CAR-126628-A = Carraro 126628); `pfExtLerPedido`/Leitor juntam "061274 R1" = 061274R1 (lista Carraro → 125455) e tiram "/438" e "-A" do fim; letra de revisão "-A" sai quando o código sem ela existe (estoque/lista Carraro).
  2) pedido ganhou `cotadoPor` (comprador da cotação) / `confirmadoPor` (requisitante do pedido de compra — `PF_PED_JSON_PROMPT` lê `requisitante`; pelo WhatsApp = pessoa da conversa): campos no Confirmar Pedido, edição do pedido, Meus pedidos, detalhe da Separação.
  3) **📦 Peso e medidas**: `pfPvVolAbrir(id)` (janela pfUi `pfPvVolJan`, volumes c×l×a cm + kg) — botão 📦 na linha da Separação (separado em diante, laranja quando vai por transportadora) e bloco no Conferir → `p.volumes`/`volumesPor`/`volumesEm` → aviso 📦 `vol` na barra (log `pfVolEventos`, `pfVolEvMeu` = vendedor do pedido) → `pfPvVolMandar` (WhatsApp do contato que confirmou/cotou, texto `pfPvVolTexto`, nota no CRM) e `pfPvFreteAbrir` (atalho de texto da Cotação de Frete preenchido: cliente, volumes, valor da NF). Chip no Meus pedidos (`pfPvVolMpHtml`) e na edição do pedido (`pfPvVolResumoHtml`).
  4) **🧪 Emitir simulado** (`pfMpEmitirSimulado(id)`, botão no cartão do lembrete da extensão — acao `mpEmitirSim` — e no menu do 📦 Meus pedidos): cria o pedido pela cotação mais nova do cliente em 30 dias (itens citados no lembrete, senão os com preço), `simulado:true` — conta em relatórios/Gestão/Meus pedidos (selo 🧪), NÃO aparece na Separação, não abate saldo nem gera solicitação. Sem cotação = vira ✔ Já emiti.
  5) BUG extensão: frase SUA de pedido ("mando sim") só vale se for de HOJE e se o cliente, logo antes, não pediu preço/cotação (`_cliAntesOrc` no `pedidoVigiar`).
- v115.3037 BUG ("pq mostra mais de 1 cliente se só coloquei 1?" — 🔎 Busca da Órbita no 3D): no 3D os nomes dos maiores clientes (`x.rotulo`) continuavam aparecendo; agora, com cliente buscado, o `pfOrb3DMontar` só põe o nome dele (os planetas dos outros já ficavam apagados).
- v115.3038 ("no link que o cliente preenche, se ele for distribuidor de mais de uma marca, ele consegue preencher?"): já dava pra tocar em várias marcas por linha; agora o "+ outras" de cada linha e o campo novo da
  CONCESSIONÁRIA ("+ outras (separe por vírgula)", `d.concOutra`) aceitam várias marcas separadas por vírgula / "/" / "e" — o `pfConhEnviarForm` separa (`_spl`) e grava cada uma.
- v115.3039 + extensão **12.9** (print do selo 📄 com cabeçalho e botões laranja: "isso está no padrão? Revisa toda extensão"): bloco CSS "12.7 padrão" no fim do `whatsapp.css` põe as janelinhas no padrão do Alt+B
  (`#pfwa-sp/rr2/qk/ask/of/anpop/ccp/mppop/sm/rr/crmp/mc/ab/mp`: branco, cantos 14, borda cinza, sombra leve; faixa de cima escura #1c2940 no 📄, ⚡ e 🏷️; verde = ação principal, branco com borda = secundário;
  cartões 🚜 máquina citada / 💡 oferta brancos com faixa de cor só na esquerda). Selo 📄 (`spPinta`): linhas cinza clarinho, "Criar cotação" (verde) + "Criar minimizada" presos embaixo (`.sp-ft`), JBoss/Mapa/painel numa linha discreta;
  BUG junto: o cabeçalho contava os códigos do SELO ("2 códigos" com 1 lido) — agora = itens que o PF leu. ⚡ "Pôr na caixa" sem quebrar linha. Capturas antes/depois em `docs/referencias/extensao-padrao/`.
  Ainda pra revisar no padrão: painel lateral (abas), ⚙️ Configurações, 🔎 Alt+B (`#pfwa-ab`), 🗂️ Mandar pro mapa (`#pfwa-mp`), 📋 Copiar pro JBoss (`#pfwa-jb`, estilo inline).
- v115.3040 BUG ("pq não achou o item que acabei de cadastrar" — Alt+B da extensão com 04425: achou no Cardan o terminal 04-425 cujo código principal é REI S-117 e depois buscou
  S-117 no estoque → mostrou PARAFUSO CUMMINS de mesmo número): o código achado por outro (`pfAltbAchados`, 1 resultado) só usa as fichas do estoque da MARCA dele (`pfAltbFichasDaMarca`, no
  `pfExtAltB` e no `pfExtMontaComReal`); nenhuma = sem ficha e vale a descrição do Componentes Cardan. O Alt+B do PF já passava a marca.
- v115.3041 + extensão **13.0** ("quero poder arrastar essa janela" + "se tiver foto o item, quero poder ampliá-la para mandar para o cliente" + "como ele descobriu que monta com a S-118?"):
  1) 🔎 Alt+B da extensão (`#pfwa-ab`) se arrasta pela faixa escura (pointerdown em captura no `.ab-cab`). 2) fotos da peça (`pfExtAltBFotos`: ficha do cadastro > Componentes Cardan pelo `ccFotosGrupoCC` > Data Sheet, até 4)
  em miniatura; clique = `#pfwa-fv` (`fvAbrir`/`fvAcao`: ‹ ›, Esc, 💬 Pôr na conversa = cola a imagem na caixa e o WhatsApp abre a prévia, 📋 Copiar a foto = PNG na área de transferência).
  3) Monta com do Alt+B (PF e extensão, `pfItemCardMcLista`) compara o código IGUAL (`ccMontaComBuscar(t,{exato:true})` — antes era "contém") e cada peça diz o porquê (`r.porque`: "o cadastro X cita Y no Monta com dele" /
  "está no Monta com do cadastro X", no title). A busca "Buscar por monta com" da tela continua por "contém".
- v115.3042 + extensão **13.1** **🔎 Ler a plaqueta e ver as peças** (cliente mandou a foto da plaqueta Carraro Drivetech: "botão direito… o PF identifica o PN do eixo, puxa a lista e já dá uma
  analisada… qualquer coisa abre uma janela pra eu enviar o catálogo" → prévia `docs/referencias/whatsapp-plaqueta/previa.png` → "tudo aberto · peças prováveis pode ser · já faz tudo (Carraro, DANA, ZF)" +
  "a IA pode ler a plaqueta errada, pode ser que eu precise corrigir"): botão direito na FOTO (submenu 🧩 PartsFlow › e menu do Chrome `img_plaqp`) → janela `#pfwa-pq` (arrastável, Esc, padrão pfUi):
  foto + campos EDITÁVEIS (fabricante, modelo, referência/PN, nº do cliente, série) com "🔎 Procurar com esses números" (acao `plaqBuscar` → `pfExtPlaqBuscar`) e "🤖 Ler de novo". PF: `pfPlaqLer` (IA com `PF_PLAQ_PROMPT`,
  marca `pfPlaqMarcaN` CARRARO/DANA(Spicer/Clark)/ZF) → `pfPlaqBuscar(L,k)`: 1) catálogo do 📖 pela referência/nº do cliente/série (`pfPlaqChaves`/`pfPlaqBate`: só letras+números, sem zero na frente, igual ou contido com 6+) →
  grupos do catálogo; 2) série em Aplicações (por catGrupo/equip); 3) 🧬 Variações do modelo (`pfVarCalc`, % de chance por peça); sempre "🛡 Vedação (de todos os grupos)" primeiro e tudo aberto; peça = `pfPlaqItem` (saldo, marca, preço do cliente `pfExtPreco`).
  Marcadas → "➕ Pôr na cotação" (cotHoje); "💬 Mandar o desenho" = visualizador de foto (`fvAbrir`) com os desenhos dos grupos. Sem catálogo (só o Vitor `pfCatPodeSubir`): arrastar/⬆ o PDF → acao `plaqCatSubir` →
  `pfPlaqCatSubir` (formato Carraro de texto grava sozinho como o 📚 lote; ZF/Dana/escaneado abre a leitura normal no PF pra conferir e salvar) e procura de novo. Simulador com o mock `plaqLer`/`plaqBuscar`.
- v115.3043 + extensão **13.2**: 1) BUG Leitor ("leu errado aqui" — lista do WhatsApp "006514780U1 → Ref. Carraro 45165" virou o código do cliente): no `lpLerTextoReal` linha "código → (Ref.) (MARCA) número" (também ->, =>, "= Ref.", " Ref. ") vale o número da DIREITA (o nosso),
  o da esquerda vai em `codCli`; quantidade no começo ("02 - …") ou no fim ("x 3") vale. 2) ("coloca a regra de leitura aqui na extensão também, caso eu queira ver ou incluir alguma"): no 📋 Copiar pro JBoss da extensão,
  "⚙️ ver / incluir regra" (`jbRegras`) lista as regras do Leitor de Peças (`lp_regras_v1`), inclui (texto) e apaga (com a lápide `lp_regras_v1_deletados`) — acao `lpRegras` → `pfExtLpRegras` {modo listar|add|del}.
- v115.3044 + extensão **13.3** ("coloca um botão aqui no direito, no ícone que leu, pra eu excluir a cotação… vai me ajudar nos testes"): botão direito no selo verde **✓ cot.** do balão → "🗑 Excluir a cotação criada" (`smFazer('cotDel')`)
  → acao `cotExcluirWa` → `pfExtCotExcluirWa` (1ª chamada pergunta com nº/cliente/itens, 2ª com `ok` exclui): `pfExtCotAchaWa` = cotação com os códigos da mensagem (`pfExtLerPedido`, código ou código do cliente), do mesmo cliente,
  criada depois do clique do selo (`spFeitos[h]` − 2 min) ou mexida depois; cotação que já existia (só foi atualizada) ou com item em pedido NÃO é excluída. Fecha a aba aberta e usa `pfCotExcluir` (marca que não volta na sync); o selo volta a 📄.
- v115.3045 + extensão **13.4**: 1) BUG ("pq não entendeu como item pra cotar?" — "Cota por favor" + "2 - 1760705503"): 10 dígitos tinha cara de telefone e o `pfExtLerPedido` jogava fora; agora número com a QUANTIDADE na linha
  ("2 - N", "N - 2", "N x2" — `pfExtLinhaQtdCod`) é peça mesmo fora do estoque; na extensão o `soCodigo` tira a quantidade ("2 - …", "… - 2", "x2", com espaço antes do traço — 41-230 e 2-70-59 não mudam) e o selo 📄 aparece.
  2) **📅 Pedidos por dia** ("o tanto de coisa que peço no dia, quero ter isso como parâmetro, registrado"): `scripts/pf-numeros.py` grava `porDia` (versões novas publicadas por dia) → box no 📈 O tamanho do PF (`pfTamPedDiaBox`: últimos 30 dias,
  média, recorde, hoje, média por dia da semana) + registro de cada pedido em `docs/pedidos/AAAA-MM.md` (regra no "Fluxo de trabalho combinado").
- v115.3046 + extensão **13.5** **🔎 Pesquisar o cliente na internet** (Vitor: "o PF não consegue pesquisar o cliente? perfil, marcas que trabalha, que distribui" + "na extensão também… aprovar ou não na entidade… mesmo que eu não salve, quero que fique salvo"):
  `pfPqPesquisar` (Claude com web_search, `pfPqIA`) → registro SEMPRE gravado em **`pfPesqCli_v1`** (3 listas da sync) {k,nome,cnpj,resumo,fontes,itens[{campo `PF_PQ_CAMPOS`,valor,fonte,certeza,dec}]}; ✔/✖ por item (`pfPqDecidir`: tipo, linhas, marcas, distribui, concessionária, oficina, site, insta, tel, cidade → cadastro; resumo → nota no CRM).
  Onde: ficha do CRM (`pfPqFichaHtml` → `pfPqAbrir`) e 👤 Salvar contato da extensão (`svPqCarregar`/`svPqRender`, acoes `pesqCli`/`pesqDec`). Junto: rótulos do Salvar contato mais escuros; linha **DISTRIBUIDOR DE** (`SV_DISTRIB`, `svDistrib` → `cad.distribMarcas` via `pfExtDistribAplicar`)
  pra revenda/concessionária; "➕ marca" virou campo com as marcas do PF (`svMarcaCampoHtml` + acao `marcasLista` → `pfExtMarcasLista`). BUG: "Abrir conversa" do anel abria outra pessoa da mesma empresa — `pfMpExt` usa o `nomeWa` do lembrete antes do contato ligado ao cliente.
- v115.3047 BUG ("mandei uma cotação pro PF pela extensão… abriu a cotação e fechou"): logo depois de o PF carregar/recarregar, a reabertura das cotações guardadas (`pfCotAbertas_v1`, v115.2923, ~4 s depois do login)
  abria a antiga, MINIMIZAVA tudo e ia pra tela inicial — a cotação que a extensão tinha acabado de abrir sumia. Agora, com uma cotação já na tela, as guardadas só voltam como abas minimizadas.
- v115.3048 BUG (cotação #151 da Cardans do Vale: "pq não deixa criar? marca diferente?… se a marca fosse diferente a gente não tinha q tirar do pedido, pra pelo menos simular certo"): o Gerar pedido parava na
  🔓 Liberação de preço por 2 itens abaixo do mínimo — o 5-153X e o 3011066, os dois "⚠ pediu TX" (marca que não temos). Agora item com `marcaPedidaFalta` NÃO vem marcado pro PV (pfExtAtualizarCot e
  ☑ marcar todos `vendasToggleAllPV`/`vendasTodosPV`). E o cliente pediu 301106 e entrou 3011066 (CONEXÃO DE ÁGUA): no `vendasBuscarItem`, código só de números só aceita variante com LETRA no sufixo
  (301106A1) ou separada por traço/ponto/espaço (230857-90) — `_varOk`.
- v115.3049 BUG ("MARCANDO 2 VEZES?" — 📎 O que já mandei pra ele com o portfólio 2x no mesmo dia): o botão 📎 Mandar do PF (`pfExtMaterialEnviado`) e a leitura do arquivo na conversa (`pfOfConversa`) gravavam cada um uma oferta. `pfOfSalvar` agora não grava material igual (mesma `key`) pro mesmo cliente no mesmo dia; a lista do matMandados junta os já gravados (nome + dia).
- v115.3050 + extensão **13.6** (print do 📄 Cotar com VOE15071270… todos "não achei": "desconsiderar VOE do início… coloque aqui para eu incluir regra"): `PF_COD_PREFIXOS` ganhou
  {p:'VOE',marca:'VOLVO'} (VOE15071270 = Volvo 15071270, código do cliente fica o com VOE). Regra do Leitor escrita "desconsiderar/ignorar/tirar/remover XXX do início/começo" vira prefixo
  cortado na hora (`pfLpRegrasPrefixos`, cache 3 s, lido pelo `lpRegrasLoad`) dentro do `pfCodPrefixo` → vale no WhatsApp, na cotação e no Leitor, sem IA. Extensão: aba Cotação do painel
  ganhou "⚙️ Leu errado? Ver / incluir regra de leitura" (`cotRgHtml`/`cotRgFazer`, acoes `rgVer/rgAdd/rgDel` → acao `lpRegras`); incluir = lê a conversa de novo.
- v115.3051 + extensão **13.7** **📋 Resumo do cliente no WhatsApp** (prévia `docs/referencias/busca-orbita-resumo-whats/previa.png` → "as duas"; capturas `feito-resumo-etiqueta.png`/`feito-resumo-aba.png`):
  PF `pfExtResumoCli(c,N)` (vai no `pfExtCardCliente` como `R.resumo`): último contato (`pfContatoRecente`), última compra e ritmo (`pfPerfilDe`: dias/gap), situação (sumido = alerta do Perfil, inativo > PF_INATIVO_DIAS,
  atrasado > 1,5× o ritmo), resto do 🧠 Perfil, título vencido e cotações 90 dias; `nivel` 0/1/2 e `etq` (até 2). Extensão: **A** etiqueta `#pfwa-rsb` no bloco de selos do cabeçalho (`pfwaCabLayout`, depois do 👤+) só quando
  preocupa (`CFG.resumoSempre` mostra o ✔ em dia); clique = cartão `#pfwa-rsp` (`rsAbrir`, "🙈 esconder" só nesta conversa `rsOculto`); **B** o mesmo cartão (`rsCardHtml`) no topo da aba Cliente. ⚙️ `resumo`/`resumoSempre` no CFG_LISTA; linha no AJUDA e no PF_FUNCOES.
- v115.3052 + extensão **13.8** ("como vc está pesquisando se é distribuidor de alguma linha ou marca?" → "1 e 2"): o 🔎 Pesquisar o cliente na internet (`pfPqIA`) agora procura o "Distribuidor de" pelo lado das FÁBRICAS
  (pesquisas "<nome> distribuidor autorizado" + páginas onde comprar/rede de distribuidores das marcas de peças e de máquinas; vender a marca ≠ autorizado), até 10 pesquisas (era 6), e a IA devolve `distribProcurou`.
  Sem distribuidor achado = `rec.distribNada` ("não achei em nenhuma fonte — procurei: …"), linha cinza sem botão no PF (`pfPqRecHtml`) e no 👤 Salvar contato da extensão (`svPqRender`).
- v115.3054 + extensão **13.9** BUG (print do 👤 Salvar contato da Niagara: "mas o que tá gravado não preencheu aqui nesse card?"): o TIPO aprovado na 🔎 pesquisa vinha da IA como texto longo ("revenda (distribuidora…)")
  e o `pfExtTipoAplicar` não casava — não ia pro cadastro. `pfPqTipoChave` tira a chave (revenda/conc/servico/consumo/rental pela 1ª palavra ou pelo texto); `pfPqTipoReparar` (no `pfExtPesqCli`) grava os já aprovados
  em cadastro sem tipo. O pesqDec devolve `info` (`pfExtSvInfo` do cadastro) e o card do Salvar contato marca na hora tipo/grupos/marcas/distribuidor gravados (`svAplicarCad`).
- v115.3055 **⚠ Furo de estoque no pedido** (Vitor: "esse pedido aqui. hd deu furo no estoque. vamos simular isso. em um dos itens" → opção A + "temos que ter essas coisas no dia a dia, pra já irmos pensando na solução"):
  menu do cartão do 📦 Meus pedidos → "⚠ Deu furo num item" (`pfFuroAbrir`/`pfFuroRender`, janela `pfFuroJan`: item, quantas achou, motivo `PF_FURO_MOT`) → `p.furos` [{id,i,cod,desc,marca,qtdPed,achou,falta,mot,em,por,st aberto|esperar|comprando|ok,hist,sol,okEm}] + logHistorico 'furo'.
  Furo parado (`pfFuroAbertos`) = cartão vermelho com chip `pfFuroChip`, a simulação NÃO anda (volta pra separação; resolvido = recomeça do `okEm`) e a bolinha vermelha de furo da barra (reservada desde a v115.1001) conta `pfFuroContar` → abre o Meus pedidos.
  Resolver `pfFuroResolverAbrir`: 🛒 Comprar fora (`pfFuroComprar`: solicitação venda casada urgente `furo:true` → Mesa; fica 'comprando' até ✔ Chegou), 🔄 Trocar a marca (`pfFuroTrocarAbrir`: outras marcas do código com saldo), ✂️ Tirar do pedido (qtd = achou ou tira o item),
  ⏳ Esperar chegar, 💬 Avisar o cliente (`pfFuroAvisar`, texto conforme a decisão). Ainda NÃO: ajuste de saldo do estoque e números na Gestão (opção B).
- v115.3056 BUG ("pq só está esse cliente no meu nome?" — Órbita filtrada em vitoregee com 1 cliente): os 3.948 pedidos do 📥 Importar vendas do ERP têm só `vendedorNome` "VITOR LIMA" (sem e-mail) e o vendedor do cliente vinha só do cadastro. `pcMontarDadosReal`: cliente sem vendedor no cadastro fica com o do pedido mais novo (`vendedorEmail` ou nome → e-mail por `pfVendEmailDoNome`: usuários do PF `pfTrUsuarios`/`pfVendUsuarios`, carregados 1x, depois FUNC_KEY) e, sem pedido, com o `atendenteEmail` da cotação mais nova (`x.vendAuto`). `pfVendMesmo(a,b)`: 2 contas com o MESMO nome de usuário (vitoregee "Vitor Lima" e vitor.lima@triex "VITOR LIMA") = mesmo vendedor nos filtros do `pcVisiveis` (Órbita, Painel de Clientes).
- v115.3057 + extensão **14.0** **painel da extensão no padrão do Alt+B** ("a barra aqui acha que já está no nosso padrão? podemos melhorar. ela toda. inclusive qnd abrimos a cotação nela" → prévias `docs/referencias/extensao-painel/` A/B/C → "deixa assim" = A; captura `feito.png`): o cliente saiu do corpo e virou faixa escura fixa embaixo do cabeçalho (`.pfwa-clih`, `cliHeadHtml`: nome, pessoa·cargo, etiquetas = etqs + `resumo.etq` + "⚠ N avisos" fora da aba Cliente + margem; `cabCliente` agora devolve vazio); abas em seletor cinza com a escolhida branca; corpo cinza com cada `.pfwa-bloco` virando card branco (cantos 14, título com linha embaixo, links do título `.pfwa-btl`); botões dentro dos cards brancos com borda (verde continua verde); rodapé preso com no máximo 2 botões (`.pfwa-ft`, `ftPinta`): Cotação vazia = 🧠 IA + 📄 Cotar no PF, lida = Abrir no PF ▾ (menu `.pfwa-ftm`: abrir a cotação, criar minimizada, PDF, mandar pro mapa; `ftMenuAb`) + 💬 Pôr na conversa, Cliente/Histórico/Peças = Ficha no PF + 📝 Anotar (`anotar` rola até a nota). Cotação lida = uma linha por peça (`.pfwa-itr`: código + qtd + preço numa linha só, descrição·marca + saldo em etiqueta verde/laranja/vermelha embaixo), Total + chave "Cotar todas as marcas" (checkbox virou interruptor) no mesmo card, resposta fechada em "ver / editar ▾" (`respAb`, `respTog`; o textarea continua no DOM pro Pôr na conversa). Avisos: o botão do Assistente virou link "regras do Assistente ›" no título; a faixa curta de avisos saiu da Cotação (fica a etiqueta vermelha de cima). Todo CSS novo escopado em `.pfwa-pad` (o corpo nas abas; Ajuda/Configurações ficam como eram).
- v115.3058 **🪐 Planetas e sol do kit do Vitor** ("Substitua os planetas e o sol por esses. Use apenas esses daqui para frente. Tem variações de cores e anéis. Como os da órbita"; capturas `docs/referencias/orbita-planetas/feito-kit-*.png`):
  no visual Espaço TODO planeta é imagem de `icons/orbita-planetas/<nome>.png` (256 px, esfera com raio = lado/3,8 no meio, `PF_ORB_PL_F`=1,9; os 5 antigos saíram). `PF_ORB_PL_SET` cor da linha → [normal, com anel]:
  amarela amarelo/amarelo_anel · agrícola verde/verde_anel · energia preto · rodoviário vermelho/vermelho_anel · marítimo roxo · portuário azul/azul_anel · retífica laranja/laranja_anel; cor fora da tabela = a mais parecida,
  cinza = rochoso (`pfOrbPlCorSet`). `x.top` = versão com anel (sem versão = anel desenhado `pfOrbSaturno2D`/anel 3D); 2 linhas = planeta da 1ª + luazinha da 2ª, amarela+agrícola = verde_amarelo (`pfOrbPlEsc`/`pfOrbPlDesenhar`).
  3D: textura com a esfera em 2/3 do raio e sprite 1,5x (`_img`). Sol = `sol.png` (`pfOrbSol2D`, vale no 3D). Sobraram no kit e NÃO entraram: verde_cratera, vermelho_cratera. Cor nova de linha → linha no PF_ORB_PL_SET.
- v115.3059 ("Quero com máxima qualidade… vamos esquecer a transparência. E vamos considerar mais o tamanho dos planetas"; capturas `docs/referencias/orbita-planetas/feito-hd-*.png`): imagens do kit refeitas em 512 px (sol 640),
  2D com `imageSmoothingQuality='high'`, 3D com textura 512 + mipmap/anisotropia; `pfOrbImpOpac` = 1 sempre (ninguém fica transparente por comprar pouco nem pelo 🌫️ do botão direito; o filtro continua apagando quem está fora);
  sem o brilho colorido em volta dos planetas do kit; `pfOrbTamValor` = 5 + (valor/maior)^0,6 × 31 (era 4 + ^0,7 × 17) — cliente grande bem maior que o pequeno.
- v115.3060 BUG (iPad, 3D com Linha Amarela filtrada: "pq esses clientes aparecem nome? eles nem são linha amarela"): os nomes (`x.rotulo`, maiores clientes/alerta) eram escolhidos entre TODOS os clientes, sem olhar o filtro.
  Agora no 2D (`pfOrbIniciar` + `querRot`) e no 3D (`pfOrb3DMontar` + divs dos nomes) só ganha nome quem passa no `pfOrbPassa(x, _pfOrbFiltro)` — os 10/14 maiores DENTRO do filtro. Captura `docs/referencias/orbita-planetas/feito-nome-filtro.png`.
- v115.3061 ("pq uns aparecem nome e outros não?" → opções 2 e 3): pílula "🏷️ nomes de todos" no grupo OUTROS do cabeçalho da Órbita (`pfOrbNomesSet`, por usuário em `pfOrbPrefs_v1.nomes`) e,
  mesmo desligada, filtro que deixa até `PF_ORB_NOMES_ATE`=30 clientes = nome de todos (`pfOrbNomesAplicar`, no 2D e no 3D depois da escolha normal); nesses casos o 2D não esconde nome encavalado (`window._pfOrbNomesTudo`).
  Captura `docs/referencias/orbita-planetas/feito-nomes-todos.png`.
- v115.3062 + extensão **14.1** BUG (print do 👤 Salvar contato do "Fabio - Equip - 8333": "não entende que o número que estava antes é o código do JBoss… quando digito o código do jboss, ele já não localiza e preenche o restante"):
  `svPartes` ignora pedaço só de número (2–8 dígitos) — era lido como EMPRESA; `svCodBase` também pega "… - 8333" no fim (além do "(8333)"). Ao abrir sem cliente ligado, o código do nome já procura (`svBuscar(cod)`);
  código digitado/achado que é o Código JBoss de UM cliente só (`porCod` + `codJb` igual) liga direto (`svUsar(0)`: empresa curta, tipo, grupos). A Equip (000104) tem o Código JBoss 8333 no banco.
- v115.3063 (link 📨 Conhecer você, print da FOMAGRO: "a função digitada está saindo maiúscula… inclua Supv. de Manutenção, Assistente, Secretário(a)… se o cliente informar outra, me perguntar se já deixa salvo como opção"):
  o "Outra…" da função tem `data-pf-minusc` (a maiusculização global não mexe). `PF_CONH_FUNCOES` +3. Função digitada fora da lista → `pfConhFuncAnotar` (no `pfConhReceber`) → pendência em
  **`pfConhFuncoes_v1`** {extras,nao,pend,ts} (3 listas da sync + rótulo) → janela pro vitoregee `pfConhFuncPerguntar` (20 s depois de abrir e a cada 90 s): ✔ Salvar como opção (→ extras) / Não salvar / Depois (1 h).
  Os salvos vão no prefill `fx` dos links NOVOS (a página pública não lê a sync). Captura `docs/referencias/cliente-preenche/feito-funcoes.png`.
- v115.3064 + extensão **14.2** (print das ⚙️ Configurações › Status automático: "aqui está tudo com a cara nova já?" — não estava): página de Configurações no padrão do card do Alt+B —
  `config.css` (cartões `.au-sec` cantos 14 + sombra leve + título com faixa cinza clarinha e linha embaixo, campos cinza clarinho, hora estreita, item do menu escolhido = verde clarinho) e `whatsapp.css`
  (vale no ⚙️ do painel também): `.pfwa-cfgb` branco com borda (`.verde` = ação principal verde #1e8a4c), chips escolhidos (`.au-modos/.au-est span.on`) verde clarinho (eram azul/laranja), interruptor ligado verde, `.au-bt` branco.
  Simulador ganhou mock do `dispInfo`. Captura `docs/referencias/extensao-padrao/feito-config.png`.
- v115.3065 ("um campo para eu digitar a quantidade de clientes que aparece o nome, além de exibir todos ou não"): ao lado do "🏷️ nomes de todos" da Órbita, campo "nomes de [N] clientes"
  (`pfOrbNomesN`/`pfOrbNomesNSet`, por usuário em `pfOrbPrefs_v1.nomesN`, vazio = padrão dos maiores): no `pfOrbNomesAplicar` os N que mais compraram em 12 meses DENTRO do filtro ganham nome
  (sem esconder nome encavalado no 2D); "nomes de todos" ligado manda (campo fica desligado). Vale no 2D e 3D. Captura `docs/referencias/orbita-planetas/feito-nomes-quantos.png`.
- v115.3066 ("MARCAR PONTO 12:00 / 13:00… deixar exibindo só um e uma opção pra exibir os outros"): no painel da tela inicial, lembretes com o MESMO texto e a mesma repetição
  viram 1 linha = o próximo horário de hoje (`pfLembAgrupar`) + "+N horários ▾" → `pfLembAgrTog` abre os outros embaixo ("mesmo lembrete", só nesta tela). Cada um continua tocando no horário dele e o ✕ apaga só aquele.
  Capturas `docs/referencias/lembretes-agrupar/`.
- v115.3067 **🪐 Órbita em ABAS** (prévia `docs/referencias/orbita-blocos/` opção D → "acho que é isso ai. monta la"; capturas `feito-tempo.png`/`feito-vis.png`): o cabeçalho da Órbita
  virou linha de cima (título, ⓘ quem aparece, busca, ✕ Fechar quando ampliada, ❓ Como ler a órbita) + abas `PF_ORB_ABAS` (⏱️ Período sem compra · 💬 WhatsApp · 🎯 Destaques · 🎨 Linha ·
  🏷️ Nomes · 👁 Visualização · 🔍 Mais filtros · 📊 Resumo) em `pfOrbAbasHtml(lista,cont,nWa,pg,_orbOc,leg)`; aba aberta = `pfOrbAba()`/`pfOrbAbaSet` (localStorage `pf_orb_aba`; clicar na aberta fecha),
  bolinha verde com o nº de filtros ligados naquela aba. Cada opção = cartão `pfOrbTile(on,título,qtd,explicação,onclick,cor)` em grade `pfOrbTiles` (verde + ✔ = ligado); Linha com a descrição
  `PF_ORB_LINHA_DESC`; Visualização junta modo 2D/3D, visual (N/A/B/C), cor linha/situação, rastro 30/90/sem, tela cheia, enfeites, 👁 esconder (só o Vitor); Mais filtros = selects com nome
  (vendedor, tipo, grupo, revenda/conc., destacar) + ↺ Zerar + ⚙️ regras; Resumo = cartões dos números + "Abrir o resumo completo" (`pfOrbResumoPainelHtml`). Saíram do cabeçalho: as pílulas,
  o 🔍 Filtros (popover), a faixa do resumo e a legenda de linhas embaixo (`pfOrbLinhaLegHtml`/`pfOrbResumoFaixaHtml` sem uso aqui). Opção nova da Órbita → cartão na aba certa.
- v115.3068 + extensão **14.3** BUG (print do botão direito numa FOTO → 📋 Copiar pro JBoss: "Mensagem sem texto" — "Só lê texto?"): a foto do balão não era achada (`fotoMelhor` só olhava `<img src=blob:>`)
  e a extensão mandava o texto vazio pro PF. Agora `fotoMelhor` também pega foto desenhada como fundo (`background-image: url(blob:…)`) e, com a mensagem SEM texto (`txtUtil`), o 📋 Copiar pro JBoss e o
  📝 Mandar pro Leitor baixam a mídia pelo ⚙️ motor (`midiaDaMsg`: pelo id da mensagem; sem id, a última foto/PDF da conversa — motor `midia` com `ultima:true`) e leem a foto/PDF. Sem motor = aviso claro.
- v115.3069 ("mandei para o leitor… só abriu o PF na principal" — print com o PF ainda na v115.3061): a mensagem chegou ao PF sem texto e sem foto (PF e extensão antigos) e o `pfExtLeitor` só devolvia
- v115.3070 + extensão **15.0** BUG (print do Paulo Scarin: "pq não reconheceu como cotação?" — "BOM DIA / 01 CORNETA - 148937A1" sem selo 📄): 1 código só precisava de cota/preço/tem ou nome de peça da `PECA_RE`. `linhaQtdCod(t)` = linha com um código e uma QUANTIDADE solta (1–3 dígitos: "01 CORNETA - X", "X 02", "X - 3 pçs"; hora/data fora) conta como pedido no `spContaCods` (selo) e no `pareceCotacao` (bolinha); `PECA_RE` ganhou corneta, mangueira, bucha, pino, parafuso, porca, arruela, válvula, sensor, correia, tampa. Vitor: "em breve vou querer que cota sozinho" — calibrando antes.
- v115.3071 (Vitor: "quero que vc estude na minha rotina as coisas que vc poderia responder sozinho… item solto que provavelmente é cotação… montar e me perguntar se poderia cotar… talvez numa tela no iPad caso eu esteja ocupado… anota pra pensarmos depois"): ideia **🤖 Piloto automático do vendedor** no `PF_FUNC_IDEIAS`. NÃO feito. Base: `pfAprendeEventos` (🧠 O que a extensão aprendeu), selo 📄, ⚡ respostas rápidas, 🤖 Assistente do WhatsApp, 🎯 calibração; fila de aprovação no iPad.
- v115.3072 (Vitor: "fico sem responder uma galera… coisa bem simples… quando estou verificando algo complexo em catálogo" → plano em 3 fases (fila do simples no iPad / manda sozinho o que não tem erro / cota sozinho) + "o PF abre a msg sem eu abrir e faz a pré-leitura do assunto; se for cotação simples, já responde sozinho… vai anotando"): tudo anotado na ideia 🤖 Piloto automático do vendedor (`PF_FUNC_IDEIAS`). NÃO feito. Falta definir com ele os parâmetros de "cotação simples" (nº de itens, todos com saldo, cliente conhecido, sem regra especial, valor máximo). Base técnica já existe: motor `idPorNome`/`msgs` (ler sem abrir, v115.3018), `pfExtCotar`, `pfExtPreco`, `enviar` do motor, Assistente do WhatsApp (`pfAssistente`).
- v115.3073 (Vitor: "às vezes nem abro a msg por achar que pode ser muita coisa… mas às vezes é um item só" + "vai só anotando as coisas soltas, vou falando conforme as ideias vêm"): anotada no 🤖 Piloto automático a etiqueta do TAMANHO do pedido na lista de conversas sem abrir. NÃO feito. **Regra combinada: ideias soltas dele = só anotar (PF_FUNC_IDEIAS + aqui), resposta curta, sem prévia nem pergunta, até ele pedir pra fazer.**
  erro com o PF já na frente. Agora mostra o aviso na tela (`pfChToast`) pedindo pra atualizar a extensão (14.3, que baixa a foto pelo motor) e dar F5 no WhatsApp.
- v115.3074 BUG URGENTE ("cliente disse que não carrega" — Mateus/Brasif no celular: link 📨 Conhecer parado em "Carregando formulário…"): o link `?f=` abria o PF INTEIRO (index.html 10,7 MB +
  scripts de CDN no head) só pra mostrar o formulário. Agora o começo do `<head>` manda `?f=` pra **`f.html`** (página leve, ~26 KB: busca o link, desenha o 📨 Conhecer e envia); outros tipos de
  link (garantia, pesquisa, cadastro) voltam pro `index.html?f=…&full=1`. `f.html` é GERADO do index por `scripts/gerar_f.py` (copia SB_URL/SB_KEY, `pfFormClienteBuscarPorCodigo` e do
  `PF_CONH_FUNCOES` ao `pfConhObrigadoHtml`) — **mexeu no formulário Conhecer no index → rodar `python3 scripts/gerar_f.py`**. Sem resposta em 20 s = "A internet está lenta · Tentar de novo".
- v115.3075 ("quando o cliente preencher o link quero que fique salvo quando foi preenchido" + "registro de tudo que eu perguntar no futuro… não quero que falte dado"): cada resposta do link 📨 Conhecer fica
  guardada INTEIRA no cadastro, sem apagar as antigas — `cad.conhecerRespostas` [{sid (id da submissão, não repete),link,em = criado_em da submissão (hora que o CLIENTE enviou),nome,funcao,d = TODAS as respostas cruas,res,obs}]
  + `cad.conhecerRespEm`; a nota no CRM leva a mesma data/hora. Ficha do CRM → 🧭 Conhecer o cliente mostra "📨 Respondeu o link Nx · última em …" com cada resposta aberta por data (`pfConhHistHtml`).
  Pergunta nova no link entra sozinha no `d` guardado. A resposta original também continua na tabela `formulario_submissoes`.
- v115.3076 + extensão **15.1** ("como eu corrijo aqui se ver q está errado a leitura mesmo?" + "mas deixa o esquema de salvar a regra tbm" — aba Cotação do painel do WhatsApp com "4N9213 não achei"):
  o código de cada peça virou clicável (`.pfwa-codedit` ✏️ → `codEditar(i)`: pergunta o código certo e a quantidade → acao `cotar` com `itensDiretos` só desse código → a linha troca; o que o cliente
  escreveu fica em `codCli`) e, achado, pergunta "Salvar como regra?" → acao `jbCorrigir` (`pfLpJbCorrigir` → `lp_exemplos_v1`, as correções do Leitor de Peças). `pfExtCotar` aplica essas correções
  (`lpCorrecoesIdx`) nos códigos lidos da conversa — da próxima vez o mesmo código já entra certo (selo 📄, painel, Leitor). Captura `docs/referencias/whatsapp-menu/feito-corrigir-codigo.png`.
- v115.3077 BUG (iPad: "a barra tá zuada no iPad hein? Barra inferior" — dock sumido, só a pontinha do canto): o 📌 auto-ocultar escondia o dock e só voltava com o MOUSE perto do rodapé; no iPad não tem mouse. Em aparelho de toque (`(hover: none) and (pointer: coarse)`) o `pfAplicarNavAutoHide`/`pfNavAutoHideMouseMove` deixam o dock sempre à vista.
- v115.3078 BUG (iPad: aviso "armazenamento local cheio" mesmo depois do Liberar Espaço — pfCatEnv_v1 403KB, pfWhatsAtend_v1 276KB, pfContatosWhats_v1, pfAprendeEventos, pfDemoDados_v1): essas listas e os logs que só crescem (`PF_IDB_TRANSP`) foram pro IndexedDB de forma TRANSPARENTE — o redirecionamento está no `_pfLsGetOrig`/`_pfLsSetOrig` (verdadeiros = `_pfLsGetTrue`/`_pfLsSetTrue`/`window._pfLsRemTrue`) e no `Storage.prototype.removeItem`, então até `localStorage.getItem` direto lê o valor certo; migram sozinhas no `pfIdbInit` (gravado na sessão antes de carregar vale, `_pfIdbEscritoAntes`). Chave grande nova → acrescentar no PF_IDB_TRANSP. O aviso "⏰ Pagamento não confirmado" voltava toda hora porque não conseguia gravar que já avisou (agora lembra em memória também, `window._pfPgAvJa`). Órbita: arrastando/pinça desenha todo quadro (antes ~30/s).
- v115.3079 + extensão **15.2** (foto da cotação da Triex: "queria os itens q não têm para já mandar para os fornecedores. itens q não estão como imediato" + "com a imagem aberta aparecem funções diferentes"): botão direito na foto/PDF da cotação (submenu 🧩 PartsFlow › e menu do Chrome com a foto aberta) → "🗂️ Mandar pro mapa os que não são imediato" (`img_mapanim`/`doc_mapanim`) → acao `mapaDoc` → `pfExtMapaDoc` (mesma leitura do Avise-me pela coluna Prazo; IMEDIATO fica fora; qtd, descrição e marca da cotação; cliente pelo código da cotação) → janela 🗂️ Novo mapa (`mqAbrir({itens,k})`). Menu do Chrome com a foto aberta ganhou também 🔔 Avise-me os que não são imediato e 📝 Mandar pro Leitor (`img_leitor`). `pfExtMapaPrep` usa o `st` do item ("não im.").
- v115.3080 BUG ("como que o último contato é hoje? … falei com ele ontem. Está salvando…?" — 📋 Resumo do cliente no WhatsApp do Arthur - Tratolin): estava gravando certo (pfWhatsDias_v1 tem 01/12 e 02/12),
  mas o "Último contato" contava a mensagem que o cliente mandou HOJE (a conversa aberta). Agora a linha é "💬 Conversa anterior" = dia de conversa do WhatsApp (`pfWdIdx`) ou evento do CRM ANTES de hoje
  (+ " · hoje ele chamou"); sem nada antes = "primeira conversa registrada". Só no `pfExtResumoCli` (extensão não mudou).
- v115.3081 (Vitor: "talvez precise salvar toda a conversa. de repente fz uma leitura todo dia ou semanal para ver os contextos"): ideia **💾 Guardar a conversa inteira do WhatsApp e ler o contexto** no `PF_FUNC_IDEIAS`. NÃO feito.
  Base: motor `recentes`/`msgs` (já usados no ⏱️ Atendimento e na 🔄 Varredura do CRM), `pfCrmEventos`, Perfil. Cuidar de espaço (só texto) e custo da IA.
- v115.3082 BUG ("ainda to passando vergonha com o link" — Brasif continuou em "Carregando formulário…" mesmo com o f.html): pelos registros do Supabase as tentativas do cliente NEM CHEGAVAM no servidor (só as do Vitor e um robô da Microsoft) = rede da empresa barrando ou a página travada antes. Agora: o redirecionamento do ?f= é o 1º script do `<head>` (antes das fontes do Google, que bloqueiam o script se a rede segura); o link NOVO do 📨 Conhecer (`pfConhCriarLink`) já vai direto pra `f.html?f=` (não baixa o PF inteiro); no f.html (gerado pelo `scripts/gerar_f.py`) um vigia em JavaScript antigo troca o "Carregando" em 12 s — e erro/espera de rede — pela mensagem `PF_F_REDE` ("📶 Não consegui abrir… a rede da sua empresa pode estar bloqueando. Tente pelo celular no 4G… Tentar de novo"). Se a resposta chegar depois, o formulário abre normal.
- v115.3083 ("os números da Massey: muita gente informa só o código antes do M91, M1 e M92" — "01 - 6269961 coroa e pinhão" deu não achei): no `vendasBuscarItem` (cotação, WhatsApp, Alt+B…), número só com 6–8 dígitos sem nada achado procura no estoque o mesmo número + M e 1–2 dígitos no fim (6269961 = 6269961M91/M1/M92), aceitando até 3 letras na frente (MF6269961M91). Antes já achava o sufixo grudado; o "MF" na frente é o novo. Se nem assim acha = a peça não está na planilha do estoque.
- v115.3084 + extensão **15.3** **📏 Medida do retentor no Alt+B** (Vitor: "um retentor pelo código… ver a medida e procurar por medida, pro caso de ter de outro fabricante que não esteja convertido" → prévia `docs/referencias/retentor-medida/previa.png` → "pode fazer"; captura `feito.png`): `pfRetMedidaDe(cod,desc)` = catálogo de Retentores (`retLoad`, índice `pfRetIdx` só letras+números, prefixo único 5+) senão a medida escrita na descrição de retentor (`pfRetMedDesc`: "130X150X12", eixo/alojamento ordenados, altura menor). Alt+B do PF (`pfRetAltbHtml`, antes do Monta com) e da extensão (`ret` no `pfExtAltB` → bloco `.ab-ret` + sub-lista `rmAbrir`/`rmPinta`) com EIXO/ALOJAMENTO/ALTURA + "🔎 Outros com essa medida (N)" → `pfRetMesmaMedida(med,tol)` (catálogo + estoque com RETENT/VEDADOR na descrição e a medida, até os não convertidos; saldo; exata e com saldo primeiro; tolerância exata/±0,5/±1/±2) na janela `pfRetMmJan` (`pfRetMmAbrir`/`pfRetMmRender`): marcar → ➕ Pôr na cotação (`pfRetMmCot`) / 🔁 Gravar como conversão da ficha (`pfRetConvGravar`, cria a ficha se só existe no estoque); acoes `retMedida`/`retConv`. Área Técnica › Retentores: botão "🔎 mesma medida" em cada resultado (preenche os 3 filtros, tolerância 0,5). Junto: regra Massey da 3083 só com 6–7 dígitos e fora 2xxxxx/420xxxx (Dana) — "não ficar colocando número Dana ou CAT com Massey" (só começando com 6 deixaria de fora as Massey 3xxxxxx/1xxxxxx/4xxxxxx). Plano do 🤖 PF responder sozinho: `docs/ideias/pf-responde-sozinho.md`.
- v115.3085 + extensão **15.4** BUG ("PQ NÃO ENTENDEU QUE ERA UMA COTAÇÃO?" — Eduardo - Tratoreste mandou só "SPL55X"): a extensão só contava como código token com 4+ números ou letras + 3 números; cruzeta SPL com 2 números
  não ganhava o selo 📄. `ehCodTk` aceita `SPL-?\d{2,3}` e o `soCodigo` aceita SPL com 2 números (o PF já lia). Junto: prévia da organização dos selos do cabeçalho da conversa (👤+ / atrasado / 🧭 caindo em cima
  das mensagens com o painel aberto) em `docs/referencias/whatsapp-selos-cabecalho/previa.png` — A (selos dentro do painel quando ele está aberto) / B (só ícone) / C (faixa embaixo do cabeçalho). Esperando o Vitor escolher.
- v115.3086 + extensão **15.5**: princípio ⭐ Mais usados primeiro anotado no `PF_FUNC_IDEIAS` (menu do botão direito do WhatsApp em abas — prévia aprovada `scratchpad` menu2 — + varredura no PF/extensão depois). BUG visual ("pq só entendeu 9?" — Sara - LM assistência com 16 códigos): o selo 📄 do balão cortava em "9+"; agora mostra o número até 99.
- v115.3087 + extensão **15.6** ("não tô conseguindo mover essa janelinha"): a janelinha do selo 📄 (`#pfwa-sp`) se arrasta pela faixa de cima (pointerdown em captura, `SP._movido` faz o `spPos` não recolocar até fechar/abrir outro).
- v115.3088 + extensão **15.7** **📋 Faixa do PF embaixo do nome da conversa** (prévia `scratchpad/selos/previa3` → "vamos deixar a C3, com opção de deixar C2, meio que só os ícones" + "coloca um ícone caso ele tenha crédito"):
  `#pfwa-fx` (`fxVigiar` 1 s, `fxHtml`/`fxChip`/`fxClique`) = elemento logo DEPOIS do `#main header` (não flutua — não cai em cima de nada): SITUAÇÃO (etiquetas do 📋 resumo, clique = `rsAbrir(anc)`) · CRÉDITO (💰 `resp.credito`, clique = acao credito) ·
  PRA FAZER (📦/📨/📌 do `AN[ultimo]` → `anPopAbrir`, ⏳ pendência do `sitCache`) · à direita 🧭 perguntas (`ccAbrir`) e 👤 salvar (`svAbrir`) + botão ▤/☰ que troca C3 (com título e nome) ↔ C2 (só ícone + número), `CFG.faixaC2`.
  Com a faixa (`html.pfwa-fxon`) os selos soltos do cabeçalho (👤+, 📋, 📦📨📌, 🧭) somem e o `pfwaCabLayout` não roda; a dica 🧭 ancora no chip da faixa. Desliga em ⚙️ (`CFG.faixa`) = volta o jeito antigo. Simulador com `credito`.
- v115.3089 + extensão **15.8** (prévia `scratchpad/selos/previa4` → "sim para os dois" + "mas não muda ainda"): 1) a faixa `#pfwa-fx` começa pelo **👤 salvar** (parte CONTATO, `fxsv`: verde = salvar, azul = já no PF), depois
  Situação, Crédito, Pra fazer, PERGUNTAS (🧭); o botão de trocar virou texto "▤ só ícones" / "☰ com nomes" (com só o salvar na faixa a troca não aparecia). 2) **Tipo do cliente com mais de um**: 👤 Salvar contato marca vários
  (`svTipos`, `svTem`; 1º = principal com etiqueta, ★ = tornar principal `svTipoPrin`) → `tiposCli` → `pfExtTiposCliAplicar` (principal = `cad.tipo` de sempre, vale pro preço/imposto; `cad.tiposCli` = [principal, outros]);
  cadastro do cliente ganhou "Também é" (`cadTiposXHtml`/`cadTiposXColetar`); `pfExtSvInfo`/`pfExtCardCliente` devolvem `tiposCli`; etiqueta da lista soma os outros ("🏪 Revenda + 🔧 Serviço", `PF_TIPOCLI_ROT`).
- v115.3090 **🧰 Kits pelos símbolos do catálogo + 🧰 Conferir os kits** (catálogo Carraro 28.43M ref 143812, Tab 8: o cliente comprou o 066570 + avulsas e quis devolver → "isso não pode acontecer nunca no PF" +
  "ensinar o PF a ler o padrão dos catálogos, cada fabricante coloca de uma maneira" + "vamos pelo catálogo, que é o oficial do fabricante" + "deixa uma tela pra você me perguntar se está certo o que entendeu dos kits"):
  na Carraro o kit muitas vezes NÃO está na coluna Kit — está nos SÍMBOLOS do desenho (vetor, não é texto no PDF) com legenda ("● = 3", "✸ = 13", "1=●", "■ = pos. 20 tav 1"). A leitura das observações
  (`pfCatEnvObsIA`) também devolve `kits:[{simbolo,pos,tab,nums,semNumero}]` (`pfCatKitsSimbNorm`) → `g.kitsSimb` → `pfCatKitsSimbRecalc(id)`: kit x ganha `kitInclui` (+ `kitSimbInc` pra desfazer), `kitCods` [{codigo,desc,qtd}]
  (também de outra tabela), `kitSemCod` (peças sem código, nome padrão `PF_CAT_SEMCOD_NOMES`: pino com esfera na ponta do semieixo = **PINO GUIA**), `kitSimb`, descrição com **JG** na frente (`pfJgDesc`, antiga em `descAntesJg`);
  peça y ganha `kitPai` (+ `kitSimbPai`) e `kitDeCods`. **Regras de leitura por fabricante** `PF_CAT_REGRAS_FAB` (CARRARO por enquanto; `pfCatRegrasFabTexto` vai junto no pedido à IA pela `c.marca`) — padrão novo de fabricante → linha aqui.
  Tela do catálogo: barra `pfCatKitsSimbBarHtml` embaixo do desenho (🧰 Ler os kits pelos símbolos deste desenho / os N que faltam = `pfCatEnvObsLer(...,{soKits:true})`, não mexe nas observações) e **🧰 Conferir os kits**
  (`pfCatKitsConfAbrir`, janela `pfCatKitJan`: desenho com as peças circuladas, chips clicáveis tira/põe, peças sem código ✕/+, ✔ Está certo `k.conf` / ✖ Não é kit `k.nao`; abre sozinha depois de ler). Kit conferido/corrigido (`conf`/`ed`/`nao`)
  não é trocado na releitura. `vendasKitInfo` agora vê kitCods/kitDeCods/kitSemCod, peça em 2 kits e kit do cadastro que contém a peça (`C.dentroProd`). **Aviso de kit + avulsas na cotação PRONTO mas DESLIGADO** (`PF_KIT_DUP_COT=false`,
  `pfKitDupCot`/`pfKitDupBoxHtml`/`pfKitDupEtq`/`pfKitDupPedido` no `pvCriarPedido`) até o Vitor definir como aparece pro vendedor e pro cliente (prévia `scratchpad/kitcad/previa.png`).
- v115.3091 BUG ("tô ajustando a largura das colunas, mas não está ficando gravado" — lista de Cotações): só se lia o `pfCotCabPrefs_v1.lstW` quando o localStorage estava vazio e a lista era desenhada antes da sincronização — valia a cópia velha. Agora `pfLstWidthsLer` pega a MAIS NOVA (`_ts`) entre localStorage, `lstW` e memória; `pfLstWidthsGravar` grava nas três (localStorage cheio não perde); a cada 2 s, se as larguras guardadas mudaram (ex.: sync de outro computador), o cabeçalho é refeito (`window._pfLstHdrRefazer`, não durante o arrasto). Soma mínima da tabela conta ▶ e AÇÕES.
- v115.3092 **🧩 CJ na cotação e no PDF** (prévias `docs/referencias/kits-cj/` → "vamos deixar CJ" + "a imagem do desenho de fácil acesso na cotação" + ícone de quebra-cabeça do Vitor + "o que tiver marcado errado eu posso arrumar? no desenho"):
  prefixo dos kits = **CJ** (`pfJgDesc`, os já lidos refeitos 1x por navegador `pfCjPrefixoMigrar`); textos do aviso de peça em dobro com CJ e **`PF_KIT_DUP_COT=true`**. Ícone `icons/cj-kit.png` (`PF_CJ_ICO`, `pfCjIconHtml(it,i)`) ao lado do código nas 3 visões
  da cotação quando o item É um CJ ou vem dentro de um (`pfCjInfo`: `pfCjAch` pelo `pfCatEnvIdx`; `pfCjComp` = peças com código + CJ que vem inteiro dentro (sub, pelas peças sem código em comum: 146260 traz o 066570) + sem código;
  `pfCjOnde` = em quais CJs a peça vem). Clique = `pfCjVer` (janela `pfCjJan` z 100056: desenho com as peças circuladas, VEM NO CJ / NÃO VEM com saldo / TAMBÉM ACOMPANHA, 📋 Copiar o desenho (canvas com os círculos) e
  **✏️ Corrigir no desenho** (`window._pfCjEd`): todos os nº do desenho aparecem (laranja ✔ = no CJ, cinza = fora), clique põe/tira (`pfCjEdTog` → `g.kitsSimb[k].nums`, kit só da coluna Kit ganha entrada ✎), peças sem código
  ✕/+, ✔ Está certo grava `k.conf`). PDF/WhatsApp: `vendasItemInfoAuto` começa com `pfCjInfoTxt` ("Composto por: …" só descrição + "Não acompanha: …" / "Também acompanha o CJ X"); ▾ do PDF: 🧩 Mostrar códigos (`v.pdfCjCod`, código
  na LINHA do cliente `pfCjLinhaCli`: escolhida > conversão Carraro > conversão do nosso código que bate com o código do cliente > `vendasLinhaCliente`; `pfCjCodNaLinha` pelo `pfConvItemLista`; sem código nessa linha = só descrição),
  🔤 Linha dos códigos (`v.pdfCjLinha`), 🖼 Anexar o desenho dos CJ (`v.pdfCjDes` → `pfCjAnexosHtml`, uma página por CJ; html2canvas com useCORS). Os 3 vão na cotação salva.
- v115.3093 BUG ("pq vc entendeu que 064115 é formado por todos esses itens? olhando a figura vejo que é composto por apenas 5" — Carraro 28.43M ref 143812, Carcaça do Eixo): a IA leu os símbolos
  ● e ■ e marcou peças a mais (5, 6, 7, 8, 13, 21, 22 no 064115; 10 no 064116). Agora, quando a COLUNA KIT da tabela cita o kit ("064115 / 064116"), ela manda no `pfCatKitsSimbRecalc` (texto oficial; os
  símbolos só valem sozinhos onde a tabela não diz nada; kit conferido/corrigido pelo Vitor fica como ele deixou) + o corpo do próprio kit sem código (`pfCatKitCorpoNome`: "Kit Tromba trave SX" = TROMBA DA TRAVE
  LADO ESQUERDO). `pfCatEnvKits` aceita 2+ kits na coluna separados por / , ;. Pedido à IA dos símbolos mais rígido + regra no `PF_CAT_REGRAS_FAB.CARRARO`. Catálogos já gravados: `pfCatKits3093Migrar` (1x por navegador, 32 s).
  Os outros desenhos do 28.43M (Redução final, Cubo de roda) foram lidos pela IA só pelos símbolos e parecem errados — precisam do 🧰 Conferir os kits.
- v115.3094 **🌐 tradução pelo italiano + ✏️ Arrumar só o que precisa** (Vitor: "sempre precisa traduzir né? pra definirmos a descrição padrão daquela peça, e nas similares que outros fabricantes chamam por outro nome" → "opa, por favor"):
  `pfCatEnvTraduzItem(x)` (usado no `pfCatEnvDesc` e `pfCatEnvDescCatalogo`): traduz o inglês como antes; sobrou palavra em inglês (`pfCatTemIngles`, `PF_CAT_EN_RE` — sem KIT/SENSOR/FLANGE, que são português também) e tem
  italiano na linha = `pfCatItTraduz(descIt)` pelo `PF_CAT_IT_DIC` (frase mais longa primeiro; "Kit Tromba trave SX" = KIT TROMBA DA TRAVE LADO ESQUERDO). Termo italiano novo → linha no PF_CAT_IT_DIC.
  ✏️ Arrumar descrições: abre em "⚠ Só o que precisa" (`pfCatArrPrecisa` = ainda em inglês, sem 📘 nome padrão ou mexida; `pfCatArrSo`) × Todas; catálogo já gravado com descrição em inglês já vem traduzido pelo
  italiano (linha amarela "🌐 traduzido do italiano", `r.trad`, CJ mantido) — é só conferir e Gravar. Etiqueta vermelha "🌐 ainda em inglês" na linha.
- v115.3095 **🧰 kits lidos direto do PDF + o que o Vitor corrige fica aprendido** (Vitor: "não quero conferir manual, quero ver se você entendeu e se fará certo das próximas vezes" + "a cada leitura, a cada
  ajuste e calibração, fique melhor" + "não quero no próximo ter que ficar fazendo a mesma coisa"): os símbolos dos kits da Carraro (● ■ ▲ ▽ ✸ e o asterisco, que é TEXTO) são desenhos do próprio PDF — a IA
  olhando a imagem errava (064115 com 12 peças). `pfCatSimbLerPagina(page)` (pdf.js 3.11 `getOperatorList`: CTM, constructPath com bbox de todas as coordenadas, fill escuro 2,5–12,5 pt; forma C círculo / T3 quadrado /
  T5–T6 triângulo / T13 estrela / S* asterisco) acha a LEGENDA ("1=●", "● = 3", "■ = pos. 20 tav 1": símbolo perto do "=") e põe cada grupinho de símbolos do desenho no número da MESMA LINHA (até 22 pt); grupinho sem número
  = peça sem código; mesmo símbolo 2x no grupo conta 1. `pfCatSimbKitsGrupo` → g.kitsSimb com `det:1` (página com texto e sem legenda = [] e a leitura antiga da IA sai; página sem texto/escaneada = null → IA).
  Nomes das peças sem código: os da IA se a contagem bate, senão o corpo do kit (`pfCatKitCorpoNome`) ou "N PEÇAS SEM CÓDIGO (VER DESENHO)". `pfCatSimbKitsCatalogo(id,pdf)` lê todos (roda no
  `pfCatEnvObsLer` antes da IA — catálogo novo já sai com os kits do PDF), botão **📄 Reler os kits do PDF** na barra do desenho (`pfCatKitsDetReler`, abre a lista de todos os kits) e migração 1x
  `pfCatKitsDetMigrar` (catálogos com kits da IA, `kitsDetV`, só quem sobe catálogo, 45 s). Kit lido do PDF não fica "falta conferir" (📄 lido do PDF). **🧠 Aprendizado**: kit que o Vitor corrigiu ou conferiu
  vai pra **`pfCatKitAprende_v1`** {por:{código do kit só letras+números:{cods,sem,cat,ref,por,em,n}}} (3 listas da sync) e, no `pfCatKitsSimbRecalc`, o mesmo código de kit em qualquer catálogo/releitura usa o
  aprendido (antes da coluna Kit e dos símbolos). Achado no 28.43M: a página do Cubo de Roda (tab 7) diz "● = pos. 1 tav 1" e "■ = pos. 20 tav 1" — pelo catálogo o 064115/064116 também levam o retentor, o o-ring e os
  itens 8 e 9 do cubo (+ 2 anéis sem número).
- v115.3096 (Vitor confirmou o 064115/064116 = opção A: "18 e 19 falam qtd 2, porém no 064115 vai só 1 de cada" + "são para os dois lados a quantidade marcada no catálogo, precisamos saber disso"): **a qtd do catálogo é a do eixo inteiro (os 2 lados)** — peça que a coluna Kit põe em N kits ("064115 / 064116") entra com qtd ÷ N em cada um (`pfCatQtdNoKit`, no recalc/`pfCjComp`/"Vem no kit"/`pfCatKitCompTxt`). Kit que a coluna Kit da própria tabela (ou o aprendido) define NÃO ganha peças de símbolo de outra tab ("● = pos. 1 tav 1" do Cubo de roda fica fora). Aprendido guarda `q` {código: qtd por kit}; semente `PF_CAT_KIT_APR_SEED` com o 064115/064116 confirmados (corpo da tromba + 028562 ×2, 028500 ×4, 025311 ×1, 131954 ×1). Refeito 1x por navegador `pfCatKits3096Migrar`.
- v115.3097 ("pq não tem os PN aqui ou série, para eu já saber qual preciso entrar" + "não tem data que subi" + "facilita minha vida"): cards do 📖 Catálogos de peças (`pfCatListaCardHtml`) mostram REF./PN em destaque (`r.serie` = c.ref||c.modelo; sem = ⚠) e "📅 subido em dd/mm/aaaa hh:mm · quem" (`c.em`, `c.porNome` gravado no salvar a partir de agora); ☰ Lista ganhou a coluna "Subido em".
- v115.3098: 1) **kit dentro de kit** ("pq no item 13 ele não diz que vai o item 3? que são mais 3 peças" — Redução final do 28.43M, ● = 3 e ✸ = 13): no `pfCatSimbLerPagina`, se TODO grupinho com o símbolo do kit A também tem o do kit B (e B tem mais), o nº do A entra no B (`inclKit`) e as peças sem código do A não contam de novo no B. Só kit da própria página. Catálogos relidos do PDF 1x (`kitsDetV` < 3098 no `pfCatKitsDetMigrar`). 2) **Alt+B acha catálogo** pela REF./PN, série ou modelo (`pfAltbCatHtml`, só letras+números; em cima das máquinas, dentro do `pfAltbMaqHtml` → o antigo virou `pfAltbMaqHtmlReal`); clique = `pfCatAbrirDe`.
- v115.3099 (Órbita "amontoada" no ver como os outros): o tamanho do planeta é relativo ao maior cliente — com valores parecidos (demonstração: 87 de 150 compraram no último mês, valores sem um cliente muito maior) todos ficavam grandes. `pfOrbDensidade` = teto `PF_ORB_AREA_MAX`=26000 na soma das áreas (tam²): passou, todos encolhem na mesma proporção (mín. 0,4). 2D `window._pfOrbDens` no `pfOrbIniciar`, 3D `_dens3` no `pfOrb3DMontar`.
- v115.3100 BUG ("quando abre o card do cliente não dá pra rolar pra baixo" — Órbita 3D): no 3D a rodinha em cima da órbita SEMPRE era zoom (preventDefault no `renderer.domElement`), a página não rolava e o balão do cliente ficava atrás da barra. Agora `pfOrbWheelZoomOk` = false com o balão aberto (`_pfOrbTipFixo`, fora da tela ampliada) → a rodinha rola a página (zoom = Ctrl/⌘ + rodinha ou pinça); o 3D também usa o `pfOrbWheelZoomOk` e, no mais longe (RAIO_MAX), rodar pra trás rola a página (igual ao 2D).
- v115.3101 ("quando rola, ainda fica coisa pra trás da barra inferior"): `pfOrbTipPosicionar` põe o balão do cliente dentro da parte da órbita À VISTA (do topo da tela até a barra de baixo `pfAiDockClearance`), não da órbita inteira; altura máxima idem (o resto rola dentro dele). 2D: guarda os args em `_pfOrbTipArgs` e reposiciona no scroll (listener em captura); 3D já reposiciona todo quadro.
- v115.3102 **📚 Catálogos e cadastro (fila)** ("com o novo cargo, essas coisas devem entrar pras minhas pendências" → opção B "minha mesa ou meu dia" + "conferir os kits, calibrar o PF" + "perguntas que ele deve ir me fazendo pra calibrar"): card no ☀️ Meu dia (`pfCurFaixaHtml`, só `pfCurPode` = Vitor ou cargo com "catálogo"/"cadastro") + janela `pfCurAbrir` (`pfCurJan`). `pfCurDados` (30 s) por catálogo do 📖: ✏️ descrições (inglês ou sem 📘 nome padrão, 1x por código), 📍 números sem marcar (`pfCatEnvNumsFaltam`), 🧩 peça sem código genérica ("N PEÇAS SEM CÓDIGO"), 🧰 kits sem ✔ Está certo (inclui os lidos do PDF — confirmar vira aprendido) e 🧾 fichas `doCatalogo` sem NCM (`pfCurNcm`); botões direto pro Arrumar / catálogo / Conferir os kits. Linha 🎯 com as perguntas da Calibração (`pfCalibPendContar` → `pfCalibAbrir`). Falta: aba na 📥 Minha mesa e o cargo novo em 🧩 Cargos (nome do cargo a definir com o Vitor).
- v115.3103 ("só pergunta se quer incluir na frota caso o cliente seja consumidor ou rental" — Maximus Cardans, cartão 🚜 "Máquina citada… pôr na frota?"): o `pfExtFrotaDetectar` só pergunta quando o tipo do cliente (principal `pfTipoCliX` ou um dos "também é" `pfExtTiposCliDe`) é consumo ou rental; sem tipo, serviço, revenda e concessionária = não pergunta.
- v115.3104 + extensão **15.9** **⭐ Mais usados no botão direito do WhatsApp** ("arrumou a janela do botão direito já?" — prévia aprovada 02/12): o submenu 🧩 PartsFlow › virou ABAS `WM_ABAS` (⭐ Mais usados · Cotação · Responder · Cliente · Mais; `wmAbaDe` pelo `wmGrupo`, aba lembrada `wmAba`). ⭐ = os 6 que o usuário mais clicou em 30 dias (`WM_USO` em chrome.storage.local `wmUso`, `wmUsoAdd` no clique do menu e do submenu, img_/doc_ contam junto com msg_; nº de cliques à direita), completando com os da lista padrão. Sem 2 colunas.
- v115.3105 + extensão **16.0** ("teria que abrir as abinhas só colocando o cursor em cima né?"): as abas do submenu 🧩 PartsFlow › trocam só de passar o mouse (mouseenter com 120 ms de espera; clique continua valendo).
- v115.3106 ("cotar só Spicer e Albarus; TX só se não tiver outra marca, mas quero na cotação a Albarus ou Spicer, mesmo zerada"): a regra ⏳ Só se faltar do Assistente de Vendas (`so_se_faltar`: a marca X só entra se as outras NÃO têm saldo; as outras continuam na cotação mesmo zeradas) aceita VÁRIAS marcas no 2º campo (vírgula, /, E, OU → `r.seFaltar`).
- v115.3107 BUG ("ISso é um motor.. naõ um rolamento" — 📥 Cotação do JBoss 398160 da CC Santos: MOTOR NEF4 FPT virou "ROLAMENTO CPN/F.CTAR SKF DV2994"): a IA inventou o item. `PF_JB_PROMPT` diz que a cotação da Triex NÃO tem coluna de código e proíbe inventar (ilegível = "" + `duvida`); `pfJbConferirLeitura(S)` (no `pfJbArquivo` e no `pfExtJbAbrir`) confere cada item (`pfJbItemSuspeito`: NCM que não bate com o tipo `PF_JB_NCM_TIPO`, prazo com data antes da cotação, código sem coluna de código, dúvida) e, estranho, RELÊ só a tabela de itens com pedido focado (1x, `S._relido`); a conferência mostra "⚠ conferir: …", "1ª leitura dizia: …" e descrição/marca viraram campos (`pfJbDescSet`/`pfJbMarcaSet`).
- v115.3108 + extensão **16.1** ("clickei no assistente e não abriu nada" + "não dá para resolver isso aqui na extensão já?" + "incluir regra para o cliente"): o 🤖 da coluna e o link do card de avisos abrem, NO PAINEL do WhatsApp (aba Cliente),
  o bloco **🤖 Regras do Assistente pra este cliente** (`rgHtml`/`rgAbrir`/`rgAcao`, estado `RG`): lista as regras do cliente (bolinha liga/desliga, ✕ exclui), as gerais que também valem, e "🤖 Incluir regra" (escreve como fala → acao `regraEntender` →
  `pfExtRegraEntender`: mesmas regras do chat do Assistente — mais barato/só com saldo sem IA, o resto pela IA com `pfVR2PromptIA`, que virou função — → "Entendi assim" → ✔ Salvar / Salvar como anotação → acao `regraSalvar` → `pfExtRegraSalvar` = `pfVR2SalvarNova` com escopo do cliente).
  Acoes `regrasCli`/`regraMexer`. Mesmas permissões do Assistente (`pfVR2PodeCliente`). Cliente sem código e sem CNPJ não guarda regra (avisa). Captura `docs/referencias/whatsapp-menu/feito-regras-cliente.png`.
- v115.3115 + extensão **16.2** BUG ("não abriu a barra lateral quando cliquei… simplesmente não abriu nada"): com o painel FECHADO o 🤖 da coluna só marcava `aberto` (`abrirPainel` não desenha) e, com a aba Cliente já escolhida, ninguém chamava `pinta()`. `rgAbrir` agora sempre vai pra aba Cliente, abre o painel e desenha (e zera o `RG` quando é outro cliente). Testado no simulador com o painel fechado.
- v115.3116 BUG ("mesmo com a regra cotou TX" — 📄 Cotar do WhatsApp da Vacari & Martins): o `pfExtCotar` (e Carraro/Cardan/junto) chamava o `vendasEscolherFichaResumo` com `window._venda.cliente` = só o NOME, e as regras do cliente (`pfVR2RegraDoCliente`) casam por código/CNPJ → nenhuma regra do cliente valia no WhatsApp. Agora passa `pfExtCliObj(c)` e, de reserva, `pfVR2RegraDoCliente` com texto acha o cliente pela razão/fantasia (`pfVR2CliPorNome`, só letras+números, índice 5 s).
- v115.3122 ("NÃO COLOCOU O R1 AQUI NO FINAL?" — WhatsApp 053965/053966 "não localizei"; na lista Carraro OM estão como MASSEY 053965R1 = 132741 / 053966R1 = 125390): `pfCarraroDe` (cotação, WhatsApp, conversões) — número só de dígitos (5–8) que não está na lista tenta com R1 e R2 no fim. 068383 continua achando a ficha CARRARO 068383 do estoque (068383R1 = MASSEY → 47703 só se o 068383 não existisse).
- v115.3123 + extensão **16.5** ("colocar linha para algumas revendas q são específicas… esse cliente mexe com Volvo, mas não é concessionária"): no 👤 Salvar contato, com 🏪 Revenda marcada, linha **ESPECIALIZADA EM** (`svEspecHtml`, chips `SV_ESPEC` Volvo/Scania/Mercedes-Benz/VW/Ford/Iveco/DAF/Agrale + as marcas de máquina do `SV_MARCAS` + ➕ marca) → `espec`/`especMexeu` → `pfExtEspecAplicar` → **`cad.especMarcas`** (maiúscula); volta no `pfExtSvInfo`/`R.espec`; etiqueta da lista "🏪 Revenda VOLVO". Ainda não aparece no cadastro do cliente nem na Órbita.
- v115.3126 ("não sei se atrasado é um bom nome" → "pode ser o 2"): no 📋 Resumo do cliente (WhatsApp) "atrasado" virou **"demorando"** — etiqueta "🟠 demorando · N dias" e Situação "demorando (normal: a cada N dias)" (`pfExtResumoCli`). Os textos de ajuda da extensão ainda dizem "atrasado".
- v115.3128 + extensão **16.6** ("já dá negativo com saudação de bom dia, boa tarde, pra eu nem precisar dar bom dia" + "poder ser usado pra atendimento automático"): a 🏷️ Resposta curta
  (NEGATIVO / SEM CADASTRO / ZEROU, pela janelinha ou pelo botão direito) com a caixa vazia e sem você ter falado com ele hoje (`autoFaleiHoje`) põe na 1ª linha "Bom dia, José!" — `saudacaoAbertura(nome)`
  (whatsapp.js): apelido/1º nome (`autoChamar`), tom formal = ponto, jeito aprendido (🪞 "Fala José, bom dia!"). Liga/desliga no 👋 da janelinha ou em ⚙️ (`CFG.qkSaud`). Vários códigos = 1 saudação só
  (`window._pfwaQkSaud`, 8 s). **Resposta automática nova (Piloto) → usar `saudacaoAbertura`.**
- v115.3129 + extensão **16.7** ("quero fazer a regra aqui. da leitura. não quero ter q ficar procurando… desconsiderar o .T" — 212279-1X.T, 45-948CR.T, SPL90.T "não achei"):
  regra do Leitor "desconsiderar XXX do final/fim" corta o SUFIXO na hora (`pfLpRegrasSufixos`, junto do `pfLpRegrasPrefixos`; aplicado no `pfCodPrefixo` → WhatsApp, cotação e Leitor). Painel do WhatsApp,
  aba Cotação: link "⚙️ regra" no título (ao lado de ler de novo / IA) e, quando 2+ códigos não achados terminam igual (".T", "/A"…), faixa `cotSufixoSug` "🧹 N códigos terminam com “.T” → ✔ Desconsiderar no fim e ler de novo"
  (acao `rgSufixo` → `cotRgFazer('add',0,'desconsiderar .T do final')`). Captura `docs/referencias/whatsapp-menu/feito-regra-sufixo.png`.
- v115.3130 + extensão **16.8** BUG ("descrição de áudio duplicado" — 2 "📝 Descrever este áudio" por áudio, um embaixo do balão e outro na borda esquerda): partes diferentes do mesmo áudio (botão ▶, `<audio>` escondido na linha) achavam balões diferentes no `audBalao` (o de fora = a linha inteira). `audVigiar` agora joga fora o balão que CONTÉM outro (fica o de dentro).
- v115.3131 + extensão **16.9** BUG ("a barrinha embaixo do nome sobe e desce e some a janela de anexar"): com algo por cima da conversa (menu de anexar 📎) o `fxVigiar` TIRAVA a faixa `#pfwa-fx` da tela → a conversa subia, o menu fechava e a faixa voltava (vai e volta). Agora coberto = a faixa fica no lugar com `visibility:hidden`. **Elemento da extensão que fica no meio da página do WhatsApp (não flutuante): esconder com visibility, nunca tirar do lugar.**
- v115.3132 + extensão **17.0** **coluna do PF no WhatsApp refeita** (Vitor: "acho que a gente consegue melhorar essa barra" → prévias `docs/referencias/whatsapp-coluna/` A/B/C → A1/A2/A3 → D1/D2/D3 → "d2" + "pq essa cor é diferente" + "esteticamente bonito"):
  os anéis dos pedidos SAÍRAM. Em cima 3 quadrinhos com os números (`.pfwa-cnts`, `railGrupos`: ⚠ atrasados = `x.al` em qualquer etapa · 📝 a emitir = lembretes `tipo emit` · 🧾 emitidos = o resto); clique = lista ao lado `#pfwa-grp` (`railGrpAbrir`/`railGrpPinta`; linha = `mpPop` do pedido com as ações de sempre; Abrir no PF / 🧹 Limpar; Esc/clique fora fecha).
  Embaixo só ☀️ Meu dia (ícone pela mesa `mesaPintar`), 📒 CRM, 🛒 Mesa e ⋯ (`railMaisAbrir`: Meus pedidos, Cotações, Quadro, Início, Extensão, Configurações). 📄 e ⚙️ saíram da coluna. Ícones de traço fino `railSvg`.
  Cor: `railCor` (a cada 15 s) copia o fundo da barra de navegação do próprio WhatsApp (elementsFromPoint logo à direita da coluna) → `--rbg/--rfg/--rln/--rcard`, claro ou escuro. O cartão do pedido e o "Tirar daqui" continuam (o anel com mouse parado não existe mais).
- v115.3133 (Vitor: "no futuro… qnd o cliente mandar uma lista de itens, a gente tenta adivinhar qual modelo de componente são os itens e qual máquina pode ser"): ideia **🔮 Adivinhar o componente e a máquina pela lista de peças** no `PF_FUNC_IDEIAS` (v115.3134: "sem nem o cliente falar" — o PF descobre sozinho, só pelos códigos). NÃO feito. Base: `pfVarIdx`/`pfVarCalc` (🧬 Variações), `pfCatEnvIdx`, APLIC_KEY, `maqIndice`, Cardan.
- v115.3135 + extensão **17.1** **🧾 Fat. SP / Fat. SC** ("melhorar a estética do Fat. SP e criar um Fat. SC de outra cor" → prévias `docs/referencias/whatsapp-fat-sc/` → "gostei do D e do F, coloca pra eu escolher… ou o usuário" + "já coloca na parte de salvar"):
  etiqueta ao lado do nome na lista de conversas = **bolinha** com a sigla (D) ou **placa** com faixa da cor (F) — SP azul `#1F5FA8`, SC verde `#138A5E` (classes `.pfwa-fatsp.bola|.placa` + `.sp|.sc`). Escolha de cada um (chrome.storage `fatEst`, `FAT_EST`, `fatEstHtml`, acao `fatEst`) em ⚙️ Configurações → Aparência e no ⚙️ do painel.
  👤 Salvar contato: "🧾 Faturar por SP" | "🧾 Faturar por SC" (`svFatSp` agora 'SP'|'SC'|'') → `fatPor` → `pfExtFatSpAplicar` grava `cad.fatPor` (o mesmo 🧾 Faturar por do cadastro, que muda o ICMS da cotação; `fatSp` acompanha o SP). `pfExtSituacaoDe`/`pfExtSvInfo` devolvem `fatPor` (`pfFatDoCad`).
- v115.3139 ("da preguiça qnd a pessoa lê parecer ser algo q da trabalho" → texto A + "algo que seja para finalizar o cadastro dele"): mensagem do link 📨 Conhecer (`pfConhMsg`, PF, extensão e f.html; prévia do link no WhatsApp = "Finalizar seu cadastro · 3 toques e pronto", `scripts/gerar_f.py`) = "Bom dia, Fulano! Tô finalizando seu cadastro aqui pra agilizar suas cotações. Me ajuda com 3 toques? 👇" + link na linha de baixo. Endereço próprio = sugerido, esperando.
- v115.3140 BUG ("qnd eu altero uma descrição aqui, lá atrás já não muda na hora"): o 💾 do ✏️ Descrição da peça (`pfCatEnvTradGravar`) redesenhava sempre o `pfCatEnvBody` — com o catálogo aberto na janela por cima (popup) a tabela de trás ficava com a descrição velha. Agora guarda a tela de onde veio (`_pfCatEnvTrad.bid`), redesenha nela antes de atualizar as fichas e mantém a rolagem.
- v115.3141 + extensão **17.3** BUG ("qnd eu mudo a aba aqui a caixa desce" — submenu 🧩 PartsFlow › do botão direito no WhatsApp): a caixa era posta pela altura da aba aberta (Mais usados alta = subia pra caber; Responder baixa = descia). Trocar de aba guarda o lugar (`WS._fix`) e a caixa fica onde estava (só sobe se não couber).
- v115.3142 ("qnd eu colar o preço aqui se na cotação do fornecedor tiver data, registra e informa no e-mail pro compras… qnd e quem me cotou"): janela 💲 Custo dos itens da Solicitação ganhou a faixa "📄 COTAÇÃO DO FORNECEDOR" (data `#pfSolicCotData`, quem cotou `#pfSolicCotQuem`, nº `#pfSolicCotNum`) preenchida sozinha ao colar a cotação (`pfSolicCustoLer` pede {cotacao:{data,quem,numero},itens}) → `window._pfSolicCotForn` → e-mail (frase + 📅 Cotado em / 👤 Quem cotou, nº vai no nº da cotação do fornecedor se vazio) e `solicitacao.cotForn`.
- v115.3143 + extensão **17.4** **💰 Preço do fornecedor (não é concorrente)** (print da cotação da Pavoni colada numa Solicitação: "esse preço deve já ficar registrado… aparecer no Alt+B… quem foram os últimos fornecedores que nos cotou" + "botão direito na imagem dela, já lanço esses preços"):
  o 💰 Preços dos fornecedores (`pfFpIdx`) agora junta também os custos das Solicitações de compra (`it.custo.precoUnit`, data/quem da 📄 cotação do fornecedor `cotForn`) e a lista nova **`pfPrecoForn_v1`** (3 listas da sync + PF_IDB_TRANSP + rótulo) — `pfFpExtras`, coluna "DE ONDE" (`pfFpOrigemHtml`: 📨 solicitação / 💬 WhatsApp / 🗂️ mapa). Alt+B do PF (`pfFpAltbHtml`, verde, top 3 + "ver todos ›" → `pfFpAbrirCod` = janela sem cotação, `window._pfFpCod`) e da extensão (`fp` no `pfExtAltBReal` via `pfExtFpResumo`, bloco `.ab-fp`, acao `fpVer`).
  WhatsApp: botão direito na FOTO/PDF da cotação do fornecedor → "💰 Lançar preço do fornecedor (PF)" (`img_fp`/`doc_fp`, menu do WhatsApp e do Chrome) → acao `precoFornLer` → `pfExtPrecoFornLer` (IA `PF_PF_PROMPT`) → janela `pfPfJan` (fornecedor = conversa se for fornecedor, data, quem cotou, nº; itens com ✔ no estoque, preço/IPI/ST/prazo editáveis) → `pfPfWaGravar`.
- v115.3144 + extensão **17.5** ("cadê as funções que tinha aqui? para emitir, etc" — lista ⚠ atrasados / 📝 a emitir / 🧾 emitidos da coluna do PF no WhatsApp): cada linha da lista (`railGrpPinta`) ganhou os botões direto (`rgBts`): lembrete = ✔ Já emiti (verde) / 🧪 Simulado; faturado sem aviso = 💬 Avisar; sempre 💬 Conversa / 📄 PF / ⋯ (abre o cartão de antes com não era pedido, tirar daqui…). Clique no botão não fecha a lista e ela se redesenha em 1,5 s.
- v115.3145 + extensão **17.6** ("seguir para simulado / colocar que não era pedido"): na linha do lembrete da lista da coluna também 🧪 Seguir pra simulado e 🚫 Não era pedido (abre o cartão já no "por quê?", `mpPop` + `mpNeAbrir`); cartão que já andou (`tipo av`) = ⏩ Avançar.
- v115.3146 ("qnd for noticia da eae, eu quero saber" — Revista **Eae Máquinas**, eaemaq.com.br): o robô `noticias-scraper` **v7** (deploy direto no Supabase) lê também o feed RSS do WordPress da Eae (`/feed/`: título, link, pubDate, categoria e a foto do 1º `<img>` do content:encoded), fonte "Eae Máquinas", junto com a Revista M&T (as duas em paralelo, uma falhar não derruba a outra; `debug.mt`/`debug.eae`). No PF elas entram no banner principal como as da M&T. Testado pelo `net.http_get`: 10 notícias da Eae com foto.
- v115.3147 BUG ("ta certo isso pra vc? to no macbook" — abas da Órbita com o 📊 Resumo cortado na direita): a linha das abas rolava de lado e o Mac esconde a barra de rolagem. Agora as abas quebram linha (`flex-wrap`, no `pfOrbAbasHtml`).
- v115.3148 BUG ("Visualização vc não viu que está pra cima? sou bem detalhista"): na linha das abas da Órbita o 👁 (sem o seletor de emoji) ficava mais alto. Agora o ícone fica numa caixa fixa de 16 px e cada aba tem altura fixa (38 px) com o texto centrado (`pfOrbAbasHtml`); 👁 virou 👁️.
- v115.3149 BUG ("coloquei para abrir a ficha do cliente e abriu assim com essa parada no meio" — painel 📖 Pedidos pelo catálogo da barra de notificações por cima da ficha do CRM): `pfCrmAbrir` fecha o `#pfAvisosPainel` antes de abrir.
- v115.3150 + extensão **17.7** **ícone do CRM** (Vitor mandou 3 ícones "CRM" → "vamos no 2… muda todo e qualquer ícone de crm para esse"): `icons/crm.png` (PF) e `extensao-whatsapp/icones/crm.png`. PF: `pfCrmIco(px)` (ao lado do `pfCrmAbrir`) nos botões que abrem o CRM — "🤝 FICHA (CRM)"/"🤝 Ficha" viraram ícone + "CRM" (cotação A/B, painel do cliente, pesquisa, barra de notificações, Quadro de vendas, Meus pedidos "Abrir o CRM do cliente"). Extensão: `crmImg(px)`; rodapé "CRM no PF", botão 'ficha' da coluna/barra (`icoHtml` com k 'ficha' = sempre o ícone novo, em qualquer estilo), 📒 da coluna (relatório do CRM), "Foi pro CRM", "Abrir o CRM completo", menu da conversa/Chrome "Abrir o CRM do cliente". Botão novo que abre o CRM → usar `pfCrmIco`/`crmImg`.
- v115.3151 BUG ("foda aparecer 2 vezes hein" — 💰 Preços dos fornecedores do 148909A1: PAVONI R$ 4,98 da solicitação SOL-0088 e o mesmo da cotação 1505599 lançada pelo WhatsApp): `pfFpJuntarIguais` (no `pfFpIdx`, depois do `pfFpExtras`) junta mesmo preço (±1 centavo) + mesmo fornecedor (`pfFpMesmoForn`: fid igual, nome igual/começa com o outro sem LTDA/COMÉRCIO…, ou 1ª palavra igual com 4+ letras) + até 15 dias = 1 linha; fica a com mais informação (prazo, quem cotou, nº) e embaixo "✔ também em solicitação SOL-0088" (`pfFpOrigemHtml` → `pfFpOrigemHtmlTambem`).
- v115.3152 BUG ("não tinha mudado a descricao para cj?" — Alt+B da extensão do 66570 mostrava "CUBO DE RODA"): a descrição CJ salva no catálogo/ficha só era aplicada nos itens da cotação. `pfCjDescDoCod(cod)` (= `pfCjDescMelhor` quando o código é CJ) agora vale no Alt+B da extensão (`pfExtAltBReal`, campo desc) e no card do Alt+B do PF.
- v115.3153 + extensão **17.8** ("se não tiver foto, que tal colocarmos o desenho se tiver?" — Alt+B da extensão do 66570): peça sem foto ganha o DESENHO do catálogo do 📖 com o anel laranja no número dela (`pfExtAltBDesenho` no `pfExtAltB`: `pfCatEnvLugares`, canvas 1100 px JPEG data: → `x.desenho` {img,nome,marcado}); extensão mostra o bloco `.ab-des` (clique = ampliar no visualizador `fvAbrir`, dá pra mandar pro cliente) e embaixo o "📷 Pôr a foto". Simulador com o caso 66570.
- v115.3154 (1) (catálogo TLB1: "não seria melhor eu clicar em um item de kit na lista e ele deixar marcado só os itens que o compõe?"): clicar em qualquer lugar da linha do catálogo acende no desenho; num KIT ficam acesos só o nº dele, as peças com nº que vêm dentro e os SÍMBOLOS das peças sem código (quadrinho laranja `data-ksim`), o resto apaga (opacity .12); clicar de novo no mesmo kit volta tudo (`window._pfCatKitSel`, `pfCatEnvNum`). A posição dos símbolos vem do PDF: `pfCatSimbLerPagina` guarda o centro de cada grupinho por kit (`K.pp`) e os números do texto (`numsTxt`); `pfCatSimbPts` converte pra fração da imagem com uma reta por eixo calibrada pelos próprios números (texto × `g.nums`) → `kitsSimb[].pts` (o `pfCatSimbJuntar` passa os pts pros kits conferidos). Catálogos já gravados relidos 1x (`kitsDetV` 3154, `pfCatKitsDetMigrar`, navegador do Vitor). (2) BUG ("não foi essa que coloquei" — 066570): a atualização das fichas criadas pelo catálogo (`pfCatEnvMandarAplic`) trocou a descrição que ele tinha posto. Agora só troca se a descrição ainda é a que o catálogo pôs (`f.descAuto`); mexida à mão no cadastro (`descMao`, gravado no `cadSalvarProdutoV2`) não muda mais. `pfDesc3154Restaurar` volta o 066570 pra "CJ CARCACA CUBO DE RODA - EIXO TRASEIRO" (1x, flag `pf_desc_3154`).
- v115.3155 BUG ("o que quer dizer veio do erp mesmo?" — linha do tempo do CRM com "26/04 21:00 · Pedido ERP-140593 · 1 item"): pedido ERP = importado pelo 📥 Importar vendas do ERP (relatório do JBoss, só o total → "1 item"). A data vinha só com o dia ("2026-04-27") e era lida como meia-noite UTC = 21:00 do dia ANTERIOR no Brasil. `pfVErpDataIso` grava "…T00:00:00" (meia-noite daqui) e o `pvLoad` acerta 1x os já importados (tsMod). Linha do tempo mostra "📥 do JBoss · só o total".
- v115.3156 (print do ✏️ Descrição da peça do catálogo: "quero qnd eu fizer alguma alteração já muda em tudo" + "ter algo que eu dê uma conferida em todos itens que estão mudando" + "colocar exemplos lá na parte de substituição de descrição para eu nunca fazer errado"): depois do 💾 do `pfCatEnvTradGravar` (que já muda todos os catálogos) abre a conferência `substCadAbrir(so)` só com o que ESSA alteração muda no cadastro — fichas do mesmo código = descrição nova, as outras = só a regra digitada (`pfSubstSoDepois`, `substCadCalc(so)`); tudo marcado (Triex, mexidas à mão e linhas de Aplicações), z 100110, "Não trocar no cadastro" / "✅ Trocar N"; gravado = `descMao` (o catálogo não troca de volta). Nada a mudar = aviso de sempre. Tela Substituições de Descrição ganhou a caixa "❓ Como funciona — exemplos pra não errar" (`pfSubstExemplosHtml`: Contém JOGO→JG, SHIM→CALÇO, ⚠ COMPLETA→vazio, Começa com PARAFUSO, Exato). Capturas `docs/referencias/substituicao-conferir/`.
- v115.3157 ("o que quer dizer q falta marcar 9? já coloca ? explicando"): botão "?" (`pfCatFaltaAjudaBtn` → `pfCatFaltaAjuda`, pfAlert com a explicação: número da lista sem o círculo no desenho, pra que serve, como resolver, quando ignorar) nos 2 avisos "⚠ Faltam marcar" do catálogo. E kit mostrado só pela LEGENDA dos símbolos (● = 9, `kitsSimb` sem tab) não conta mais como falta (`pfCatEnvNumsKitSimb` no `pfCatEnvNumsFaltam`) — no Carraro esses números não existem no desenho.
- v115.3158 **🔍 Ficha da tela + ▶ Apresentar** (Vitor: "todas as funções que a tela de cotação tem… quantos pedidos fiz só nela… peculiaridades" + "pra quando eu quiser mostrar pra alguém" + "juntar as funções do whats"; A + B, a mais leve): no 📈 O tamanho do PF botões "🔍 Tela por tela: Cotação" (`pfFichaAbrir(k)`, tela `#pfFicha` z 10050: funções, ⭐ peculiaridades, pedidos seus nela e desde quando, gráfico por mês, lista por parte com filtro "só ⭐") e "▶ Apresentar" (`pfFichaShow(k)`, tela cheia `#pfFichaShow`, capa + 1 tela por parte + fecho, ← → espaço Esc). Itens em `PF_TELAS_FICHA` {k:{ic,nome,sub,grupos:[[ícone,nome,[[nome,o que faz,versão,1=⭐]]]]}} (Cotação = 66 funções, 38 ⭐, WhatsApp junto). Pedidos por tela = `telas` do `scripts/pf-numeros.py` (`TELAS` regex no assunto do commit; cotação 447). **Tela nova na ficha → entrada no PF_TELAS_FICHA + regex no TELAS.** Próximas: outras telas, capturas, PDF.
- v115.3160 **4 funções novas da cotação** (prévia `docs/referencias/cotacao-4-novas/` → "e já vamos incluir essas coisas no PF"; bloco antes do `vendasRefresh`, que chama `pfCotNovasTodos`):
  ① **🗂 item sem ficha guardado**: item sem ficha (`pfSfEhSemFicha`: saldo null, sem marca interna/daFicha) grava no log só-acrescenta **`pfSemFichaEventos`** (PF_SYNC_KEYS + logKeys + PF_IDB_TRANSP + rótulo; id `sf|<cotação>|<código só letras+números>`, quem/cliente/qtd/data) — etiqueta "🗂 guardado / cotado Nx antes" na cotação, "📜 Esse código já foi cotado antes de ter ficha" na ficha do produto (`pfSfFormHtml`, lê o #prodCodigo) e no Alt+B (`pfSfHistHtml`). Saiu do PF_FUNC_IDEIAS.
  ② **⚠ saldo menor que a quantidade**: status "⚠ SÓ 4 DE 10" nas 3 visões (`pfSaldoParcial`/`pfSaldoParcialBadge`), `vendasItemPrazo` = "4 IMEDIATO · 6 A CONSULTAR" com o "4 IMEDIATO" grifado no PDF; pedido com `it.origem.sem` > 0 (pvOrigemItens) vira linha `pedFalta` em Vendas perdidas como falta de saldo (`pfVpFaltasPedido`; conta no "perdido por falta de saldo", Gestão e Mesa, não no % do vendedor). Comprado fora (mapa) não conta.
  ③ **🔁 3 dias = 1 vez**: `pfVpJuntar3d` (fim do `pfVpAnalisar`) junta o mesmo cliente + mesmo código (qualquer marca) em até `PF_VP_JUNTA_DIAS`=3 dias; fica a linha vendida (senão a aberta/última) com `juntas` ("🔁 junto com cot. X"). Nº de cotações do vendedor não muda.
  ④ **🔒 Contratos**: lista **`pfContratos_v1`** (3 listas da sync + rótulo, lápide `del`) {cli,k,nome,ate,itens[{cod,qtd,marca}],obs}; card em Vendas (`_contratos` → `pfCtAbrir`/`pfCtEditar`, só gestor+). `pfCtAplicar` (no vendasRefresh): cotação de OUTRO cliente = `it.saldo` = livre (bruto em `it.saldoBruto`, `it.contratoRes` → etiqueta vermelha "🔒 N reservados"); dono = `it.contratoMeu` (verde). Reserva não diminui sozinha com as vendas; contrato vencido (`ate`) para de valer.
  Decisões que tomei sem o Vitor (avisar): junta pelo código só letras+números; contrato reserva QUANTIDADE; pedido parcial também conta o que faltou.
- v115.3162 ("eu poder mudar algo para peculiaridades e tirar. pq tem coisas que são básicas"): na ficha da tela (🔍 Tela por tela) cada função tem a ⭐ clicável (só admin, `pfFichaPecPode`) → `pfFichaPecToggle` grava em **`pfFichaPec_v1`** {por:{"tela|nome da função":1|0},ts} (3 listas da sync + rótulo; igual ao padrão do PF_TELAS_FICHA = apaga a troca). `pfFichaEhPec(k,it)` vale na contagem, no filtro "só ⭐" e no ▶ Apresentar. Imagens por função: ainda NÃO.
- v115.3183 ("cotação do concorrente da LNG… a IA vai entender que o código mesmo está na descrição e o do código é conversão?" — orçamento ABMBHN: CÓDIGO 41-571, descrição "3-53-2401 - PONTEIRA CARDAN"): o `pfPcCodsDesc` PULAVA a 1ª palavra da descrição (feito pro jeito da Sorocard "TERMINAL CÂMBIO - 500-3992") e o 3-53-2401 se perdia. Agora descrição que COMEÇA com código + " - " = só esse código (cruzeta/monta com depois, 5-273X, fica fora); sem código no começo = como antes. `PF_PC_PROMPT` manda copiar a descrição inteira com o código do começo e diz que (IMPORTADO)/(NACIONAL) não é marca. A conversão (LNG 41-571 na ficha 3-53-2401) sai com a linha só se marcar 🏭 fabricante LNG ou a marca.
- v115.3184 ("quero" — criar a ficha quando o código está só no estoque): no gravar do 💲 Preço do concorrente (`pfPcConvGravar`), código da descrição (`pfPcCodsDesc`) sem ficha no cadastro mas na planilha do estoque (`vendasFichasDoCod`) = cria a ficha (marca com saldo, descrição do estoque, `criadoDe:'preco-concorrente'`) e põe a conversão; aviso "📝 N fichas criadas do estoque" (`window._pfPcFichasNovas`). Código que não existe em lugar nenhum não cria nada.
- v115.3185 ("pq tem preço sem virgula?" — 💲 Preço do concorrente com 162 e 169,36): o preço lido pela IA (`pfPcLerArquivo`) vira sempre "162,00" / "1.500,00" (pt-BR, 2 casas); "169.36" da IA = 169,36.
- v115.3196 ("na vdd isso aqui teria q ser. Sai do cliente né?… ele vai fz essa anotação somente qnd sair"): no resumo do cliente das 📍 Visitas o botão "▶ Entrei no cliente" virou "🎤 Saí do cliente · contar a visita" (mesmo `pfVisEntrar`).
- v115.3197 + extensão **19.1** **🪐 Órbita do cliente no WhatsApp** ("colocarmos alguma coisa aqui para abrir a órbita… só para eu ver onde esse cliente está. Pois é um cliente que eu nem lembro" → prévia → "manda bala"): na faixa `#pfwa-fx` parte ÓRBITA com 🪐 "onde ele está" (só quando `resp.resumo.nivel>=1`; `CFG.orb`/`CFG.orbSempre` no ⚙️) → janelinha `#pfwa-orb` (`orbAbrir`/`orbPos`, padrão pfUi, Esc/clique fora) → acao `orbCli` → `pfExtOrbCli(k)`: o PF desenha a mini-órbita num canvas (520×170, todos do `pfOrbDados` apagados, ele aceso com anel laranja e nome; fora da órbita = na borda) e manda o PNG data: + linhas (onde está, comprava, o que mais levava pela `pfNcFamilia`, linha/tipo/cidade, cotações 90 dias, tamanho = posição pelo valorAno). Botões CRM e 🪐 Abrir a Órbita no PF (acao `orbAbrir` → `pfExtOrbAbrir`: tela inicial + busca da Órbita nele). Simulador com mock `orbCli`.
- v115.3198 ("no celular ficou péssimo… vamos começar só por essa função do representante"): no CELULAR (≤ 700 px, `pfEhCel`) o PF abre sozinho nas 📍 Visitas externas depois do login (IIFE perto do `pfExtVerifHash`; `?pftela=visitas` também abre); a tela ocupa tudo, por cima do dock e das notificações (z 70, sem `pfTelaCheiaEsq`), cabeçalho quebra linha, campos 16 px (o iPhone não dá zoom). BUG junto: o dock (465 px) e a tela de login alargavam a página no celular e empurravam tudo pro lado — `<style id="pfCelLargura">` (overflow-x hidden, dock com rolagem própria). O resto do PF ainda NÃO foi feito pro celular.
- v115.3199 (Cardan JR não aparecia na busca das 📍 Visitas logado como VITOR LIMA → "para testar"): `pfSoDonoEu` vale também pra vitor.lima@triexpecas.com.br — as duas contas do Vitor veem os 171 clientes do backup (`soDono`); os outros usuários continuam sem ver.
- v115.3200 ("desfaz. melhor"): DESFEITO o da v115.3199 — os clientes do backup (`soDono`) voltam a aparecer SÓ pro vitoregee@gmail.com.
- v115.3201 ("coloca vitoregee@gmail.com como representante de todos meus clientes para teste"): `pfRepTeste3201` (9 s depois de cada pull, 1x por navegador, flag `pf_rep_teste_3201`, só no do vitoregee): cliente real do Vitor (vendedor vitoregee/vitor.lima pelo cadastro ou pelos pedidos, `pfVendMesmo`) SEM representante ganha `representanteEmail`=vitoregee@gmail.com. Pra desfazer depois: tirar o representante desses clientes.
- v115.3202 BUG ("mudei de item e vai mudar de tudo isso? fiquei confuso" — conferência do ✏️ Descrição da peça com 116 linhas, quase todas com o antes IGUAL ao depois): espaço duplo/no fim, acento decomposto ou caractere invisível contava como mudança. `substCadCalc` compara por `pfSubstIgual` (`pfSubstNorm`: NFC, sem invisíveis, espaços juntos, maiúscula) — só aparece o que muda de verdade.
- v115.3204 + extensão **19.2** **📖 Abrir no catálogo ›** (prévia `docs/referencias/altb-abrir-catalogo/previa.png` → "manda bala"): no Alt+B da extensão, embaixo do nome do desenho do catálogo, link "📖 Abrir no catálogo ›" (`.ab-catl`, data-ab `cat`) e o mesmo no ⋯ Mais (só quando a peça tem desenho) → acao `altbCat` {catId,gid,n} (do `x.desenho` do `pfExtAltBDesenho`) → `pfCatAbrirDe(id,gid,n)`: fecha o Alt+B, minimiza a cotação, fecha as telas cheias, abre o 📖 Catálogos de peças nesse catálogo e grupo e marca o número da peça (`pfCatEnvNum`). Clicar no desenho continua ampliando. No PF, o bloco do desenho do Alt+B/ficha (`pfCatEnvOndeCorpo`) ganhou o mesmo botão. Junto ("vamos tirar pendencias daqui por enquanto"): `PF_PAINEL_PEND_ON=false` — o painel da tela inicial fica só com Timer + Lembretes (Lembretes ocupam o espaço; o ícone de Pendências do painel recolhido também sai); `true` = volta. As pendências continuam existindo (📦 Meus pedidos, ☀️ Meu dia). Feriados municipais do dia = esperando o Vitor escolher (fonte dos dados).
- v115.3205 (1) ("MARCAR PONTO… se repete, exibir apenas 1, como um grupo"): `pfLembAgrupar` junta lembretes pelo TEXTO (sem acento, pontuação e hora escrita), qualquer repetição. (2) **🎉 Feriados do dia** (prévia `docs/referencias/feriados/previa.png`, opção A): no painel da tela inicial, no lugar das Pendências, `pfFerPainelHtml` (cidades dos clientes em feriado hoje, nº de clientes, "amanhã" e "ver a semana ›"); janela `pfFerAbrir` (8 dias, ✔ conferido/desmarcar `pfFerMexer`, ✕ não é feriado → `nao`, ✏️ `pfFerEditar`, 🔎 `pfFerPesquisarFaltam` = IA com web_search `pfFerIA`, 8 cidades por vez, as com mais clientes primeiro). Nacionais = `pfFeriadosNac`, estaduais = `PF_FER_EST` (só estados com cliente), municipais = **`pfFeriados_v1`** {por:{'CIDADE|UF':{lista:[{d:'MM-DD',n,conf}],pesqEm}},nao:{'AAAA-MM-DD|chave':1},ts} (3 listas da sync); municipal da IA = "? conferir" (conf 0). Cidades = cadastro de clientes reais (`pfFerCidades`). `pfFerDoCliente(cad)` → aviso 🎉 na caixa de avisos da cotação e etiqueta no 📋 Resumo do cliente do WhatsApp. Só gestor+/Vitor mexe (`pfFerPode`). A lista de estaduais foi montada de memória — corrigir pelo ✕ se algum estiver errado.
- v115.3206 (1) ("como vou confirmar se é feriado? a IA que tem que confirmar"): feriado municipal só entra se a IA confirmou em fonte oficial (prefeitura, câmara, lei) — guarda `fonte` (link "municipal · fonte ›"), sem "? conferir"/✔ conferido; a pesquisa roda SOZINHA 1x por dia no navegador do vitoregee (`pfFerAutoTick`, flag `pf_fer_auto`, cidades nunca pesquisadas ou há 330+ dias); o botão virou "🔎 Pesquisar agora". (2) ("bom colocar data das notícias e fonte"): lista de notícias da home (`pfCategoriasRender`) mostra "fonte · data" embaixo do título. (3) ("baixa os logos das marcas e coloca"): o servidor daqui NÃO alcança a Wikimedia, então o NAVEGADOR baixa — `pfLogosBaixar` (28 s depois de abrir): pra cada marca das histórias e das notícias sem logo guardado, tenta o `logoUrl` do json e, se falhar, procura "<marca> logo" na API da Commons (`pfLogoCommonsAchar`, título com LOGO + nome); vira PNG 360 px (`pfLogoImgDataUrl`) em `pfMarcaMidia_v1.por[id].logo` (`logoAuto:1`, compartilhado). Tentou e não achou = tenta de novo em 7 dias (`logoTent`). Não deu pra testar o download aqui (Wikimedia bloqueada no servidor).
- v115.3210 ("feriado vazio. ta certo?"): o quadro 🎉 Feriados hoje vazio não dizia se a IA já tinha pesquisado. Agora embaixo do "Nenhum feriado" vem `pfFerStatusLinha` (N de M cidades pesquisadas, "A IA está pesquisando: cidades X de Y…" via `window._pfFerProg`, falta a chave / roda no computador do Vitor, último erro `pfFeriados_v1.ult`). `pfFerAutoTick` só marca o dia (`pf_fer_auto`) quando a pesquisa termina sem erro (antes um erro travava o dia calado), confere a cada 30 min e começa 45 s depois de abrir; `pfFerPesquisarFaltam` devolve true/false.
- v115.3221 + extensão **19.9** (5 pedidos de 08/12): 1) Alt+B da extensão — "📋 Colar a foto" sem permissão de ler a área de transferência abria a janela de arquivo: agora pede Ctrl+V
  (manifest com `clipboardRead`); foto que existia e sumia ("esse item tinha foto" — 212279-1X): `pfExtAltBFotos` procura também em TODAS as famílias do Cardan (código, substitui, similar,
  equivalentes) e nas fichas com o código como conversão. 2) Conversa que a LISTA não reconhecia (só nome, sem telefone — "Rafael Felipe - Ricambi (332)" sem cidade e com as etiquetas do WhatsApp):
  cliente achado com a conversa aberta (`pfExtQuem`) fica lembrado pelo nome (`pf_wa_nomek`, `pfExtNomeKGuardar`/`pfExtNomeKDe`, usado no `pfExtAcharK`); etiqueta nativa escondida em toda conversa
  (`etqNativaEsconder`). 3) Catálogo: "Vem no kit"/"Composto por" viraram tabela Nº | Código | Descrição | Qtd (`pfCatKitTabHtml`). 4) 🧾 Ler como pedido de compra (`pfExtPedLer`) aceita planilha
  (XLSX/CSV, vira texto pra IA) e Word. 5) 📍 Visitas: filtro de REGIÃO (`pfVisRegiao`: Grande São Paulo pela lista da região metropolitana `PF_VIS_RMSP`, resto pela região administrativa
  mais perto da sede `PF_VIS_REGIOES`, fora de SP = o estado) e de GRUPO (`pfVisGrupos`), grupo + região no cartão e o grupo no cabeçalho do cliente. Zonas da capital (leste, sul…) ainda NÃO.
- v115.3222 ("PQ AQUI NÃO MOSTRA COM OS ITENS SELECIONADOS IGUAL NO CATALOGO?" — desenho do 146260 no Alt+B da extensão): `pfExtAltBDesenho`, quando a peça é KIT, marca também os números do `kitInclui` (anel mais claro) e os símbolos das peças sem código (`kitsSimb[].pts` com pos = nº do kit, quadradinho laranja), igual ao clique no kit no catálogo.
- v115.3223 ("diminui a altura dessa faixa azul. pela metade"): cabeçalho escuro da tabela de itens da linha aberta na lista de Cotações com padding 2px (era 8px) — metade da altura.
- v115.3224 BUG ("continua a mesma merda"): a regra `#vendasListaTable thead th{height:56px}` (v115.1883) valia também na tabela de itens da linha aberta — `#vendasListaTable table thead th{height:auto}` libera; agora o padding 2px da 3223 vale.
- v115.3225 + extensão **20.0** BUG ("ta no lugar errado" — filtros do Menu do PF em cima da caixa "Pesquisar" do WhatsApp): no WhatsApp de hoje o título "WhatsApp" fica FORA do `#side` (e pode ser desenho) e o `menuTituloEl` caía no reserva (`#side` top + 30 = a pesquisa). Agora procura o título na coluna toda, acima da caixa de pesquisa (`menuBusca`), também em svg/img com nome WhatsApp; sem achar, fica 30 px acima da pesquisa.
- v115.3226 BUG ("kd o card do whats?" — Ferramentas sem o 💬 WhatsApp): com a config compartilhada `pfCardGruposCfg_v1` da área, grupo padrão que sumiu dela (cards arrastados pra outro grupo) não voltava. `pfCgGrupos`: grupo do `PF_CARD_GRUPOS` que não existe na config volta com os cards dele que não estão no `fora` (tirados dos outros grupos). Não deu pra ler a config dele no servidor (Supabase não conectou) — se continuar sumido, pode ser o 👁 escondido no grupo.
- v115.3227 ("fui gravar o áudio do representante mas pediu api… do celular?"): a chave da transcrição (`pf_stt_cfg_v1`) agora vai no `PF_SYNC_KEYS` (por conta; pull = a mais nova com chave vence) e `pfSttCfgSet` sobe na hora — guardou no computador, chega sozinha no celular (a que já estava só no computador sobe 1x 20 s depois de abrir). Nas 📍 Visitas, sem chave aparece "🔑 Pôr a chave aqui" (`pfSttCfgAbrir`) no aviso. Cada usuário (representante) tem a sua conta: precisa pôr a chave 1x na conta dele.
- v115.3228 BUG ("ta certo gastar tanto assim com a busca de feriados?" — 6 chamadas de 200–660 mil tokens no Opus em 08/12, ~R$ 45): `pfFerIA` agora usa o Sonnet (`claude-sonnet-5-5`), 3 cidades por vez, web_search max_uses = cidades+1 (máx. 4), max_tokens 3000, no máx. 2 voltas; `pfFerPesquisarFaltam(btn,lim)` para no 1º erro; `pfFerAutoTick` marca o dia ANTES de rodar (erro não tenta de novo no mesmo dia) e pesquisa no máx. `PF_FER_AUTO_MAX`=6 cidades por dia. O botão "Pesquisar agora" continua fazendo todas.
- v115.3229 + extensão **20.1** BUG ("fui no botão de colar foto e abriu para eu procurar arquivo" — Alt+B da extensão): o print era de extensão antiga (até a 19.8 o Colar abria o arquivo quando não conseguia ler). Na 20.1, se o WhatsApp barrar o `navigator.clipboard.read`, cola por `document.execCommand('paste')` numa div escondida (`abColarExec`, usa a permissão clipboardRead); sem conseguir, pede Ctrl+V.
- v115.3230 + extensão **20.2** **🚜 Peças da máquina no WhatsApp** (prévia `docs/referencias/altb-maquina-cardan/previa.png` → "deixa tbm a opção de abrir no pf" + "qnd eu colocar algum componente tbm" + "preciso desse monta com"; captura `feito.png`): no Alt+B da extensão, "ver peças ›" numa máquina ou série abre na janela do Monta com (`mcAbrirMaq`, `mcCab`, abas `mcAba`) a lista → acao `maqPecas` → `pfExtMaqPecas` (abas 🔩 Cardan `x.ccG` · ⚙️ Por componente `x.dirComp` · 🧩 Componentes = séries ligadas (vedação primeiro) · 🔧 Manutenção `pmPecasDa`; série = só as peças dela); marcar → Pôr na cotação / conversa / copiar; "‹" volta pra busca, "abrir no PF ›" no cabeçalho e "PF ›" em cada linha do Alt+B (`maqpf`/`seriepf`). Botão "🔗 Monta com" sempre nas peças de cardan; o Monta com procura também pelos outros códigos do MESMO card (`pfItemCardMcLista`) e SPL90 = SPL-90 = SPL90X = SPL90-1X (`ccCruzBase`).
- ANOTADO (09/12/2026, NÃO feito — Vitor: "não precisa fazer agora. faz depois. Mas aqui os códigos exibidos precisam ser preferencialmente os Spicer" — print da página da máquina, tabelas de cardan com 41-211/801020/801046 LNG):
  nas tabelas do cardan da máquina (`maqCardanHtml`) e na lista de peças do WhatsApp (`pfExtMaqPecas`) o código principal tem que ser o SPICER — usar também o `pfCcSpicerDe` e o LNG vai pra "outros códigos".
- v115.3234 + extensão **20.4**: 1) **📂 Fotos da pasta da Encopel** (OneDrive "Produtos Sem Marca - 1500x1500" da Camila: "qnd eu digitar a peça, no alt+b… ver se tem fotos dele ai? E se tiver ja salvar e deixar na ficha"
  + "deixa só qnd eu pedir uma a uma" + "isso desconsidera os zeros"): botão "📂 Procurar foto na pasta da Encopel" no Alt+B do PF (`pfFotoPastaBtnHtml` → `pfFotoPastaAbrir`) e no ⋯ Mais do Alt+B da extensão
  (`AB_MAIS` 'pasta' → fundo `abrirUrl`, só sharepoint da Encopel) → abre `PF_FOTOS_PASTA_URL#pfcod=<código>`. Content script novo **`onedrive.js`** (encopelgtxe-my.sharepoint.com): lista a pasta pela API REST do
  SharePoint com o login dele (`GetFolderByServerRelativePath`, cache 30 min; sem API = nomes da tela), código do arquivo = nome sem extensão/" (n)", só letras+números SEM zeros na frente (00.245897 = 245897,
  000.050147 = 50147; `pfFpzN` no PF), caixa padrão pfUi com as fotos (marcar; "✔ já na ficha" pelo `p.fotosPasta`), "📷 Pôr N na ficha do PF" → JPEG 1200 px → acao **`fotoPasta`** → `pfExtFotoPasta`
  (`pfFotoPastaAcha`: ficha do cadastro ou estoque, zeros ignorados; grava pelo `pfExtAltBFotoGravar` — sem ficha e no estoque cria — e guarda o nome em `p.fotosPasta`). Só baixa o que ele pede (nada em massa — T.I.).
  API do SharePoint real NÃO testada (testado com página falsa). 2) **Spicer primeiro nas peças de cardan da máquina** (o anotado acima): `maqCcPrinc` — grupo sem peça Spicer usa o código ligado pelo
  `pfCcSpicerDe` (cache 60 s `_maqCcSpMemo`); o de outra marca vai pra "outros códigos". Vale na página da máquina e na lista 🔩 Cardan do WhatsApp.
- v115.3235 BUG (lista 🔩 Cardan da MERCEDES-BENZ 1620 no WhatsApp: "ctza q essas peças não têm em estoque?" + "801020 = 5-438X, 801031 = SPL90" + "41-087 o número Spicer é 90-53-11"):
  1) o estoque era conferido só pelos códigos LNG do card — `maqCcOutrosCods(g,p)` junta as outras peças + equivalentes (menos ORIGINAL) + conversões de todas (até 14) e vale na lista do WhatsApp e no SALDO da
  página da máquina (mostra "código marca" de onde veio). 2) `pfCcSpicerDe` junta TODOS os candidatos Spicer (mesmo card, card Spicer que cita/é citado, equivalente SPICER/DANA/ALBARUS, código citado no estoque como
  Spicer) e escolhe com saldo > no estoque > tem card Spicer > ordem (antes: o 1º — 41-087 dava 5-53-271). Vale também no Alt+B.
- v115.3231 + extensão **20.3** (prints do catálogo e do Alt+B do 130195: "o 3 vai no 2… não sei se está claro" + "mostrar em qual eixo está aplicado… imagem de outros catálogos/eixos tbm" + "não está informando que essa engrenagem vai no kit 452093"): 1) texto do kit no catálogo (`pfCatEnvKitSelo`): o CJ diz "🧰 CJ · dentro vem N peças" + tabela "Dentro deste CJ (nº X) vem"; a peça diz "↳ vem dentro do CJ nº X (código)". 2) **página de explosão** (`pfCatExplKits`, no `pfCatEnvLoad`): grupo sem título "Página N" com o item 1 = CJ/KIT/JG/CONJ/ASSY e 3–12 peças = as outras vêm dentro dele (`kitInclui`/`kitPai` com `kitExpl`/`kitExplPai`; só quando ninguém do grupo já tem kit). Eixo 20.09 ref 457021 Página 8: 130195 vem no CJ 452093. 3) Alt+B da extensão: `pfExtAltBDesenho(cods,true)` devolve TODOS os lugares do 📖 (até 6, `x.desenhos` {img,cat,ref,grupo,n,kitDe,catId,gid}) mesmo com foto; `x.kitDe` (`pfExtAltBKitDe`) → faixa "🧰 Vem dentro do CJ X" e bloco "📖 Aplicado em N desenhos de catálogo" (miniatura amplia todas, "abrir no catálogo ›" por lugar). Com 1 desenho só e sem foto, fica o desenho grande de antes.
- v115.3232 ("Para o Roberto quero que apareça dados reais, de clientes, mas só clientes que ele esteja como representante. inclusive na órbita"): `pfSoRepEu()` = cargo `vendedor_externo` sem ser gestor/diretor/admin → `pfModoDemoAtivo` = false (vê o real) e `PF_REP_KEYS` (clientes, cotações, pedidos, títulos, CRM) passam pelo `pfRepFiltrar` na leitura (getItem e pfRawGetItem): só clientes com `representanteEmail` = ele (por código, Código JBoss, razão/fantasia só letras+números, CNPJ, k do CRM) + o que ele mesmo criou (atendente/vendedor/porEmail); `pfRepGravar` devolve o escondido na gravação da tela. `pcVisiveis` não filtra mais por vendedor pra ele (Órbita/Painel). Em 09/12 ele era representante de 1 cliente só.
- v115.3233 **Permissões dentro de Vendas** (prévia `docs/referencias/permissoes-vendas/` → "os três juntos"; capturas `feito-lista.png`/`feito-cartoes.png`): no Gerenciar Usuários → Permissões, seção "Vendas — o que tem dentro" (`.pfVndRow` por card do PF_VENDAS_CARDS, chips 🚫 Bloqueado / 👁 Só ver / ✏️ Pode mexer, `pfVndNivSet`/`pfVndNivPintar`, marca do cargo/★ só pra ele) e "Dentro da cotação" (Ver custo e margem `vnd_custo`, Gerar pedido de venda `vnd_gerarpv`). Por baixo são toggles escondidos `vnd_<card>` (padrão LIBERADO quando não tem valor — `pfPermDef`, usado no cargo/exceções) e `vndro_<card>` (só ver: cotações, pedidos, receber, contratos, visitas). Botão ☰ Lista | ▦ Cartões por área (`pfPermVisao`, localStorage `pf_perm_visao`; cartões = `pfPermCardsPintar` em abas Módulos/Ferramentas/Vendas/Na cotação, clique troca). Valer: `pfVndPode(k)`/`pfVndSoVer(k)` — card some do menu de Vendas, da aba e do ＋; abrir pela função (pfMpAbrir, pfKbAbrir, pfOfRelAbrir, pfDispAbrir, pfGeMenuAbrir, pfCtAbrir, pfVisAbrir, Assistente, pvCriarPedido) avisa "não está liberado"; só ver = gravação da tela nessas listas é recusada com aviso (`pfVndBloqGravar`, a sync passa); sem custo = colunas CUSTO e MARGEM somem da tabela da cotação (`pfVndCustoAplicar`). Card novo em Vendas → linha nova no bloco do painel.
- v115.3236 + extensão **20.5** **🧠 Resumo da conversa pela IA** (Vitor: "muito sem contexto o que tá indo pro CRM… a IA faz uma leitura… salvar o resumo" + "custo bem claro" + "não vamos perder nenhuma informação importante?" + "já quero em todas as conversas passadas" + "faz um teste só em 2 clientes"; prévia `docs/referencias/crm-resumo-ia/previa.png`, Haiku 5.5 + teto R$ 20/mês):
  1 resumo por cliente por DIA = evento `resumo` no `pfCrmEventos` {dia, n = nº de mensagens lidas, res {ignorar,assunto,detalhes,combinado,pendente,clima,proximo,proximoData,codigos[{cod,qtd,obs}],trechos,imp},usd}; id `res_<hash k|dia>_<n>` (mais mensagens = resumo novo, máx. 3/dia, vale o de maior n). Extensão manda as mensagens: ao vivo no `atdTick` (acao `resumoConv`, junto do ⏱️ Atendimento) e na varredura `resVarrer` (⚙️ → 📇 Contatos/📒 CRM: 🧪 Testar em 2 clientes = escolhe pelo nome, 🧠 Resumir todas; acao `resumoEst` mostra o custo estimado antes, gasto ao vivo, para no teto).
  PF `pfResConv` agrupa por dia; dia passado = resume (`pfResProcDia`, fila `pfResFila`); HOJE ao vivo = guarda em `pf_res_pend` (IDB) e o `pfResPendTick` (10 min) resume quando esfriou 2 h ou deu 18:30. IA `pfResIA` = Haiku 5.5 SEM raciocínio (`thinking disabled`), prompt `pfResPrompt` (não inventa, copia todo código/qtd/preço/data) + contexto `pfResContexto` (cotações/pedidos do dia, resumo anterior). Custo REAL pelo `usage` em **`pfResumoCfg_v1`** {on,teto R$,modelo,mes{'AAAA-MM':{usd,n,tin,tout}}} (3 listas da sync; `PF_RES_DOLAR`=5,5); passou o teto = para. Janela: 📒 O que a extensão entende → 🧠 (`pfResCfgHtml`: liga, gasto do mês, barra, teto).
  Linha do tempo: card verde `pfResHtml`; assunto `resumo` (🟡, ou 🔴 quando a IA diz imp 3); no 📋 Básico as anotações automáticas do WhatsApp do mesmo dia (📌 📨 👋 varredura) ficam "dentro" do resumo (contagem embaixo), o 📊 Completo mostra tudo — nada é apagado. Próximo passo com data vira retorno no ☀️ Meu dia (só ao vivo, sem outro aberto).
  Junto (extensão): botão do filtro de grupo na linha do título ("já arruma esse botão"): ícone desenhado no lugar do 🗂 e a barra fica no espaço livre entre o título e os botões do próprio WhatsApp (`menuBotoesWaEsq`), sem passar da coluna.
- v115.3237 BUG ("fui mudar o disco para disco de fricção e mudei de todos os discos… não consigo mudar só de um" — DANA 176/413 e 176/414, Freios: 112.07.610.03 e 734.07.004.02, os dois "BRAKE DISC"): o ✏️ Descrição da peça do catálogo (`pfCatEnvTradGravar`) gravava a tradução pelo TEXTO do catálogo e mudava toda peça com o mesmo texto, até no "Só esta peça". Agora 4 opções: **Só esta peça** = só o mesmo CÓDIGO (em qualquer catálogo, `y.descSoEsta`), **Toda peça com o mesmo texto do catálogo** (grava a tradução, catálogos novos herdam; não mexe em quem tem descSoEsta), e as 2 regras de sempre. Texto do catálogo que aparece em 2+ códigos (`T.nCods`) = aviso laranja e já vem em "Só esta peça"; salvar "só esta peça" num texto assim apaga a tradução fixa dele (`catpdf_traducoes_v1`).
- v115.3238 ("o PF já tem os campos pra preencher no futuro?" — print da aba Impostos do JBoss → "vamos colocar"): bloco recolhível **🧾 Fiscal** na ficha do produto (`pfFiscalFormHtml`, depois do IPI/ST): origem da mercadoria `PF_FISCAL_ORIGEM`, CEST, exceção da TIPI, CST do ICMS `PF_FISCAL_CST_ICMS`, CST + alíquota de PIS e COFINS `PF_FISCAL_CST_PC`, ☑ monofásico, peso líquido/bruto → `prod.fiscal` (`pfFiscalColetar`; tudo vazio = null). Só guarda — nada da cotação usa ainda. Fonte dos dados (XML das notas / sugestão pelo NCM) a combinar.
- v115.3239 + extensão **20.6** (foto à mão do Comtel no 📋 Copiar pro JBoss: "não leu com as regras da case" — "01-E68932" ficou E68932; + "não achei para ler o teste"): `pfCodZeroPad` agora prefere o código COMPLETADO com zero quando ele existe EXATO no estoque (`porRefExata`) ou no cadastro (E68932 = E068932); só fica como veio quando o completo não existe e o que veio sim (R3065). Antes qualquer parecido do como veio segurava. Extensão: 🧪 Testar em 2 clientes / 🧠 Resumir todas / 🔄 Varrer também em ⚙️ Configurações → 📇 Contatos (antes só em Avisos), e pela página de Configurações os nomes e o ok são perguntados NA PÁGINA (config.js) — na aba do WhatsApp a pergunta ficava escondida; `resVarrer(b,teste,nomesArg)`.
- v115.3240 + extensão **20.7** (4 pedidos): 1) BUG ("pq na extensão não encontrou a luva?" — MERCEDES-BENZ 1620): o LNG escreve "MERCEDES … OF1620" (letras da Mercedes coladas) — no `maqCcIdx` as peças de OF1620/L1620/1620E entram também no veículo só com o número (`g.via`, "catálogo diz OF1620" na lista do WhatsApp e na página); `maqCcVeicParse` sem montadora escrita usa a deduzida pelo modelo (`ccMontDaAplic`, só com `certo`). 2) BUG ("luva da 5-438x não achou"): a luva 41-073 cita a cruzeta pelo código LNG 801020 — o `ccMontaComBuscar` agora compara também os equivalentes da peça citada (DANA 5-438X…, menos ORIGINAL) e o caminho inverso usa `ccCruzBase`. 3) BUG ("teste dos 2 clientes só fica carregando"): a pergunta do custo do `resVarrer` abria na aba do WhatsApp escondida atrás das Configurações — `window._pfwaCfgOk` (a página já perguntou) pula o confirm; motor `recentes` aceita `filtro` (só procura o telefone das conversas com o nome). 4) ("como eu zero isso?" — ⏳ pendência): na lista do filtro ⏳ cada conversa tem ✔ (resolver) e "✔ resolver todas" no cabeçalho (`data-flok`/`data-flokall` → `pendTirar`). 5) ("diferença 32310 × 32310B… já cadastra"): `rolDetectarSufixoConicoEspecial` explica o B nas séries 303/322/323 = ângulo de contato maior (~13° → ~20°, e 0,35 → 0,55), mesmas medidas, não intercambiável; 32310 com os números (fontes Schaeffler/Timken/SKF).
- v115.3241 BUG ("na extensão não encontra a luva" — Alt+B do WhatsApp com 5-438X e 5-510X): a luva ESTAVA no Monta com, mas o card do Alt+B da extensão mostrava só as 15 primeiras e os 70 acessórios vinham antes. Agora a lista do Monta com (`pfItemCardMcLista`, PF e extensão) vai na ordem `PF_MC_FAM_ORDEM` (luva, ponteira, pontuva, garfo, terminal, flange de orelha, flange, cruzeta… acessórios no fim) e o card mostra até 4 de cada tipo (`pfMcAmostra`, máx. 24); o "Monta com (N) ›" continua com todas.
- v115.3242 ("e quanto ao teste do crm?"): o 🧠 resumo pela IA rodou em 46 clientes (392 resumos de 21/08 a 09/12, US$ 0,13 ≈ R$ 0,74 no mês). Achado: "CARLOS CANDIS" (colega, vendedor) virou cliente (`r:` dos pedidos) — `pfResConv` agora pula colega 👔 (`pfExtLigadoColega`) e conversa cujo nome/chave `r:` é o nome de um usuário do PF (`pfTrUsuarios`, 5+ letras). Os resumos dele que já foram feitos ficam no log.
- v115.3243 + extensão **20.8** BUG ("só ficou buscando" — 🧪 Testar em 2 clientes pela página de Configurações): o trabalho roda na aba do WhatsApp, que fica escondida atrás das Configurações, e o Chrome quase congela aba escondida (o motor não devolvia a lista). Tarefa longa começada nas Configurações (resTeste, resTodas, crmVarrer, importar, listaMassa, numeros) agora traz a aba do WhatsApp pra frente (`config.js`, chrome.tabs.update + windows.update); o andamento aparece no ⚙️ do painel do PF lá.
- v115.3244 BUG ("TRAVOU AQUI" — página sem resposta na Órbita, console com LONGTASK de 81 s ao buscar RICAMBI): a 🔎 Busca da Órbita (`pfOrbBuscaLista`) chamava `pfOrbDados()` (a órbita inteira: pcMontarDados + cálculo de cada cliente) a CADA letra digitada. Agora guarda a lista 2 min (`window._pfOrbBuscaMemo`).
- v115.3245 ("ta demorando muito ainda" + "coloca o nome da pessoa" — resumo da IA no CRM): 1) `pfOrbDados` guarda o resultado 60 s pelos mesmos filtros (vendedor/segmento/tipo/revenda) e `_pfDadosRev` (`window._pfOrbDadosMemo`; conta real = `pfOrbDadosReal`) e escreve no console "🪐 pfOrbDados levou N ms" quando passa de 300 ms. 2) 🧠 resumo da conversa: o nome da pessoa da conversa (`pfWdPessoa` do nome do WhatsApp) e o do vendedor (`pfNomeUsuario`) vão no pedido à IA (`pfResPrompt(...,nomes)`, "chame pelo nome") e no evento (`e.pessoa`) → título "Resumo da conversa de 07/12/2026 com Fulano (IA)". Resumos antigos ficam como estão.
- v115.3246 ("coloca um campo de busca tbm. no crm… caso queira buscar algum assunto"): campo 🔎 em cima dos filtros da linha do tempo da ficha do CRM (`#pfCrmBuscaIn` → `pfCrmBuscar`, 180 ms, redesenha só `#pfCrmTlBox`): `pfCrmBuscaFiltrar` procura todas as palavras sem acento em título/texto/resumo da IA/códigos/pessoa (`pfCrmEvTexto`), código também só letras+números; buscando = modo Completo (`pfCrmModo`), Esc limpa, outro cliente limpa. Junto: os comentários da v115.3244/3245 tinham ficado com o número errado.
- v115.3247 ("descubra pq ta travando" — console com LONGTASK de 73 s logo depois de a aba do PF voltar pra frente, abrindo o 📒 CRM pela extensão): não reproduziu aqui — com 30 mil anotações, 4.600 pedidos (+115 mil repetidos), LNG e Máquinas, a ficha do CRM, a lista 📒, a Órbita (`pfOrbDadosReal`) e o `pfExtAcharK` ficam abaixo de 0,7 s. Agora o console diz QUEM travou: quadro de 1 s ou mais (long-animation-frame) escreve "🔎 QUEM TRAVOU (N ms, tela X): função Nms ← quem chamou @posição" e trava de 2 s ou mais escreve "🔎 TRAVA DE N s — … o que você fez antes: …" (sem nome de função = provável janela do navegador alert/confirm/prompt). Próxima trava: pedir o print do console com essas linhas.
- v115.3248 (log novo: trava de 72 s logo depois de "Aba voltou pra PRIMEIRO PLANO", 404 do portal logo depois; o log era de versão antes da 3247, sem as linhas 🔎): ao voltar pra aba roda o `pfSyncPull`. Agora cada chave do forEach de merge é medida (`_pfPullUmaChave`) e as que passam de 400 ms saem no console "🐌 SYNC — chaves que demoraram pra juntar: …" (+ `pull_chave_lenta` no diagnóstico), e a gravação de cada merge da worker que passa de 400 ms também ("🐌 SYNC — gravar X levou N ms (KB)"). Próximo log com 🔎/🐌 = culpado.
- v115.3249 BUG ("faz um tempo q nao acesso desse note. pq aparece os icones antigos. acaba com isso de uma vez"): os ícones escolhidos só chegavam no fim do pull completo e o navegador mostrava os guardados (velhos) ou os padrão. Agora `pfIconesPuxarRapido` (começo do `pfSyncPull`, 1x por abertura) busca SÓ `pfIconOverrides`/`pfIconeCor` de todas as linhas da empresa, junta pelo ts e aplica; os ícones do dock, da `#pfSidebar` e da barra de notificações `#pfAvisosRail` ficam escondidos até isso chegar (`pfIconesProntos` só depois do servidor; reserva 20 s no `<head>`).
- v115.3250 BUG ("no cel ainda está abrindo assim e só depois conserta. Arruma de uma vez" — iPhone mostrava a tela inicial espremida antes das 📍 Visitas): a capa do celular (`pfCelCapa`) só entrava depois do login detectado, no fim do arquivo. Agora `<style id="pfCelCapaCedo">` + script no começo do `<head>` (largura ≤ 700, fora de ?f=/monitor) põem `html.pfCelCapa0` antes da página desenhar: tudo do body escondido menos `#pfVisitas`, `#authOverlay` (login) e avisos, fundo escuro com "Abrindo as Visitas…"; sai quando o `#pfVisitas` aparece (ou em 15 s; aí a `pfCelCapa` de sempre segura).
- v115.3251 + extensão **20.9** **🔎 Fotos do site da Perkins** (prints do shop.perkins.com: "no mesmo esquema daquele da encopel… puxar a foto qnd eu quiser" → opção B + "entra só na Perkins"):
  botão "🔎 Procurar foto no site da Perkins" no Alt+B do PF (`pfPerkBtnHtml`, só quando o código tem ficha Perkins ou peça Perkins no estoque, `pfPerkTem`) e no ⋯ Mais do Alt+B da extensão (item `perkins`, só com marca PERKINS) →
  abre `https://shop.perkins.com/#pfcod=<código>` (fundo `abrirUrl` liberado pra shop.perkins.com). Content script novo **`perkins.js`**: fora do produto escreve o código na caixa de pesquisa do site (o endereço da busca não é fixo), 1 produto com o código = entra sozinho,
  vários = lista; na página `/product/` confere o SKU, junta a maior foto + as da galeria em volta (`fotosDaPagina`, versão grande do srcset), caixa padrão pfUi com as fotos marcáveis → acao **`fotoPerkins`** → `pfExtFotoPerkins`: sobe em
  `ferramentas-arquivos/fotos-site/perkins_<cód>_…jpg` (sem conseguir baixar = guarda o endereço da foto) e põe SÓ nas fichas com marca/linha PERKINS do código (`pfPerkEh`, código sem zeros/traço `pfFpzN`; outra marca com o mesmo número não é mexida); sem ficha Perkins e com Perkins no estoque = cria (`criadoDe:'site-perkins'`); `p.fotosPerkins` marca "✔ já na ficha".
  Qualquer produto do site aberto à mão também mostra "📷 Fotos pro PF". Foto bloqueada pela página → fundo `baixarImg` (*.perkins.com / *.cat.com). Seletores do site real NÃO testados (o servidor não alcança o shop.perkins.com) — testado com página falsa.
- ANOTADO (03/12/2026, NÃO feito — Vitor: "acho que dá pra tirar esse item… na msg já aparece a paradinha laranja… deixa aí para quando formos mudar algo"): tirar o botão 📄 (com a bolinha laranja do nº de códigos) da coluna do PF no WhatsApp,
  já que o selo 📄 laranja aparece no balão da mensagem. Fazer junto da próxima mudança na coluna da extensão.
- v115.3109 ("pq com um único item está mandando oferecer óleo?" — cotação com 1 engrenagem planetária em 2 marcas, 💡 Ofereça também óleo de eixo "100%"): o `pfOfertaCalcular` só oferece com 2+ peças DIFERENTES do conjunto (`PF_OFERTA_MIN_PECAS`=2; mesmo código/código do cliente em 2 marcas conta 1).
- v115.3110 ("será q a partir de 10 peças?"): o mínimo de peças diferentes do 💡 Ofereça também virou campo em cada regra ("e no mínimo N peças diferentes", `r.minPecas`, padrão `PF_OFERTA_MIN_PECAS`=10) na tela de regras; texto do ❓ Como funciona atualizado.
- v115.3111 ("coloca botão para incluir o item na cotação. pra não ter q decorar o código"): na janela do 🧩 CJ (`pfCjVerEnt`) cada peça com código ganha "➕ Cotação" quando a cotação está aberta (`pfCjCotAberta`) → `pfCjPorNaCot`: põe o código no campo da cotação e chama o `vendasAdicionarItem` (mesmo caminho de digitar: fichas, marcas, regras), qtd 1.
- v115.3112 ("eu tinha mudado lá no catálogo a descrição como CJ. mas aqui tá a mesma merda" — 146260 CUBO DE RODA na cotação): `pfCjDescTodos` (começo do `vendasRefresh`): item da cotação que é CJ no catálogo (`pfCjAch`, com kitInclui/kitCods/kitSemCod e descrição começando com CJ) passa a usar a descrição do catálogo (antiga em `descAntesCj`, `_cjDesc`; mexida à mão depois fica; item em pedido não muda). Info embaixo da descrição no iPad = botão "🏷️ Informações" (por usuário, sincronizado).
- v115.3113 ("veio em descrição. e não a que eu alterei lá" — veio CJ FINAL DRIVE ASSY): a mesma peça está em mais de um desenho/catálogo e o índice (com cache) pegava a 1ª. `pfCjDescMelhor` lê o catálogo na hora e escolhe: ficha da Triex com CJ (memo 15 s) > descrição do catálogo com CJ sem inglês > qualquer com CJ.
- v115.3114: `pfCjDescMelhor` guarda 15 s só as fichas com descrição CJ (`window._pfCjDescMemo`) — não relê o cadastro inteiro a cada redesenho da cotação.
- v115.3117 ("se eu buscar uma conversão, quero que mostre aqui o número principal. Spicer no caso" — Alt+B da extensão com SL06 = Sorocard SL-06, Spicer 03-339XS): `pfCcSpicerDe(cc,cod)` acha o código SPICER/DANA da peça achada nos Componentes Cardan (mesmo card `ccPontChave` > cadastro Spicer em qualquer família que tem o código no código/substitui/similar/equivalentes/conversões > equivalente SPICER/DANA/ALBARUS escrito na peça); o `pfExtAltB` troca o `cod` pelo Spicer (o digitado vai em `codCli` = "achado por"), as marcas/saldo passam a ser os do Spicer quando ele tem ficha. Só no Alt+B da extensão. Sem ligação com a Spicer no cadastro do Cardan, nada muda.
- v115.3118 + extensão **16.3** ("quero poder colar a foto aqui tbm. caso não tenha. para inserir. igual lá no PF" — Alt+B da extensão do 03-339XS com a foto QUEBRADA): o WhatsApp não carrega imagem de outro site → `pfExtAltB` virou async (o antigo = `pfExtAltBReal`) e manda as fotos como data: (`pfExtAltBDu`, 600 px; foto que não baixa sai). Sem foto, o card mostra "📷 Sem foto — colar (Ctrl+V) ou escolher arquivo" (`.ab-fnova`; com foto, quadradinho "📷+" `.ab-fmais`): Ctrl+V com o mouse em cima do card (`abHover`), clique (lê a área de transferência) ou arquivo → acao `altbFoto` → `pfExtAltBFotoGravar`: peça do Cardan = `ccFotoRapidaGravar` no grupo (`ccPontChave`, Spicer primeiro via `ccFotoRapidaAlvo`); senão ficha do produto (`pfExtFotoSite` modo add, sobe no Storage); sem ficha = avisa. ponte.js: altb/altbFoto 30 s. Simulador com o caso SL06. Captura `docs/referencias/whatsapp-menu/feito-altb-colar-foto.png`.
- v115.3119 + extensão **16.4** ("ABRE DIFERENTE NÉ?" — Alt+B da extensão: 210121CR mostrava o estoque SPICER sem foto/catálogo e LR50 mostrava a Sorocard LR-50A "não está no estoque"; o site da Sorocard
  diz REFERÊNCIA 210121CR): o PF não tinha a ligação entre as duas. `pfCcSpicerDe` agora também usa qualquer código citado na peça do Cardan (equivalente/conversão de qualquer marca) que existe no ESTOQUE como
  SPICER/DANA/ALBARUS. E na peça do catálogo sem estoque o Alt+B da extensão mostra "🔗 Ligar a um código do estoque" → acao `altbLigar` → `pfExtAltBLigar`: o código vira `equivalentesExtra` da peça (marca do
  estoque, tsMod, ccSave + pfSyncPush) → buscar um ou outro mostra a mesma coisa (estoque, catálogo e foto).
- v115.3120 BUG ("mas é diferente LR-50 p LR-50A"): buscando LR50 o Alt+B (PF e extensão) e o Monta com abriam direto a LR-50A porque o `pfAltbAchados` também acha o que COMEÇA com
  o digitado (nv 1) e 1 resultado só abria sozinho. Agora só abre direto quando o código é IGUAL (nv 2, só letras+números); "começa com" vira lista de parecidos pra escolher.
- v115.3121 BUG ("leu errado aqui. veja o motivo" — planilha COTAÇÃO CARREGADEIRA.xlsx da Rolimaq no 📋 Copiar pro JBoss: tudo com qtd 1 e "D769970R"): 1) a coluna "Qtde" não era reconhecida como quantidade (regex só `quant|^qtd$`) → `^qtde?\.?$|^qt\.?$` no `lpLerExcelReal` e `vendasLerExcelReal`. 2) a célula do código traz código + palavra ("D76997 OR", "237141 NOR", "3003088 IMP", "592608 3/8") e o espaço era tirado → `lpCodCelula`: 1ª parte com número (4+) e o resto sem 3 dígitos seguidos = só a 1ª parte (também no `pfPlanilhaLinhasTexto`). "KIT TRAVA CONV28000" não tem código (o nº real 000358 está em outra coluna) — o "28000/VONV/TRAVAS" veio de uma correção guardada no Leitor.
- v115.3124 **🦒 Ponteira com pescoço × ⚙️ para rolamento** ("os caras pedem ponta pelo diâmetro de 40mm… preciso saber e lembrar de perguntar se é para rolamento ou não"): nos Componentes Cardan › Ponteiras, filtro "Encaixe" (`ccPontEncFiltroHtml`, `_ccFiltro.encPont` pescoco/rolamento/sem) ao lado do Tipo, etiqueta roxa no card (`ccPontEncBadgeHtml`, admin clica e marca pro grupo todo `ccPontEncEscolher`/`ccPontEncDefinir` → `it.encPonteira` + tsMod) e faixa amarela "💬 Pergunte ao cliente: com pescoço ou para rolamento?" em cima dos resultados enquanto o filtro está vazio. Encaixe `ccPontEncMapa`: marcado à mão > descrição (ROLAMENTO/MANCAL × PESCOÇO) > desenho do catálogo Spicer de medidas (`PF_CC_PONT_ENC_SPICER`: tabela "a" = pescoço, "b"/"c" = degraus de rolamento, 35 códigos). Deduzido pelo desenho — confirmar com o Vitor.
- v115.3125 BUG ("pq não consigo abrir o catálogo de novo?" — ☰ Lista do 📖 Catálogos de peças): com as colunas MODELO/SUBIDO EM a tabela ficou mais larga que a tela e o botão "Abrir" (última coluna) ficava escondido à direita. Agora clicar em qualquer lugar da linha abre o catálogo (`pfCatListaRes`, onclick no tr).
- v115.3127 BUG ("digitei só R3065 e não achou, só com o -" + "melhor entender sem traços e pontos… nem todo cliente vai mandar igual está no catálogo"): a regra "letra + até 5 números completa com zeros até 6" (D55252 = D055252) virava R3065 em R003065. `pfCodZeroPad(cod)` só completa quando o código como veio NÃO existe no estoque/cadastro (a busca do estoque já ignora traço, ponto e espaço: R3065 = R-3065); usado na cotação (`vendasAdicionarItem`), print lido pela IA, WhatsApp (`pfExtLerPedido`, Alt+B, Cotar) e Leitor de Peças.
- v115.3136 ("qnd abre ta meio feio" + "solto assim na tela" — link 📨 Conhecer no computador → opção A da prévia `docs/referencias/cliente-preenche/previa-visual.png`): o formulário (`pfConhFormRender`) fica num cartão branco no meio da tela (`#pfChRaiz` 520 px, cantos 14, sombra leve, `overflow:clip` pra faixa de cima continuar presa ao rolar); no celular (< 600 px) ocupa a tela toda. f.html regerado. Capturas `feito-visual-pc.png`/`feito-visual-cel.png`.
- v115.3137 ("veja o tempo q fica para carregar o link… só para eu colar no whats"): a demora é o WhatsApp montando a PRÉVIA do link (ele abre a página). O f.html (via `scripts/gerar_f.py`) ganhou `<title>` "Perguntinhas rápidas" + og:title/og:description/description (sem imagem) — a prévia sai na hora com o texto certo, sem nome da Triex nem "Formulário". Dá pra fechar a prévia no ✕ antes de mandar.
- v115.3138 + extensão **17.2** BUG ("deu até uma travada no whats" ao colar o link do Conhecer; console: `wppc-linkpreview.cloudtrix.com.br … fetch-data.png?url=undefined`): o ⚙️ motor (`wppconnect-wa.js`, WA-JS) troca a prévia de link do WhatsApp por servidores DE FORA (uppermesh/titanchat/cloudtrix) e põe a espera da prévia em 7 s — no WhatsApp de hoje vai `url=undefined`, todos falham e a caixa fica presa. Desligado no próprio wppconnect-wa.js (`false&&u.onFullReady(...link_preview_wait_time...)`, marcado "PartsFlow v115.3138"); o WhatsApp volta a fazer a prévia sozinho. **Atualizou o wppconnect-wa.js → refazer esse desligamento.**
- v115.3161 BUG ("clico aqui em Cotações, vai para o PF mas não abre cotação" — item Cotações da coluna/⋯ da extensão): o `pfExtIrTela` com tela vendas/cot marcava `_vendasIrMenu` e caía nos CARDS de Vendas; agora abre a LISTA de Cotações (`_vendasMainTab='cotacoes'`, `_vendasTab='lista'`). Extensão não mudou.
- v115.3163 **📍 Visitas externas** (Vitor: área do representante externo — "registrar visitas, rotas, clientes que precisam de visita, objetivo claro… hoje o externo tira a sexta só pra relatório… com áudio o PF faz o relatório e anota no CRM"; prévias `docs/referencias/representante-externo/` previa.png/previa2.png aprovadas):
  card em Vendas `_visitas` → `pfVisAbrir` (tela `#pfVisitas` z 58, Esc, celular). Telas (`window._pfVis.tela`): lista (`pfVisPrecisam`: clientes de SP com motivo — alerta do 🧠 Perfil, sem visita há 6+ meses, 🆕 nunca visitado, 🌱 prospect; NÃO entram cotou-e-não-levou nem título vencido; caixinhas → 🗺️ Abrir rota no Google Maps) /
  resumo do cliente (`pfVisResumoDados`: cliente há, 12 meses × anteriores, última compra e ritmo, gráfico Mês|Trimestre|Ano `pfVisGrafHtml`, O que mais compra Família|Peça (família = `pfNcFamilia` nos pedidos do próprio cliente), 📉 Compra pouco ou não compra (parou 120+ dias / caiu 40% / 🚫 não compra = `pfNcCalcDe(c).op.fam`), últimas do CRM) /
  gravando (roteiro na tela `pfVisRoteiroDe` = padrão + tipo do cliente `pfVisRot()` + 🧠 o PF viu; MediaRecorder webm/mp4, pausar, onda, 📷/🖼️/📎 anexos) / relatório (`pfVisTranscrever` = mesmo serviço de áudio `pfSttCfg`/`PF_STT_PROV`, `pfVisIA` = `_anthropicAsk` → JSON; campos editáveis; "não falou" em laranja) → `pfVisAprovar`: áudio e anexos no bucket `cadastro-clientes/interno/visitas/<id>/`, evento CRM tipo `visita` {vis} (assunto `visita` 🔴, abre `pfVisVer`) + `prox` com a data do próximo passo, contato "falou com" vai pro cadastro.
  Dados: `pfVisitas_v1` (lista, 3 listas da sync + PF_IDB_TRANSP), `pfVisRoteiros_v1` {por:{todos|revenda|conc|consumo|servico|rental:[{q,s:'se'?}]}} (🗒️ Roteiros, gestor+, `pfVisRotAbrir`; 's:se' = só enquanto nenhuma visita respondeu), log `pfVisitaEventos` → barra 📍 `visita` (`pfVisEvMeu`: gestor+ e o vendedor do cliente, nunca quem fez).
  FALTA (fase 2, combinado): aviso da semana pro vendedor/gestor pedir perguntas antes, mapa de SP com a rota no PF, números pro gestor (visitas feitas × planejadas, perguntas sem resposta).
- v115.3164 **📍 Visitas — fase 2** ("já faz tbm"): 📅 Planejar (marca clientes → `pfVisPlanAbrir`, um dia por cliente) → `pfVisPlano_v1` [{id,k,cli,cidade,dia,porEmail,por,vendEmail,perg:[{q,por,porEmail,em}],visId}]
  (3 listas da sync + PF_IDB_TRANSP) + evento `plano` na barra 📍 (vendedor do cliente e gestor+) com "🙋 Pedir o que perguntar" (`pfVisPergAbrir`/`pfVisPergGravar` → evento `perg` só pro externo,
  `paraEmail`). Perguntas pedidas entram no roteiro como "🙋 Nome" (`pfVisPergsDoPlano` no `pfVisRoteiroDe`) e num card do resumo; aprovar a visita liga o plano (`visId`, `v.planoId`) e avisa
  também quem pediu (`pedEmails`). Card "📅 Visitas planejadas" no topo da lista (semana atual + próximos 7 dias, `pfVisPlanSemana`), etiqueta 📅 dia nos que precisam. 🗺️ Mapa (`pfVisTelaMapa`/`pfVisMapaDesenhar`:
  Leaflet do Mapa Comercial pela cidade, vermelho precisa / azul numerado planejado / verde visitado 30 dias; sem Leaflet em 7 s = pontinhos dos municípios de SP). 📊 Números (gestor+, `pfVisTelaNum`): semana planejadas × feitas,
  fora do plano, perguntas pedidas × respondidas, por externo, 8 semanas, planejadas que passaram. 📄 Cotou e não levou no resumo (`pfVisPerdidas`, 180 dias, mesma regra das Vendas perdidas, 1 vez por peça pelo menor preço).
- v115.3165 ("em todo o campo de clientes precisa ter o campo representante, além do vendedor"): cadastro do cliente (formulário que vale, `cadFormCliente` ~37941) ganhou 👤 Vendedor (`vendedorEmail`, antes só no formulário antigo que não aparece) e 📍 Representante (`representanteEmail`) — selects com os usuários do PF (`pfRespSelHtml`, nome `pfRepNome`, `pfRepDe`); lista de Clientes com a coluna Vendedor / Repr. (+ filtro), ficha do CRM "representante: X", 📍 Visitas mostra o representante e quem é representante de algum cliente abre em "📍 só os meus" (`_pfVis.soMeus`). BUG junto: o formulário que vale NÃO tem o campo Código e salvar gravava código vazio — agora mantém o que existia (nenhum cliente no banco tinha perdido). Cargo novo no banco: `vendedor_externo` (Vendedor externo, mesmas permissões do Vendedor) — Roberto Hoppe nele.
- v115.3166 (print das 📍 Visitas no iPad: "aqui não seria o lugar pra ele escolher ou filtrar por região?"): barra de filtros em "Precisam de visita" (`pfVisFiltrosHtml`/`pfVisFiltrar`, estado `_pfVis.fRep/fCid/fKm`): representante (todos / 📍 só os meus — padrão pro externo que não é gestor / sem representante / cada um), cidade (com a contagem) e raio (só a cidade / 30–250 km, distância pelos municípios `pfVisCoord`/`pfVisKm`, "N km" na linha). "atende:" mostra o nome (`pfRepNome`), não o e-mail.
- v115.3167 BUG GRAVE ("tá errado aqui o ano" — 📍 Visitas do Mercadão 000173 com 12 meses R$ 172.569 ▲ 0%, o real é ~R$ 6,6 mil): os pedidos do 📥 Importar vendas do ERP não tinham `id` e a sync juntava as cópias — no banco eram 102 mil pedidos, 3.948 do ERP × 25. Tudo que soma pedidos (Órbita, Painel, Gestão, CRM, Visitas) estava inflado ~25x nos clientes do JBoss. `pvLoad` agora deixa 1 por `erpNum` (id fixo `erp_<nº>`, o mais novo vence) e regrava; `pfVErpGravar` já grava com id. **Lista sincronizada: todo item precisa de id.** Obs.: o Mercadão tem 3 cadastros (000105/000173/000174, CNPJs diferentes) e os pedidos estão divididos entre eles.
- v115.3168 ("coloca o motivo das visitas"): na lista "Precisam de visita" das 📍 Visitas cada cliente tem o quadro **Por que visitar** (`pfVisPorque` no `pfVisPrecisam` → `x.pq`, até 4 frases): 🌱 prospect = conhecer e apresentar a Triex · alertas do 🧠 Perfil (até 2) · ⏰ última compra há N dias × ritmo · 🆕 nunca visitado (cliente grande ≥ R$ 50 mil = conhecer pessoalmente) · 🕒 última visita há N meses · ❔ tipo do cliente vazio = perguntar. Motivo novo → frase no pfVisPorque.
- v115.3169 ("e as imagens q combinamos?"): 🔍 Ficha da tela ganhou IMAGEM por função. Botão "🖼️ Pôr imagens (N)" (só admin, `window._pfFicha.img`) mostra em cada função 📋 Colar print / ⬆ Carregar arquivo (+ Ctrl+V com o mouse em cima, `window._pfFichaHov`) → `pfFichaImgGravar` (reduz pra 1800 px JPEG, sobe em `ferramentas-arquivos/ficha-telas/<tela>/`) → **`pfFichaImg_v1`** {por:{"tela|função":{u,por,em}},ts} (3 listas da sync + rótulo). Miniatura na lista (clique amplia `pfFichaImgVer`), ✕ Tirar imagem. ▶ Apresentar: depois de cada parte, um slide grande por função com imagem (⭐ primeiro; bolinha menor).
- v115.3170 ("onde mostra o total de clientes que está sendo exibido aqui na órbita?" — só aparecia com filtro, na faixa amarela): pílula `pfOrbContaHtml(lista)` ao lado do título 🪐 Órbita — verde "👥 N clientes" sem filtro, amarela "👥 N de M clientes" com filtro (conta pelo `pfOrbPassa`).
- v115.3171 ("é pra vc criar as imagens de exemplo, não eu"): `PF_FICHA_IMG_PADRAO` {"tela|função": caminho} = imagens de EXEMPLO em `assets-visuais/ficha/cotacao/` (1º lote: 17, recortes da foto da cotação de exemplo do Treinamento `assets-visuais/treino/cotacao.jpg` com a parte em laranja; gerador no scratchpad `gerafi.py`). `pfFichaImgDe`: colada pelo Vitor > exemplo; ✕ Tirar num exemplo grava `{off:1}`. Faltam ~55 (janelas e WhatsApp) — próximos lotes com capturas novas (dados fictícios).
- v115.3172 ("acho que so as peculiares q precisa e fa diferenca"): na 🔍 Ficha da tela imagem (miniatura, botões de pôr, slide do ▶ Apresentar e a contagem) só nas funções ⭐; saíram os exemplos das 5 não-⭐. 2º lote de exemplos (capturas com cotação fictícia, script `cap.js` no scratchpad): Crédito, Contratos, Preço do concorrente, Só uma marca, Incluir como conversão, Unidades e grupo, Faturar SP/SC, Saldo menor — 20 de 43 ⭐ com imagem; faltam 23 (variações, Carraro, prefixo/sufixo, JBoss, pedido de compra, CJ, desenho, mapa e os 7 do WhatsApp).
- v115.3173 + extensão **17.9** ("quero poder mover essa tela. caso eu precise ver a conversa pra preencher algo"): a janela 👤 Salvar contato (`#pfwa-sv`) se arrasta pela faixa escura de cima (pointerdown em captura em `.sv-cab`, ignora `[data-acao]`); `SV._movido` faz o `svPos` não recolocar até fechar/abrir de novo (zerado no `svAbrir`).
- v115.3174 + extensão **18.0** ("esse cliente é de outro vendedor… quero opção de colocar em nome de outro vendedor, pra não ficar aparecendo no meu nome" + "na órbita por exemplo"): 👤 Salvar contato (modo Cliente) ganhou o select VENDEDOR DO CLIENTE (`.sv-vend`, opções pela acao `vendedores` → `pfTrUsuarios`, "— não mudar —" = não mexe; já vem com o vendedor do cadastro `R.vend`/`pfExtSvInfo().vend`) → `vend` no salvarContato → `pfExtVendAplicar` (dentro do `pfExtGueriAplicar`) grava `cad.vendedorEmail` — a Órbita/Painel/Meu dia passam a contar o cliente pra ele.
- v115.3175 + extensão **18.1** BUG ("ver itens sem abrir… abriu a janelinha mas sumiu sem mostrar os itens"): sem conversa aberta o `selosVigiar` achava o selo 📄 "desligado" (`contatoAt` vazio) e fechava a janela — agora não fecha a do Ver os itens sem abrir (`spMsg._sa`).
- v115.3176 + extensão **18.2** BUG ("como assim não tem ficha? se tá aparecendo TX ali" — Alt+B da extensão do CZ184: "essa peça não tem ficha no PF pra guardar a foto"): a peça estava só na planilha do estoque (JBoss), sem ficha no cadastro. `pfExtAltBFotoGravar` agora cria a ficha (uma por marca do estoque, descrição do estoque, `criadoDe:'altb-whatsapp'`) e põe a foto. E ("pq não tem o botão direto de colar?"): o texto "colar" virou botões de verdade "📋 Colar a foto" (verde) e "⬆ Escolher arquivo" (`abFotoBtsHtml`); Ctrl+V continua.
- v115.3177 (WhatsApp "6269961 não localizei": "acho que a conversão não está na ficha. 6269961M91 = 68536"): as fichas 68536 (CARRARO ARGENTINA / CARRARO-IMP) não tinham conversão. `pfConv3177Aplicar` (1x por navegador, 20 s depois de abrir, flag `pf_conv_3177`) põe {ref 6269961M91, linha MASSEY} e `pfConvMasseyBate(ref,cod)` faz o número Massey sem o M91/M1/M92 (6–7 dígitos, fora 2xxxxx/420xxxx) bater com a conversão que termina em M+1–2 dígitos — na cotação (`vendasAdicionarItem`) e no 📄 Cotar do WhatsApp (`pfExtCotar`). 6269953 ainda sem correspondência.
- v115.3178 + extensão **18.3** (print do Alt+B do 68756: "botão para inserir conversão por aqui… um botão múltiplo pra depois a gente ir incluindo funções" + "botão de ir para a ficha do item"): no Alt+B da extensão o 💲 virou **⋯ Mais** (`abMaisHtml`, lista `AB_MAIS` — função nova do Alt+B → linha aqui): 📝 Abrir a ficha do item (acao `altbFicha`: ficha do código só letras+números, a da marca com saldo se tiver, senão `dashAbrirFichaItem`), 🔁 Incluir conversão (formulário no próprio card: código de outra marca/montadora + linha opcional → acao `altbConv` → `pfExtAltBConv`: conversão em todas as fichas do código, sem ficha e no estoque cria a ficha; linha vazia = `idLinha`) e 💲 Guardar preço do concorrente.
- v115.3179 + extensão **18.4** ("enquanto carrega, coloca um aviso q esta carregando e abrira a tela em breve" — botão direito → Ler a foto/PDF e criar a cotação minimizada): cartão fixo `#pfwa-iav` (`iaAviso`/`iaAvisoFim`, padrão pfUi: faixa escura com rodinha e segundos contando + "a cotação vai ser criada minimizada no PF em breve") enquanto a IA lê, também no Ler com IA normal; no fim "✔ Cotação criada minimizada no PF (N peças)". Simulador responde `cotarImg` com 4 s de espera.
- v115.3180 BUG ("como eu configuro para já me perguntar se quero que envie o pix? igual no Portfólio" — "Me passa o pix 1 unidade" sem ⚡): o ⚡ Resposta rápida no balão casa o atalho pelo NOME + sinônimos (`PF_RR_SIN`), e a chave 'banco' não estava dentro de "BANCÁRIOS" — o atalho Dados Bancários nunca casava com "pix". Chave virou 'banc' com pix/chave pix/passa o pix/depósito. Atalho com o campo "⚡ Quando o cliente disser no WhatsApp" preenchido usa só essas palavras.
- v115.3181 + extensão **18.5** ("como fecha essa janelinha?" — resumo "✔ Varredura pronta" nas Configurações da extensão): ✕ no canto da caixa do resumo das tarefas (varredura, importar contatos, buscar números) — `tarefaCopiaHtml` (cópia nas Configurações) e `tarefaPor` (painel) põem o `.pfwa-tarefa-x` (`data-acao="tarefaFechar"` → limpa o `TAREFA_EL`).
- v115.3182 (pedido do Rogerio - Cardan JR: "apareceu com todas as marcas… não leu com as regras desse cliente" + "um jeito de visualizar só a tabela" + "linhas das colunas sendo atropeladas"):
  1) `vendasOutrasMarcasDe` (Cotar todas as marcas / 🔀 Trazer outras marcas) passa as marcas a mais por TODAS as regras do Assistente (`pfVR2Aplicar(cod, linhas já na cotação + candidatas, cliente, {semEnxuta:true})`) —
  antes só o bloquear marca valia. Obs.: em 07/12 o servidor NÃO tinha nenhuma regra do Cardan JR (000072) em `pfVendasRegrasV2` (só as da demo). 2) `pfExtLerPedido`: "3-  801101 tx" (número + traço + ESPAÇO no começo) = quantidade
  (`_qPre`); "5-12213XS" não vira 5 × 12213XS (cruzeta 3–5 dígitos + X). 3) **⛶ Só a tabela** na barra dos itens (`pfCotSoTab`): a tabela dos itens ocupa a tela (`html.pfCotSoTab`, CSS `pfCotSoTabCss`, barra `#pfCotSoTabBar`), Esc/✕ volta; sai sozinho se a cotação fechar/minimizar.
  4) célula VENDA: selos (△% do último preço, ⛔ liberação) num `.pfVendaSelos` que encolhe/corta e o campo não encolhe — não passam mais pra coluna CUSTO.
- v115.3186 BUG (Leitor de Peças › Regras de leitura: "botão de adicionar não está funcionando. não abre para eu incluir arquivo"): o "+ Adicionar" com o campo vazio não fazia nada e não existia jeito de anexar ARQUIVO (só o 📋 Colar print, que no Safari/iPad pode ser barrado). Agora botões padrão 📋 Colar print + ⬆ Carregar arquivo (`lpRegraArquivo`, imagem) + Ctrl+V no campo (`lpRegraColarEv`), tudo por `lpRegraImgDeBlob`; o texto digitado não se perde ao anexar (`window._lpRegraTxtPendente`); "+ Adicionar" vazio avisa o que fazer.
- v115.3187 **🖼️ Minhas imagens no ⏰ Status automático** (Vitor mandou um status pronto do motor 1104D-44T: "tenho vários… quero programar para ficar postando sozinho todo dia"): card no topo do `pfStAutoRender` (`pfStImgCardHtml`): fila de imagens prontas em `pfStatusAuto_v1.imgs` {on,hora,dias,lista:[{id,u,leg,nome,em,usadas,ultEm}],idx,ultTent,desde} — 📋 Colar print / ⬆ Carregar arquivo (VÁRIAS de uma vez) / Ctrl+V com a janela aberta → `pfStImgAdd` (reduz pra 1920 px JPEG `pfStImgReduzir`, sobe em `ferramentas-arquivos/status/`). Cada dia marcado, no horário, o `pfStAutoVerificar` posta a PRÓXIMA (`pfStImgPostarProx`: baixa a imagem → `pfStAutoPostar`, idx anda; acabou = volta pra 1ª); legenda por imagem, ▲▼ ordem, 🗑, "Ser a próxima", ▶ Postar agora. Publicar sozinho ou pedir ok = a mesma escolha do card de baixo.
- v115.3188 + extensão **18.6** ("ta ruim essa barra de rolagem aqui… teria que estar abaixo da linha azul" — 👤 Salvar contato): a janela `#pfwa-sv` virou coluna (display flex, overflow hidden) e tudo depois da faixa escura fica dentro do `.sv-corpo` (só ele rola); a barra de rolagem começa embaixo da faixa e os botões 💾/📱 continuam presos embaixo.
- v115.3189 + extensão **18.7** BUG ("qnd eu deço a rolagem, está voltando ao topo e tá ficando verde a barra" — lista 📝 A emitir da coluna do PF no WhatsApp): o redesenho de rotina da lista (`railGrpPinta`, a cada atualização dos pedidos e 1,5 s depois de um botão) trocava o HTML e a lista voltava pro topo — agora não refaz se nada mudou (`GRP._pfHtml`) e, mudando, devolve a rolagem da `.ls`. E a cor da coluna (`railCor`) era copiada do que estava à direita dela — com a lista aberta pegava o botão verde "Já emiti"; agora ignora tudo da extensão (`[id^="pfwa"]` / classe pfwa).
- v115.3190 + extensão **18.8** BUG ("pq isso. resolva" — aviso "Não consegui abrir o Status sozinho (não achei o ＋ do Status)"): o WhatsApp mudou o botão ＋ do Status. Agora o 📢 Status
  pode ser publicado pelo ⚙️ motor, por dentro do WhatsApp, sem clicar na tela (op `statusImg` no motor.js = `WPP.status.sendImageStatus`): ⏰ Status automático com "publicar sozinho" vai direto
  pelo motor; o 📢 Postar normal tenta a tela (pra você conferir e apertar enviar) e, se não achar o botão, publica pelo motor (`statusPeloMotor`); sem motor = baixa a imagem como antes.
  Mais seletores pro ＋ (new-status, Novo status, Meu status…). Simulador com o mock `statusImg`.
- v115.3191 ("na imagem do caminhãozinho, um + de colar foto se eu quiser colocar a foto do veículo"): na página da máquina (🚜 Máquinas) a caixa do ícone (`maqFotoCaixaHtml`) ganhou um ＋ verde no canto
  (menu 📋 Colar a foto copiada / ⬆ Escolher arquivo, ou mouse em cima + Ctrl+V) → `maqFotoGravar` (1000 px JPEG, Storage `ferramentas-arquivos/maquinas/`) → **`pfMaqFoto_v1`** {por:{chaveMaq:{u,por,em}|{off}},ts}
  (3 listas da sync + rótulo). Com foto: a foto fica no lugar do 🚚/🚜 (clique amplia `maqFotoVer`, ✕ tira `maqFotoTirar`) e aparece também no card da lista de Máquinas.
- v115.3192 BUG ("pq o monta com do componentes aparece tudo e o da extensão não?" — 5-12072X: busca geral 24, Monta com do Alt+B/extensão só 1): o Alt+B usa o Monta com EXATO (v115.3041) e os
  cadastros citam 5-12072XS. `ccCruzBase` (cruzeta N-NNNN com/sem X, XS, ALB na frente = a mesma) entra na comparação exata do `ccMontaComBuscar`. Outros códigos continuam iguais só se escritos iguais.
- v115.3193 BUG ("eu tinha trocado essa foto" — card 26-253 GARFO dos Componentes Cardan com a foto velha): `componentes_cardan_v1` é UM objeto e o `pfMergeCardanObj` usava o lado com o `ts` do OBJETO mais novo e só completava campo vazio do outro — outro computador que salvava depois (as correções automáticas de cada abertura salvam com ts=agora) trazia a foto velha de volta. Agora, peça que existe nos dois lados = vale a mexida por último (max(tsMod, ts) da PRÓPRIA peça), completando o resto. Trocar/pôr/tirar foto (`ccFotoRapidaGravar`, `ccFotoSubstituir`, `ccColarMaisUmaFotoItem`, `ccRemoverFotoItem`) grava `ts`+`tsMod` na peça. **Mexeu numa peça do Cardan → `o.tsMod=Date.now()`.** A troca que já tinha se perdido precisa ser feita de novo.
- v115.3194 + extensão **18.9** ("ainda não tá indo o status" — mesmo aviso "não achei o ＋ do Status"): o aviso não dizia se o caminho por dentro (⚙️ motor, 18.8) foi tentado. Agora `statusPeloMotor` espera o motor carregar (até ~9 s) e, falhando, o aviso mostra "Também tentei por dentro: motor desligado / motor: <erro>" + a versão da extensão (`window._pfwaStMotor`, `VER`) — o próximo print diz o porquê.
- v115.3195 + extensão **19.0** **🖼️ Status: várias juntas + 🔁 todo dia** ("e se eu quiser postar várias de uma vez? e repetir depois de 24 horas?" → "simultaneamente"): no ⏰ Status automático › Minhas imagens, campo JUNTAS (`I.porDia`, 1–10) = no horário saem juntas as N próximas da fila + as marcadas "🔁 repetir todo dia" (`x.fixa`) — `pfStImgDoDia(I)`/`pfStImgPostarLote(manual,todas)` (no `pfStAutoVerificar`); várias = publica sozinho (motor). Botões "▶ Postar as de hoje agora (N)" e "▶ Postar todas agora". Extensão 19.0: o fundo.js guarda uma FILA `statusFila` (antes `statusPend` = só a última) e o whatsapp.js publica uma de cada vez. O Status some em 24 h — as 🔁 voltam no dia seguinte.
- v115.3203 ("uma coisa importante pra incluir sobre o que o PF faz e seu objetivo: juntar em um único sistema CRM, WhatsApp, Dashboard, catálogos… por enquanto" + "deixa na pendência pra darmos atenção no nosso [sistema de chamados]"): caixa "🎯 O objetivo do PartsFlow" no topo de Ferramentas → 📚 O que o sistema faz (`ferrFuncoes`); ideia "📨 Dar atenção ao sistema de Chamados" no `PF_FUNC_IDEIAS`.
- v115.3207 (iPhone: "qnd loga, antes da tela se ajustar fica assim [espremida]" + "qnd clic no cliente, bom ter nome do contato, assuntos tratados" + "CRM completo no cel fica tudo desconfigurado… qnd fecha volta pro jeito desconfigurado do início"):
  1) no celular, assim que o login entra, uma capa "Abrindo as Visitas…" (`pfCelCapaPor`/`pfCelCapaTirar`, classe `html.pfCelCapa` esconde o resto) tampa a tela inicial até as 📍 Visitas abrirem.
  2) resumo do cliente das Visitas: cards 👥 Com quem a gente fala (contatos do cadastro + quem chama no WhatsApp `pfWdResumo`, 📞 liga) e 🗂️ Assuntos tratados (90 dias: contagem por assunto do `PF_IMP_ASSUNTOS` + as 6 últimas da linha do tempo, só importância ≥ normal) — `pfVisContatosAssuntosHtml`, no lugar do "Últimas do CRM".
  3) CRM no celular: CSS no `#pfCelLargura` (1 coluna, cabeçalho e botões menores, nada passa da largura); no celular o "CRM completo" abre POR CIMA das Visitas e o `pfCrmFechar` volta pras Visitas (nunca pra tela inicial).
- v115.3208 BUG (print do iPhone na v115.3207 com a tela inicial toda torta): no celular o PF É as 📍 Visitas — o ✕ das Visitas volta pra lista e, na lista, pergunta "Sair do PartsFlow?" (`doLogout`);
  vigia a cada 2,5 s (no IIFE da capa): logado no celular, sem Visitas, CRM, cotação aberta nem janela/aviso por cima = reabre as Visitas. A tela inicial não aparece mais no celular.
- v115.3209 **🎯 Antes de entrar + 💡 sugestões pro representante** (Vitor: "antes de entrar no cliente… vê o que precisa tratar, se tem alguma observação que o gestor ou vendedor interno colocou como sugestão… saindo grava o áudio com o guia… inclusive com as questões do gestor e consultor interno"):
  resumo do cliente das 📍 Visitas abre com o card roxo **🎯 Antes de entrar: o que tratar** (`pfVisAntesHtml`, logo depois dos números): 🙋 pedidos do gestor/vendedor (plano + sugestões, com nome e data), ⏰ retorno combinado do CRM, e o que o PF viu (`pfVisPorque`); "💡 + sugerir".
  Sugestões SEM precisar de visita planejada: lista **`pfVisSugest_v1`** [{id,k,cli,q,por,porEmail,em,visId,del}] (3 listas da sync + rótulo) — `pfVisSugAbrir(k)`/`pfVisSugGravar`/`pfVisSugTirar`, card "📍 Pro representante (visita)" na ficha do CRM (`pfVisSugFichaHtml`) e no resumo; avisa o representante do cliente (evento `perg` na barra 📍) e anota no CRM.
  `pfVisPergsDoPlano` junta as sugestões → entram no guia da gravação com "🙋 nome". Visita aprovada marca as sugestões como feitas (`visId`). O antigo card "🙋 Pediram pra você perguntar" saiu (está no 🎯).
- v115.3211 + extensão **19.3** BUG ("2 ler como pedido de compra?" — submenu ⭐ Mais usados numa mensagem com PDF): a miniatura da 1ª página do PDF era lida como FOTO (`fotoMelhor`) e o menu ganhava as opções de foto (img_ped, "Ler a foto…") junto das do PDF. `wmPor`: mensagem com nome de PDF/"PDF •" = sem imgSrc. ⭐ Mais usados não repete opção com o mesmo texto (`_vistoRot`).
- v115.3212 ("e se eu quiser manter o preço do pedido? E a marca tbm? se eu quiser mudar?" — janela 🧾 Pedido de compra do cliente × cotação): coluna AÇÃO por item — "Manter R$ X" (`pfPedUsarPreco`: preço do pedido só nesse item, `it.precoDoPedido`; depois "↩ preço da cotação" `pfPedVoltarPreco`) e "🔄 Mudar marca" (`pfPedMarca` → `vendasMudarMarcaAbrir` por cima, z 100080; o embrulho do `vendasMudarMarcaOk` mantém o preço do pedido, tira o "marca pedida sem saldo" e reabre a comparação). Etiquetas verdes "preço do pedido mantido" / "marca escolhida por você" não contam como diferença.
- v115.3213 ("qnd eu clicar na linha e não só o botão de selecionar, quero saber se está selecionada ou não" — cotação): clicar na linha pintava de azul e parecia selecionada. `pfCotSelPintar` (400 ms + change/click no #vendasModal, CSS `#pfCotSelCss`): linha com a caixinha Sel. marcada = fundo verde clarinho + faixa verde na esquerda (`.pfSelOn`); linha só clicada = contorno azul, sem fundo (`.pfAtvOn`). Vale nas 3 visões.
- v115.3214 ("se eu quiser cadastrar marca no item, como eu faço?" — 907/52200 "⚠ pediu TRIEX" sem ficha TRIEX): a janela 🔄 Mudar a marca (botão direito no item) ganhou "➕ Cadastrar outra marca nesse código" (marca já vem com a que o cliente pediu `marcaPedidaWa`, datalist `pfOfMarcas`, custo opcional) → `vendasMudarMarcaNova`: cria a ficha em PROD_KEY (código + marca + descrição do item, sem saldo, `criadoDe:'cotacao'`, tsMod + pfSyncPush) e troca a marca da linha (mantém o preço do pedido se tinha; marca igual à pedida tira o "pediu X"). A lista da janela também mostra fichas só do cadastro (`_cad`).
- v115.3215 ("não to vendo incluir outra marca" — menu do botão direito do item): opção própria "➕ Cadastrar outra marca" no grupo ITEM (`vendasCadMarcaAbrir`: abre o 🔄 Mudar a marca já com o cursor no campo MARCA da caixa de cadastrar).
- v115.3216 + extensão **19.4** (prints da 🪐 mini-órbita no WhatsApp: "fica piscando" + "essa que abre aqui tá meio feia" + "não dá pra abrir a mesma do PF"): 1) a janelinha `#pfwa-orb` não estava no `MEUS` → contava como foto do WhatsApp por cima, a faixa sumia e voltava; agora todo `[id^="pfwa"]` é da extensão. 2) `pfExtOrbCli` desenha com a cara da Órbita do PF (fundo do visual Espaço `pfOrbFundoUrl(true)`, sol `pfOrbSol2D`, planetas do kit mais visíveis, halo laranja no cliente, nome em plaquinha; 640×250) — virou Promise (espera o fundo carregar, 1,5 s no máximo). 3) "O que mais levava" vazio (pedido do ERP sem itens) não aparece mais.
- v115.3217 + extensão **19.5** ("esse é o segundo cliente que manda contato de outra pessoa… acho que assusta" → mensagem com as perguntas + "cuidado com a saudação, às vezes já tô falando com o cliente"): a mensagem do link 📨 Conhecer (`pfConhMsg(cad,url,opc)`) escreve as perguntas que FALTAM pra aquele cliente (`pfConhPerguntasMsg`: pelo tipo e pelo `pfConhJa`, até 4, sempre "quem compra as peças") + "Pode responder aqui mesmo, do seu jeito 😉" + "Ou, se preferir, é só tocar: <link>". `opc.semSaud` = sem "Bom dia": a extensão manda `semSaud` quando você já mandou mensagem hoje na conversa (`autoFaleiHoje`, no `conhLinkPor`) → `pfExtCadLink`. f.html regerado. Ainda NÃO: o PF ler a resposta escrita no WhatsApp e preencher o 🧭.
- v115.3218 + extensão **19.6** ("melhor ele fz então… quanto menos trabalho pra mim melhor"): o cliente respondeu as perguntas do 📨 Conhecer ESCREVENDO no WhatsApp → o PF anota sozinho. Extensão: o `conhLinkPor` guarda a conversa em `chrome.storage.local.conhRespWa` {nome:{k,ts,feitos}} (7 dias); `crwVigiar` (5 s) pega as mensagens dele depois da sua mensagem do link (perguntinhas/f.html), só as novas (`feitos` = hash), quando a última dele tem 1,5 min+ → acao `conhRespWa` → `pfExtConhRespWa`: IA (`PF_CONH_WA_PROMPT`, devolve o mesmo formato do link, nada inventado; "ok/vou ver" = nada) → `pfConhReceber` (cadastro, CRM, histórico `conhecerRespostas`) + telefone do comprador no contato. Aviso "🧭 Anotei no cadastro: …". Só com a conversa aberta.
- v115.3219 + extensão **19.7** BUG ("pq fala 2 pendências mas mostra um monte de conversa?"): o "⏳ pendência N" (e o "📦 a emitir N") da barra de cima contava só as conversas desenhadas na tela, e a lista do filtro mostrava todas (motor) — eram 11 de verdade. Agora contam as da tela + `grpLista`, sem repetir. E pendência marcada numa conversa (com `nomeWa`) não aparece mais nos outros contatos da mesma empresa (`pfPendAbertasPorK`: k só pra pendência sem nomeWa).
- v115.3220 + extensão **19.8** ("precisamos organizar essa barra superior… não to gostando" → prévia `docs/referencias/whatsapp-barra-topo/previa2.png` "pode ser"): a faixa de cima do Menu do PF (`#pfwa-menu`, 46 px) SAIU — `#app` sem padding-top e a coluna `#pfwa-rail` começa em 0. Os filtros ficam na linha do título "WhatsApp" (`menuPosTit`/`menuTituloEl`: acha o texto "WhatsApp" no alto do `#side` por Range e põe o `#pfwa-menu.pfm-tit` logo depois, a cada 1,5 s e no resize; sem espaço = classe `pfm-cmp`, só ícone e número): 🗂 Grupo ▾ (`menuDD` → lista `.pfm-dd` com 👥 Todas as conversas, os grupos com a contagem, ❔ Sem grupo, cor azul/discreta e ⏻ Desligar o menu; fecha no Esc/clique fora), ⏳ N pendência e 📦 N a emitir (só quando têm). Grupo escolhido = "● Nome N" + ✕ vermelho (volta a ver todas).
- v115.3252 + extensão **21.0** ("botão da CNH no Alt+B igual ao da Perkins"): "🔎 Procurar foto no site da CNH" no Alt+B do PF (`pfCnhBtnHtml`, só quando o código tem ficha ou estoque
  de marca CASE / CASE IH / NEW HOLLAND / FPT / CNH — `pfCnhLoja` → loja `PF_CNH_LOJAS`) e no ⋯ Mais do Alt+B da extensão (item `cnh`) → abre `https://www.mycnhstore.com/br/pt/<loja>#pfcod=<código>` (fundo `abrirUrl`
  liberado pra www.mycnhstore.com). `cnh.js`: com o `#pfcod` (guardado 10 min no sessionStorage `pfcnh_cod`) escreve o código na caixa de pesquisa do site, acha o link `/p/<código>` (só letras+números, sem zeros
  na frente) e entra na peça → aparece o "📷 Mandar pro PF" de sempre (acao `fotoSite`). Não achou = aviso pra escolher na lista. Testado em página falsa; o site real NÃO abre daqui (403) e o shop.perkins.com
  é bloqueado pela rede do servidor — conferir as fotos da Perkins (v115.3251) e da CNH no Chrome do Vitor.
- v115.3253 ("coloca um copiar todas" — 📷 Mandar fotos/vídeos pro cliente do Data Sheet): botão "📋 Copiar todas" (`pfDsEnvCopiarTodas`): o navegador só guarda UMA imagem na área de transferência, então junta as fotos marcadas numa imagem só (grade 900×700 por foto, fundo branco) e copia pra colar na conversa.
- v115.3254 (Data Sheet: "esse código aqui a gente prefere nunca mandar… quando for pro cliente" + "alguns periféricos precisam ser utilizados do motor antigo, a depender da máquina"): cópia do PDF e das fotos SEM o código
  (`data/datasheets/perkins-1104a-44.pdf` com o RR60131 apagado de dentro + `perkins-1104a-44-fotos/`; caminho antigo vira o novo pelo `pfDsSemCod`); Mandar pro cliente, Copiar especificações, fotos/links e nome dos arquivos baixados sem `d.cods`;
  Data Sheet de MOTOR leva o aviso `pfDsNotaPerif` (periféricos do motor antigo reaproveitados/adaptados conforme a máquina). 🔧 Troca de motor (texto e observação da cotação) sem o código dos periféricos. Regra geral no topo deste arquivo.
- v115.3255 + extensão **21.1** BUG ("abre aqui na Encopel mas não puxa a foto" — 126629): a Microsoft apaga o `#pfcod` quando a pasta do OneDrive carrega. O PF (com extensão) abre a pasta pela extensão (`postMessage pfExt:abrirUrl` → ponte → fundo), que guarda o código em `chrome.storage.local.pfodPend` (3 min); o onedrive.js lê dali (`pend()`). Em qualquer pasta do OneDrive aparece o botão "📂 Fotos pro PF" (`lancador()`) pra digitar o código na mão.
- v115.3256 + extensão **21.2** BUG ("pq não achou?" — 125616: "a Microsoft não deixou listar a pasta (500)", e a pesquisa do OneDrive achava 125616.png): a pasta da Encopel tem mais de 5 mil fotos e a lista simples do SharePoint (`GetFolderByServerRelativePath/Files`) dá 500. Agora, falhando, o onedrive.js lê pela lista paginada (`listarStream` = `RenderListDataAsStream` com `X-RequestDigest` do `/_api/contextinfo`, 5 mil por vez, `NextHref`); sem nada, a pesquisa da Microsoft dentro da pasta (`porBusca`, `/_api/search/query` com `path:`); e o reserva da tela (`daTela`) lê todo texto/title/aria-label da página (pega o que a pesquisa do OneDrive mostra). Não testado no SharePoint real.
- v115.3257 + extensão **21.3** BUG (print "PartsFlow · fotos Perkins · search" — "Esse código não tem ficha Perkins" na página do 4115R612, que tem ficha e saldo 2): o `skuDaPagina` do perkins.js pegava a 1ª palavra depois de "Part Number"/"SKU" na página toda — o menu do site tem "Part number search" e o código virava "search". Agora o código do endereço /product/ vem primeiro e o do texto só vale com número (procura dentro do `main`).
- v115.3258 + extensão **21.4** **⛔ Item inativo na Spicer/Dana** (print do site da Spicer com 4-2-1069 "Status Inativo": "coloca algo para eu marcar… se for, eu provavelmente não tenho, é fora de linha"): marca compartilhada **`pfForaLinha_v1`** {por:{códigoSóLetrasNúmeros:{cod,com:[outros códigos],por,porNome,em,obs,del}},ts} (3 listas da sync + rótulo). Marcar: ⋯ Mais do Alt+B da extensão ("⛔ Marcar inativo na Spicer/Dana", de novo = desmarca; código marcado = o pesquisado (`codCli`), o achado vai em `com`) → acao `foraLinha`; botão no card do Alt+B do PF (`pfForaLinhaAltbHtml`). Aparece: faixa vermelha no Alt+B (PF e extensão, `x.foraLinha` = `pfForaLinhaTxt`) e etiqueta vermelha "⛔ fora de linha" na cotação (`pfForaLinhaEtqHtml`, no `vendasEtiquetasHtml`). `pfForaLinhaDe(cods)` acha por qualquer um dos códigos.
- v115.3259 ("talvez seja bom criar uma ficha… depois da descrição (INATIVO)… pelo menos sai nas cotações, pra entender a demanda e ver se vale importar TX" — ex.: FLANGE CARDAN DE ORELHA (INATIVO)): marcar fora de linha (`pfForaLinhaMarcar`) chama `pfForaLinhaFicha(cod,true)`: fichas do código ganham " (INATIVO)" no FIM da descrição (`descMao`, tsMod); sem ficha, cria uma (marca do estoque ou SPICER, descrição do Componentes Cardan/estoque + " (INATIVO)", `criadoDe:'fora-de-linha'`). Desmarcar tira o "(INATIVO)".
- v115.3260 LENTIDÃO ("alt+b da extensão esta demorando muito para encontrar o item"): o `pfExtAltB` lia o cadastro de produtos (~6 MB) e o do Cardan várias vezes por busca e baixava fotos e desenhos um por um. Agora `window._ccLoadMemo` + `window._pfCadLoadMemo` (o `cadLoad` devolve a mesma leitura só enquanto o cartão é montado), fotos e desenhos ao mesmo tempo (`Promise.all`, desenho com espera máx. 12 s) e guardados 15 min (`_pfAltbDuCache`, `_pfAltbDesCache`); passou de 0,8 s = console "⏱ Alt+B da extensão levou N ms: dados · imagens <código>".
- v115.3261 + extensão **21.5** BUG ("não resolveu nada" + "nem achou a peça agora" — 4115R612 "Não achei no PF" depois do F5): a planilha do estoque ainda não tinha carregado na aba do PF e o `vendasBuscarItem` voltava vazio. `pfExtAltB` espera até 20 s pela planilha (`vendasTodasLinhas`); sem ela devolve `semPlanilha` e a extensão avisa "a planilha ainda não carregou". Sem nada na planilha, mostra as fichas do cadastro com o código (saldo 0, `soFicha`). Extensão: 1º pedido `rapido` (só dados, cartão aparece na hora), fotos/desenhos no 2º; embaixo do cartão "⏱ achou em X s (no PF Y s) · fotos/desenhos Z s" (`abTempo`) pra saber onde está a demora.
- v115.3262 (log do Vitor: "⏱ Alt+B da extensão levou 81165 ms: dados 81162 ms" com centenas de "vendasBuscarItem: planilha não carregada" — a planilha do estoque leva ~90 s pra chegar depois do F5 e o Alt+B rodou sem ela): o aviso do `vendasBuscarItem` sem planilha sai no máx. 1x a cada 10 s. Com a 3261 o Alt+B espera a planilha (até 20 s) e não roda mais sem ela.
- v115.3263 LENTIDÃO (log: trava de 78 s em "DOMWindow.onmessage" = pedido da extensão, com o PF na tela de Máquinas): a lista de conversas manda até 150 conversas no `situacoes` e cada uma relia/reconvertia os ~500 contatos salvos 6x (`pfExtLigadoK/Forn/Colega`, `pfExtContGrupos`, `pfExtIntimDe`, `pfExtJeitoDe`). Agora `pfExtContLeit()` guarda a lista já lida (só leitura, nomes normalizados `__an`/`__wan`) enquanto o texto não muda; o `situacoes` para em 2,5 s (o resto fica pra próxima volta) e escreve "⏱ extensão: situações de N conversas em X ms"; todo pedido da extensão que passa de 1,5 s escreve "🐢 extensão pediu \"X\" e o PF travou N ms" — o próximo log diz qual pedido trava.
- v115.3264 (log: `🐢 extensão pediu "altb" e o PF travou 63598 ms`): `pfExtAltB` mede cada função chamada dentro do `pfExtAltBReal` (lista `PF_ALTB_TM_FNS`, troca `window[n]` só durante a chamada) → console "⏱ Alt+B da extensão (rápido) levou N ms: … f:vendasBuscarItem X ms · f:pfAltbExtras Y ms…"; e o 2º pedido (com fotos) reaproveita os dados do 1º (rápido) por 60 s (`window._pfAltbRCache`) — antes fazia a busca inteira 2x.
- v115.3265 (log da 3264: `f:pfAltbExtras 74651 ms`, `f:pfPcDoCod ~3,1 s`, `ofertaChecar` 7,4 s): `pfAltbExtras` usa o índice de máquinas já montado (até 10 min) e, com código com número que já achou peça (`window._pfAltbAchou`) e índice não pronto, nem monta; `pfPcIdx` não expande mais conversões (o `pfPcDoCod` procura as conversões só dos códigos pedidos); `pfOfDoCliente` guarda 60 s por cliente (o antigo = `pfOfDoClienteReal`).
- v115.3266 + extensão **21.6** BUG ("AINDA NÃO CONSEGUIU BUSCAR" — 125616.png na pasta da Encopel, "Não achei"): a lista da pasta podia voltar vazia/parcial (e ficava guardada 30 min) e a leitura da tela só rodava com erro. Agora lista vazia não é guardada; sem achar, o onedrive.js tenta o ARQUIVO direto pelo nome (`direto`: HEAD em <código>.png/.jpg/.jpeg/.webp e depois " (2)"…" (10)"), depois a pesquisa e a tela sempre; o "Não achei" mostra o que cada jeito deu (diagnóstico).
- v115.3267 (log do Vitor: "TRAVA DE 79.3 s" — `QUEM TRAVOU … TimerHandler:setTimeout @540468`; posição dentro do `<script>` da linha ~84998 = setTimeout do `pfExtAcao` → `pfCrmAbrir`, a ficha do CRM aberta pela extensão): não deu pra achar a parte culpada daqui. Cada parte da ficha (`pfCrmFichaHtml`, timeline, Não compra, Frota, Concorrência, 🧭, Perfil, Ofertas…) é medida (embrulho 3 s depois de abrir) e a que passar de 300 ms sai no console "🔎 CRM: parte X levou N ms". **`sourceCharPosition` do QUEM TRAVOU é a posição DENTRO do `<script>` (não no arquivo).**
- v115.3268 **🌱 Órbita de PROSPECTS** (prévias `docs/referencias/orbita-prospect/` → "manda bala" + "talvez colocar um prospect de fundo"; capturas `feito-2d.png`/`feito-3d.png`): chave "🪐 Clientes | 🌱 Prospects" no cabeçalho da Órbita (`pfOrbModoHtml`/`pfOrbModoSet`, `pfOrbPrefs_v1.modo` por usuário; trocar zera filtros e volta pra aba Tempo). Modo pro = `pfOrbDados` devolve `pfOrbProDados` (memo 60 s): pcMontarDados + clientes só do cadastro, SEM nenhum pedido (1ª venda = sai sozinho e vai pra órbita de clientes), com `cad.prospect`, origem do lead ou contato/cotação no último ano; vendedor que não é gestor vê os dele + os sem vendedor. Distância = dias sem contato (`pfContatoRecente` ou cotação) passados pelo `pfOrbProDiasPseudo` pras mesmas faixas (7/15/30/60 caem onde ficam 30/60/90/180; nunca = fora); rótulos `pfOrbGuiasTxt` (2D e 3D). Item tem `pro:true`, `diasCont`, `etapa` (`pfOrbProEtapa`: lead/contato/qualif = 2 de tipo·linha·🧭/cotou/negoc = mexeu depois do PDF, `PF_ORB_ETAPAS`), `origem` (`cad.origemLead`, `PF_ORB_ORIGENS`, sem = deduz do comoConheceu/criadoDe), motivos `p_porte/p_interesse/p_encaixe/p_perto/p_indic` (`PF_ORB_PRO_MOT`, também em PF_ORB_MOT/PF_ORB3D_ANEL_COR) — anéis sempre à vista no prospect; tamanho = pontos de potencial (`x.potPts`, em `valor12m`×1000). Abas `PF_ORB_ABAS_PRO` (Tempo sem contato, Etapa do funil, Motivos, Origem, Linha, Nomes, Visualização, Mais filtros, Resumo com funil) → `pfOrbProAbaCorpo`, filtros `_pfOrbProEtapa/_pfOrbProMot/_pfOrbProOrig` no `pfOrbProPassa`. Balão `pfOrbProTipHtml`: barra do funil, último contato, origem (select → `pfOrbProOrigemSet` grava no cadastro + nota no CRM), motivos, ❄️ esfriando, CRM / 💬 Chamar (`pfOrbProWhats`). Fundo = `pfOrbFundoUrlPro` (fundo da órbita + verde clarinho + "PROSPECTS" bem clarinho), também nos visuais A/B/C. Falta (combinado na prévia): bloco "🌱 Leads pra tocar" no ☀️ Meu dia e conversão por etapa/origem na Gestão.
- v115.3269 ("ta grande aqui e não consigo descer mais" + "pode aumentar para 120 dias" — Órbita de prospects): planetas dos prospects encolhem (`pfOrbDensidade`: lista com `pro` = no máx. 0,5); no 3D da Órbita rodar pra baixo no zoom normal (c.z ≤ 1) já rola a página (afastar mais = Ctrl/⌘ ou pinça); faixas de tempo sem contato 15/30/60/120+ (eram 7/15/30/60; `PF_ORB_PRO_FAIXAS`, `pfOrbProDiasPseudo`, `pfOrbGuiasTxt`), ❄️ esfriando = 30+ dias.
- v115.3270 **📥 Novo lead** ("pra incluir clientes no prospect… um local mais simples" + "os por site chegam pra nós por e-mail" — print do e-mail "Detalhes da conversão" do formulário materias.triexpecas.com.br): botão verde "📥 Novo lead" no cabeçalho da Órbita de prospects (`pfLeadBtnHtml` → `pfLeadAbrir`, janela `pfLeadJan`). Colar o TEXTO do e-mail (campo ou Ctrl+V) = lido sem IA, linhas "Chave: valor" (`pfLeadParseTexto`, `PF_LEAD_CAMPOS`: Nome, Empresa, Email lead, Celular, Estado, Cidade, CNPJ, Segmento da empresa, Utm campaign, Utm source, Identificador, Origem, Criado em); sem esse formato ou print/PDF = IA (`PF_LEAD_PROMPT`). `pfLeadNormalizar`: campanha = utm_campaign ou identificador, origem pelo utm_source (padrão Site), tipo/linha pelo segmento. Já existe (`pfLeadAchar`: CNPJ, e-mail, celular ou nome) = não duplica, põe o contato e anota. `pfLeadGravar`: cliente `prospect:true`, `origemLead`, `leads[]` {em,camp,seg,msg,fonte,quando,nome,email,cel}, contato; CNPJ puxa a Receita; nota no CRM "📥 Lead …". Na órbita a chegada do lead conta como contato (fica perto do sol) sem mudar a etapa (Lead). Captura `docs/referencias/novo-lead/feito.png`. Endereço do link sem o nome do GitHub: a Triex já tem triexpecas.com.br (materias. é do formulário) — dá pra criar um subdomínio apontando pra Vercel (esperando o Vitor).
- v115.3271 (print do topo da Órbita de prospects: "pq são diferentes os cantos e tamanhos dos botões e campos… vc faz os raios diferentes"): Clientes|Prospects (`pfOrbModoHtml`, 32 px / cantos 10, de dentro 24 / 7), 📥 Novo lead (`pfLeadBtnHtml`), 👥 contagem (`pfOrbContaHtml`, era 14), 🔎 busca (`pfOrbBuscaHtml`, era 15 e borda 1,5), botões `pfOrbBt` (era 30/8) e ⓘ quem aparece (24 px) — tudo 32 px de altura e cantos 10. Regra nova na Regra nº 1.
- v115.3272 + extensão **21.7** (prévia `scratchpad/leadprev` A+B → "para começar está bom… tem lugar pra CNPJ? não vi e-mail do contato. veja todas as informações do e-mail" + "a IA ajustar o registro do contato pra ter um padrão e, se faltar algo importante, informar que está anotando"): 📥 Novo lead (`pfLeadRender` refeito, 520 px) no jeito do 👤 Salvar contato: pessoa/cargo, empresa, celular/e-mail do contato, CNPJ/cidade/UF, chips Tipo (`PF_LEAD_TIPOS`), Linha (várias, `L.linhas`, `pfLeadLinha`) e De onde veio, interesse/segmento/pediu, botões presos embaixo, Esc fecha. Caixa "✔ Li o e-mail do site" com Conta, Página (identificador), Chegou (criado em), Veio de, Fonte e link da página (`conta`/`url`/`cargo` novos no `PF_LEAD_CAMPOS`). Padrão sem IA `pfLeadPadrao` (nome/cargo/cidade em Título, empresa maiúscula, e-mail minúsculo, celular e CNPJ formatados — ao sair do campo e ao gravar) e `pfLeadFalta` → faixa "📝 Falta: …" + nota no CRM "📝 Cadastro do lead incompleto — falta: …". Lead gravado guarda conta/ident/url/utm/cargo/falta. Extensão 21.7: no 👤 Salvar contato (modo Cliente) empresa sem cliente ligado mostra "🌱 … vai entrar como prospect" + DE ONDE VEIO (`SV_ORIGENS`, `svOrig`, padrão WhatsApp) + INTERESSE (`.sv-int2`) → `origLead`/`interesse` → `pfExtLeadAplicar` (no Criar cliente e no pré-cadastro pelo CNPJ: `prospect:true`, `origemLead`, `leads[]`, nota no CRM).
- v115.3273 + extensão **21.8**: 1) LENTIDÃO ("demorando muito para encontrar" — log `f:pfAltbExtras 65925 ms` no Alt+B da extensão): `maqCompConfDe` lia e convertia a lista `pfMaqCompConf_v1` a CADA componente de cada máquina (`pfMaqCompConfLeit` guarda 3 s pelo `_pfDadosRev`); `pfAltbFichaComps` monta as linhas dos componentes da ficha 1x por índice (`I._fcl`); com o índice das máquinas não pronto o Alt+B da extensão não espera (devolve vazio e monta o índice 4 s depois, fora da busca); passou de 0,5 s = console "⏱ pfAltbExtras …". 2) **Foto em segundo plano** (Encopel e Perkins; "abrir a guia e fazer a busca sem sair do WhatsApp… com loading"): ⋯ Mais do Alt+B → a guia abre escondida (`fundo.js` `abrirUrl` com `bg`, trabalhos em `chrome.storage.session` 'bgj'); onedrive.js/perkins.js mandam o andamento (`bgEst`/`bgFotos`/`bgFim`) pra aba do WhatsApp, que mostra o cartão `#pfwa-fbg` (rodinha + segundos, fotos pra marcar, 📷 Pôr na ficha, "Abrir a guia" — 75 s sem resposta = provável login). CNH continua abrindo na frente.
- v115.3274 (Google mostrou outra empresa Partsflow, partsflow.ai, do mesmo ramo: "vamos ter q mudar o nome" + "nome eu vou pensar com mais calma depois"): só anotado no `PF_FUNC_IDEIAS` — nome novo do sistema + domínio neutro + página só de prospect sem Triex/GitHub. NÃO feito.
- v115.3275 **🧪 testetriex.vercel.app = PF de teste pra mostrar à Triex** (Vitor: "criar algo separado pra eles, pra eu mostrar o teste" + "deixa aberto só área técnica, CRM, tela inicial e órbitas" + "visita tem que deixar" + "área técnica vai com tudo" + "o código lá quando tá cadastrando… se tiver no PF ele puxa, sem alarde"):
  o projeto da Vercel `dash-v-jfuz` virou o domínio testetriex.vercel.app (mesma `main`). `PF_TESTE` (endereço testetriex.* ou `?pfteste=1`, desliga `?pfteste=0`) troca o `sbFetch` por `pfTesteSbFetch`: user_sync com chave fora do `PF_TESTE_REAL` (Área Técnica + aparência, só leitura — gravar nelas é ignorado) vira `tt__<chave>` (ida e volta), tabelas `PF_TESTE_TAB_LIVRE` passam, `PF_TESTE_TAB_LER` só leitura, o resto (cotações, trânsito, solicitações, formulários…) volta vazio. Dock: só Área Técnica + 👥 Clientes (`pfTesteAbrirClientes`) + 📍 Visitas, selo laranja TESTE ao lado da versão. Cliente NOVO no teste: digitar o Código JBoss = `pfTesteCodTriex` lê o cad_clientes_v1 REAL (`window._pfSbFetchReal`) e preenche o formulário (sem id/código/vendedor/anotações/leads). Nada do teste grava nos dados reais. **Chave nova da Área Técnica → acrescentar no PF_TESTE_REAL.**
- v115.3276 (testetriex: "os ícones de baixo não estão aumentando, só o de área técnica" + "coloca para mostrar a órbita sozinha"): Clientes e Visitas do dock do teste com o ícone dentro do `.pf-nav-icon` (36 px, aumenta no hover igual aos outros); no teste a tela inicial esconde notícias, dicas, coluna da direita e o painel de tarefas — fica só a Órbita, larga (CSS no `#pfTesteCss`).
- v115.3277 (testetriex): 1) BUG "Cannot read properties of undefined (reading 'map') at pcSegmentoSelectHtml" na Órbita: o ciclo da tela inicial (`pfAvisosWatch`) rodava a 1ª volta NO MEIO do `<script>` (linha ~67728), antes do `var PF_GRUPOS` (linha ~68026) — com login já pronto, a Órbita era desenhada com PF_GRUPOS undefined. Agora a 1ª volta é `setTimeout(pfAvisosWatch,0)` (depois do arquivo inteiro). **Código que roda na hora (IIFE/top-level) não pode chamar função que usa `var` declarada mais embaixo no mesmo script.** 2) ("na Triex, preciso que os clientes que estejam com algum vendedor externo como representante também apareçam lá"): `pfTesteRepTrazer` (depois do login e a cada 10 min) copia pro teste os clientes REAIS cujo `representanteEmail` é de um usuário com cargo `vendedor_externo` (profiles) — mesmo id já no teste não é trocado; pedidos/histórico deles NÃO vêm. Pendente na extensão (fazer junto da próxima mudança nela): o 👤 Salvar contato fechar sozinho depois de salvar. Ideia em proposta: botão direito na foto/álbum → mandar as fotos pra ficha do item.
- v115.3278 (print do testetriex: "assim que era para abrir?" — Timer/Feriados/Lembretes à esquerda e Órbita em Prospects com 0): `pfPainelTarefasAtualizarVisibilidade` põe display com !important inline (o CSS do teste não vencia) → agora não mostra com `body.pfTeste`; no teste a Órbita abre sempre em 🪐 Clientes (`pfOrbModoPro`); `pfTesteRepHist` (1x por abertura, chamado no `pfTesteRepTrazer`) traz os PEDIDOS e as COTAÇÕES reais dos clientes do representante externo (casa por código, Código JBoss, CNPJ, razão/fantasia só letras+números) — a Órbita só mostra quem comprou no último ano.
- v115.3279 ("só está mostrando a órbita. a tela inicial é para mostrar normalmente"): desfeito o "só a Órbita" da v115.3276/3278 — no testetriex a tela inicial mostra notícias, dicas e o painel Timer/Lembretes como no PF. Continua: dock só com Área Técnica/Clientes/Visitas e a Órbita abrindo em Clientes.
- v115.3280 BUG ("essas duas ponteiras com o mesmo código" — 6.5-53-51 Spicer × 6-5-53-51 REI SP-3014/Sorocard SP-41/LNG 41-136): o 📏 Medidas Spicer (v115.2601) achava a peça pelo número só letras+números, mas como ela não era SPICER criava um card Spicer SEPARADO. Agora `ccSpMedAplicar` põe o card da outra marca de mesmo número debaixo da Spicer (`ccRechavearGrupoSpicer`) e `ccJuntarMesmoNumSpicer` (1x por sessão no ccRender) junta os já gravados: card de outra marca cuja chave é o MESMO número de uma peça Spicer da família passa a ter a Spicer como principal (tsMod + pfSyncPush).
- v115.3281 LENTIDÃO (log: `extensão pediu "frotaDetectar" e o PF travou 61874 ms` — o resto do log era normal: GAP de 60 s = aba em 2º plano, 404 do portal = SQL do portal não rodado, CORS/503 = Supabase fora uns segundos): `pfExtFrotaDetectar` (cartão 🚜 "pôr na frota?" da extensão) guarda a resposta 10 min por cliente + texto (`_pfFrDetMemo`, o antigo = `pfExtFrotaDetectarReal`), não monta o índice das máquinas DENTRO do pedido (sem índice pronto devolve vazio e monta 4 s depois) e mede cada parte (cliente, códigos, índice) → console "⏱ frotaDetectar levou N ms: …" quando passa de 0,5 s.
- v115.3282 ("da triex ta nesse [3278] e o pf ta 80"): o testetriex parou na 3278 porque a Vercel bloqueou publicar por 24 h ("Deployment rate limited" nos 4 projetos dash-v, dash-v-jfuz, triex, triexpecas — cada envio publica nos 4 + as prévias da branch). `vercel.json` ganhou `git.deploymentEnabled` {"claude/*": false}: branch de trabalho não gera mais prévia na Vercel, só a main publica. O GitHub Pages (PF principal) não tem esse limite. Sugestão ao Vitor: desligar na Vercel os projetos triex/triexpecas se não forem usados.
- v115.3283 (print da Órbita de prospects do testetriex: "vamos deixar as de prospect. com dados reais tbm" + "esse texto no fundo está estranho" + "danilo, cezar e leila. deixa com a mesma permissão do triex… dados reais para eles"):
  no teste a Órbita pode abrir em 🌱 Prospects de novo (`pfOrbModoPro` sem a trava da v115.3278) e o `pfTesteRepTrazer` traz também os PROSPECTS reais (cliente com `prospect`, `origemLead` ou `leads`, menos `soDono`).
  Fundo dos prospects (`pfOrbFundoUrlPro`) sem o "PROSPECTS" escrito. **Danilo, Cezar e Leila** (`PF_TRIEX_UI_EMAILS`, `pfTriexUiEu`): no PF de verdade ficam com a tela do teste (`pfTesteUiInstalar(false)` = dock só Área Técnica,
  Clientes e Visitas, sem o selo TESTE) e dados REAIS (`pfModoDemoAtivo` = false pra eles). Pessoa nova nesse jeito → e-mail no PF_TRIEX_UI_EMAILS.
- v115.3284 ("tá travando bastante no cel" + "no gráfico que mostra quanto comprou só aparece a barra, não aparece valor" — 📍 Visitas do representante): 1) `pfVisGrafHtml` escreve o valor curto em cima de cada barra (8,5k / 125k / 1,2M; o `<title>` não aparece no celular). 2) no celular (`pfEhCel`) o ciclo da tela inicial `pfAvisosWatch` não monta nada (Órbita, notícias, avisos, painel), para os loops da Órbita 2D/3D que estiverem rodando e roda a cada 5 s (`window._pfAvisosCel`) — antes a Órbita girava por trás das Visitas.
- v115.3285 + extensão **21.9** (pendências: "vamos seguir as pendências então"): 1) 👤 Salvar contato FECHA SOZINHO 1,6 s depois de salvar (cliente ligado, colega ou fornecedor) se nada deu aviso (`svFecharDepois`), com avisinho verde `.pfwa-svtoast`; empresa fora do PF/aviso = fica aberto. 2) 📄 saiu da coluna de botões do PF no WhatsApp (`BOTOES` sem 'cot'; o selo laranja do balão faz o mesmo; `marcaCot` só acha `.pri` no 'cot'). 3) **🌱 Leads pra tocar** no ☀️ Meu dia (`pfLeadsTocarHtml`/`pfLeadsTocarLista` sobre o `pfOrbProDados` com o vendedor do Meu dia): 📥 lead novo (14 dias, etapa lead), 📄/🤝 cotou/negociando parado 7–60 dias, ❄️ esfriando 15–60 dias; top 8, 💬 Chamar (`pfOrbProWhats`), "ver todos na Órbita de prospects" (`pfLeadsTocarOrbita`). 4) Gestão → aba Vendas: quadro **🌱 Prospects — funil e conversão** (`pfGeProHtml`, `#pfGeF_pro`, sem grupo): prospects hoje, viraram cliente (1ª compra no período com cadastro de prospect/lead/origem, `pfGeProEh`), vendido pra eles, funil por etapa e tabela por ORIGEM (entraram no período pelos `leads[].em`, prospects hoje, viraram cliente, conversão = conv ÷ (conv + hoje)).
- v115.3286 + extensão **22.0** **📷 Foto do WhatsApp pra ficha da peça** (prévia `docs/referencias/whatsapp-foto-ficha/previa.png` → "a A, faz mais sentido"; captura `feito.png`): botão direito na foto/álbum (submenu 🧩 PartsFlow › Mais, `img_ff`, e menu do Chrome) → janela `#pfwa-ff` (`ffAbrir`/`ffPinta`/`ffGravar`, padrão pfUi, arrastável, Esc): fotos do ÁLBUM pelo ⚙️ motor (op nova `album`: mensagens de imagem seguidas do mesmo remetente até 2 min entre elas → `midia` de cada = original; sem motor = as imagens da linha, foto sozinha pelo `fotoDados`), marcar quais, peça sugerida pela legenda + 8 últimas mensagens (acao `fotoFichaPrep` → `pfExtFotoFichaPrep`/`pfExtFotoFichaInfo`: estoque, cadastro ou Componentes Cardan, marcas, nº de fotos) ou digitada, EM QUAL MARCA (Todas ou uma → `marcaSo` no `pfExtFotoSite`), ➕ Acrescentar / 🔁 Trocar a 1ª → acao `fotoFicha` → `pfExtFotoFicha` (só no estoque = cria a ficha pelo `pfExtAltBFotoGravar`; só no Cardan = grava no grupo). Junto ("me parece estar desorganizado… talvez por causa da informação sem saldo" — lista 🚜 peças da CASE W20E): linhas do Monta com / peças da máquina (`#pfwa-mc .mc-it`) em grade fixa: código em cima e descrição embaixo, marca numa coluna de 150 px (sem saldo = a própria caixa vermelha clarinha, a etiqueta "sem saldo" saiu), qtd sempre no mesmo lugar. Captura `feito-lista-alinhada.png`.
- v115.3287 + extensão **22.1** **⚡ Atalhos de Texto em cards no WhatsApp** (print dos Atalhos de Texto do PF: "como podemos levar isso para a extensão" → prévia `docs/referencias/whatsapp-atalhos/previa.png` → A + "e esses que tem essas funções?"; captura `feito.png`):
  o ⚡ da coluna (rótulo "Atalhos de Texto") abre os atalhos em GRADE de 2 colunas (`.rr-grid`/`.rr-card`, ícone do card do PF `x.ico` = `pfIconOverrideGet('atxt-'+id)` virado data: no `pfRrListaExt`); o "/" na caixa continua a lista com o texto. `pfRrLista` manda também os atalhos de ARQUIVO (`arq` → `materialMandar` = motor `enviarArq` ou cola na caixa), ordem do PF (`pfCardOrder_atalhosTexto`) como desempate do uso,
  e nos de cadastro (`formularioCliente`): 🔗 `link` (`pfRrModoCad` pelo nome À VISTA/NOVO A PRAZO/REANÁLISE → acao `rrLink` → `pfRrLink` = `pfExtCadLink` do cliente, senão link do formulário do atalho; mensagem na caixa) e 📄 `prench` (acao `rrPreencher` com foco → `pfRrPreencher` abre o `ferrAtalhosTextoAbrirPreencher` e, se o cliente mandou foto/PDF na conversa (`docCliAchar`), já roda o `ferrAtalhosTextoPreencherAnalisar`).
- v115.3288 + extensão **22.2** ("acho que algumas coisas estão inúteis aqui" → "pode tirar"): saíram da coluna de botões do PF no WhatsApp 🎤 Descrever áudio (cada áudio tem o botão; liga/desliga em ⚙️), 📦 Saldo (Alt+B) e 📤 PDF (painel da cotação). Ficam 🏷️ Resposta curta, 🔔 Avise-me, CRM, ⏰ Lembrete, ⚡ Atalhos de Texto, 🤖 Assistente (`BOTOES` + `PF_EXT_BOTOES` iguais).
- v115.3289 + extensão **22.3** **🎤 Áudios no resumo do CRM** ("áudios tbm estão indo para o CRM? se estão sendo analisados para ver se é importante" → "quero!"): o 🧠 resumo da IA via só "[áudio]". Agora `pfResConv` (só com `a.aud`, extensão 22.3+) devolve `{audios:[ids]}` dos áudios sem transcrição dos dias que vai resumir; a extensão (`resEnviar`) baixa cada um pelo motor `midia {id}` → acao **`audioTx`** → `pfAudTx` (transcreve com a chave do Groq `pfExtTranscreverAudio`, guarda em localStorage `pf_aud_tx` por id da mensagem, até 3.000; falhou = '' e não tenta de novo, 429/500 tenta depois) e pede o resumo de novo — no prompt o áudio vai com o texto e "[áudio — transcrição do que foi FALADO]", e a IA decide a importância (🔴/🟡) junto. Até 25 áudios por vez, 4 voltas. O "📝 Descrever este áudio" na mão também guarda (`audioTx {id,texto}`). Sem chave de transcrição = como antes. `resMsgs` manda o `id` dos áudios.
- v115.3290 LENTIDÃO (log: "TRAVA DE 75.8 s" — `vendasBuscarPorSerieInput 75758ms` digitando no Série/modelo da cotação, 887 peças): cada linha da lista chamava `pfCatEnvIdx` (etiqueta 📖 nº, 🧰 kit, CJ) e ele relia + convertia o `pfCatEnv_v1` inteiro (~700 KB) só pra conferir o ts. Agora o cache do índice confere pelo TEXTO guardado (`c.raw`, mesma string do `pfSafeGetItem`) e só converte quando mudou. Busca que passar de 1 s escreve "⏱ busca Série/modelo levou N ms: …" com o tempo de cada parte (`PF_SERIE_TM_FNS`). **Função chamada por linha de lista: nunca reler/converter blob grande dentro dela.**
- v115.3291 + extensão **23.0** **busca Série/modelo no padrão + grupos novos + Na reforma** (Vitor: "essa tela… desorganizado, muito colorido… roxo… maiúsculas e minúsculas" → prévias `docs/referencias/serie-modelo-padrao/`
  → "vou na C e extensão na B" + "Pinos e buchas um grupo só" + "FPS com parafusos, porcas, pinos e retentores dos FPS" + "filtros um grupo só, classificar de onde: motor, hidráulico, transmissão" + nível na reforma; capturas `feito-*.png`):
  a janela da busca Série/modelo (`vendasBuscarPorSerieInput`) tem filtros na COLUNA DA ESQUERDA (`window._vendasSerieSideHtml`, montado no `vendasSerieAgruparHtml`; cada filtro conta com os outros ligados `_passa`): componente, **Na reforma**
  (`window._vendasSerieNivel` 1/2/3), grupo (`_vendasSerieGrupoP`; Filtros abre "de onde é" `_vendasSerieFOrig`), tipo de peça (select) e série. Linha da peça `.pfSrRow` (código + marca, descrição, nível clicável, qtd); faixa "N peças que sempre trocam → Selecionar as N"
  (`vendasSerieSelVisiveis`). Grupos `PF_PECA_GRUPOS_PADRAO`: + `pin` Pinos e buchas (PINO sai de Fixação, BUCHA de Rolamentos — config salva migra no `pfPecaGruposLoad`), `fil` Filtros, `fps` FPS (peça do grupo fps das Peças por máquina ou descrição com
  dente/unha/lâmina/adaptador… — aí o retentor/parafuso/porca/pino vão pro FPS e o retentor NÃO é vedação), `rod` Rodante; Fricção e freio NÃO virou grupo (o Na reforma cobre). Membro de grupo = `pfSerieGruposDe`. **Nível na reforma** `pfRefNivelDe`: à mão
  **`pfReformaNivel_v1`** {por:{códigoSóLetrasNúmeros:1|2|3},ts} > `pfRefNivelAuto` (descrição + componente: vedação/disco/separador/rolamento/filtro/bronzina… = 1; bucha/engrenagem/pistão/mola/fixação… = 2; carcaça/eixo/cubo… = 3; kit de reparo/vedação = 1).
  **De onde é o filtro** `pfFiltroOrigemDe`: à mão **`pfFiltroOrigem_v1`** > `pfFiltroOrigemAuto` (`PF_FILTRO_ORIGENS` motor/hidráulico/transmissão/cabine/outros). As 2 chaves nas 3 listas da sync. Extensão 23.0: no Alt+B, as variações da mesma máquina (CASE W20E, W20E 12-08 a 12-16,
  W20E Reforçada) viram 1 cartão com "também:" (`.ab-mq`), componente = linha com "Peças ›" (`.ab-cr`); na lista de peças (Monta com / peças da máquina, `#pfwa-mc`) campo **Cliente: nome ou código (PF ou JBoss)** (`mcCliHtml`/`mcCliBuscar` → acao `clientesSugerir`) → "Cotação de X" =
  `cotHoje('',itens,k)` (vazio = o cliente da conversa, como antes).
- v115.3292 ("ja vamos fazendo essas outras" — telas fora do padrão): o ROXO (#7B2D8B/#8E44AD) saiu das telas do sistema (80 linhas): botão roxo = verde #1e8a4c, cabeçalho/selo roxo = #1c2940, texto roxo = link #1F5FA8, fundo lilás = #f6f8fa — Componentes Cardan (busca geral, família, colar print, Spicer), Cadastro/Reativação e histórico, Uso da IA, Importar aplicações, 📈 O tamanho do PF, Modo TV, Meu dia, lembrete, Dashboard (Mandar pro mapa), Permissões, Comparar séries. Continua roxo só onde é COR DE CATEGORIA (paletas de gráfico/grupos/Órbita, etapa do Kanban/Meus pedidos, óleo, card de Ferramentas). Captura `docs/referencias/serie-modelo-padrao/feito-roxo-*.png`.
- v115.3293 **☀️ Meu dia no padrão — opção B** (prévia `docs/referencias/meudia-padrao/previa.png` → "Vamos na B"; capturas `feito.png`/`feito-estreita.png`): `pfCrmMeuDiaRender` = faixa escura (botões iguais 32 px pelo CSS `.pfMdTop button`, KPIs clicáveis escolhem o assunto) + busca "Abrir o CRM de um cliente" + **coluna da esquerda** com os assuntos (`.pfMdSide`: ⏰ Retornos, 📄 Cotações pra cobrar, 📞 Pra contatar, 💬 Conversa não compra, e os blocos que antes ficavam empilhados — 📦 Meus pedidos, 🌱 Leads, 📣 Chegou, ⏱️ Atendimento, 📚 Catálogos — só quando têm algo) e a lista do escolhido ao lado (`.pfMdRow` linha cinza em grade: nome · etiqueta/valor · detalhe · até 2 botões + ⋯ `pfMdMais` com abrir cotação/CRM/Fechou/Perdeu/🗑 Tirar). Escolha em `window._pfMdSec`/localStorage `pf_md_sec` (`pfMdSecSet`); sem escolha = 1º com itens. Cor só dizendo algo (etiqueta vermelha atrasado/atenção, laranja hoje/conferir, verde em dia/crescendo). Tela < 1000 px: assuntos viram fila de chips e a linha empilha. CSS em `pfMdCssGarantir`. Tour do Meu dia atualizado (passo da coluna).
- v115.3294 **🛒 Mesa do comprador no padrão — opção B** (prévia `docs/referencias/mesa-padrao/previa.png` → "VAMOS NA b TBM"; capturas `feito*.png`): assuntos na coluna da esquerda (mesmas classes do Meu dia `.pfMdSide/.pfMdSi`, `pfMdCssGarantir`): 📨 Pra comprar agora · 📦 Repor estoque · 🗂️ Em cotação · 🚚 Comprado, esperando · 🧺 Carrinho (abre a janela) · 📄 Ordens de compra, e a lista do escolhido larga ao lado. `window._pfMs.sec` (localStorage `pf_ms_sec`, `pfMsSecDeAba` — pfMesaAba('mesa'|'repor'|'oc') continua valendo). `pfMesaColunasHtml` agora devolve só a barra de filtros e guarda cada coluna em `window._pfMsCols[sol|rep|cot|oc]`; `pfMsCol` = cartão com faixa escura; `pfMsLinha` = linha cinza (checkbox verde). Saíram as abas do cabeçalho, a fileira de números e o ⛶ ampliar; Ajustes foi pro ⋯ Mais (em cima ficam Colar lista, Como usar, ⋯ Mais). Passos 1–5 em pílulas brancas (aberto = verde clarinho); filtros 32 px cantos 10, ligado = verde.
- v115.3295 + extensão **23.1** BUG ("fui preencher a Vento Sul… mudei a janela e mudou o Chai Tractor"): o 👤 Salvar contato usava a conversa aberta NA HORA DE SALVAR (`contatoAt`) — trocar de conversa com o cartão aberto
  gravava o nome no WhatsApp (e o telefone no PF) do contato errado. Agora `svAbrir` guarda a conversa do cartão (`SV._c` nome/tel + `SV._cid` = id pelo motor, op nova `ativoId`); `svSalvar` usa o `SV._c`; `waSalvarNome` salva pelo motor com esse id e, sem o id, NÃO mexe no WhatsApp (avisa); a etiqueta "Cliente PF" só vai se ainda está na mesma conversa. Simulador: motor de mentira salva pelo id.
- v115.3296 **cabeçalho da cotação no padrão — opção B** (prévia `docs/referencias/cotacao-cabecalho-padrao/previa.png` → "vamos na B tbm"; capturas `feito.png`/`feito-mais.png`/`feito-1024.png`):
  `vendasCabecalhoCompactoHtml` (fora do pedido em edição) desenha um cabeçalho só (`data-estilo="n"`): faixa escura com código, nome grande (campo transparente, letra branca), 🔍 Trocar, 🏢 Unidades,
  nº/data, Detalhes ›, CRM, ✏️ Cadastro (32 px, cantos 10, sem maiúscula); embaixo uma linha de texto (fantasia se diferente · CNPJ · cidade · perfil · crédito) e pílulas UF (select só sem estado no cadastro) /
  Condição / Comprador / Margem; avisos como antes. O seletor C1/C2 sumiu (C1/C2 ficaram no código, sem uso). CSS `#vendasCabCompacto[data-estilo="n"]` (as regras antigas forçavam 36/40 px). Barra dos itens:
  código+qtd+Adicionar e Série/modelo 32 px cinza clarinho, 📥 Subir lista / colar print VERDE, **⋯ Mais** (`vendasItensMaisAbrir`: Marcar aplicação, Pedido de compra do cliente, Trazer de outra cotação,
  Cotar só uma marca, Só a tabela, ordem/larguras padrão — os botões antigos ficaram escondidos no DOM); Tabela/2 linhas/Compacta e 🏷️ Informações | Ocultas em seletor segmentado. Tour da cotação ajustado.
- v115.3297 **Nova RMA e Novo lembrete no padrão** (prévia `docs/referencias/rma-lembrete-padrao/previa.png` → "Manda bala"; capturas `feito-rma.png`/`feito-lembrete.png`): classes compartilhadas `.pfJn*` (`pfJnCssGarantir`: cartão branco cantos 14, faixa escura com ✕, campos cinza 32 px cantos 10, seletor segmentado, chave liga/desliga, chips, rodapé com Cancelar + ✔ Salvar verde) + `pfJnEscLigar(ov,temAlgo,fechar)` (Esc fecha só a janela de cima, pergunta se tem algo digitado) + `pfJnAltMax()` (acima do dock). `rmaFormHtml`/`rmaRenderItensArea`/`rmaSetTipo` refeitos (mesmos ids; itens = Código/Marca/Qtd/Motivo + descrição embaixo; "✔ sugerido pelo pedido de venda" `#rmaVendDica`); fechar = `window._rmaNovaFechar`. `pfLembreteNovoAbrir` refeito (Repetir em chips com os radios `lbRep` escondidos, dias da semana verdes, som em chave; `window._pfLbFechar`). **Janela nova simples → usar as classes .pfJn*.**
- v115.3298 + extensão **23.2** **cabeçalho e abas do painel da extensão — opção B** (prévia `docs/referencias/extensao-cabecalho/previa.png` → "vamos na B"; captura `feito.png`): linha de cima = logo + PartsFlow + pílula `.pfwa-con` (verde com a versão quando conectado; laranja Dê F5 / vermelho PF fechado) + 3 botões iguais 28 px `.pfwa-ib` com ícone de traço fino (⚙️ config, ? ajuda, › recolher). O `.pfwa-ver` e o `.pfwa-cabsub` saíram da tela; o seletor A|D foi pras Configurações (seção 📍 Onde ficam os botões do PF, acao `visSet`). Abas Cotação/Cliente(ou Fornecedor)/Histórico/Peças com ícone SVG no lugar do emoji.
- v115.3299 **Mapa de Compras no padrão — opção A** (prévia `docs/referencias/mapa-padrao/previa.png` → "A mesmo"; capturas `feito-passo1/3/4.png`): etapas em pílulas (`pfMapaStepsPintar(n)`, chamada no `mapaGoStep` e no `mapaRender`: atual = escura `.on`, feita = verde `.ok`) + pele de CSS só no Mapa (`pfMapaPadraoCss`, `#mapaView.pfMpad`): cartões cantos 14, cabeçalho das tabelas cinza claro, campos cinza, botões 32 px cantos 10, botões laranja viram brancos e os verdes = #1e8a4c. Passo 4: título de cada item = faixa escura (`.pfMpItHd`), tabela igual a de hoje; barras de baixo `.pfMpBar` nos passos 3 e 4 (Voltar · N de M decididos · Devolver pra cotação · Gerar solicitação). Passo 3: "Não tinha nada" / "Subir resposta". Painel Fornecedores do mapa com faixa escura e chave verde (laranja = só em alguns itens). Faixa do rascunho mais fina com Descartar / Criar o mapa. **Coisa nova no Mapa → as classes da pele já pegam; botão novo no #mapaBody com background laranja vira branco sozinho.**
- v115.3300 **Cálculo NF no padrão** (prévia `docs/referencias/nf-padrao/previa.png` → "Pode"; captura `feito.png`): `pfNfCssGarantir` (classes `.pfNf*`, escopo `.pfNf`): um cartão com faixa escura (‹ Voltar, título, fórmula `#nfFormula` que acompanha o desconto), Cliente / 📋 Colar print / ⬆ Carregar arquivo / chip verde do status / desconto (slider verde), opções do PDF em chave (`.pfJnSw`, mesmos ids `nfMostrarPix`/`nfMostrarDesconto`); tabela `.pfNfTab` com cabeçalho cinza claro e bolinha de cor nas colunas de resultado, total em faixa escura, adicionar item numa linha cinza (`.pfNfAdd`); Últimos cálculos em linhas cinza com Abrir ›; barra presa embaixo `#nfFt` (`#nfFtTotal` = N itens · total pro cliente, Novo cálculo, 📋 Copiar PDF ▾ com o menu abrindo pra cima). Contas, arrastar, editar e PDF iguais.
- v115.3301 **Me Avise no padrão** (prévia `docs/referencias/meavise-padrao/previa.png` → "Pode"; captura `feito.png`): `ferrMeAvise` = cartão `pfMaCssGarantir` (classes `.pfMa*`): faixa escura (‹ Voltar, título, "N itens monitorados · N chegaram", 📋 Colar print / ⬆ Carregar arquivo / ⋯ Mais `pfMaMais` = trocar e-mail do aviso, ativar notificações), coluna da esquerda com Situação (`window._maFSt`) e De onde veio (`window._maFOrig`; Colocados à mão/De solicitação — escolher grava o antigo `meAvise_ocultar_solic`; a caixinha "Ocultar itens vindos de Solicitação" saiu), contagens pela base `window._maTodosBase` (depois da busca, que agora acha também código/marca). Adicionar numa linha cinza com Código/Marca/Cliente (nome ou código → `pfMaAdicionar` preenche os campos escondidos maCodCliente/maNomeCliente)/Observação; o e-mail extra foi pro ⋯ do item (`pfMaItemMenu`: WhatsApp, e-mail extra, excluir). Linhas cinza: peça (código+marca), cliente (código · SOL · ✉), pedido, situação em etiqueta (laranja aguardando, azul comprado/faturado, verde chegou), desde, ✅ Chegou (some quando já chegou; aí 💬 Avisar). Rodapé com o e-mail do aviso e as notificações. Ações (maChegou/maRemover/maExcluirSelecionados/ordenação) as mesmas.
- v115.3302 **Cadastros no padrão — transportadora e produto** (prévia `docs/referencias/cadastros-padrao/previa.png` → "Pode"; capturas `feito-*.png`): faixa de cima (`.pfCadHead`) com Voltar 32 px e as abas
  num seletor segmentado à direita (sem emoji). CSS compartilhado `pfCadCssGarantir` (classes `.pfCadP .pc*`). **Transportadoras**: `cadRenderTransportadoras` = busca (`_cadTranspBusca`), 🖨 Imprimir, 🚚 Horários do carro, + Nova; linhas
  cinza com etiquetas (🚚 carro sai HH:MM pelo `pfSaidaRegDeTransp`, laranja sem e-mail de frete/telefone), clique edita, ⋯ = `pfCadTranspMenu`. `cadFormTransp` = cartão com faixa escura (📋 Colar print / ⬆ Carregar arquivo / ➖ / ✕), partes
  Empresa / Onde fica (+ **Carro sai às** = select das regiões do pfSaidaCfg → grava em `pfSaidaCfg_v1.transp` pela razão e fantasia no `cadSalvarTransp`) / Contato / Regiões / Observações; Esc e ✕ perguntam se mudou (`cadTranspFechar`/`pfCadTranspSnap`);
  salvar mantém os campos que o formulário não mostra (+ tsMod). **Produtos**: barra = busca + ⋯ Mais (`pfCadProdMais`: Importar, Criar fichas faltantes, Padronizar) + Novo produto verde; filtros Marca/Linha/Grupo/Subgrupo/NCM numa linha;
  linhas com foto, código · marca, descrição e etiquetas (sem foto, falta NCM, conversões, linha), ⋯ `pfCadProdItemMenu`. **Ficha do produto**: o `cadFormProduto` final ganhou um embrulho `pfCadFichaPadrao` que só MUDA DE LUGAR os elementos (ids iguais):
  faixa escura (código · marca · descrição, ✕ = Esc), coluna da esquerda com as partes (`.pfCadFNav`, na ordem da tela; ● laranja = falta, número = quantas) e títulos `.pfCadFSecT`, campo vazio importante em laranja (descrição completa, NCM, grupo),
  Esc pergunta se mudou. Rodapé Cancelar/✔ Salvar preso embaixo por `pfCadFtPrender(card,ft)` (o `#pfMain` tem overflow e o sticky não segura: vira fixed enquanto o fim do cartão está fora da tela). Ficha técnica de máquinas = próxima.
- v115.3303 + extensão **23.3** **Ficha técnica de máquinas no padrão — opção A** (prévia `docs/referencias/ficha-tecnica-padrao/previa.png` → "vou na A… mais padronizado, familiar e fácil de entender"; captura `feito.png`):
  `ftRenderForm` = cartão `.pfFt` (CSS `pfFtCssGarantir`): faixa escura com marca+modelo e ✕ (= `ftCancelarForm`), plaqueta em linha cinza (`ftPlaquetaBlocoHtml` refeito: 📋 Colar print escuro / ⬆ Carregar arquivo branco / Ler plaqueta verde, mesmos ids),
  Marca/Modelo/Categoria/Ano/Série em campos cinza 32 px; **confirmado** = campo verde com ✔ (botão `.pfFtCf` dentro do campo → `ftCfTog`; a caixinha `ftF_x_ok` continua, escondida, e o `ftSalvarForm` lê igual); componentes = `<details class="pfFtComp">` em linha cinza
  com o resumo (fabricante + modelo) e a etiqueta ✔ confirmado / conferir / + preencher, abrem os campos + plaqueta do componente; tudo repintado a cada 0,6 s (`ftCfLigar`/`ftCfPintar`: IA, rascunho e tradução escrevem direto). Rodapé Cancelar / ✔ Salvar.
  Cabeçalho de Máquinas: Voltar/botões 32 px cantos 10, Cards|Lista segmentado, ⋯ Mais (`maqCabMais`: Colocar peças, Tabela das fichas, Grupos e tipos, Tour) e só + Nova máquina verde (tour ajustado).
  Junto (extensão 23.3, "um atalho aqui, que leve direto para o cadastro da entidade"): etiqueta "✏️ Cadastro ›" na faixa escura do cliente no painel do WhatsApp (`cadAbrirK` → irTela `cadcliK`); o `cadcliK` acha também pela razão/fantasia (chave r:) e avisa quando não tem cadastro.
- v115.3304 + extensão **23.4** BUG (print: "ta em cima da caixa de texto" — menu de anexar do WhatsApp (Documento, Fotos e vídeos, Câmera…) com a coluna de botões do PF por cima):
  `botsCobertos()` (300 ms) — menu/lista pequena do WhatsApp (role menu/listbox/application ou data-animate-dropdown, menor que 460 px e 75% da altura, sem mensagens dentro) ou popup com 2+ itens do menu de anexar
  embaixo da coluna `#pfwa-bots` → `html.pfwa-botsoff` (visibility hidden só na coluna); fechou o menu, volta. Testado no simulador com um menu de mentira.
- v115.3305 + extensão **23.5** BUG ("eu aceitei todos. mas não preencheu nada. pq?" — 🔎 pesquisa no 👤 Salvar contato do Hernan - Brasif GO): `pfPqDecidir`/`pfPqCadDe` só achavam o cadastro pela chave "c:CÓDIGO"; cliente ligado pelo nome (chave "r:RAZÃO", pedidos do JBoss) dava erro e nada era gravado — e o aviso ficava no topo da lista, fora da vista. Agora `pfPqCadAcha(cl,k,nome)`: chave igual > código sem zeros > razão/fantasia só letras+números (chave r: ou nome da pesquisa); sem cadastro nenhum, cria a ficha mínima (`pfExtCadDoCli`) e a pesquisa passa a usar a chave "c:" dela. Extensão 23.5: aviso de erro em destaque e rolado pra vista.
- v115.3306 **Leitor de Peças no padrão — opção A** (prévia `docs/referencias/leitor-padrao/previa.png` → "vamos na A"; capturas `feito-entrada.png`/`feito-revisao.png`): `lpRenderFerr` = um cartão `.pfLp*` (`pfLpCssGarantir`): faixa escura (‹ Voltar, título, resumo "N itens lidos · N corrigidos · N pra conferir"), Colar print / Carregar arquivo / caixa de texto, ⚙️ Regras de leitura · 📊 Mapeamentos de Excel · 📜 Últimas leituras em linhas cinza que abrem, "✨ Extrair itens" verde no rodapé. Revisão em linhas cinza (laranja = corrigido/conferir, dúvida virou etiqueta embaixo da descrição, ✕ cinza), Baixar + 📋 Copiar verde presos embaixo. Mesmos ids e funções; `lpCampoKeyNav` ficou global (antes as setas ↑↓ entre linhas não achavam a função).
- v115.3307 LENTIDÃO ("deu uma travada aqui. veja o que foi" — log: "🚜 índice das máquinas montado pro frotaDetectar em 71732 ms", trava de 71,7 s em Ferramentas): o `maqIndice` tinha 2 buscas "todos contra todos" — máquina gravada na série SEM marca varria todas as máquinas pra cada uma (`_porMod` agora indexa pelo modelo) e componente da ficha sem série achada varria todas as séries com `maqAN` pra cada um (`_serAN` + `_serMemo`) — e lia as aplicações (2 MB) 2x (`_apl`, 1x). Teste com dados inflados: 1.026 → 66 ms, mesmo resultado. Passou de 1 s = console "🚜 maqIndice levou N ms (…): ler aplicações · fichas e manutenção · tabelas veículo direto · cardan · séries de componente · ligar séries · fichas → série · montar a lista". O "pôr na frota?" da extensão não monta mais o índice escondido (só pergunta quando ele já existe). Junto: `pfRmaEventosLoad is not defined` na tela inicial (o ciclo da home roda antes do bloco que define a função) → protegido com typeof.
- v115.3308 ("não dá para fz um desse no modo imagem e pdf. para eu só copiar e já colar no whats?" + "coloca um campo de observação, caso eu queira colocar outro endereço de entrega" — 🚚 Cotação de Frete): campo **Observação** no formulário (`window._pfFreteObs`, textarea depois dos volumes) → vai no texto copiado ("OBSERVAÇÃO: …"), no cartão laranja "Observação" do modelo (`pfFreteMontarHtmlGenerico(…,obs)`) e na rota do Mapa de Transportadoras (`obsFrete`). A pré-visualização (`pfFreteMostrarPreview`, botão "🖼 Imagem / PDF / e-mail") ganhou **🖼 Copiar imagem (WhatsApp)** (`pfFretePreviewImagem`: html2pdf → canvas → PNG na área de transferência; sem permissão = baixa o PNG) e **📄 Baixar PDF** (`pfFretePreviewPdf`, A4, nome `cotacao-frete-<cliente>`); o "Copiar e abrir e-mail" continua.
- v115.3309 **detalhe da Pendência no padrão** (prévia `docs/referencias/pendencias-padrao/` → "pode fazer"): `pfPendenciasVerDetalhe` = cartão `.pfJn*` (faixa escura com título, "salva em", ✔ feito e ✕; descrição em caixa cinza; anexos em linhas cinza com "abrir ›"; embaixo 🗑 Excluir discreto à esquerda + ✏️ Editar + ✔ Marcar como feito verde; editando = campos cinza, anexos com ✕, Cancelar + ✔ Salvar). Esc fecha (editando pergunta se mudou, `pfJnEscLigar`); fundo só fecha se o clique começou nele. Mesmos ids; fechar = `window._pfPendDetFechar`.
