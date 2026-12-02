# ORDEM DE SERVIÇO — Conferência do passo 1 (o porteiro no PC)

Copia AJUSTADA (testes da trava, passo 2 da construcao) de relatorios/construcao-2026-12-01/ORDEM-conferencia-passo1.md (pasta principal). A original nao muda. Volta 4 (D-923, 01/12/2026): passada ao formato de campos fixos a partir da copia da volta 3; o texto livre perdeu as aspas, as listas ficaram um caminho por linha (so os que existem no projeto, ou novo:), as Decisoes so os numeros (o montar escreve as palavras), o Sim cita a D-917. Volta 5 (P-v4-2): esta nota deixou de ser comentário HTML, que a trava recusa.

Montada pela gerente em 01/12/2026. É a conferência prevista no campo Tamanho da conferência da
`ORDEM-passo1-porteiro.md` (Curta, do tamanho da mudança (D-879): um verificador novo confere o gancho, os testes
novos, refaz o commit errado de propósito e a medida de tempo), que o Samuel aprovou com o ok de 01/12 (D-917).
Plano da construção, seção 0, regra 6.

## Passo do plano
Passo 1 — Ligar o porteiro no PC

## O objetivo
Um agente que não fez o passo 1 confere, refazendo por conta própria, que o gancho antes do commit roda o porteiro e a
trava dos donos e barra de verdade, sem mudar nada fora do Dentro, e diz PRONTO PARA CONFERIR ou NÃO ESTÁ PRONTO.

## Onde mora
Ramo `passo1-porteiro-2026-12-01` (ponta `454bd8b2`), cópia `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo1`.
Partida: `0d3ff746`.

## Todas as cópias conhecidas
Não se aplica: é conferência, não conserto de raiz.

## Dentro
- `relatorios/construcao-2026-12-01/passo1/conferencia.md`

## Fora
- `core/`

## Prova que falha antes e passa depois
1. Os testes 3 e 5 de `tests/test_porteiro_liga.py` falham com o gancho da partida (`0d3ff746`) e passam com o da ponta
   (o 3 só numa cópia descartável com o gancho ligado nela); os 1, 2, 4 e 5a: dizer se já passavam e por quê.
2. Refazer à mão, numa cópia descartável com o gancho ligado: (a) um commit com erro conhecido do porteiro é barrado;
   (b) um commit com `ctypes` num arquivo de `core/` que o programa importa é barrado pela trava dos donos; (c) um
   commit só de documentos passa sem rodar a trava; (d) arquivo de código mudado fora do commit → ponha tudo no
   commit; (e) desligar o gancho na cópia → o commit errado acontece (o teste 1 acusa).
3. **O que o relatório deixou de ressalva, conferido por ele:** caminho com espaço (a cópia descartável numa pasta com
   espaço no nome); o `ganchos/trava_dos_donos.py` sumido → o commit é barrado, e a mensagem (hoje a do Python, No
   module named ...) — dizer se o Kaique/gerente entende o que aconteceu ou se precisa de frase própria; sem internet
   no teste 4.
4. Os 12 testes antigos de `tests/test_conferencias_antes_do_commit.py` passam sem mudança (`git diff 0d3ff746..454bd8b2
   -- tests/` não toca neles). Procurar de propósito desvio para um caso (CLAUDE.md §11.12): a regra repositório que
   nunca teve a trava não tem o que rodar é regra de verdade ou desvio para a prova?
5. A medida de tempo: refazer uma vez a gravação com código e uma só de documentos (dizer o que mais rodava no PC).
6. `git diff --stat 0d3ff746..454bd8b2`: só arquivos do Dentro da ordem-mãe (com o `conversa_com_o_git.py` só com a
   função `ler_configuracao`).
7. A rodada do GitHub 46674401938 é deste ramo e passou; o que mudou entre o commit testado e a ponta.
8. O passo a passo Como ligar na pasta principal do relatório está certo e completo (lido, não executado).

## O que o Samuel vê
Nada muda no programa do Kaique. Depois, o porteiro ligado no PC, com o print de um commit errado barrado.

## Cabeçalho
- **Papel do agente:** verificador
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `{COPIA}`
- **Ramo:** `passo1-porteiro-2026-12-01`
- **Commit de partida:** `{PARTIDA}`
- **Modelo:** opus
- **Esforço:** médio

## Decisões
- D-900
- D-830
- D-917
- D-879
- D-842

## O que já está escolhido e testado
- `tests/test_trava_windows.py`

## Erros possíveis deste serviço

## Guia de leitura
- `.claude/agents/verificador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- `relatorios/construcao-2026-12-01/ORDEM-passo1-porteiro.md`
- `relatorios/construcao-2026-12-01/passo1/ONDE-PAREI.md`
- `ganchos/pre-commit`
- `tests/test_porteiro_liga.py`

## Tamanho da conferência
curta

## Plano
- **Completo:** ler o guia → refazer as provas 1 a 8 → escrever `conferencia.md` → commit e push → Entrega.
- **Resumo:** um agente novo, que não fez o passo 1, refaz as provas do porteiro e diz se está pronto.
- **Crítica do plano:** não é conserto (é conferência).
- **Sim do Samuel:** D-917

## Entrega
No `relatorios/construcao-2026-12-01/passo1/conferencia.md` e na resposta à gerente: PRONTO PARA CONFERIR ou NÃO ESTÁ PRONTO em uma frase; cada
prova 1 a 8 com o que viu; o que não conseguiu conferir; achados (sem consertar), cada um dizendo se é grave, médio ou
pequeno.
