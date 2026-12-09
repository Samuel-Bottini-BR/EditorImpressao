# ONDE-PAREI — As skills do passo 4 (08/12/2026)

Feito pela gerente nesta conversa (D-971). Ordem: `ORDEM.md` nesta pasta. Cópia `.claude/worktrees/skills-2026-12-08`,
ramo `skills-2026-12-08`, partida `9bfdc9fb`.

## Situação

**As sete skills estão escritas, cada uma com 2 casos de teste, e as sete passam no `quick_validate.py` da criadora
oficial** (`anthropic-skills:skill-creator`, D-970). Falta: rodar os testes da criadora (agentes com e sem a skill,
abertos pela gerente) e mandar a página do resultado ao Samuel; a conferência de um agente novo; a prova final de cada
skill (agente novo, só com uma ordem real e a skill, sem o `CLAUDE.md` antigo — D-963, item 6). Nada foi juntado no
ramo único. O `CLAUDE.md` e `.claude/agents/` não mudaram (D-969).

## Prova de leitura

| arquivo | lido |
|---|---|
| `ORDEM.md` | inteira (a gerente escreveu) |
| `CLAUDE.md` | inteiro (carregado no começo da conversa) |
| `.claude/agents/*.md` (os quatro) | inteiros |
| `memoria/INDICE.md` | inteiro |
| `SKILL.md` da criadora | inteiro (517 linhas); `references/schemas.md`, a seção dos casos de teste (linhas 7-74) |
| `relatorios/triagem-das-regras-2026-11-27/resumo.md` | inteiro |
| `relatorios/triagem-das-regras-2026-11-27/tabela-regras.md` | as 46 linhas SKILL, o cabeçalho (1-60) e as seções 268-308 |
| `docs/plano/CONSTRUCAO-2026-11-30.md` | inteiro |
| `.claude/skills/conferir-testes-visuais/SKILL.md` | inteiro |
| `memoria/geral/atualizador.md` | linhas 1-60 |
| `publicar_versao_kaique.py` | a explicação do começo (1-80) e o `--help` |
| Livro | D-929 a D-971 inteiras; de D-709, D-751, D-767, D-773, D-776, D-777, D-785 a D-798, D-815, D-818, D-819, D-820, D-842, D-879, D-890, D-897, D-924, D-934, a coluna "o que quer dizer" |

## As sete skills

| pasta | quando usar (resumo da descrição) | linhas |
|---|---|---|
| `perguntar-ao-samuel` | tudo o que o Samuel vai ler: pergunta, resposta, resumo, relatório, Central | 97 |
| `tela-do-programa` | abrir, clicar, tirar print ou mexer na janela e nas telas | 67 |
| `central` | ler e gravar na Central | 98 |
| `conferir-testes-visuais` (ampliada) | preparar e julgar teste que produz imagem | 142 |
| `investigar-e-planejar` | investigar causa, estudar código de fora, escrever plano | 91 |
| `publicar` | publicar, provar ou apagar uma versão para o Kaique | 67 |
| `criticar-plano` | conferir um plano antes de ir ao Samuel | 62 |

A skill "ordem de serviço e entrega" fica para depois da trava (D-969).

## De onde veio cada regra (as 46 marcadas SKILL na triagem de 27/11)

