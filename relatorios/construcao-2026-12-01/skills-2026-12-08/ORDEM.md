# ORDEM DE SERVIÇO — As skills do passo 4 (menos a da ordem de serviço), ao mesmo tempo que a trava

Montada pela gerente em 08/12/2026, a pedido do Samuel (chat 08/12: "da para escrever a trava e as skills junto?" · "no
caso, ao mesmo tempo", D-969). Trabalho novo, pasta nova (D-936): é a primeira ordem desta pasta, por isso não continua
nenhuma. Espera o "pode" dele antes de abrir (D-926).

## Passo do plano
Passo 4 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`), as skills, com os Adendos 4, 5 e 6. **Só a parte de criar
as skills.** Encolher o `CLAUDE.md` e os arquivos dos agentes fica para depois de a trava e o porteiro estarem ligados
(D-969).

## O objetivo
Escrever sete skills pequenas do projeto, com a criadora oficial da Anthropic, trazendo para elas o "jeito de fazer" que
hoje está espalhado no `CLAUDE.md`, nos quatro arquivos de agente e no Livro. Nenhuma regra nova (D-963, item 2).

As sete (D-963, item 4; "planejar" e "layout" dobrados dentro de outras, porque não vai mais existir agente de layout nem
de planejar — Samuel, 08/12: "É porque não vamos mais ter agentes de layout e planejador"):
1. **como perguntar e responder ao Samuel** (o §11.13 e o §2 do `CLAUDE.md`);
2. **a tela do programa**: pilotar a janela sem atrapalhar o Samuel (o que hoje está no `verificador.md`) e mexer na tela
   (o que hoje está no `layout.md`);
3. **a Central**: ler ordens e respostas, responder, gravar, com os dois pedidos novos do plano, 2.14 (a resposta dada no
   chat gravada no item, "respondida pelo chat"; "me ajuda a responder as perguntas paradas da Central", uma por vez);
4. **testes de imagem e gabarito**: a base é a skill que já existe, `.claude/skills/conferir-testes-visuais/` — ela é
   ampliada, não copiada (uma segunda skill sobre o mesmo assunto seria a mesma regra em dois lugares, erro E05);
5. **investigar e planejar** (o 2.5 e o 2.8 do plano da construção);
6. **publicar** (versão, instalador, GitHub);
7. **criticar plano** (a lista do que procurar do antigo passo 5; Opus alto quando o conferente a usa, D-967).

**Fica de fora:** a skill "ordem de serviço e entrega" (depois da trava, D-969). Limite duro ("não pode") não vira
skill: fica na trava e no porteiro (D-963, item 5). Skill diz como fazer.

## Onde mora
`.claude/skills/<nome>/SKILL.md` (uma pasta por skill), com `evals/` dentro, no formato da criadora. A criadora é a
`anthropic-skills:skill-creator` (a oficial que vem da conta dele no claude.ai, D-970), em
`C:\Users\fotog\.claude\skills\synced\0ab303da-b2e9-4ac1-b934-0dc81c46bc39_aa575b87-c328-4dd7-88ad-320bc2d14425\skill-creator\`
(só ler e rodar o `scripts/quick_validate.py` dela; nada é instalado nem mudado lá).

## Todas as cópias conhecidas
Não é conserto. Para cada regra que vai para uma skill, diga no ONDE-PAREI de onde ela veio (o número R da
`tabela-regras.md` da triagem, o parágrafo do `CLAUDE.md` ou do arquivo de agente, a decisão do Livro). A mesma regra não
pode ir para duas skills (E05).

## Pode mexer
- `.claude/skills/perguntar-ao-samuel/` (novo)
- `.claude/skills/tela-do-programa/` (novo)
- `.claude/skills/central/` (novo)
- `.claude/skills/conferir-testes-visuais/` (ampliar; o nome da pasta fica)
- `.claude/skills/investigar-e-planejar/` (novo)
- `.claude/skills/publicar/` (novo)
- `.claude/skills/criticar-plano/` (novo)
- `relatorios/construcao-2026-12-01/skills-2026-12-08/` (o ONDE-PAREI, a lista "de onde veio cada regra" e os testes)

Os nomes das pastas podem mudar se a criadora pedir outro formato; dizer no ONDE-PAREI.

## Não pode mexer
Todo o resto. Em especial: **o `CLAUDE.md` e `.claude/agents/`** (não encolhem até a trava ligar, D-969); o Livro; o
plano; a Central (a skill da Central ensina a mexer nela, mas o agente não grava lá); `regras_dos_agentes/`, `ganchos/`,
`core/`, `ui/`, `tests/`; a pasta da criadora no disco C; nenhum `git config`; **nenhuma junção de ramos** (D-930);
nenhum commit fora do ramo desta ordem; nada apagado; nenhuma janela na tela do Samuel (a página de resultado da criadora
sai só como arquivo, com `--static`, nunca abrindo o navegador); **nenhum outro agente** (os testes "com e sem a skill"
da criadora pedem agentes: quem os abre é a gerente, depois da entrega).

## Prova que falha antes e passa depois
Na partida as sete pastas não existem (a da imagem existe só com o texto antigo). No fim:
1. `quick_validate.py` da criadora passa em cada uma das sete.
2. Cada `SKILL.md` tem menos de 500 linhas, e a descrição diz "quando usar" de um jeito que cabe numa frase (D-963, item 4:
   "o que não cabe numa frase de 'quando usar' não é skill").
3. Cada skill tem de 2 a 3 casos de teste em `evals/`, no formato da criadora (`references/schemas.md`), tirados de
   pedidos reais do projeto (uma ordem, uma pergunta, um print de verdade, sem inventar).
4. A lista "de onde veio cada regra": toda regra marcada SKILL na `tabela-regras.md` da triagem tem destino (uma das sete,
   "fica para a skill da ordem de serviço", ou "não é jeito de fazer: trava/porteiro", com o porquê). Nenhuma fica sem
   destino; nenhuma em duas skills.
5. Nenhuma regra nova: cada frase de cada skill aponta para a origem na lista do item 4.

## O que o Samuel vê
Nada muda no programa do Kaique. Depois da entrega, a gerente roda os testes da criadora (agentes com e sem a skill) e
manda a ele a página de resultado (arquivo), para comentar. A prova final de cada skill (um agente novo, só com uma ordem
real e a skill, sem o `CLAUDE.md` antigo, cumpre o serviço — D-963, item 6) vem depois, com a gerente.

## Cabeçalho
- **Quem faz:** a gerente, nesta conversa (D-971: "eu acho que você pode fazer aqui mesmo, e depois pode seguir para construção da trava"). Onde a ordem diz "o agente", leia "a gerente".
- **Tipo de serviço:** regras dos agentes.
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\skills-2026-12-08` (a gerente cria depois do
  "pode").
- **Ramo:** `skills-2026-12-08`, saindo da ponta do ramo único `obra-2026-10-26` no momento do "pode".
- **Commit de partida:** escrito pela gerente ao criar a cópia.
- **Modelo e esforço:** Opus 5.5, esforço médio (escrever, D-897).

## Decisões
- **D-962** (Samuel, 08/12): "Ficam só dois papéis de agente: "trabalho" e "conferente". Os outros nomes de hoje (layout,
  central, investigador, crítico e os demais) deixam de existir como agente e viram skills." (linha inteira no Livro)
