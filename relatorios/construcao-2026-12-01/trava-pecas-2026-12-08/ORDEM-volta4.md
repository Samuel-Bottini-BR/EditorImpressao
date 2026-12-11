# ORDEM DE SERVIÇO — Volta 4 da trava em peças

Montada pela gerente em 11/12/2026. "Pode" do Samuel: D-1035 ("ok"). A trava ainda não está ligada: esta ordem foi
conferida à mão pela gerente contra o modelo (D-1020).
Continua a ordem `ORDEM-conferencia-volta3.md` desta pasta (a conferência da volta 3, ramo
`trava-pecas-conferencia-volta3-2026-12-11`, ponta `ec953582`, entregue: NÃO ESTÁ PRONTO). O trabalho conferido é o do
ramo `trava-pecas-2026-12-08` (ponta `b9c3b643`). Pela D-1001, como a conferência deu NÃO ESTÁ PRONTO de novo, esta volta
é de um agente novo, que parte do ONDE-PAREI da trava.

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`), a trava, com o Adendo 7.

## O objetivo
Consertar, na causa e num lugar só, os 5 achados da conferência da volta 3
(`ec953582:relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/conferencia-volta3.md`), sem criar problema novo:

1. **Grave (D-991):** o agente que esquece de entrar na cópia dele grava e faz push na pasta principal sem ser barrado,
   porque a peça 29 só olha o texto do comando. Todo agente começa na pasta da conversa principal, e o `cd` não dura de
   um comando para o outro (documentação dos agentes do Claude Code). **O conserto escolhido pela gerente:** a peça 29
   passa a olhar a pasta onde o comando roda: o `cwd` que vem na entrada do gancho (documentação dos ganchos) e o `cd`
   do começo do comando. Comando de agente que grava ou envia, rodando fora da cópia da ordem dele, é barrado. Leia a
   documentação antes (https://code.claude.com/docs/en/hooks, o campo `cwd`) e escreva no ONDE-PAREI o que ela diz.
   Os comandos que passaram na prova do conferente (`git add -A && git commit`, `git push`, `echo x > core/filtros.py`,
   `Set-Content`, `python -m pip install`, rodando na pasta principal) têm que ser barrados; os mesmos, rodando na cópia
   da ordem, não.
2. **Médio (D-1015, D-993):** a lista do "ao redor" tem ruído e esquece quem lê. "Quem lê os dados" não pode contar
   menção em comentário, nem arquivo `.md` como dado; e tem que achar o arquivo de dados citado por uma constante (ex.:
   o `trava-agentes.json` em `agentes.py:16`, que `religar` e `anotar_leitura` gravam).
3. **Médio (D-1007):** a cobrança do teste que falha na partida depende do `--ordem` no formulário e do `-f partida=` na
   rodada, que ninguém ensina. O formulário acha a ordem sozinho (a ordem ligada ao ramo, a mesma regra que a trava já
   usa) e, numa ordem de conserto, cobra a marca da "Falha na partida"; a rodada sem a marca dá pendente ("não
   conferido"), nunca passa.
4. **Médio (D-1003, com a D-1030):** a peça 31 não vê as imagens da ferramenta de antes e depois (`conferencia.py`
   grava em `relatorios/conferir/<item>-<data>/`, fora da pasta da ordem e fora do git). A peça 31 passa a contar também
   as imagens que a entrega gerou ali (as pastas criadas depois da partida, na cópia da ordem). Não mude o
   `conferencia.py` (é arquivo do programa); se não der sem mudá-lo, pare e pergunte.
5. **Pequeno (D-991):** o push com o caminho do `git.exe` entre aspas passa (`c29_comando_do_agente.py:29`).

## Onde mora
`regras_dos_agentes/trava/` (peças 29 e 31, entrada do gancho), `regras_dos_agentes/testes_afetados.py`,
`regras_dos_agentes/formulario.py`, `tests/test_trava_*.py`, `tests/test_conferencias_*.py`.

## Todas as cópias conhecidas
Não é conserto do programa. Dentro da trava, cada regra num lugar só (skill `sem-gambiarra`): "a pasta onde o comando
roda" lida por uma função só; "qual é a ordem do ramo" pela regra que a trava já usa.

## Pode mexer
- `regras_dos_agentes/`
- `tests/test_trava_*.py`
- `tests/test_conferencias_*.py`
- `tests/test_erros.py`
- `tests/repositorio_de_prova.py`
- `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/ONDE-PAREI.md`

## Não pode mexer
Todo o resto. Em especial: `core/`, `ui/`, os `.py` da raiz (inclusive o `conferencia.py`), `requirements.txt`,
`CLAUDE.md`, `.claude/agents/`, `.claude/skills/`, o Livro, os planos, a Central, `.claude/settings.json` (a trava
continua desligada), `.github/`; nenhum `git config`; nenhuma junção de ramos (D-930); nenhum commit fora do seu ramo;
nada apagado que você não criou (fora do projeto, nada); nenhum comando que cite a pasta principal fora da sua cópia
(D-1025); nenhuma janela na tela do Samuel; nenhum outro agente; nenhum teste antigo mudado para passar (D-605).

## Prova que falha antes e passa depois
- **Tipo de prova:** teste
- Cada achado com o seu par de testes "tem que barrar / não pode barrar"; o "tem que barrar" falha no `b9c3b643` por
  uma conferência que descreve o defeito (D-1007) e passa na ponta. Rodada inteira do GitHub com
  `-f partida=b9c3b643`, com a "Falha na partida" verde.

## O que o Samuel vê
Nada muda no programa do Kaique. A trava continua desligada. Depois: um conferente novo; depois, o teste dele.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\trava-pecas-volta4`
- **Ramo:** `trava-pecas-volta4-2026-12-11`
- **Commit de partida:** `b9c3b643`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-991
- D-993
- D-1001
- D-1003
- D-1007
- D-1015
- D-1025
- D-1030
- D-1035

