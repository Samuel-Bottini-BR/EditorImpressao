# ORDEM DE SERVIÇO — Passo 3, volta 4 (as marcas confirmadas e o erro novo)

Montada pela gerente em 01/12/2026, depois da resposta do Samuel no chat ("registtra e confirmo"; D-920 e D-921; gravada na
Central como "respondida pelo chat"). Vale tudo o que a `ORDEM-passo3-erros.md` diz, com as diferenças abaixo. Escritor:
o mesmo da volta 3 (D-815: até duas voltas). "Sim" do Samuel: D-920, D-921.

## Passo do plano
Passo 3 — a tabela de erros etiquetada, volta 4.

## O objetivo
(1) As 33 marcas passam de "proposta" para "confirmada" (D-920). (2) Entra o erro novo (D-921): "Mudar o programa para um
teste antigo passar, em vez de perguntar".

## Onde mora
`regras_dos_agentes/erros.json`; `memoria/catalogo-de-erros.md`. Ramo `passo3-erros-2026-12-01` (ponta `5688da58`),
cópia `D:\programas\EditorImpressao\.claude\worktrees\passo3`.

## Todas as cópias conhecidas
Não se aplica: só dados e o catálogo.

## Dentro
- `regras_dos_agentes/erros.json` (pelo `acrescentar` e por uma troca de "proposta" para "confirmada" gravada no mesmo
  formato que o `acrescentar` grava);
- `memoria/catalogo-de-erros.md` (a entrada do erro novo, no mesmo modelo das entradas C0-ag-1 e C0-ger-1);
- `tests/test_erros.py` (deste passo, ainda não juntado): só as listas esperadas e as contagens que mudam por causa do
  erro novo (escrever no ONDE-PAREI o antes e o depois de cada uma);
- `relatorios/construcao-2026-12-01/passo3/` (ONDE-PAREI, seção "Volta 4"; a proposta regenerada, agora com 34 linhas e
  "confirmada").

## Fora
Todo o resto; `erros.py` e `tabela_arquivos.py` não mudam; nenhum `git config`; nenhuma janela; não abre agentes; não
grava na Central.

## Prova que falha antes e passa depois
1. `python -m regras_dos_agentes.erros conferir`: "Tudo certo: 34 erros", todas "confirmada".
2. O erro novo tem código `C1-ag-1` (achado no passo 1 da construção, por um agente), nome "Mudar o programa para um teste
   antigo passar, em vez de perguntar", exemplo real (o porteiro ganhou a exceção "sem a trava, deixa passar" só para três
   testes antigos continuarem passando, e ela abria um jeito de desligar a proteção; conferência do passo 1, 01/12),
   arquivos `TELA`, `IMG`, `WIN`, `TESTE`, serviços "conserto de ferramenta", "funcao nova", "windows", "regras dos
   agentes", etiquetas "confirmada", fonte "chat 01/12 (D-921); `relatorios/construcao-2026-12-01/passo1/conferencia.md`,
   achado 2".
3. Teste: o erro novo aparece na lista de um conserto de ferramenta e de um trabalho no Windows; não aparece num trabalho só
   de documentos nem num de pergunta ao Samuel. Falha antes (o erro não existe) e passa depois.
4. `tests/test_erros.py`, `test_conferencias_pacote.py` e `test_conferir_memoria.py` no PC (um por vez);
   `memoria/conferir_memoria.py` diz "Tudo certo."; rodada do GitHub no ramo.

## O que o Samuel vê
Nada no programa do Kaique.

## Cabeçalho
- **Papel do agente:** `implementador` (o da volta 3). **Cópia:** `D:\programas\EditorImpressao\.claude\worktrees\passo3`.
- **Ramo:** `passo3-erros-2026-12-01`. **Commit de partida:** `5688da58`.
- **Modelo e esforço:** Opus 5.5, esforço médio.

## Decisões
- **D-920** (Samuel, 01/12): "registtra e confirmo" (as marcas dos 33 erros).
- **D-921** (Samuel, 01/12): "registtra e confirmo" (o erro novo número 34).
- D-842; D-815.

## O que já está escolhido e testado
Os 72 testes de `tests/test_erros.py`; o pacote de regras (não muda: o erro novo não mexe na tabela dos arquivos).

## Erros possíveis deste serviço
E29 (a contagem e o texto batem com os dados), E12, E23, E20, E21, E22.

## Guia de leitura
1. Esta ordem. 2. `ORDEM-passo3-erros.md`. 3. `passo3/ONDE-PAREI.md` (a "Volta 3"). 4. `memoria/catalogo-de-erros.md`
(as entradas C0). Já leu o CLAUDE.md, o implementador.md e o índice da memória na volta 3: não precisa reler.
**Prova de leitura:** no começo da seção "Volta 4".

## Tamanho da conferência
Curta (D-879): um verificador novo confere as 4 provas.

## Plano
**Completo:** ler → teste da prova 3 (falha antes) → confirmar as 33 → acrescentar o erro novo → catálogo → listas dos
testes → testes no PC → GitHub → Entrega.
**Resumo (para o Samuel):** um agente confirma as 33 marcas e acrescenta o erro novo, como você pediu.
**Crítica:** não se aplica. **"Sim" do Samuel:** D-920 e D-921 (01/12).

## Entrega
Na seção "Volta 4" do ONDE-PAREI e na resposta à gerente: cada prova; o antes e o depois das listas; a rodada do GitHub.
