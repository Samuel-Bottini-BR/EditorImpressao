---
name: central
description: Use SEMPRE que for ler ou gravar na Central de decisões do Editor de Impressão (a página do claude.ai onde o Samuel responde) — ao abrir a conversa, entre uma tarefa e outra, quando ele disser "respondi", quando uma pergunta ou conferência nova ficar pronta, quando ele responder no chat algo que estava na Central, ou quando ele pedir ajuda para responder as perguntas paradas. Diz onde está cada coisa no banco, a ordem de ler, como responder, reabrir, gravar sem perder nada e avisá-lo.
---

# A Central de decisões

Tudo o que o Samuel precisa ver ou responder vai numa página do claude.ai com banco de dados, que salva na hora
(regra dele de 06/10/2026). Ele pediu em 21/10/2026: "tem que ser como uma central de decições, para tornar as coisas
mais rapidas e mais faceis". **Quem grava na Central é só a gerente.** Agente entrega a pergunta pronta no ONDE-PAREI,
no jeito da skill `perguntar-ao-samuel`, e a gerente confere antes de publicar.

- Página: https://claude.ai/artifact/XNFrsdVR7q4K8cBcxNftZy (slug do banco `f5e9efcb-3ac3-4e35-845a-ea51f84f7c04`).
- O código da página não está no git: leia a página antes de mudá-la.
- Abas: Decidir agora · Conferência · Respostas · Quadro dos trabalhos · Etapas · Agentes · Defeitos · Velocidade ·
  Ordens e ideias.

## Onde está cada coisa no banco

| coleção | o que guarda |
|---|---|
| `ordens` | ordens dele: `tipo` (juntar, continuar, parar, testar, comentar, resposta), `estado` (vista, feita), `resposta`, `respondidaEm` |
| `testes` | "testei no PC": bom ou ruim |
| `ideias` | ideias dele; nova vai para a Lista de espera do plano e fica `estado: "registrada"` |
| `config` | `prioridade.ordem` (a fila dos agentes), `agentes.max` |
| `respostas` | uma por pergunta: `opcao`, `opcaoNome`, `comentario`, `em`, `relatorio`; a gerente acrescenta `gerente`, `gerenteEm`, `lida` |
| `conferencias` | uma por aba da Conferência (os relatórios e as perguntas) |
| `geral/resumo` | o texto do alto (`frase`), as `novidades` (uma lista) e os `blocos` que abrem e fecham |
| `trabalhos/<id>` | o Quadro dos trabalhos |

O caminho antigo de montar tudo por script (`docs/plano/central/fonte.json` → `para_a_central.py` → gravação em lote)
está parado desde 26/10/2026; hoje se grava direto no banco, documento por documento.

## Ao abrir a conversa, e entre uma tarefa e outra

1. Leia as `ordens`, `testes` e `ideias` ainda não vistos, e as `respostas` sem `lida: true`.
2. Ao ler uma ordem, marque `estado: "vista"`; ao cumprir, `"feita"`, com `resposta` e `respondidaEm`.
3. Toda decisão dele, venha de onde vier, entra **na hora** no Livro de decisões (`docs/plano/DECISOES.md`) e no
   Registro de mudanças do plano, com as palavras dele. "Pôr no programa como está" não pula os testes antes de juntar.

## Responder uma resposta dele

- Responda **no próprio documento da resposta**: `gerente` (o texto, no jeito da skill `perguntar-ao-samuel`),
  `gerenteEm` (a data de verdade) e `lida: true`.