| regra | skill | observação |
|---|---|---|
| R007 planejar antes; perguntar antes de mexer em estrutura | investigar-e-planejar | a parte do modelo da ordem vai para a skill da ordem de serviço |
| R009 primeiro a frase, depois o número | perguntar-ao-samuel | 6 cópias viram uma |
| R010 conciso | perguntar-ao-samuel | |
| R011 claro e direto | perguntar-ao-samuel | |
| R028 teste de olho | conferir-testes-visuais | já estava; X3 resolvida pela D-890 (só as páginas-gabarito do tipo) |
| R029 número que não pega o pior defeito | conferir-testes-visuais | |
| R042 caminho inteiro | conferir-testes-visuais | |
| R043 cada foto diz o caminho | conferir-testes-visuais | |
| R044 só páginas que vão ser impressas | conferir-testes-visuais | |
| R045 protocolo de mudança de imagem | conferir-testes-visuais | |
| R061 item de tela: janela real | tela-do-programa | |
| R081 conferências em página com banco | central | |
| R082 aba Respostas | central | |
| R083 responder de novo guardando a antiga | central | |
| R084 modelo de print (o girar) | perguntar-ao-samuel | a central aponta para ela |
| R085 Central: celular | central | |
| R086 Central: atualizar sempre | central | |
| R087 Central: ler as ordens primeiro | central | |
| R088 aviso no celular | central | |
| R091 aba Conferência | central | |
| R092 abrir a conferência no navegador | central | o catálogo marca a contradição X13; a skill usa o texto de hoje do CLAUDE.md §10.10 (só se a anterior foi respondida) |
| R093 comentário se responde na página | central | |
| R103 conferir o que funcionava ao redor | tela-do-programa | o texto do §11.8 diz "clicando, nos trabalhos de tela"; a regra geral de conferir vai para a skill da ordem de serviço |
| R111 pedir sobre a ferramenta inteira | investigar-e-planejar | |
| R119, R121 a R128 as regras do §11.13 | perguntar-ao-samuel | |
| R129 depois de "não entendi" | perguntar-ao-samuel | |
| R130 a lista antes de mandar | perguntar-ao-samuel | a central aponta para ela |
| R132 teste antes do código | investigar-e-planejar | |
| R138 verificador: a skill de imagem | conferir-testes-visuais | |
| R140, R141, R143, R144, R145 pilotar a janela | tela-do-programa | X8 resolvida pela D-785 (escondida × à vista) |
| R147 a R150 pesquisa | investigar-e-planejar | |

Do Livro, que a triagem pedia como skill: D-709 e D-819 → investigar-e-planejar. A D-879 (conferência do tamanho da
mudança) fica para a skill da ordem de serviço.

