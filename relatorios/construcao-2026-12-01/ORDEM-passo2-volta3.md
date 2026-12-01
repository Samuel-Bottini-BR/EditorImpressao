# ORDEM DE SERVIÇO — Passo 2, volta 3 (os achados da conferência da volta 2)

Montada pela gerente em 01/12/2026. A conferência da volta 2 (`passo2/conferencia-volta2.md`, `fe601e18`) deu "NÃO ESTÁ
PRONTO": os graves fechados, mas 4 médios (N1 a N4) e 5 pequenos (N5 a N9). Escritor: o mesmo da volta 2 (D-815: até
duas voltas), esforço alto. Vale tudo o que a `ORDEM-passo2-trava.md` e a `ORDEM-passo2-volta2.md` dizem, com as
diferenças abaixo. "Sim" do Samuel: "ok" à ordem-mãe (D-917), D-918; D-842.

## Passo do plano
Passo 2 — a ordem de serviço e a trava, volta 3.

## O objetivo
Fechar N1 a N9 pela causa, com a regra mais simples que não deixa vizinho passar (D-819), sem estragar o que já passa.

## Onde mora
Ramo `passo2-trava-2026-12-01` (ponta `fe601e18`), cópia `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo2`.

## Todas as cópias conhecidas
As três leituras escritas duas vezes (N8): `_itens`/`_pedacos`; o commit de partida em `_conferir_cabecalho` e
`conferir_entrega`; `CAMPOS_DO_TEXTO_DA_ABA`/`EXPLICACOES`.

## Dentro
O "Dentro" da `ORDEM-passo2-volta2.md` (inclui `regras_dos_agentes/formulario.py`, só a regra de vazio).

## Fora
Como nas ordens anteriores.

## Prova que falha antes e passa depois
Cada achado com um teste que falha em `fe601e18` e passa no novo. As escolhas da gerente (respondem as dúvidas que a
conferência deixou para ela):
- **N1:** o caminho do "Dentro" é normalizado num lugar só antes de qualquer comparação (`..`, `./`, `//`, barra
  invertida, maiúscula); caminho que sai da raiz do repositório é recusado.
- **N2:** ordem só vale dentro de `relatorios/` da pasta principal. A trava recusa abrir agente com ordem guardada em
  outro lugar (inclusive dentro de uma cópia de trabalho), e lê sempre o Livro da pasta principal.
- **N3:** as palavras do Samuel valem só se estiverem escritas **na própria linha do Livro** da decisão citada. Nenhum
  arquivo citado pela linha (CLAUDE.md, ONDE-PAREI, ordem, relatório) vale como fonte. Sai o remendo pelo nome do arquivo.
- **N4:** não é mais lista de frases proibidas (sempre haverá outra). A regra de vazio passa a ser pelo conteúdo: um campo
  é vazio se, tirando as palavras de remissão e de enchimento ("acima", "abaixo", "vide", "conforme", "idem", "ver",
  "pendente", "a fazer", "em aberto", "N.A.", marcas como "xxx", "<...>", "...", e o "Não se aplica:" sem motivo próprio),
  não sobra pelo menos uma frase própria (o escritor diz no ONDE-PAREI o número de palavras e por quê). Antes de mudar,
  medir de novo em todos os ONDE-PAREI dos ramos locais e nas ordens: nenhuma seção certa de hoje pode virar vazia; se
  alguma virar, PARE e mostre à gerente.
- **N5:** a linha "Fechada" só vale numa linha própria, fora de bloco de código; mais de uma linha "Fechada" → recusa.
- **N6:** o commit da linha "Fechada" tem de ser posterior ao commit de partida da ordem (a partida é ancestral dele, e ele
  não é a própria partida).
- **N7:** a tabela das ordens antigas e o roteiro da prova final dizem que as ordens abertas no formato antigo (as dos
  passos 1, 2 e 3 e as conferências de hoje) precisam ser fechadas ou reescritas pela gerente antes de ligar a trava, com
  a lista delas.
- **N8:** cada uma das três leituras num lugar só.
- **N9:** gravação parcial (`update`, `str_replace`) que mexe no `resumo` **ou** nas explicações de uma aba da Central é
  recusada ("grave a aba inteira"); a que não mexe em texto que o Samuel lê passa.
Depois: os testes no PC (um arquivo por vez) e a rodada do GitHub no ramo.

## O que o Samuel vê
Nada no programa do Kaique.

## Cabeçalho
- **Papel do agente:** `implementador` (o da volta 2).
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo2`.
- **Ramo:** `passo2-trava-2026-12-01`.
- **Commit de partida:** `fe601e18`.
- **Modelo e esforço:** Opus 5.5, esforço alto.

## Decisões
As da `ORDEM-passo2-volta2.md`.

## O que já está escolhido e testado
Os 161 testes de `test_ordem.py`, `test_ordem_resumo.py` e `test_ordem_volta2.py`; o formulário e o pacote.

## Erros possíveis deste serviço
E05, E07, E14, E15, E16, E17, E10, E12, E20, E21, E22, E23, C1-ag-1 (não mudar a trava para um teste deste passo passar:
se um teste das voltas 1 e 2 ficar errado com a regra nova, dizer na entrega qual e por quê).

## Guia de leitura
1. Esta ordem. 2. `passo2/conferencia-volta2.md` inteiro. 3. A sua seção "# Volta 2" do ONDE-PAREI.
**Prova de leitura:** no começo da seção "# Volta 3".

## Tamanho da conferência
Completa, verificador novo.

## Plano
**Completo:** causas e escolhas no ONDE-PAREI → testes que falham antes → consertos → medida do vazio → testes no PC →
GitHub → Entrega achado por achado.
**Resumo (para o Samuel):** o mesmo agente fecha os furos que o segundo conferente achou na trava.
**Crítica do plano:** não se aplica: é volta de conserto de uma peça em construção. **"Sim" do Samuel:** "ok" à ordem-mãe.

## Entrega
Na seção "# Volta 3" do ONDE-PAREI e na resposta à gerente: achado por achado, a causa, o conserto e a prova; a medida do
vazio; a rodada do GitHub.
