# ORDEM DE SERVIÇO — Passo 2, volta 4 (a ordem vira formulário: cada campo com forma fixa)

Montada pela gerente em 01/12/2026. A terceira conferência (`passo2/conferencia-volta3.md`, `7a6d5149`) deu "NÃO ESTÁ
PRONTO": 4 médios (M1 a M4) e 5 pequenos (P1 a P5), cada um **vizinho** de um furo fechado antes. A causa comum: a trava
lê a ordem como texto livre e tenta adivinhar o que foi escrito. O Samuel decidiu trocar o jeito (D-923). Escritor
**novo** (D-815: o anterior já fez duas voltas), esforço alto (D-917). Vale tudo o que a `ORDEM-passo2-trava.md` diz,
com as diferenças abaixo.

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`) — a ordem de serviço e a trava, volta 4.

## O objetivo
Os mesmos 16 campos da ordem (plano, seção 3) passam a ter **forma fixa**, e a trava confere a forma em vez de adivinhar
o texto. Assim os furos de M1 a M4 e P1 a P5 somem pela causa, sem lista de casos.

## Onde mora
`regras_dos_agentes/ordem.py` (a trava e a linha de comando) e `docs/plano/modelo-da-ordem.md` (o modelo).

## Todas as cópias conhecidas
As leituras que hoje existem e que o formato novo substitui (cada uma tem de sair ou passar a chamar a regra nova, num
lugar só, CLAUDE.md §11.12): a busca de citações do Samuel no texto (`_palavras_no_livro` e vizinhas); a leitura da
linha "Fechada" (`fechamento`, `ordens_abertas`); as duas regras de "o que é uma ordem" (o gancho e a busca das ordens
abertas, achado M1); a regra de vazio (`formulario.vazio`, usada também pela entrega); a conferência das gravações
parciais da Central (`LIDO_PELO_SAMUEL` e o "sem documento legível" escrito duas vezes, P3).

## Dentro
O "Dentro" da `ORDEM-passo2-trava.md` e da `ORDEM-passo2-volta2.md` (inclui `regras_dos_agentes/formulario.py`, só a
regra de vazio), e mais:
- a junção do ramo único `obra-2026-10-26` (ponta `cd87185f`) neste ramo, **antes** de começar, porque o formulário usa
  `regras_dos_agentes/erros.py` (passo 3, já juntado). Só `git merge`; nenhum `git config`.
- a seção "# Volta 4" do `passo2/ONDE-PAREI.md`.

## Fora
Como nas ordens anteriores: nenhum `git config` na pasta principal nem nas cópias; não copiar o `.claude/settings.json`
para a pasta principal nem para `C:\Users\fotog\.claude\`; nada na Central; não gravar "Fechada" em nenhuma ordem da
pasta principal; `erros.py`, `erros.json` e `tabela_arquivos.py` não mudam (são do passo 3, já conferidos); nada em
`core/` nem em `ui/`; não abra outros agentes; nunca abra janela na tela do Samuel.

## Prova que falha antes e passa depois
**As escolhas da gerente (a forma de cada campo):**

1. **Escolha de uma lista fechada** (a trava recusa qualquer outra coisa): Passo do plano (os passos do plano da
   construção e das fases do PLANO-DEFINITIVO, lidos do arquivo do plano, não escritos à mão); Tamanho da conferência
   (`curta` | `completa`); no Cabeçalho, Papel do agente (os nomes em `.claude/agents/`), Modelo, Esforço (`baixo` |
   `médio` | `alto` | `máximo`) e um campo novo **Tipo de serviço** (os 8 de `erros.TIPOS_DE_SERVICO`).
2. **Lista com um item por linha, cada linha conferida:** Dentro, Fora, Guia de leitura (cada linha é um caminho que
   existe no projeto, ou um caminho novo marcado como novo pela regra que já existe, `tabela_arquivos.PREFIXO_NOVO`);
   Todas as cópias (cada linha "arquivo: função", ou a linha única "Não se aplica:" com um motivo). Na mesma lista, o
   Fora aceita também número de decisão do Livro. Caminho com ponto ou espaço no fim de um nome, `C:x` sem barra, ou que
   aponta para a raiz inteira (`./`) é recusado (P1).
3. **Decisões e o "sim" do Samuel:** a ordem escrita pela gerente tem **só os números** (D-xxx). Um comando
   (`python -m regras_dos_agentes.ordem montar <ordem>`) escreve, ao lado de cada número, as palavras dele copiadas da
   linha do Livro. A trava refaz essa cópia e recusa se o que está na ordem não for igual, letra por letra, ou se o
   número não existir no Livro. Nos campos de texto livre, **nenhuma aspa de nenhum tipo** (uma lista fechada de
   caracteres, num lugar só): palavra do Samuel só entra pelo campo Decisões. Sai toda a leitura de citação no texto
   (M3 some pela causa).
4. **Erros possíveis:** o mesmo comando `montar` preenche, por `erros.erros_possiveis(dentro, tipo)`. A trava refaz e
   recusa se estiver diferente.
5. **Ramo e commit de partida:** conferidos no git (existem; a partida é ancestral da ponta do ramo).
6. **Linha "Fechada":** só o programa escreve (`python -m regras_dos_agentes.ordem fechar <ordem> <commit>`), sempre
   como **última linha** do arquivo, num formato só. A trava lê só a última linha (P2 some pela causa). As regras do N6
   continuam (o commit está no ramo único, depois da partida).
7. **O que é uma ordem:** uma função só (`relatorios/**/ORDEM-*.md` da pasta principal), usada pelo gancho e pela busca
   das ordens abertas. Qualquer outro arquivo é recusado pelo gancho (M1 some pela causa).
8. **Gravação parcial na Central (`ArtifactData`):** em vez de lista do que é proibido, lista **do que é permitido**,
   num lugar só. Na coleção `conferencias`, gravação parcial só passa se mexe apenas em campos que o Samuel não lê
   (`ordem`, `nome`, `origem`, `trabalho`, `arquivo_do_relatorio`); todo o resto exige gravar a aba inteira. Documento
   ilegível é sempre recusado, uma regra só (M2 e P3).
9. **Campos de texto livre** (Objetivo, Onde mora, O que o Samuel vê, Plano, Prova, Entrega): a regra de vazio conta
   só palavras próprias. Não contam as de remissão e enchimento que já estão na lista, nem as de ligação (artigos,
   preposições, "mesmo", "igual", "anterior", "cima", "depois", "TODO"), nem um número ou letra sozinhos. "Nenhum" e
   "Nenhuma" com ponto são resposta válida (M4, P4). Antes de mudar, medir de novo em todos os ONDE-PAREI dos ramos locais
   e nas ordens de hoje. Se alguma seção certa virar vazia, PARE e mostre à gerente. `tests/test_conferencias_formulario.py`
   não muda (D-605); se um teste dele quebrar, PARE e avise.
10. **O modelo** `docs/plano/modelo-da-ordem.md` mostra a forma de cada campo, com um exemplo preenchido.

**Testes:**
- Cada furo das três conferências (G1, G2, N1 a N9, M1 a M4, P1 a P5) tem uma prova no formato novo que falha em
  `7a6d5149` e passa no novo. P5: o teste refaz o ataque da volta 2 com o Livro da cópia anotado.
- Os testes das voltas 1 a 3 que liam texto livre (as aspas, a linha "Fechada" solta, as frases do vazio) mudam porque o
  formato mudou (D-923), não para a trava passar (erro C1-ag-1). No ONDE-PAREI, um por um: o nome, o que testava, o
  teste novo que prova a mesma proteção. Proteção que ficar sem teste: PARE e avise.
- As ordens de prova em `tests/ordens_de_prova/` passam ao formato novo; mais uma ordem certa completa, montada pelo
  `montar`, que passa.
- O teste antigo do ramo único `test_trabalho_do_windows_cobra_as_falhas_e_as_perguntas_do_windows` passa sem mudança.
- Depois: os testes no PC, um arquivo por vez (`test_ordem*.py`, `test_conferencias_formulario.py`,
  `test_conferencias_pacote.py`, `test_erros.py`), e a rodada do GitHub no ramo.

## O que o Samuel vê
Nada no programa do Kaique, nem no PDF. Na Central, nada muda nesta volta.

## Cabeçalho
- **Papel do agente:** `implementador` (novo; não fez nem conferiu o passo 2).
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo2`.
- **Ramo:** `passo2-trava-2026-12-01`.
- **Commit de partida:** `7a6d5149`.
- **Modelo e esforço:** Opus 5.5, esforço alto (D-917).

