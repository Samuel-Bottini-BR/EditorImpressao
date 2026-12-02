# ORDEM DE SERVIÇO — Conferência do passo 2, volta 4 (a ordem com campos de forma fixa)

Montada pela gerente em 01/12/2026. Confere a volta 4 (`ORDEM-passo2-volta4.md`, D-923). Verificador **novo** (D-815:
não fez nem conferiu nenhuma volta do passo 2). Vale tudo o que a `ORDEM-conferencia-passo2.md` diz, com as diferenças
abaixo.

## Passo do plano
Conferência do passo 2 da construção, volta 4.

## O objetivo
Conferir, refazendo e tentando quebrar, que a ordem com campos de forma fixa fecha pela causa os furos das três
conferências anteriores, sem estragar o que já passava; dizer "PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO".

## Onde mora
Ramo `passo2-trava-2026-12-01` (ponta `6111aebb`), cópia `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo2`.
GitHub 46785823762 (verde, testou `eca79261`) e 46789422466 (testa `6111aebb`; conferir o resultado).

## Todas as cópias conhecidas
Não se aplica: é conferência; as regras únicas da volta 4 (`e_ordem`, `caminho_da_lista`, `palavras_do_livro`,
`ASPAS`, o `montar`, o `fechar`, a lista do que é permitido na Central, a regra de vazio) são conferidas na prova 3.

## Dentro
Só `relatorios/construcao-2026-12-01/passo2/conferencia-volta4.md` (novo) e pastas temporárias fora do repositório.

## Fora
Como nas conferências anteriores: não copia o `.claude/settings.json`; nenhum `git config`; nada na Central; não grava
"Fechada" em nenhuma ordem da pasta principal; não apaga nada que não criou (nem a pasta `antigo` do rascunho da
sessão); não abre outros agentes; nunca abre janela na tela do Samuel.

## Prova que falha antes e passa depois
1. **Os achados G1, G2, N1 a N9, M1 a M4 e P1 a P5**, um por um, refeitos por ele no formato novo (não pela palavra do
   escritor). Para os que dependem do formato, mostrar que o ataque equivalente passava no código de `7a6d5149`.
2. **Tentar quebrar de novo**, pelo menos 8 casos inventados por ele, de preferência nos lugares novos: o `montar`
   (decisão que não existe, número repetido, linha do Livro com barra vertical ou aspas dentro); o `fechar` (ordem já
   fechada, commit fora do ramo, linha depois da "Fechada"); a lista fechada do Passo do plano (um título parecido);
   aspa disfarçada no texto livre; caminho com junção ou maiúscula; gravação parcial na Central por outro nome de campo;
   uma ordem certa, montada pelo `montar`, que a trava recuse à toa.
3. **Uma regra, um lugar** (CLAUDE.md §11.12): procurar de propósito cópia e desvio; conferir que as leituras antigas de
   texto livre saíram de verdade (não ficaram como caminho morto ou alternativo).
4. **As respostas da gerente** (ONDE-PAREI, "Respostas da gerente"): dizer se alguma deixa passar o que devia ser
   barrado (em especial a 1, número sozinho conta, e a 6, a entrega conta desde o `merge-base`).
5. **A medida do vazio**: refazer numa amostra dele (pelo menos 30 seções de ramos diferentes): nenhuma seção certa vira
   vazia; dizer quais disfarces continuam preenchidos.
6. **Os testes que mudaram** (lista no ONDE-PAREI): cada um segue a D-923 e tem um teste novo com a mesma proteção; nada
   mudou só para a trava passar (erro C1-ag-1). `test_conferencias_formulario.py` e
   `test_trabalho_do_windows_cobra_as_falhas_e_as_perguntas_do_windows` sem mudança desde `7a6d5149`.
7. Testes no PC, um arquivo por vez: `test_ordem.py`, `test_ordem_volta2.py`, `test_ordem_volta3.py`,
   `test_ordem_volta4.py`, `test_ordem_resumo.py`, `test_conferencias_formulario.py`, `test_conferencias_pacote.py`,
   `test_erros.py`.
8. As duas rodadas do GitHub: deste ramo, o commit testado, o resultado; o que mudou depois.
9. O modelo `docs/plano/modelo-da-ordem.md`: uma ordem escrita seguindo só o modelo, montada pelo `montar`, passa na
   trava.

## O que o Samuel vê
Nada no programa do Kaique.

## Cabeçalho
- **Papel do agente:** `verificador` (novo).
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo2`.
- **Ramo:** `passo2-trava-2026-12-01`.
- **Commit de partida:** `6111aebb`.
- **Modelo e esforço:** Opus 5.5, esforço médio.

## Decisões
- **D-923** (Samuel, 01/12): a ordem com campos de forma fixa; "ok".
- As da `ORDEM-conferencia-passo2.md`; D-815; D-842; D-605; D-921 (erro C1-ag-1).

## O que já está escolhido e testado
O resumo que cita todas as seções (D-918); o formulário da entrega e o pacote; a tabela de erros (D-920, D-921).

## Erros possíveis deste serviço
E05, E07, E10, E12, E14, E15, E16, E17, E20, E21, E22, E23, E30, C1-ag-1.

## Guia de leitura
1. Esta ordem. 2. `ORDEM-passo2-volta4.md`. 3. `ORDEM-conferencia-passo2.md`. 4. `.claude/agents/verificador.md`.
5. `CLAUDE.md` inteiro. 6. `memoria/INDICE.md`. 7. `passo2/conferencia-volta3.md` inteiro. 8. `passo2/ONDE-PAREI.md`,
a seção "# Volta 4" inteira. 9. `regras_dos_agentes/ordem.py`, `docs/plano/modelo-da-ordem.md`,
`tests/test_ordem_volta4.py`, `passo2/volta4-ataques-antes-e-depois.txt`.
**Prova de leitura:** no começo do `conferencia-volta4.md`.

## Tamanho da conferência
Completa.

## Plano
**Completo:** ler → provas 1 a 9 → `conferencia-volta4.md` → commit e push → Entrega.
**Resumo (para o Samuel):** um conferente novo tenta passar ordens erradas pela trava com o formulário novo.
**Crítica do plano:** não se aplica: é conferência. **"Sim" do Samuel:** D-923 ("ok", 01/12).

## Entrega
No `passo2/conferencia-volta4.md` e na resposta à gerente: veredito em uma frase; cada prova; o que não conseguiu;
achados (sem consertar), cada um grave, médio ou pequeno.
