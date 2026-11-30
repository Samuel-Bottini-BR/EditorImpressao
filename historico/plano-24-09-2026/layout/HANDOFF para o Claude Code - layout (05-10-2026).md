# HANDOFF — layout do Editor de Impressão (05/10/2026)

Para o agente de layout no Claude Code. A partir de agora **você faz os HTMLs de opções e mostra ao Samuel**; a conversa de planejamento no Cowork parou aqui (ficou lenta). Isto substitui a decisão 7 do plano ("o Cowork faz os HTMLs").

## Leia primeiro (nesta pasta `layout\`)
- `Plano de layout (rascunho).md` — tudo o que foi decidido, com histórico, custos (barato/médio/caro) e pendências.
- `ABRA-AQUI.html` — índice com todas as telas (Rodada 3 no alto, Arquivo embaixo). Abre sozinho, de qualquer pasta.
- `prototipo\*.html` — cada tela, clicável. `imagens\*.png` — os prints.

## Regras do Samuel (não quebre)
1. Planejamento apenas: **não mexer no código do programa** nem no PLANO DEFINITIVO. Se algo lá precisar mudar, avise; ele decide.
2. Em cada decisão: **2 ou 3 opções, com prós, contras e uma recomendação. Nunca decidir sozinho. Não inventar detalhe que ele não deu.**
3. **Nunca apagar nem substituir uma opção já mostrada.** Opção nova = tela nova ao lado.
4. **Os antigos vão para o "Arquivo"; os novos aparecem separados no alto.** Mas, ao reabrir uma escolha, **mostre as antigas junto das novas** para ele comparar, e **todas as versões são candidatas** — inclusive a primeira área de trabalho (`1-area-de-trabalho-opcao-1`) e o primeiro painel da direita (sanfona).
5. **Telas numeradas** e, no próprio HTML, campo de resposta por tela + botão "Copiar minhas respostas" (gera texto numerado para colar no chat). O `ABRA-AQUI.html` já tem isso; copie o jeito.
6. **Gravar direto na pasta `layout\`**. Nada de download.
7. Respostas curtas, português simples. Ele está aprendendo a programar.
8. Tela do Kaique: desenhar para **1280×657** (pior caso, 150%).

## O que já está decidido
- Photoshop puro, sem abas. Painel Automático que abre e fecha, com receitas; ordem livre das etapas (arrastar); o programa pergunta se pula páginas editadas à mão.
- Tema escolhido pelo usuário.
- Área de trabalho: opção 2 como base.
- Miniaturas (aprovado): padrão embaixo; pode ir para **esquerda ou direita**; e também **ver em pares**.
- Todas as páginas (aprovado): uma a uma ou em pares; no par, clique mostra as duas lado a lado, como vai ser impresso.
- Conferir (aprovado): faixa fina embaixo da página + botão que abre em tela cheia as páginas que precisam de atenção.
- Automático (aprovado): painel + botão que abre janela grande com a página ao lado (folhear e zoom) + "escolher páginas…" na grade (marcar/desmarcar).
- Menu da direita: ter **os quatro jeitos** no app, escolhendo dentro dele — sanfona, abas no alto, ícones na borda, painel flutuante.
- Trocar layout no app: **C — tudo livre**, como o Photoshop. (Você classificou isso como CARO. O Samuel ainda precisa confirmar com o gerente, porque aumenta a Fase 4.)
- Ordem de construção: **primeiro o padrão funcionando, depois as trocas.**

## O que está aberto (próximos passos)
1. **Tela inicial:** ele recusou as 4 (`2-tela-inicial-opcao-1..3` e `8-novo-tela-inicial`) e não disse por quê. Pergunte o que incomoda, faça opções novas e mostre **junto das 4 antigas**. O que ele já pediu: cartões para escolher; um clique abre ao lado um painel com opções e dá para folhear o livro.
2. **Padrão do Kaique** (o que aparece ao abrir pela primeira vez): sem resposta. Refazer a pergunta com **todas as versões como candidatas** (área de trabalho 1 e 2, os quatro menus da direita), não só as 3 que mostrei (`9-padrao-A/B/C`).
3. Miniaturas: desenhar as posições **esquerda e direita** (a tela `8-novo-miniaturas` só tem embaixo, ao lado esquerdo e pares).
4. Blocos que faltam: trilha de ferramentas, barra de opções, botões embaixo, Propriedades, Filtro, Histórico, menus, zonas achadas, margens/guias, cadernos, confirmar e processar, progresso/"Ficou pronto!", ver de perto/comparar, folhear, configurações/atalhos, idiomas e modelos, transcrição, caixas e avisos, recuperar trabalho, ajuda para o Kaique.
5. Depois: manual visual (cores, fontes, ícones) → protótipo final montado → teste do caminho de um livro → documento final "Plano de layout".
6. Perguntas antigas sem resposta: "Marcar como" ganhar iluminura/pintura e moldura; idioma do OCR (perguntar, detectar, ou detectar e confirmar); quais temas ficam; escala da tela do Kaique.

## Sobre os HTMLs
Os de `prototipo\` são pesados porque levam embutido o motor da ferramenta de design do Cowork. **Não reaproveite esse motor**: faça HTML simples, um arquivo por tela, com CSS e JS dentro, usando os existentes só como referência visual (cores: fundo #1E1F22, painel #26282C, azul #2F6FE0, laranja de aviso #F0A55C).