- **D-963** (Samuel, 08/12): as oito instruções do passo 4 (Adendo 5 do plano da construção, palavra por palavra). Em
  especial: "ela cuida do FORMATO das skills [...]. O CONTEÚDO vem das 158 regras da triagem de 27/11 e das minhas
  decisões no Livro. Nenhuma regra nova nasce no passo 4." · "As skills (6 a 8, não 46)" · "Limites duros não viram
  skill: ficam na trava (passo 2) e no porteiro. Skill diz como fazer; trava diz o que não pode."
- **D-969** (Samuel, 08/12): "da para escrever a trava e as skills junto?" · "no caso, ao mesmo tempo".
- **D-970** (Samuel, 08/12): "não precisa mostrar da onde vem, só pega a oficial da atropic e está tudo bem".
- Samuel, 08/12, sobre "planejar" e "layout": "É porque não vamos mais ter agentes de layout e planejador".
- **D-967**, **D-605**, **D-793**, **D-930**: as linhas inteiras no Livro.

## O que já está escolhido e testado
A skill `conferir-testes-visuais` (usada desde 30/07); as regras do `CLAUDE.md` e dos agentes, que continuam valendo
como estão até a trava ligar; as decisões do Livro sobre a Central (CLAUDE.md §10.10) e sobre como perguntar (§11.13).

