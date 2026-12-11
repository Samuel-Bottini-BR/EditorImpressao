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

**Os oito itens do plano estão feitos, cada um com o seu commit "Item N do plano".** São nove skills, e as nove passam
no `quick_validate.py` da criadora. Nada foi juntado no ramo único; `CLAUDE.md`, `.claude/agents/`, `tests/` e
`regras_dos_agentes/` não mudaram (os arquivos dos agentes, só a gerente: `1756fd6f`, `dbe4a9b9`, `a952df5a`). A
conferência de um agente novo já foi feita (ramo `skills-conferencia-2026-12-11`). Não há teste separado "com e sem a
skill" (D-1024: o teste é o uso real, depois de apagar as cópias). Falta: o teste do Samuel.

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

## O que mudou em cada skill

| skill | o que mudou | linhas |
|---|---|---|
| `sem-gambiarra` (nova) | os 13 tipos (D-1014), cada um com o caso do projeto e o jeito de evitar; a regra das peças de mentira (D-1002, regra 2) | 112 |
| `conferir-a-entrega` (era `criticar-plano`) | o texto aprovado (D-1000) no começo; o que procurar: D-1007, D-1008, D-1014, D-1015, D-1017, D-994 e os erros possíveis da ordem; saíram tudo o que falava de plano, o "grave/médio/pequeno" e o "rodada já conferida" (D-1014, A19 e A20) | 69 |
| `ordem-de-servico` (nova) | os campos da ordem com os nomes que a trava lê; D-989, D-992, D-995, D-996, D-997, D-999, D-1000, D-1001, D-1005, D-1015, D-1017, D-1018, D-1020; o `montar`; o que vai em cada campo da entrega, com o campo novo "Testes com peça de mentira" (D-1002) | 153 |
| `conferir-testes-visuais` | abrir cada imagem, "Abri N de N" (D-1003; saiu a folha de contato no lugar); as páginas da ordem e as que valem (D-997, D-1013); o caminho da página e a legenda (D-1004; saiu "até a ferramenta testada"); conferir o PDF, os dois casos (D-997); número que piorou (D-1010); sem medida (D-1011); o relatório vai onde a ordem manda (D-995; saiu a pasta com data e hora) | 152 |
| `perguntar-ao-samuel` | uma pergunta por mensagem e as seis condições da lista (D-1012); o tipo de prova de cada "está feito" (D-1005); a regra 4 aponta para a de imagem no caminho e nas páginas (D-1004, D-1013) | 101 |
| `investigar-e-planejar` | saiu "não espera o 'sim'" (D-992) e a crítica do plano (D-1000); a sequência nova; o plano no formato da `ordem-de-servico` (D-996, D-997); "na dúvida" aponta para o arquivo do agente (D-1017); a gaveta "gambiarra" e a peça que vigia apontam para a `sem-gambiarra` | 94 |
| `tela-do-programa` | a lista escondida/à vista confere com a D-1002 (regra 1), sem mudança; a peça de mentira e a conta na tela apontam para a `sem-gambiarra`; o "ao redor" aponta para a `conferir-a-entrega` (D-1015); saiu "toda função automática tem botão de ligar e desligar" (D-1016) | 71 |
| `central`, `publicar` | conferidas contra as decisões de 09/12: nada as contradiz; sem mudança | 102, 67 |

Casos de teste: três novos em cada skill nova (`sem-gambiarra`, `conferir-a-entrega`, `ordem-de-servico`), tirados de
casos reais (a soma do giro da grade, G-03 da vistoria; o "Desligado" dos testes à distância; o erro de leitura
engolido, N5 da volta 2 da trava; o teste do G1 que passa no código de antes, N1; a exceção do porteiro para os testes
antigos, achado 2 do passo 1; o jeito de pular o gancho, observação 4 do passo 1; a volta com o "ok" da ordem-mãe,
C2-ger-1; a ordem do conserto da miniatura, raiz 9; o relatório só em `.md`, A14). Os dois casos antigos da
`criticar-plano` (de plano) saíram (estão no `70402b19`). Quatro casos antigos foram acertados às decisões de 09/12:
`plano-do-conserto` (sem crítica, D-1000), `antes-depois-faixa-preta` (o caminho escrito e "Abri N de N", D-1003,
D-1004), `provar-arrasto-da-linha` (o "ao redor", D-1015).

