<!-- Copia AJUSTADA (testes da trava, passo 2 da construcao, volta 2, 01/12/2026) de `relatorios/construcao-2026-12-01/ORDEM-conferencia-passo3-volta2.md` (pasta principal). A original nao muda (e historico). Ajustes (o formato novo):
  - Todas as copias: "Nao se aplica: <motivo>" (o formato unico do vazio)
  - Dentro: o arquivo do relatorio num item proprio, com o caminho no comeco
  - Cabecalho: as cinco linhas, uma por linha; a copia virou {COPIA}; a partida e a ponta do ramo
  - Plano: "Critica do plano" com o nome inteiro; o sim cita a D-917 (a copia de prova do Livro cita o caminho desta ordem)
  - Entrega: o caminho inteiro do relatorio
-->
# ORDEM DE SERVIÇO — Conferência do passo 3, volta 2 (os achados da primeira conferência)

Montada pela gerente em 01/12/2026. A primeira conferência (`passo3/conferencia.md`, `f3b6a97a`) deu "NÃO ESTÁ PRONTO"
com 5 achados; o mesmo escritor consertou (volta 2, D-815: escritor o mesmo por até duas voltas). Esta é a conferência
da volta 2, por um verificador **novo** (D-815: quem confere é sempre agente novo). Vale tudo o que a
`ORDEM-conferencia-passo3.md` diz (campos, Fora, erros possíveis, guia), com as diferenças abaixo. "Sim" do Samuel: o
"ok" de 01/12 à ordem-mãe (D-917), que já previa conferência; D-842: nenhum achado fica aberto.

## Passo do plano
Conferência do passo 3, volta 2 (ordem-mãe `ORDEM-passo3-erros.md`; primeira conferência `ORDEM-conferencia-passo3.md`).

## O objetivo
Conferir, refazendo por conta própria, que os 5 achados da primeira conferência foram consertados pela causa e num
lugar só (CLAUDE.md §11.12), que nada do que passava deixou de passar, e dizer "PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO".

## Onde mora
Ramo `passo3-erros-2026-12-01` (ponta `5af9937d`), cópia `D:\programas\EditorImpressao\.claude\worktrees\passo3`.
Ponta da volta 1: `4ad772a5`. Testes da volta 2 gravados antes do conserto em `9db0c710`.

## Todas as cópias conhecidas
Não se aplica: é conferência, não conserto de raiz.

## Dentro
- `relatorios/construcao-2026-12-01/passo3/conferencia-volta2.md` (novo)

Além dele e uma pasta temporária fora do repositório.

## Fora
Como na `ORDEM-conferencia-passo3.md`. Não muda código, dados nem teste; não grava na Central; nenhum `git config`;
nenhuma janela; não abre agentes.

## Prova que falha antes e passa depois
1. **Achado 1 (pasta do relatório):** "pergunta ao samuel" e "investigacao" só com uma pasta `relatorios/<x>/` recebem
   E24 a E28; o pacote de regras continua pulando a pasta (as regras dos agentes não mudaram: comparar o pacote de um
   pedido de exemplo antes e depois). Procurar de propósito se o parâmetro novo de `tabela_arquivos.etiquetas_do_trabalho`
   é regra dita ou desvio para um caso (§11.12), e se alguém mais o chama.
2. **Achado 2:** uma etiqueta nova no vocabulário sem texto é recusada pela conferência, nunca `KeyError`.
3. **Achado 3:** `NOVO:`, `Novo:` e `novo:` dão a mesma lista.
4. **Achado 4:** as etiquetas do E10, E24, E25 e E27; as listas da prova 1 (a: 24, b: 19, c: 12) chamando a função
   ele mesmo; e 3 das outras 29 escolhidas por ele, contra a triagem.
5. **Achado 5:** a proposta para o Samuel segue o CLAUDE.md §11.13 (nada no presente que só vale depois do passo 2; de
   onde veio; que pode mudar depois; que um erro só é cobrado no tipo dele).
6. Os testes da volta 2 falham em `9db0c710` com o código da volta 1 e passam na ponta; `tests/test_erros.py` inteiro
   passa; `tests/test_conferencias_pacote.py` e `tests/test_conferir_memoria.py` passam.
7. A rodada do GitHub 46675049393 (verde, conferida pela gerente) testou o commit `0cb2b7cd`; o que mudou até a ponta.
8. `git diff --stat 4ad772a5..5af9937d`: só arquivos do "Dentro" da ordem-mãe.

## O que o Samuel vê
Nada no programa do Kaique. Depois, a proposta das etiquetas na Central.

## Cabeçalho
- **Papel do agente:** `verificador` (aberto pelo nome do papel; sem a ferramenta de abrir agente, D-793).
- **Cópia de trabalho:** `{COPIA}`.
- **Ramo:** `passo3-erros-2026-12-01`.
- **Commit de partida:** a ponta do `passo3-erros-2026-12-01`.
- **Modelo e esforço:** Opus 5.5, esforço médio (plano 2.9, "conferir").

## Decisões
As da `ORDEM-conferencia-passo3.md`, mais D-815 e D-842.

## O que já está escolhido e testado
O pacote de regras (`montar_pacote.py`, `tests/test_conferencias_pacote.py`): não pode mudar de comportamento.

## Erros possíveis deste serviço
Os da `ORDEM-conferencia-passo3.md`, e **E07** (desvio por caso: o parâmetro novo) e **E17** (o novo estragou o que
funcionava: o pacote de regras).

## Guia de leitura
1. Esta ordem. 2. `ORDEM-conferencia-passo3.md`. 3. `.claude/agents/verificador.md`. 4. `CLAUDE.md` inteiro.
5. `memoria/INDICE.md`. 6. `ORDEM-passo3-erros.md`. 7. `passo3/conferencia.md` (a primeira conferência) inteiro.
8. `passo3/ONDE-PAREI.md` inteiro (a seção "Volta 2" e a entrega). 9. Os diffs de `regras_dos_agentes/erros.py`,
`tabela_arquivos.py`, `erros.json` e `tests/test_erros.py` entre `4ad772a5` e `5af9937d`.
**Prova de leitura:** no começo do `conferencia-volta2.md`.

## Tamanho da conferência
Curta (D-879): os 5 achados e o que eles tocam.

## Plano
**Completo:** ler o guia → refazer as provas 1 a 8 → `conferencia-volta2.md` → commit e push → Entrega.
**Resumo (para o Samuel):** um conferente novo confere o conserto da tabela de erros. **Crítica do plano:** não é conserto (é conferência).
**"Sim" do Samuel:** "ok" à ordem-mãe (01/12). Anotado no Livro: D-917.

## Entrega
No `relatorios/construcao-2026-12-01/passo3/conferencia-volta2.md` e na resposta à gerente: "PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO" em uma frase;
cada prova com o que viu; o que não conseguiu conferir; achados (sem consertar), cada um grave, médio ou pequeno.

