# Conferência do passo 2 (a ordem de serviço e a trava) — verificador novo, 01/12/2026

Ordem: `relatorios/construcao-2026-12-01/ORDEM-conferencia-passo2.md` (pasta principal). Ramo `passo2-trava-2026-12-01`,
ponta conferida `6ecacfd4` (igual à do GitHub; o `git pull --ff-only` não andou porque o ramo local não tem ramo remoto
ligado: conferi com `git fetch` que `origin/passo2-trava-2026-12-01` = `6ecacfd4`). Eu não fiz este passo.
Opus 5.5, esforço médio. Tudo o que rodei ficou em pastas temporárias fora do repositório (a pasta de rascunho da sessão).

## Veredito

**NÃO ESTÁ PRONTO.** A trava recusa tudo o que a lista de prova pede, deixa passar as ordens de prova certas, o gancho
de verdade sai 2 e 0 como deve, e o acréscimo do Samuel recusa o resumo de 30/11 dizendo a tabela 5. Mas achei dois
defeitos graves que não estão na lista de prova: (1) duas ordens com o mesmo arquivo passam juntas quando o ramo da
primeira ainda não tem commit e a gerente gravou qualquer coisa no ramo único depois de criá-lo; (2) as 12 ordens que
estão hoje na pasta principal são todas recusadas, e as de conferência e de "volta" continuariam recusadas mesmo no
formato novo, porque a trava procura na pasta principal arquivos que só existem no ramo que vai ser conferido. Há ainda
oito achados médios. Pela D-842, nenhum pode ficar aberto.

## Prova de leitura

1. A ordem desta conferência (`ORDEM-conferencia-passo2.md`) — li inteira.
2. `.claude/agents/verificador.md` (o da cópia) — li inteiro.
3. `CLAUDE.md` — li inteiro (idêntico ao da pasta principal, conferido com `diff`).
4. `memoria/INDICE.md` — li inteiro. Não abri fichas: não há ficha própria da trava.
5. A ordem-mãe `ORDEM-passo2-trava.md` — li inteira.
6. `passo2/ONDE-PAREI.md` do escritor — li inteiro (510 linhas).
7. `passo2/lista-campo-a-campo.md` — li inteira.
8. `regras_dos_agentes/ordem.py` — li inteiro (1.028 linhas). `tests/test_ordem.py` — li inteiro.
   `tests/ordens_de_prova/erradas.py` e `ordem-certa.md` — li inteiros. `tests/test_ordem_resumo.py` — não li linha a
   linha (rodei e refiz as provas dele por conta própria). `ordem-certa-conserto.md` e as cinco `historicas/` — não li
   inteiras (rodei). `.claude/settings.json` da cópia — li inteiro. De `pedido.py` li `coberto` e
   `lista_de_arquivos`; de `formulario.py`, `vazio`, `ENCHIMENTO` e `NAO_SE_APLICA`; de `livro.py`, `NUMERO`,
   `VERSAO_DE_TESTE`, `existe`, `do_repositorio`.
9. Documentação do Claude Code (lida em 01/12/2026): `https://code.claude.com/docs/en/hooks` (trecho 0–100 mil
   caracteres: código 2, falha que não barra, `onFailure` só na v2.1.295, matcher, tempo esgotado, Git Bash);
   `https://code.claude.com/docs/en/agent-sdk/typescript.md` (trecho 200–300 mil: a seção "Agent"); 
   `https://code.claude.com/docs/en/tools-reference` (a seção "The web-fetch subagent", inteira). Não li o resto das
   três páginas.

## As provas, uma por uma (máquina ou olho)

**1. Ordens erradas (máquina).** Refiz 12 das ordens erradas, escolhidas por mim, num repositório de prova meu:
Dentro com arquivo que não existe, dois caminhos num item, modelo sem esforço, papel que não existe, cópia em outro
ramo, partida que não existe, palavras que não estão no Livro, "sim" de outra coisa (D-605), conserto de imagem sem
gabarito, passo 9, erro E99, Fora "ver acima". **As 12 foram recusadas, cada uma com a frase certa.**
Inventei mais, fora da lista:
- **Inventada 1 — pasta que contém o arquivo de outra ordem aberta.** A outra ordem tem
  `regras_dos_agentes/exemplo.py`. Esta tem `regras_dos_agentes/` (com barra), `regras_dos_agentes/*` ou `/**`:
  **recusada**, certo. Esta tem `regras_dos_agentes` (a mesma pasta, **sem a barra**): **passa** (achado M1). Esta tem
  `Regras_dos_agentes/exemplo.py` (só a maiúscula diferente, o mesmo arquivo no Windows): **passa** (M1).