## De onde veio cada regra (volta 2: as decisões de 09/12; linhas conferidas de novo em 11/12, depois dos itens 9 e 10)

| decisão | skill | arquivo e linha |
|---|---|---|
| D-989 | `ordem-de-servico` | `.claude/skills/ordem-de-servico/SKILL.md:76` |
| D-992 | `ordem-de-servico` | `.claude/skills/ordem-de-servico/SKILL.md:19` |
| D-992 (sai a frase) | `investigar-e-planejar` | `.claude/skills/investigar-e-planejar/SKILL.md:14` |
| D-994 | `conferir-a-entrega` | `.claude/skills/conferir-a-entrega/SKILL.md:49` |
| D-995 | `ordem-de-servico` | `.claude/skills/ordem-de-servico/SKILL.md:53` |
| D-995 (o PDF que não saiu) | `ordem-de-servico` | `.claude/skills/ordem-de-servico/SKILL.md:151` |
| D-995 (aponta) | `conferir-testes-visuais` | `.claude/skills/conferir-testes-visuais/SKILL.md:79` |
| D-996 (commit por item) | `ordem-de-servico` | `.claude/skills/ordem-de-servico/SKILL.md:147` |
| D-996 (plano numerado) | `ordem-de-servico` | `.claude/skills/ordem-de-servico/SKILL.md:80` |
| D-996 e D-997 (apontam) | `investigar-e-planejar` | `.claude/skills/investigar-e-planejar/SKILL.md:63` |
| D-997 (o campo "Páginas de teste") | `ordem-de-servico` | `.claude/skills/ordem-de-servico/SKILL.md:67` |
| D-997 e D-1030 (conferir o PDF; sem comparação automática) | `conferir-testes-visuais` | `.claude/skills/conferir-testes-visuais/SKILL.md:116` e `:131` |
| D-999 | `ordem-de-servico` | `.claude/skills/ordem-de-servico/SKILL.md:97` |
| D-999 (aponta) | `conferir-a-entrega` | `.claude/skills/conferir-a-entrega/SKILL.md:27` |
| D-1000 (o texto aprovado) | `conferir-a-entrega` | `.claude/skills/conferir-a-entrega/SKILL.md:14` |
| D-1000 (sem crítica; a sequência) | `investigar-e-planejar` | `.claude/skills/investigar-e-planejar/SKILL.md:84` e `:87` |
| D-1000 (sem crítica, aponta) | `ordem-de-servico` | `.claude/skills/ordem-de-servico/SKILL.md:84` |
| D-1000 (conferente com esforço alto) | `ordem-de-servico` | `.claude/skills/ordem-de-servico/SKILL.md:108` |
| D-1001 | `ordem-de-servico` | `.claude/skills/ordem-de-servico/SKILL.md:90` |
| D-1002, regra 1 | `tela-do-programa` | `.claude/skills/tela-do-programa/SKILL.md:12` |
| D-1002, regra 2 | `sem-gambiarra` | `.claude/skills/sem-gambiarra/SKILL.md:96` |
| D-1002 (o campo da entrega) | `ordem-de-servico` | `.claude/skills/ordem-de-servico/SKILL.md:133` |
| D-1003 | `conferir-testes-visuais` | `.claude/skills/conferir-testes-visuais/SKILL.md:25` |
| D-1004 | `conferir-testes-visuais` | `.claude/skills/conferir-testes-visuais/SKILL.md:102` |
| D-1004 e D-1013 (apontam) | `perguntar-ao-samuel` | `.claude/skills/perguntar-ao-samuel/SKILL.md:43` |
| D-1005 | `perguntar-ao-samuel` | `.claude/skills/perguntar-ao-samuel/SKILL.md:37` |
| D-1005 (a linha da ordem) | `ordem-de-servico` | `.claude/skills/ordem-de-servico/SKILL.md:57` |
| D-1007 | `conferir-a-entrega` | `.claude/skills/conferir-a-entrega/SKILL.md:32` |
| D-1008 | `conferir-a-entrega` | `.claude/skills/conferir-a-entrega/SKILL.md:36` |
| D-1010 | `conferir-testes-visuais` | `.claude/skills/conferir-testes-visuais/SKILL.md:138` |
| D-1011 | `conferir-testes-visuais` | `.claude/skills/conferir-testes-visuais/SKILL.md:145` |
| D-1012 | `perguntar-ao-samuel` | `.claude/skills/perguntar-ao-samuel/SKILL.md:18` |
| D-1013 | `conferir-testes-visuais` | `.claude/skills/conferir-testes-visuais/SKILL.md:95` |
| D-1014 (os 13 tipos) | `sem-gambiarra` | `.claude/skills/sem-gambiarra/SKILL.md:16` |
| D-1014 (gambiarra segura a entrega) | `conferir-a-entrega` | `.claude/skills/conferir-a-entrega/SKILL.md:41` |
| D-1015 | `conferir-a-entrega` | `.claude/skills/conferir-a-entrega/SKILL.md:43` |
| D-1015 (aponta) | `tela-do-programa` | `.claude/skills/tela-do-programa/SKILL.md:59` |
| D-1015 e D-1025 (a linha "Lista ao redor" na ordem do conferente) | `ordem-de-servico` | `.claude/skills/ordem-de-servico/SKILL.md:107` |
| D-1016 (saiu o liga e desliga) | `tela-do-programa` | `.claude/skills/tela-do-programa/SKILL.md:62` |
| D-1017 ("Perguntas" vazia) | `ordem-de-servico` | `.claude/skills/ordem-de-servico/SKILL.md:153` |
| D-1017 (escolha não mandada) | `conferir-a-entrega` | `.claude/skills/conferir-a-entrega/SKILL.md:47` |
| D-1017 (aponta) | `investigar-e-planejar` | `.claude/skills/investigar-e-planejar/SKILL.md:92` |
| D-1018 | `ordem-de-servico` | `.claude/skills/ordem-de-servico/SKILL.md:14` |
| D-1020 | `ordem-de-servico` | `.claude/skills/ordem-de-servico/SKILL.md:22` |
| D-1025 (os dados dos computadores apontam para o CLAUDE.md) | `investigar-e-planejar` | `.claude/skills/investigar-e-planejar/SKILL.md:52` |
| D-1025 (Papel do agente só com o nome) | `ordem-de-servico` | `.claude/skills/ordem-de-servico/SKILL.md:73` |
| D-1021 | nenhuma (quando as cópias saem: é da gerente) | — |

