# 🤖 PF respondendo sozinho no WhatsApp — Piloto automático do vendedor

> Ideia do Vitor (02/12/2026). **Ainda não feito** — só o plano, pra decidirmos juntos.
> Está guardado também em Ferramentas → 📚 O que o sistema faz → 💡 Ideias pro futuro.

## O problema

- Clientes ficam sem resposta enquanto você está num catálogo resolvendo algo complexo.
- Muitas vezes é coisa **simples**: um item só, um "tem?", um "manda o PIX".
- Você às vezes nem abre a conversa porque **acha** que é muita coisa, e era um item só.
- Mensagem aberta conta como lida, e o cliente fica esperando.

## O que você pediu

1. O PF **lê a mensagem sem abrir a conversa** (ela continua "não lida").
2. Faz a **pré-leitura do assunto**: é cotação? É pedido? É pergunta simples?
3. **Mostra o tamanho do pedido** na lista de conversas ("1 item", "8 itens", "foto de lista"), pra você saber se dá pra resolver rápido.
4. Se for **cotação simples**, o PF **já responde sozinho**.
5. O que ele não tiver certeza, **monta e te pergunta** antes. Pode ser numa tela no **iPad** quando você estiver ocupado.
6. Ele vai **estudando a sua rotina** pra aprender o que você responderia.

## Plano em 3 fases (do mais seguro pro mais solto)

### Fase 1 — Fila do simples (o PF prepara, você aprova)
- O PF lê as conversas não lidas por baixo dos panos.
- Pra cada uma, monta a resposta: cotação com preço, saldo, endereço, PIX…
- Tudo cai numa **fila de aprovação**: no PF, na extensão e numa tela própria pro iPad.
- Um toque pra **✔ Mandar**, **✏️ Mudar** ou **✖ Não**.
- **Nada sai sem você.**

### Fase 2 — Manda sozinho o que não tem erro
- Respostas que você aprovou várias vezes sem mudar passam a sair sozinhas. Exemplos: endereço, PIX, horário, "recebi, já te retorno".
- Você liga/desliga cada tipo.

### Fase 3 — Cota sozinho
- Cotação que cabe nas regras de "simples" (abaixo) sai direto pro cliente, com o preço pela margem dele.
- O resto continua na fila da Fase 1.

## O que precisamos definir juntos: o que é "cotação simples"

Sugestão pra começar (você ajusta):

| Regra | Sugestão |
|---|---|
| Quantos itens | até **3** |
| Saldo | **todos com saldo** (nada de "vou verificar") |
| Código | todos **achados com certeza** (sem "parecidos", sem conversão em dúvida) |
| Cliente | **já cadastrado**, com tipo e margem definidos |
| Regras especiais | cliente **sem** regra do Assistente diferente, sem título vencido, sem crédito pendente |
| Valor | até **R$ ____** (a definir) |
| Marca | só se o cliente não pediu marca que a gente não tem |
| Horário | só em horário comercial |

Fora disso, vai pra fila pra você aprovar.

## Cuidados

- **Nunca** mandar preço errado: usar a mesma conta da cotação (margem do cliente, regras, liberação de preço).
- **Limite por hora** e **1 resposta automática por conversa** até você responder, pra não virar robô chato (a mesma trava da saudação automática).
- Tudo que sair sozinho fica **registrado**: no CRM do cliente e numa lista "o que o PF respondeu hoje", com desfazer quando der.
- Começa **só com você**. Depois, se funcionar, libera pros outros vendedores.
- Um botão **🛑 Parar tudo**, na extensão e no iPad.

## O que já existe no PF e vai ser usado

- **Ler sem abrir a conversa:** o motor da extensão já faz isso, no "📄 Ver os itens sem abrir".
- **Ler códigos e quantidades da mensagem:** é a leitura do "📄 Cotar no PF".
- **Preço pela margem do cliente:** o mesmo cálculo da cotação.
- **Respostas rápidas** (endereço, PIX…): vêm dos Atalhos de Texto e do ⚡ no balão.
- **Saudação automática com as travas** (horário, 1 por conversa, limite por hora).
- **🧠 O que a extensão aprendeu:** já registra o que você responde pra cada tipo de pedido. É a base pra "estudar a rotina".
- **🤖 Assistente do WhatsApp:** já cota e manda PDF quando você pede pelo WhatsApp.
- **🎯 Calibração:** você ensina o PF o que está certo e errado.

## Próximo passo

1. Você revisa a tabela "cotação simples" e diz os números.
2. Faço a **prévia da Fase 1** (fila de aprovação + etiqueta do tamanho do pedido na lista de conversas) pra você ver antes.