- **Inventada 2 — palavras do Samuel levemente trocadas.** "arquivo" → "arquivos", e "não tiverem" → "tiverem" (sentido
  invertido), num item de lista: **recusada**, certo. A mesma troca escrita em parágrafo (sem o "-" na frente):
  **passa** (M2: as citações só são conferidas dentro de itens de lista).
- **Inventada 3 — um "sim" que cita decisão que existe e fala de outra coisa.** D-916 (o quadro da Central): recusada.
  D-918 (a lista campo a campo): recusada. **D-917** numa ordem nova e diferente ("ORDEM-passo5-outra-coisa.md") na
  mesma pasta: **passa** (M3: a linha da D-917 cita só a pasta `relatorios/construcao-2026-12-01/`, então vale para
  qualquer ordem futura dessa pasta).
- **Inventada 4 — a sequência de todo dia da gerente.** Ordem A aberta (ramo criado, ainda sem commit); a gerente grava
  outra coisa no ramo único; ordem B com o mesmo arquivo: **passa** (G1). Sem o commit da gerente, a B é recusada.
- **Vizinhos do vazio (E15):** "TBD", "...", "N/A", "- -", "Não se aplica (x)." são recusados; **"Ver acima.", "A
  fazer.", "Idem."** (com ponto ou maiúscula), "pendente" e "(vazio)" **passam como preenchidos** (M4). Títulos
  "## DENTRO", "## Dentro:", "## Dentro (os arquivos)" valem como Dentro; "### Dentro" não vale (recusa "falta o
  campo"), coerente.

**2. Ordens certas passam (máquina).** As duas ordens certas de prova passam. As cinco cópias ajustadas: passo 1,
passo 2, passo 3 e quadro passam; a da junção é recusada só pelo "sim" (o "pode" dela não está no Livro), como o
escritor disse. **Mas, por conta própria, rodei a trava nas 12 ordens que estão hoje na pasta principal: as 12 são
recusadas** (G2). Parte é o formato novo, que o Samuel já sabia que mudaria ("cada arquivo numa linha própria" e o
número do "sim"). A outra parte não muda com o formato: as ordens de conferência e de "volta" citam no Guia de leitura e
no "O que já está escolhido" arquivos do ramo conferido (`regras_dos_agentes/ordem.py`, `tests/test_erros.py`,
`tests/test_porteiro_liga.py`...), e a trava os procura na pasta principal, onde ainda não existem: "Guia de leitura:
regras_dos_agentes/ordem.py não existe". A conferência de qualquer passo seria recusada sempre. As cópias ajustadas
não pegam isso porque o teste copia esses arquivos para o repositório de prova.

**3. Arquivo em comum (máquina).** Duas ordens abertas com o mesmo arquivo: a segunda é recusada, com a ordem e o
arquivo no motivo. Depois de juntar o ramo da primeira: passa. Certo. Com as falhas das inventadas 1 e 4.

**4. O gancho de verdade (máquina, Git Bash de verdade).** Rodei a linha do `.claude/settings.json` da cópia pelo Git
Bash, com a entrada no formato de uma chamada real de abrir agente (conferi o formato em chamadas reais desta conversa
gerente: `description`, `subagent_type`, `model`, `effort`, `prompt` — igual à documentação do SDK, seção "Agent":
"Tool name: `Agent`. The previous name `Task` is still accepted as an alias"). Ordem certa: **sai 0** (0,6 s). Ordem sem o
campo Fora: **sai 2**, com o motivo na saída de erro. Pasta sem o programa da trava: **sai 2**. Sem Python (PATH só com
`/usr/bin`, pasta vazia): **sai 2**, "nao achei o Python do projeto". A leitura da documentação pelo escritor confere com
o que li: código 2 barra e o motivo vai pela saída de erro; qualquer outro código, ou o gancho que nem começa, deixa
passar ("Non-blocking error [...] The action goes ahead"); `onFailure: "block"` exige a v2.1.295 e o PC tem a 2.1.282
(conferi com `claude --version`); tempo esgotado deixa passar; o matcher só com letras e `|` é lista de nomes exatos.
Conferir uma ordem real leva ~0,5 s (18 ordens em `relatorios/`), longe dos 60 s do limite.

**5. Fora do Dentro barra na entrega (máquina).** Arquivo apagado ou mudado fora do Dentro: recusa, com o nome. Na
própria entrega do escritor (a cópia ajustada da ordem-mãe contra esta cópia): passa, partida lida `0d3ff746`. **Mas
tudo o que fica debaixo da pasta da ordem é liberado**, e essa pasta é a de todas as ordens da construção: um agente
que mexe na ORDEM de outro agente e no `passo1/ONDE-PAREI.md` passa na entrega (M5). Arquivo mudado sem commit não é
visto (P2).

**6. Sem papel e papel, modelo ou esforço diferentes (máquina).** Sem `subagent_type`, só espaços, `Plan`, `Explore`,
`general-purpose`, papel diferente da ordem, `Implementador` com maiúscula, modelo `haiku` numa ordem Opus, esforço
`max` numa ordem "médio, sobe para alto": **todos saíram 2** com a frase certa. Opus + medium: 0.

**7. O acréscimo do Samuel, D-918 (máquina).** O resumo de 30/11 contra o `inventario.md`: **recusado, com "Tabela 5 —
segunda cópia do plano" no motivo** (e mais quatro seções: tabelas 1, 2, 4 e "Resultado da conferência", como o
escritor avisou). Um resumo certo, escrito por mim: passa. "tabela 50" no lugar da 5: recusado pela 5. Nomes postos
só no campo do caminho do relatório: não contam (5 recusas). Gravações: `set` com `data` e com `file_path` (o formato
de duas gravações reais desta conversa), `batch` com uma resposta e uma aba errada (barra), `batch` só com resposta e
ordem (passa), outra página (passa), "nenhum: motivo" (passa), sem o campo novo (barra). **Falso alarme:** um `update`
que mexe só nas `perguntas` de uma aba (o caso de refazer uma pergunta depois de um "não entendi") é recusado como se
fosse um resumo incompleto (M6). Nomes escritos num campo que o Samuel não lê, como `origem`, contam como citados (P1).
Página da Central: a cópia do git (`docs/plano/paginas-claude-ai/central/index.html`) é de **22/10**; as linhas 666
(`relatorio: rel.id`) e 696 (`relDe(t)`) existem como o escritor disse, e nenhuma linha percorre os campos de uma aba;
conferi também a cópia de 17/11 em `EditorImpressao-arquivos\central-banco\arquivo-2026-11-16\` (mesmo uso, linhas
881 e 935). A página no ar não li (não tenho a ferramenta).

**8. Gambiarra (olho, no código).** A lista dos campos está escrita uma vez (`CAMPOS`) e o modelo em arquivo é gerado
dela; conferi que o arquivo é igual ao gerado. Nenhuma lista do passo 3 copiada (procurei `TIPOS_DE_SERVICO`,
`xhigh`, `"sonnet"` em `regras_dos_agentes/`: só no `ordem.py`). O gancho só lê e chama `conferir`. Achei **um remendo
de sintoma**: em `ordens_abertas`, "ramo recém-criado na mesma ponta do ramo único conta como aberto" trata só o caso
exato que apareceu; a causa (um ramo sem commit é igual, pelo git, a um ramo já juntado) continua, e é o G1. E duas
regras para "vazio" (`ordem._vazio` aceita "Não se aplica (motivo)", o `formulario.vazio` não), declaradas pelo
escritor (P3). O jeito de achar o Python escrito em dois lugares: declarado como pendência.

**9. O que mudou (máquina).** `git diff --stat 0d3ff746..6ecacfd4`: 15 arquivos, **todos novos**, todos dentro do
Dentro da ordem-mãe (`ordem.py`, `.claude/settings.json`, `docs/plano/modelo-da-ordem.md`, `tests/test_ordem*.py`,
`tests/ordens_de_prova/`, `passo2/`). Nenhum arquivo existente mudou.

**10. GitHub e PC (máquina).** Rodada 46686497632: deste ramo, commit `96012a74`, **verde** (as 5 partes da suíte,
botões e prints da janela real, juiz do porteiro; 7.112 passaram, 0 falharam; `test_ordem.py` 106,
`test_ordem_resumo.py` 18, `test_conferencias_pacote.py` 26). Depois dela só mudou o `ONDE-PAREI.md` (2 commits
`[skip ci]`). No PC, um arquivo por vez: `tests/test_ordem.py` **106 passaram** (2 min 5 s);
`tests/test_ordem_resumo.py` **18**; `tests/test_conferencias_pacote.py` **26**.

**11. O roteiro da prova final (olho).** Completo nos passos 1 a 4 e 6, e seguro: nada liga sozinho, e o passo 6 diz o
que fazer se a recusa não aparecer (tirar o `.claude/settings.json`). **Falta segurança no passo 5:** ele grava de
verdade na Central do Samuel uma aba de teste; se a recusa não acontecer, a aba fica gravada, e o roteiro não diz qual
`doc_id` usar nem como apagá-la (M8). Também não avisa que, ligado, as ordens de hoje são todas recusadas (G2).

**12. A pergunta ao Samuel (olho, contra o CLAUDE.md §11.13).** Tem o que é, a situação, "O que você escolhe" com a
sugestão e "Só comentário", de onde veio e se ele continua no controle. **Falhas:** não tem print (regra 3); e não diz
a situação de agora (regra 10) com exatidão: a documentação diz que o agente ajudante de ler página só existe a partir
do Claude Code **v2.1.287**, e o PC tem a **2.1.282** — hoje ele não é usado, nem aparece em nenhuma das 60 conversas
mais recentes deste projeto. A frase "os agentes que têm a ferramenta de ler página continuam lendo" não foi provada.
E a escolha se liga a outra: atualizar o Claude Code para ter o "barrar quando o gancho falha" (v2.1.295) traz junto o
ajudante (M7).

## O que eu não consegui conferir

- O Claude Code de verdade barrando um agente ou uma gravação: só a gerente pode (eu não tenho a ferramenta de abrir
  agente nem a da Central).
- O formato das gravações da Central só confirmei pelas chamadas reais desta conversa (`set` com `file_path`, `batch`
  com `writes[].op`, `update`); a documentação da ferramenta não tenho.
- A página da Central no ar (li só as cópias de 22/10 e 17/11).
- Se os agentes de dentro de um Workflow disparam o gancho (a documentação não diz).
- O que o "sim" pelo Livro deixa passar (E14): a gerente escreve o Livro e a ordem; a trava só confere que um número
  existe e que a linha dele cita a ordem ou a pasta. Quem escreve os dois pode fazer os dois baterem; e, pela pasta, um
  "sim" vale para todas as ordens futuras dela (M3).

## Achados (sem consertar)

**Graves**
- **G1 — arquivo em comum escapa.** Ordem aberta cujo ramo ainda não tem commit conta como "fechada" assim que o ramo
  único anda um commit (a gerente grava ordens e anotações nele o tempo todo). Uma segunda ordem com o mesmo arquivo
  passa. Prova: inventada 4 (passa) contra o controle (recusa). Causa: "fechada = o ramo já está dentro do ramo único";
  o caso "mesma ponta" foi tratado à parte (remendo de sintoma).
- **G2 — as ordens de hoje são todas recusadas, e as de conferência continuariam.** Rodando na pasta principal, como o
  gancho vai rodar, a trava procura ali os arquivos citados no Guia de leitura, no "O que já está escolhido" e no
  Dentro; os das ordens de conferência e de "volta" só existem no ramo conferido. Ligada assim, a gerente não abre
  nenhum verificador sem deixar de citar os arquivos que ele precisa ler.

**Médios**
- **M1 — Dentro com pasta sem a barra final** (`regras_dos_agentes`) não conta como em comum com um arquivo de dentro
  dela; e a mesma pasta escrita com maiúscula diferente também escapa (no Windows é o mesmo arquivo).
- **M2 — palavras do Samuel só são conferidas em item de lista.** Em parágrafo, qualquer palavra passa.
- **M3 — o "sim" pela pasta vale para qualquer ordem futura da pasta** (D-917 serve para um "passo 5" inventado).
- **M4 — vazio disfarçado:** "Ver acima.", "A fazer.", "Idem.", "pendente", "(vazio)" passam como preenchidos. Vem do
  `formulario.vazio` (fora do Dentro deste passo), mas a ordem-mãe pediu isso nesta trava (E15).
- **M5 — na entrega, toda a pasta das ordens fica liberada:** um agente pode mudar a ordem de outro agente ou o
  ONDE-PAREI de outro passo sem recusa.
- **M6 — falso alarme no `update` das perguntas de uma aba da Central:** é recusado como resumo incompleto; o
  ONDE-PAREI só avisou do `str_replace`.
- **M7 — a pergunta ao Samuel** sem print e sem dizer que o ajudante de ler página não existe na versão do PC hoje.
- **M8 — o passo 5 do roteiro** grava na Central de verdade sem dizer como desfazer se a trava não barrar.

**Pequenos**
- **P1** — nomes de seção escritos num campo que o Samuel não lê (`origem`) contam como citados.
- **P2** — arquivo mudado fora do Dentro e não guardado em commit não é visto na entrega.
- **P3** — duas regras para "vazio" (`ordem._vazio` e `formulario.vazio`), declaradas; o jeito de achar o Python em dois
  lugares, declarado como pendência.
- **P4** — a cópia da página da Central no git é de 22/10; a conclusão sobre o campo novo vale para ela e para a de
  17/11, não para a página no ar.

Nenhum dos achados é do programa do Kaique: nada do que ele vê ou do PDF muda neste passo.