**Cada regra num lugar só:** a busca por uma frase-chave de cada decisão (programa no rascunho da sessão, 32 frases)
acha um lugar só em todas; as duas que aparecem duas vezes estão na mesma skill (a descrição e o corpo). Onde outra
skill precisa da regra, ela aponta ("skill `x`"), sem copiar.

## Decisões que esta tarefa precisa cumprir → Como cumpri cada uma

| decisão | como cumpri | prova (tipo: texto) |
|---|---|---|
| D-962, D-963 (só o formato da criadora; nenhuma regra nova) | o conteúdo de cada regra é a coluna "o que quer dizer" do Livro; os exemplos da `sem-gambiarra` vêm de casos anotados (tabela de erros, vistoria, CLAUDE.md §11.12, `melhorias.md`) | a tabela acima; o `quick_validate` nas nove |
| D-970 | usei só a criadora `anthropic-skills:skill-creator` do disco, só para ler e rodar o `quick_validate.py` | "Skill is valid!" nas nove |
| D-989 a D-1020 (as de 09/12) | uma linha de skill para cada uma | a tabela "De onde veio cada regra" |
| D-992, D-1000 (as frases que saem) | "não espera o 'sim'", "criticar-plano", "crítica do plano" como exigência, "grave/médio/pequeno" e "rodada já conferida" não existem mais nas skills | busca: só sobram "Não há crítica do plano" (`investigar-e-planejar:84`, `ordem-de-servico:83`) |
| D-998 | não mexi no `skills:` dos agentes (é da gerente) | `git diff --stat 70402b19..HEAD` não tem `.claude/agents/` |
| D-1021 | o `CLAUDE.md` não encolheu | idem, não tem `CLAUDE.md` |

## Arquivos que vou mexer