## Erros possíveis deste serviço
Pelo programa da tabela (tipo "regras dos agentes", os arquivos do "Pode mexer"): E02, E05, E08, E10, E11, E12, E13, E14,
E15, E16, E20, E21, E22, E23, E25, E27, E29, E30, E31, C0-ag-1, C0-ger-1, C1-ag-1. Os que mais pesam: **E02** (regra
nova que ninguém pediu), **E05** (a mesma regra em duas skills, ou a skill nova repetindo a antiga), **E29** (a skill diz
uma coisa e o projeto faz outra), **E31** (duas regras que se contradizem: quando o `CLAUDE.md` e o Livro divergem, vale
a decisão mais recente do Livro; diga qual escolheu), **E22** (abrir agente para testar: não abra).

## Guia de leitura
1. Esta ordem, inteira.
2. `.claude/agents/implementador.md`; `CLAUDE.md`; `memoria/INDICE.md` — inteiros.
3. A `SKILL.md` da criadora inteira e o `references/schemas.md` dela (só a parte dos casos de teste).
4. `relatorios/triagem-das-regras-2026-11-27/tabela-regras.md` e `resumo.md`, inteiros.
5. `docs/plano/CONSTRUCAO-2026-11-30.md`, inteiro.
6. Os outros três arquivos de agente (`verificador.md`, `layout.md`, `pesquisador.md`) e a skill `conferir-testes-visuais`.
7. No Livro: D-962, D-963, D-967, D-969, D-970, as linhas inteiras; e, para cada skill, as decisões do assunto (busca pelo
   nome).
**Prova de leitura:** no começo do ONDE-PAREI, arquivo por arquivo, com quantas linhas leu.

## Tamanho da conferência
Completa: as sete skills contra a lista "de onde veio cada regra" e contra o Livro. Quem confere é um agente novo, com
ordem e "pode" próprios.

## Plano
**Completo:** ler → no ONDE-PAREI, a lista "de onde veio cada regra" (item 4 da prova) e, para cada skill, a descrição de
"quando usar" → escrever uma skill por vez (commit e push a cada uma) → os casos de teste de cada uma → `quick_validate`
→ entrega. Se uma regra se contradiz com outra, ou não cabe em nenhuma skill, pare e escreva em "Perguntas para o Samuel".
**Resumo (para o Samuel):** um agente novo escreve sete skills pequenas, com a criadora oficial da Anthropic, juntando o
jeito de fazer que hoje está espalhado pelas regras. As regras antigas continuam como estão. Ele não abre agente nem
mexe no programa. Depois eu rodo os testes das skills e te mando o resultado.
**Crítica do plano:** sem nova crítica (o jeito de testar é o da própria criadora).
**"Sim" do Samuel:** D-971 (08/12): "eu acho que você pode fazer aqui mesmo, e depois pode seguir para construção da trava".

## Entrega
O ONDE-PAREI e a resposta à gerente: as sete skills (caminho e a descrição de cada uma); a lista "de onde veio cada
regra"; o resultado do `quick_validate`; os casos de teste; as perguntas; o hash do último commit; as pastas deixadas fora
do projeto.