**Regras que não estavam marcadas SKILL e entraram, e por quê:**
- Na `tela-do-programa`, as regras do `layout.md` (pista visual, liga e desliga, não congelar, português, sem emoji,
  PySide6), porque o agente de layout deixa de existir (Samuel, 08/12: "É porque não vamos mais ter agentes de layout
  e planejador"). Na triagem elas estavam como "regra por pasta" ou "fica no CLAUDE.md": **por enquanto estão nos dois
  lugares**, até o `CLAUDE.md` encolher (D-969).
- Na `tela-do-programa`, o caso de 25/11/2026 (fechar só o que abriu; a área de trabalho separada), da memória da
  gerente, e a D-796.
- Na `central`, os dois pedidos do 2.14 do plano, a D-947 e o que o checkpoint de 08/12 achou do banco (`novidades` é
  uma lista; o caminho do script parado desde 26/10).
- Na `publicar`, toda a skill: nenhuma regra da triagem era de publicar. Fontes: a explicação do
  `publicar_versao_kaique.py` e D-714, D-751, D-773, D-776, D-777, D-785, D-789, D-790, D-795, D-816, D-818, D-820, e a
  frase do Samuel de 30/11 sobre a primeira atualização.
- Na `criticar-plano`, a lista do antigo passo 5, D-934, D-842, D-967 e a frase de 08/12 sobre o "looping".

**Nenhuma regra em duas skills:** três cópias achadas e tiradas ao montar esta lista (o "ao redor" ficou só na tela; o
"relatório em três formatos" ficou só na de imagem, onde já estava; "mexer em tela só com o sim" ficou só na de
investigar). **Ressalva:** o que o plano precisa dizer (investigar-e-planejar) e o que o crítico procura
(criticar-plano) olham a mesma coisa de dois lados — quem escreve e quem confere; se um mudar, o outro tem de mudar
junto.

## Casos de teste

Dois por skill, em `evals/`, no formato da criadora, com as conferências em português. Tirados de casos reais do
projeto (o girar nas pares do Gradus, a miniatura que não fica branca, o "não entendi" duas vezes, a resposta pelo
chat, o detector "10 de 10" de 30/07, a publicação que parou depois de liberar).

## Perguntas para o Samuel

Nenhuma.

## Depois dos testes (08/12, D-972)

Os 14 casos rodaram com 2 agentes (com e sem as skills); a página do resultado é `testes/resultado-dos-testes.html`.
O agente sem skills foi quase tão bem, porque os dois leram o `CLAUDE.md`, que tem o mesmo conteúdo: este teste não
mostra a skill sozinha; a prova final (D-963, item 6) mostra. O caso `resposta-pelo-chat` do agente sem skill ficou
sujo (ele viu sem querer a resposta esperada) e não conta. O caso `pergunta-do-girar-nas-pares` estava mal escolhido
pela gerente: a pergunta já tinha resposta (D-666), e a skill fez o agente não perguntar.

Acertos feitos pelo que os testes acharam:
- `central`: no segundo "não entendi", perguntar no chat (era contradição com a `perguntar-ao-samuel`); e onde gravar a
  resposta dada no chat (o documento em `respostas/`).
- `tela-do-programa`: a pasta de dados separada (regra de 29/09/2026, `pasta_de_dados_dos_scripts.py`).

Ficou de fora, sem fonte (não vira regra nova, D-963 item 2): como evitar que a janela pisque na tela do Samuel ao
abrir, antes de ir para fora da tela. Se for preciso, vira pergunta. Também anotado: nenhuma página de faixa preta está
em `gabarito/lista.json` (as páginas estão em `memoria/bugs.md`); é do gabarito, não da skill.

---

# Volta 2 (09/12/2026)

Ordem: `ORDEM-volta2.md` (na pasta principal, ramo único, `3ef4322d`; "pode" D-1022). Agente: implementador novo
(Opus 5.5, esforço médio). Cópia `.claude/worktrees/skills-2026-12-08`, ramo `skills-2026-12-08`, partida `70402b19`.

## Situação

Item 1 do plano feito (leitura e as duas seções abaixo). Próximo: item 2 (`sem-gambiarra`).

## Plano (copiado da ordem, com os mesmos números)

1. Ler o guia; anotar "Decisões que esta tarefa precisa cumprir" e "O que já está escolhido e testado aqui".
2. `sem-gambiarra` (nova), e as outras skills passam a apontar para ela.
3. `criticar-plano` → `conferir-a-entrega`.
4. `ordem-de-servico` (nova), com os nomes dos campos iguais aos da ordem da volta 3 da trava.
5. `conferir-testes-visuais`, `perguntar-ao-samuel`, `investigar-e-planejar`.
6. Conferir `tela-do-programa`, `central` e `publicar` contra as decisões de 09/12.
7. `evals/` das skills novas; `quick_validate.py` em todas; a lista "de onde veio cada regra"; a busca "cada regra num
   lugar só".
8. ONDE-PAREI com "Como cumpri cada uma" e o formulário da entrega.

## Prova de leitura

| arquivo | lido |
|---|---|
| `ORDEM-volta2.md` | inteira |
| `.claude/agents/implementador.md`, `CLAUDE.md`, `memoria/INDICE.md` | inteiros |
| Livro (`docs/plano/DECISOES.md`, ramo único) | D-962 a D-973 e D-988 a D-1022, inteiras; D-925, D-934, D-937, D-955 (para o conferente) |
| `docs/plano/CONSTRUCAO-2026-11-30.md` | inteiro (seção 3, Adendos 4 a 7) |
| as sete skills e os casos delas; o ONDE-PAREI da volta 1 | inteiros (`SKILL.md`); os casos, a lista de arquivos e um caso inteiro |
| `trava-pecas-2026-12-08/ORDEM-volta3.md` | inteira |
| `regras_dos_agentes/formulario.py` (ramo da trava, `6d69b1a3`) | linhas 1-280 (os campos `CAMPOS`, `vazio`, as conferências por campo pelo nome) |
| trava, `comum/ordem_lida.py`, peças 3, 5, 6, 9, 12, 13, 14, `montar.py`, `__main__.py`, `comum/marcas.py` | o começo de cada (os nomes dos campos e das linhas que a trava lê) |
| criadora: `SKILL.md` (517 linhas) e `references/schemas.md` (514) | inteiros |
| `regras-duplicadas-2026-12-08:listas.md` | a lista 2 inteira (os textos propostos de A1 a A31) |
| `regras_dos_agentes/erros.json` (ramo único) | nomes e exemplos dos erros (os exemplos da `sem-gambiarra`) |

## Decisões que esta tarefa precisa cumprir

Copiadas da ordem (palavras do Samuel). O texto de cada regra que vai para as skills é a coluna "o que quer dizer" da
linha do Livro, que é o texto que ele aprovou ("ok").

- D-962: "Ficam só dois papéis de agente: "trabalho" e "conferente". [...] viram skills." (Adendo 4)
- D-963: "ela cuida do FORMATO das skills [...] O CONTEÚDO vem das 158 regras da triagem de 27/11 e das minhas decisões
  no Livro. Nenhuma regra nova nasce no passo 4." · "Cada skill pequena".
- D-967, D-969, D-970, D-971: os agentes de hoje até o passo 4; trava e skills ao mesmo tempo; a criadora oficial; as
  sete skills da volta 1.
- D-989: "ok" (o commit de partida é o número).
- D-992: "ok" (toda ordem, inclusive de investigação, só abre com o "pode").
- D-994: "ok" (teste enfraquecido por fora fica com o conferente).
- D-995: "ok" (os três arquivos do relatório no Pode mexer).
- D-996: "ok" (plano numerado; um commit "Item N do plano" por item).
- D-997: "ok" (o passo a passo de conferir o PDF; "Páginas de teste").
- D-998: "ok, mas esse teste vai ser feito por uma trava?" (as skills do papel no arquivo do agente: é da gerente).
- D-999: "ok" (onde o conferente grava).
- D-1000: "não vai ter mais conferente de plano" · "esforço pode ser alto, e ele tem que procurar problemas que alteram
  o resultado do que foi pedido [...] ver se ele realmente entrega o que foi pedido" · "ok".
- D-1001: "sua sugestão" (as voltas).
- D-1002: "ok" (duas regras: onde roda; de verdade ou de mentira).
- D-1003, D-1004, D-1005: "ok" (abrir cada imagem; o caminho da página; o tipo de prova).
- D-1007, D-1008: "ok" (o teste que falha antes; a prova de cada decisão).
- D-1010, D-1011, D-1012, D-1013: "ok" (número que piorou; sem medida; uma pergunta por mensagem; as páginas que valem).
- D-1014: "A" (a skill "sem gambiarra", os 13 tipos).
- D-1015: "a opção 2, mas eu ainda vou querer usar o graphify no futuro" (o "ao redor" calculado).
- D-1017: "qualquer duvida ele para e te avisa" · "ok".
- D-1018, D-1020, D-1021: "ok" · "vamos fazer do seu jeito, assim que estiver tudo ligado".

## O que já está escolhido e testado aqui

- As sete skills da volta 1 (`70402b19`), que passam no `quick_validate.py`, e os 14 casos de teste delas, rodados com e
  sem skill (`testes/resultado-dos-testes.html`, D-972). O que as decisões de 09/12 não tocam fica como está.
- A lista "de onde veio cada regra" da volta 1 (acima): continua valendo; a desta volta vem abaixo, à parte.
- Os nomes dos campos que a trava lê (`ordem_lida.CAMPOS`, `formulario.CAMPOS`, ramo da trava): a skill da ordem de
  serviço usa esses nomes, sem mudar nenhum.
- Nenhum teste em `tests/` toca as skills (não há o que rodar no PC; a prova desta ordem é de texto).

## Como fica para quem usa e no livro

Nada muda para o Kaique nem no PDF: nenhum arquivo do programa mudou (só `.claude/skills/` e esta pasta de relatório).
As skills só valem para os agentes quando a gerente as juntar ao projeto, depois do teste do Samuel (D-1021).

## Perguntas para o Samuel

Nenhuma.
