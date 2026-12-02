# ORDEM DE SERVIÇO — Passo 3, volta 3 (os 4 achados pequenos da segunda conferência)

Montada pela gerente em 01/12/2026. A segunda conferência (`passo3/conferencia-volta2.md`, `544808ee`) deu "PRONTO PARA
CONFERIR" com 4 achados pequenos. Pela D-842 nenhum fica aberto sem o "deixo para depois" do Samuel, e os quatro têm
conserto curto. É a terceira volta: **escritor novo** (D-815: o mesmo escritor por até duas voltas). Vale tudo o que a
`ORDEM-passo3-erros.md` diz (campos, Fora, decisões, erros possíveis), com as diferenças abaixo. "Sim" do Samuel: o "ok"
de 01/12 à ordem-mãe (D-917); D-842.

## Passo do plano
Passo 3 — a tabela de erros etiquetada, volta 3 (ordem-mãe `ORDEM-passo3-erros.md`).

## O objetivo
Consertar os 4 achados da segunda conferência, cada um pela causa e num lugar só (CLAUDE.md §11.12).

## Onde mora
Ramo `passo3-erros-2026-12-01` (ponta `544808ee`), cópia `D:\programas\EditorImpressao\.claude\worktrees\passo3`.

## Todas as cópias conhecidas
Não se aplica (achado 3: as leituras do prefixo "novo:" são listadas pelo escritor).

## Dentro
- `regras_dos_agentes/erros.py`, `regras_dos_agentes/erros.json` (só se o texto mudar), `tests/test_erros.py`;
- `regras_dos_agentes/tabela_arquivos.py`, só para o achado 3;
- `relatorios/construcao-2026-12-01/passo3/` (o ONDE-PAREI, a proposta regenerada).

## Fora
Como na ordem-mãe. Em especial: `regras_dos_agentes/pedido.py`, `montar_pacote.py`, `formulario.py` (o passo 2 os lê)
não mudam; o pacote de regras não pode mudar para nenhuma entrada que já funciona hoje (só para "NOVO:" maiúsculo, que
hoje cai no lado seguro). Nenhum `git config`; nenhuma janela; não abre agentes; não grava na Central.

## Prova que falha antes e passa depois
1. **A proposta diz a regra inteira:** "um erro só é cobrado quando o serviço é de um tipo marcado na linha dele **e
   mexe numa das partes marcadas**"; teste que confere a frase pelo que o programa gera.
2. **O ONDE-PAREI anota** que o teste da etiqueta sem texto mudou a montagem depois de `9db0c710` (afirmação igual).
3. **O prefixo "novo:" lido num lugar só:** a leitura sem ligar para maiúscula passa para `tabela_arquivos.py` (a função
   que todos chamam), e o `erros.py` deixa de ter a sua; teste: "NOVO:", "Novo:" e "novo:" dão as mesmas etiquetas na
   tabela e a mesma lista de erros; e três pacotes de exemplo saem iguais aos de hoje (SHA-256). Se o `pedido.py` tiver
   leitura própria do prefixo, ela é listada como pendência dita (fora do Dentro), não mudada.
4. **Etiqueta nova sem texto:** escrito no cabeçalho do `erros.py` e no do vocabulário de onde ela vem (só comentário em
   `erros.py`; o `catalogo.py` está fora) que ela faz a tabela inteira recusar até ganhar texto, e por quê.

## O que o Samuel vê
Nada no programa do Kaique. Depois, a proposta das etiquetas na Central, com a regra inteira.

## Cabeçalho
- **Papel do agente:** `implementador` (novo; não fez as voltas 1 e 2).
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\passo3`.
- **Ramo:** `passo3-erros-2026-12-01`. **Commit de partida:** `544808ee`.
- **Modelo e esforço:** Opus 5.5, esforço médio.

## Decisões
As da ordem-mãe; D-815; D-842; CLAUDE.md §11.12 ("Uma lista [...] é escrita uma vez e importada").

## O que já está escolhido e testado
O pacote de regras (`tests/test_conferencias_pacote.py`); os 63 testes de `tests/test_erros.py`.

## Erros possíveis deste serviço
E05 (duas leituras do mesmo prefixo), E17 (o pacote não pode mudar), E10, E12, E23, E20, E21, E22.

## Guia de leitura
1. Esta ordem. 2. `ORDEM-passo3-erros.md`. 3. `.claude/agents/implementador.md`. 4. `CLAUDE.md` inteiro.
5. `memoria/INDICE.md`. 6. `passo3/conferencia-volta2.md` inteiro. 7. `passo3/ONDE-PAREI.md` (as seções da volta 2).
8. `regras_dos_agentes/erros.py` e `tabela_arquivos.py` inteiros.
**Prova de leitura:** no começo da seção "Volta 3" do ONDE-PAREI.

## Tamanho da conferência
Curta (D-879): um verificador novo confere os 4 achados e o pacote igual.

## Plano
**Completo:** ler → escrever no ONDE-PAREI, achado por achado, a causa e o conserto → testes que falham antes → conserto
→ testes no PC (um arquivo por vez) → rodada do GitHub no ramo → Entrega.
**Resumo (para o Samuel):** um agente novo corrige quatro detalhes da tabela de erros que o conferente achou.
**Crítica:** não se aplica. **"Sim" do Samuel:** "ok" à ordem-mãe (01/12).

## Entrega
Na seção "Volta 3" do ONDE-PAREI e na resposta à gerente: achado por achado, como consertou e a prova; a rodada do
GitHub; o que não conseguiu.