- **O comentário dele com dúvida se responde na página, não no chat** (07/10/2026: "não me responda no chat quando
  tiver questionamentos nas conferencias, responda nas conferencias."). Refaça a explicação da pergunta respondendo ao
  que ele escreveu (com imagem quando ajudar), mostre a questão de novo com opções tiradas do comentário, e no chat só
  um aviso curto de que a página mudou.
- **O comentário dele sobe e fica fixado** quando a pergunta volta: copie para o `historico` da pergunta
  (`[{quem: "samuel"|"gerente", em, texto}]`) e esvazie o `comentario` da resposta.
- **Responder de novo, guardando a antiga** (08/11/2026): para pedir resposta nova numa pergunta já respondida, ponha
  `reabrir: true`. Quando ele escolher de novo, a página passa a resposta antiga para `anteriores`
  (`[{opcao, opcaoNome, comentario, em}]`); nunca apague `anteriores`.
- **"Ainda não entendi" não é resposta**, mas conta como respondida por ele enquanto espera a gerente (fica verde e sai
  do número da aba). Quando a gerente grava `gerente`/`gerenteEm` mais novos que o `em` dele, a pergunta volta sozinha
  como "responder de novo". Refaça também a pergunta e os prints na Conferência.
- **No segundo "não entendi" na mesma pergunta**, não mande outra explicação: pergunte no chat qual parte não
  ficou clara (CLAUDE.md §11.13; o mesmo da skill `perguntar-ao-samuel`).

## Quando ele responde no chat uma pergunta da Central

Grave no documento da resposta (`respostas/<id da pergunta>`), com as palavras exatas dele em `comentario`, marcado
`respondidaPeloChat: true`, com uma linha em `conversa` e com `gerente`, `gerenteEm` e `lida: true` como numa resposta
qualquer
("Respondida pelo chat do Claude Code (data): ..."), e diga a ele numa linha onde gravou (plano da construção, 2.14).

## Quando ele pede "me ajuda a responder as perguntas paradas da Central"

Traga **uma pergunta por vez**, no jeito da skill `perguntar-ao-samuel`, espere a resposta, grave como acima, e só
então traga a seguinte (plano da construção, 2.14).

## Pergunta nova

- Pergunta de agente vai para a Central **na hora**, sem esperar a entrega (falha de 22/10/2026: as perguntas ficaram
  no ONDE-PAREI e ele perguntou "tem alguma coisa para responder já?"). A cada aviso de agente, leia a seção "Perguntas
  para o Samuel" do ONDE-PAREI dele.
- Antes de publicar, confira a lista da skill `perguntar-ao-samuel`; a que não passar volta ao agente.
- Pergunta nova vira aba na Conferência, cartão em "Decidir agora" e notícia no alto.
- Ao pôr cartão novo em "Decidir agora", mande aviso no celular dele.
- Relatório com muitas seções e tabelas: a citação de cada uma fica num bloco que abre e fecha, fechado de início
  (`resumo.blocos` = `[{titulo, linhas}]`, só texto; D-947, 07/12/2026: "Essa lista pode ser uma informação oculta com
  dropdows que eu abro e leio se quiser conferir").

## Abrir a página no navegador dele

Quando uma conferência nova fica pronta, a gerente abre no navegador dele com `start "" "<endereço>"` (a ação de abrir
da ferramenta não chega ao navegador dele), **só se ele já fez a conferência anterior e deu ok** (06/10/2026). Se ainda
há conferência sem resposta, só avise no chat que há outra pronta.

## Gravar sem perder nada

- Leia a versão atual do documento **logo antes** de gravar.
- Use o **horário de verdade** (em 13/11/2026 um horário inventado sumiu com um comentário dele).
- `novidades` é uma lista: para acrescentar uma notícia, regrave a lista inteira, com as antigas.
- O que já foi respondido ou resolvido sai do "para decidir", com uma frase dizendo onde ficou.
- Atualize a Central sempre que um trabalho muda de situação, um agente começa, entrega ou para, e em todo checkpoint.

## Celular

Antes de mudar a página, teste todas as nove abas, nos três jeitos de ver ("Lista que abre e fecha", "Caixa de
entrada", "Um por vez"), em 360 e 300 px de largura: nada pode passar da borda (falha de 08/11/2026: o Quadro e as
Etapas ficaram de fora do teste e ele achou no celular).