- `.claude/skills/criticar-plano/` (renomeada para `conferir-a-entrega`)
- `.claude/skills/conferir-a-entrega/`
- `.claude/skills/sem-gambiarra/`
- `.claude/skills/ordem-de-servico/`
- `.claude/skills/conferir-testes-visuais/`
- `.claude/skills/tela-do-programa/`
- `.claude/skills/perguntar-ao-samuel/`
- `.claude/skills/investigar-e-planejar/`
- `relatorios/construcao-2026-12-01/skills-2026-12-08/`

## A causa, a regra e todos os caminhos

Não se aplica: não é conserto de defeito; é texto de skill, e a "regra num lugar só" de cada decisão está na tabela "De
onde veio cada regra".

## O que li da peça de fora e onde

A criadora de skills (`anthropic-skills:skill-creator`, pasta no disco C dada pela ordem): `SKILL.md` inteiro e
`references/schemas.md` inteiro (o formato dos casos: `prompt.md` com o bloco de cima, `case.yaml` com
`schema_version: "1.1"`, um arquivo por conferência em `graders/`); `scripts/quick_validate.py` lê o `SKILL.md` com a
codificação padrão do Windows: por isso rodei com `PYTHONUTF8=1` (sem isso ele quebra em letra acentuada).

## O que foi feito

As decisões do Samuel de 09/12 entraram nas skills, cada uma num lugar só, e nasceram as três que faltavam (`sem-gambiarra`,
`conferir-a-entrega` no lugar da `criticar-plano`, `ordem-de-servico`).

## Arquivos criados ou alterados

`.claude/skills/` (as nove pastas; a `criticar-plano` virou `conferir-a-entrega`) e este ONDE-PAREI. Lista completa:
`git diff --stat 70402b19..HEAD` (75 arquivos).

## Testes

Não há teste em `tests/` para as skills, e esta ordem não mexe em `tests/`. A prova é de texto: o `quick_validate.py` da
criadora ("Skill is valid!" nas nove, rodado em 09/12 depois do item 7) e a busca "cada regra num lugar só". Não
disparei rodada do GitHub: nenhum arquivo do programa mudou e os commits são `[skip ci]`, como os da volta 1.

## Testes com peça de mentira

Nenhum: não escrevi nem rodei teste de programa (só texto de skill e casos de teste da criadora, que não rodam peça
nenhuma).

## Caminho e função

Não se aplica: nenhuma função do programa mudou; o "caminho → lugar" de cada regra está em "De onde veio cada regra".

## Máquina ou olho

Máquina: o `quick_validate` e a busca das frases. Olho: se o texto de cada skill está claro e fiel às decisões, para o
conferente e para o Samuel.

## Ressalvas

1. **(Resolvida em 09/12, D-1025: é a seção `## Páginas de teste`.) "Páginas de teste" como seção.** A ordem da volta 3 da trava (B11) diz "o campo 'Páginas de
   teste'", sem dizer se é seção ou linha. Escrevi como seção, igual aos outros campos. Se a trava ler de outro jeito, a
   skill tem de mudar (a skill diz que vale o programa).
2. **(Resolvida em 09/12, D-1025: linha `- **Lista ao redor:** <caminho>` dentro de `## Guia de leitura`, peça 30 da trava.) Onde vai o caminho da lista "ao redor" (D-1015):** nem o Livro nem a ordem da trava dizem
   o campo. A skill diz só "o caminho da lista", sem campo. A gerente precisa acertar isso com a trava.
3. **O tipo 13 da gambiarra ("esperar um tempo fixo") não tem caso no projeto.** A ordem pede "cada um com o exemplo
   do projeto que a decisão traz", mas a linha da D-1014 não traz exemplos; os outros 12 vieram de casos anotados (com
   a fonte). Para o 13, a skill diz "nenhum registrado até 09/12/2026" em vez de inventar.
4. **Apliquei a D-1016 na `tela-do-programa`** (saiu "toda função automática tem botão de ligar e desligar"). A D-1016
   não está na lista da ordem, mas é de 09/12 e diz "a regra sai das regras dos agentes"; deixar a linha seria uma
   regra que contradiz o Livro. Se a gerente preferir esperar, é uma linha para voltar.
5. **D-1017 diz "não é skill: uma linha no arquivo do agente".** A ordem pedia o "parar e devolver" na
   `investigar-e-planejar`; pus só um apontador ("a regra mora no arquivo do agente"), para a regra não ficar em dois
   lugares quando a gerente escrever o arquivo do agente.
