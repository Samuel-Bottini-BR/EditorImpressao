# ORDEM DE SERVIÇO — Conferência da volta 4 da trava

Montada pela gerente em 11/12/2026. "Pode" do Samuel: D-1036 ("pode abrir o conferente já"). A trava ainda não está ligada:
esta ordem foi conferida à mão pela gerente contra o modelo (D-1020).
Continua a ordem `ORDEM-volta4.md` desta pasta (a volta 4 da trava, ramo `trava-pecas-volta4-2026-12-11`, ponta `caba772d`;
último commit com código `b2241e7d`; rodada do GitHub 48854080643 verde, com a "Falha na partida").

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`), a trava, com o Adendo 7; e, de novo, o passo 4 (as
skills), só nos consertos depois da conferência delas.

## O objetivo
Conferir, só lendo e rodando testes, se a volta 4 consertou na causa e num lugar só os 5 achados da conferência da
volta 3 (`ec953582:relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/conferencia-volta3.md`: 1 grave, 3 médios,
1 pequeno), sem criar problema novo. Em especial o grave: o comando de agente rodando na pasta principal, fora da cópia
dele, agora é barrado (repita a prova do conferente anterior, `prova_c29.py`). Para cada teste novo "tem que barrar",
leia a mensagem da falha no código de antes (`b9c3b643`) e diga se ela descreve o defeito (D-1007): o registro do GitHub
ainda não mostra a mensagem (D-1036, na Lista de espera).

## Onde mora
`regras_dos_agentes/`, `tests/test_trava_*.py`, `tests/test_conferencias_*.py` no ramo `trava-pecas-volta4-2026-12-11`.

## Todas as cópias conhecidas
Não se aplica: é conferência, não conserto.

## Pode mexer
- `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/conferencia-volta4.md`
- `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/conferencia-volta4.html`
- `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/conferencia-volta4.pdf`

## Não pode mexer
Todo o resto: o código da trava, os testes, as skills, os arquivos dos agentes, o CLAUDE.md, o Livro, os planos, a
Central, `.claude/settings.json` (a trava continua desligada); nenhum `git config`; nenhuma junção de ramos (D-930);
nenhum commit fora do seu ramo; nada apagado que você não criou (fora do projeto, nada); nenhum comando que cite a
pasta principal fora da sua cópia (D-1025); nenhuma janela na tela do Samuel; nenhum outro agente.

## Prova que falha antes e passa depois
- **Tipo de prova:** teste
- Não se escreve teste novo (é conferência). A prova é o relatório: cada decisão com o teste que a cobra (rodado por
  você, um arquivo por vez) ou o arquivo e a linha; cada achado com o caso concreto.

## O que o Samuel vê
Nada muda no programa do Kaique. O resultado vai a ele em resumo; passando, vem o teste dele e só então a trava é ligada.

## Cabeçalho
- **Papel do agente:** verificador
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\trava-conferencia-volta4`
- **Ramo:** `trava-pecas-conferencia-volta4-2026-12-11`
- **Commit de partida:** `caba772d`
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
- D-1036

## O que já está escolhido e testado
A receita da trava (D-954, D-957). As 33 peças e os testes da volta 3, que a conferência da volta 3 confirmou
(`ec953582`), e os 8 achados da volta 2 e os 4 das skills, já confirmados consertados ali.

## Erros possíveis deste serviço
(preenchido pelo montar)

## Guia de leitura
- `.claude/agents/verificador.md`, `CLAUDE.md` e `memoria/INDICE.md`, inteiros.
- As skills `conferir-a-entrega` e `sem-gambiarra` do ramo `skills-2026-12-08`.
- No Livro (`docs/plano/DECISOES.md`, ramo único): as linhas inteiras das decisões acima.
- `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/ORDEM-volta4.md` e o ONDE-PAREI da trava (seções "Volta 4"), no
  ramo da volta 4.
- A conferência da volta 3 (`ec953582`) e as provas dela em `C:\Users\fotog\AppData\Local\Temp\claude\s\633623748120\scratchpad\`
  (`prova_c29.py`, `prova_d1007.py`, `dados_citados.py`), para repetir.
- `git log b9c3b643..caba772d` e `git diff b9c3b643 caba772d`.
- https://code.claude.com/docs/en/hooks (o campo `cwd`) e https://code.claude.com/docs/en/sub-agents (onde o agente começa).
- **Lista ao redor:** `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/ao-redor-caba772d.txt` (172 linhas, feita pela
  gerente com o comando `testes-afetados` em 11/12, partida `b9c3b643`)

## Tamanho da conferência
Completa nos 5 achados e no que eles tocam ao redor.

## Plano
- **Completo:**
  1. Ler o guia.
  2. Rodar, um arquivo por vez, os `tests/test_trava_*.py`, `tests/test_conferencias_*.py` e `tests/test_erros.py`; ler a
     rodada 48854080643 do GitHub.
  3. Para cada um dos 5 achados: repetir a prova do conferente anterior no código novo; consertado ou não, com a prova.
  4. Para cada teste novo "tem que barrar": rodar no `b9c3b643` e ler a mensagem da falha; ela descreve o defeito?
  5. Procurar problema novo (com caso concreto, D-1000) e gambiarra, testando a lista "ao redor"; e conferir as duas
     escolhas do agente (a entrada sem `cwd`; a pasta sem nenhuma ordem), dizendo se deixam passar algum erro da tabela.
  6. Escrever o relatório com `relatorio.gravar` nos três arquivos do Pode mexer; guardar e enviar.
- **Resumo:** um conferente novo confere os 5 consertos da volta 4 da trava, antes do teste do Samuel.
- **Sim do Samuel:** D-1036

## Entrega
O relatório nos três arquivos do Pode mexer, no seu ramo: o veredito ("PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO"), a
tabela dos 5 achados com a prova, a mensagem da falha de cada teste novo, e os achados novos, cada um com o caso
concreto. Commit "Item N do plano: ..." a cada item e push.