## O que já está escolhido e testado
As 33 peças e os 633 testes da volta 3 (ramo `trava-pecas-2026-12-08`, `b9c3b643`), que continuam passando; a rodada
48818529366 verde. A conferência da volta 3 confirmou consertados os 8 achados da volta 2 e os 4 das skills: não mexa
neles além do que estes 5 exigirem.

## Erros possíveis deste serviço
(preenchido pelo montar)

## Guia de leitura
- `.claude/agents/implementador.md`, `CLAUDE.md` e `memoria/INDICE.md`, inteiros.
- As skills `sem-gambiarra` e `ordem-de-servico` do ramo `skills-2026-12-08`.
- Esta ordem e a conferência da volta 3 (`ec953582`), inteiras, com as provas dela em
  `C:\Users\fotog\AppData\Local\Temp\claude\s\633623748120\scratchpad\` (`prova_c29.py`, `prova_d1007.py`,
  `dados_citados.py`), só para ler e repetir.
- O ONDE-PAREI da trava (seções "Volta 3", "continuação" e "ajuste").
- No Livro: as linhas inteiras das decisões acima.
- https://code.claude.com/docs/en/hooks e https://code.claude.com/docs/en/sub-agents.

## Tamanho da conferência
Completa nos 5 achados e no que eles tocam ao redor.

## Plano
- **Completo:**
  1. Ler o guia; anotar no ONDE-PAREI (seção "Volta 4") as decisões e o que já está escolhido e testado.
  2. Achado 1 (o grave): ler a documentação do `cwd`; a peça 29 com a pasta onde o comando roda; o par de testes com os
     comandos da prova do conferente.
  3. Achado 5 (o pequeno), na mesma peça.
  4. Achado 3 (o formulário acha a ordem sozinho).
  5. Achado 4 (a peça 31 e as imagens do antes e depois).
  6. Achado 2 (a lista do "ao redor").
  7. Rodar, um arquivo por vez, os testes mexidos; rodada inteira do GitHub com `-f partida=b9c3b643`.
  8. ONDE-PAREI com o formulário da entrega, "Como cumpri cada uma" e a lista "caminho → função".
  Qualquer dúvida: pare e devolva a pergunta à gerente (D-1017).
- **Resumo:** um agente novo conserta os 5 achados da conferência da trava; o principal, a trava passar a olhar em que
  pasta o comando roda.
- **Sim do Samuel:** D-1035

## Entrega
O ONDE-PAREI da trava (seção "Volta 4") com o formulário da entrega, os testes que falham no `b9c3b643` e passam na
ponta, o número e o resultado da rodada do GitHub, e "Perguntas para o Samuel" vazia (ou o trabalho parado nela).
Commit "Item N do plano: ..." a cada item e push no ramo `trava-pecas-volta4-2026-12-11`.