6. **Na `conferir-testes-visuais` saiu a pasta com data e hora (`relatorio.pasta_de_teste`)**, porque a D-995 manda
   gravar o relatório só no caminho que a ordem lista no "Pode mexer"; a pasta com hora não cabe numa lista feita antes.
7. **A tabela dos campos da entrega na `ordem-de-servico` copia os títulos de `formulario.CAMPOS`** (a ordem pede "o
   que pôr em cada campo"). Se a trava mudar um título, a skill fica velha; ela diz que vale o programa. O campo novo
   "Testes com peça de mentira" ainda não existe no `formulario.py` (entra na volta 3 da trava, B16): usei o nome exato
   da ordem da trava.
8. **"Não há crítica do plano"** aparece em duas skills (a de planejar e a da ordem, esta como apontador). É a mesma
   frase negativa, sem regra dentro; se o conferente quiser uma só, sai a da `ordem-de-servico`.
9. **A `central` já repetia, da volta 1, o "segundo 'não entendi', pergunte no chat" da `perguntar-ao-samuel`** (ela diz
   "o mesmo da skill"). As decisões de 09/12 não tocam nisso; deixei como estava.
10. **Criei sem querer uma pasta `__pycache__`** na pasta da criadora, fora do projeto
    (`C:\Users\fotog\.claude\skills\synced\0ab303da-b2e9-4ac1-b934-0dc81c46bc39_aa575b87-c328-4dd7-88ad-320bc2d14425\skill-creator\scripts\__pycache__`,
    com `__init__.cpython-314.pyc` e `quick_validate.cpython-314.pyc`, 09/12 15:31), ao rodar o `quick_validate` a
    primeira vez. Fora do projeto não apago nada: fica para a gerente perguntar ao Samuel. Depois disso rodei com `-B`.
11. Não há testes "com e sem a skill" a rodar (D-1024: o teste é o uso real) nem a página `--static`.

## Ideias e bugs

- Ideia (Lista de espera): o `quick_validate.py` da criadora quebra em Windows com letra acentuada sem `PYTHONUTF8=1`;
  vale anotar o jeito de rodar na skill ou no guia da gerente.

## Commit

`60cf0716` (item 7) e o commit deste item 8 (o último do ramo `skills-2026-12-08`).

## Item 9 do plano (acertos da gerente, D-1025, 09/12)

1. `investigar-e-planejar`: saíram as linhas com os dados do computador (Python 3.14, GTX 1650, notebook do Kaique);
   no lugar, o apontador para o CLAUDE.md §3 (linha 51).
2. `ordem-de-servico`: "Páginas de teste" confirmada como seção própria; na ordem do conferente, a lista "ao redor" vai
   na linha `- **Lista ao redor:** <caminho do arquivo>` dentro de `## Guia de leitura` (peça 30 da trava); "Papel do
   agente" leva só o nome do papel, sem "(novo)" (a trava compara o nome inteiro) (linha 73).
3. `quick_validate`: "Skill is valid!" nas duas.

## Item 10 do plano (D-1030, 11/12)

1. `conferir-testes-visuais`, "Conferir o PDF": saiu a parte em que o programa conferia sozinho (o mesmo número de
   páginas, as páginas idênticas pixel a pixel, toda página que mudou com a sua linha) e o "falta conferir se existe o
   comando". Ficam os passos 1 a 4 da D-997, com o antes e depois pela `conferencia.py`, que já existe; depois, a linha
   por página ("igual" / "mudou: <o quê>", "esperado" / "NÃO esperado") e o Samuel decide olhando. A skill diz que a
   comparação automática "não vai existir".
2. Nenhuma outra skill falava da comparação automática (busca por "compar", "idêntic", "pixel", "confere sozinho":
   só a `publicar`, que fala do comando de publicar, nada a ver).
3. Observações 1 e 8 da conferência: a tabela "De onde veio cada regra" refeita com as linhas de hoje (por programa,
   cada frase achada uma vez só); a "Situação" e a ressalva 11 não falam mais dos testes "com e sem a skill" (D-1024).
4. `quick_validate`: "Skill is valid!".

## Perguntas para o Samuel

Nenhuma.