## Decisões
- **D-923** (Samuel, 01/12): a ordem com campos de forma fixa. Palavras dele: "já não era para ser assim, com campos
  fixos?" · "mas como vão ser textos fixos sempre?" · "ta mas e essa questão do objetivo e do texto livre e porque vai
  ser os codigos?" · "ata , mas vai estar explicito que ele vai ter que ir na d 917 para elr?" · "ok" (à resposta: "Antes
  de o agente abrir a ordem, o programa já escreveu as suas palavras dentro dela, ao lado do número.").
- **D-917** (Samuel, 01/12): "ok" à ordem-mãe do passo 2, com o esforço médio subindo para alto.
- **D-918**: o acréscimo do resumo que cita todas as seções e tabelas (continua valendo; `conferir_resumo` não muda).
- D-815 (quem confere nunca é quem fez); D-842 (nenhum achado aberto); D-605 (o novo não estraga o que já está testado).

## O que já está escolhido e testado
O resumo que cita todas as seções (D-918); o formulário da entrega e o pacote; os 34 erros da tabela (D-920, D-921);
o teste antigo do Windows (acima).

## Erros possíveis deste serviço
E05, E07, E10, E12, E14, E15, E16, E17, E20, E21, E22, E23, E30, C1-ag-1.

## Guia de leitura
1. Esta ordem. 2. `ORDEM-passo2-trava.md`. 3. `passo2/conferencia-volta3.md` inteiro. 4. `passo2/conferencia-volta2.md`
e `passo2/conferencia.md`, só os achados. 5. `.claude/agents/implementador.md`. 6. `CLAUDE.md` inteiro.
7. `memoria/INDICE.md`. 8. `docs/plano/CONSTRUCAO-2026-11-30.md`, seções 2.10, 2.11 e 3. 9. `regras_dos_agentes/ordem.py`,
`regras_dos_agentes/erros.py`, `regras_dos_agentes/tabela_arquivos.py`.
**Prova de leitura:** no começo da seção "# Volta 4" do ONDE-PAREI.

## Tamanho da conferência
Completa, verificador novo.

## Plano
**Completo:** juntar o ramo único → prova de leitura → no ONDE-PAREI, a forma de cada campo e a lista dos testes que
mudam → testes que falham antes → o formato novo, o `montar` e o `fechar` → medida do vazio → modelo → testes no PC →
GitHub → Entrega.
**Resumo (para o Samuel):** um agente novo troca o texto livre da ordem por campos de forma fixa, como você escolheu.
**Crítica do plano:** não se aplica: a forma de cada campo foi escolhida pela gerente a partir das três conferências.
**"Sim" do Samuel:** D-923 ("ok", 01/12).

## Entrega
Na seção "# Volta 4" do `passo2/ONDE-PAREI.md` e na resposta à gerente: campo por campo, a forma e a prova; achado por
achado (G1 a P5), o teste no formato novo; a lista dos testes que mudaram e por quê; a medida do vazio; a rodada do
GitHub. Commit e push no ramo.
