# ORDEM DE SERVIÇO — Conferência das skills (volta 2)

Montada pela gerente em 11/12/2026. "Pode" do Samuel: D-1028 ("bota 1 e 2"). A trava ainda não está ligada: esta ordem
foi conferida à mão pela gerente contra o modelo (D-1020).
Continua a ordem `ORDEM-volta2.md` (as skills, ramo `skills-2026-12-08`, ponta `1756fd6f`, com os arquivos dos agentes
acertados pela gerente).

## Passo do plano
Passo 4 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`), as skills, com os Adendos 5, 6 e 7.

## O objetivo
Conferir, só lendo, se as nove skills e os quatro arquivos de agente do ramo `skills-2026-12-08` fazem o que foi pedido:
cada decisão do Samuel de 09 e 11/12 que vai para uma skill está nela, com o texto que ele aprovou, num lugar só, sem
regra nova e sem contradizer a trava. Não é teste de uso: as skills se testam no uso real (D-1024).

## Onde mora
`.claude/skills/*/SKILL.md` e `.claude/agents/*.md` no ramo `skills-2026-12-08`.

## Todas as cópias conhecidas
Não se aplica: é conferência, não conserto.

## Pode mexer
- relatorios/construcao-2026-12-01/skills-2026-12-08/conferencia-volta2.md
- relatorios/construcao-2026-12-01/skills-2026-12-08/conferencia-volta2.html
- relatorios/construcao-2026-12-01/skills-2026-12-08/conferencia-volta2.pdf

## Não pode mexer
Todo o resto: as skills, os arquivos dos agentes, o CLAUDE.md, o Livro, os planos, a Central, `regras_dos_agentes/`,
`tests/`, `.github/`, `core/`, `ui/`; nenhum `git config`; nenhuma junção de ramos (D-930); nenhum commit fora do seu
ramo; nada apagado que você não criou (fora do projeto, nada); nenhuma janela na tela do Samuel; nenhum outro agente.

## Prova que falha antes e passa depois
- **Tipo de prova:** texto
- Não se aplica teste (é conferência). A prova é o relatório: cada achado com o arquivo e a linha, e a frase do Livro ao
  lado.

## O que o Samuel vê
Nada muda no programa do Kaique. O resultado vai a ele em resumo.

## Cabeçalho
- **Papel do agente:** verificador
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\skills-conferencia-2026-12-11`
- **Ramo:** `skills-conferencia-2026-12-11`
- **Commit de partida:** `1756fd6f`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-963
- D-989
- D-992
- D-995
- D-996
- D-997
- D-998
- D-999
- D-1000
- D-1001
- D-1002
- D-1003
- D-1004
- D-1005
- D-1007
- D-1008
- D-1010
- D-1011
- D-1012
- D-1013
- D-1014
- D-1015
- D-1016
- D-1017
- D-1018
- D-1020
- D-1024
- D-1025
- D-1027

## O que já está escolhido e testado
As nove skills passam no `quick_validate` da criadora (conferido pela gerente em 09/12). A lista "de onde veio cada
regra" do ONDE-PAREI das skills (seção "Volta 2"). A trava (ramo `trava-pecas-2026-12-08`), que confere os nomes dos
campos da ordem e o `skills:` dos papéis.

## Erros possíveis deste serviço
(preenchido pelo montar)

## Guia de leitura
- `.claude/agents/verificador.md`, `CLAUDE.md` e `memoria/INDICE.md`, inteiros.
- A skill `conferir-a-entrega` do ramo `skills-2026-12-08` (`.claude/skills/conferir-a-entrega/SKILL.md`): use-a como
  o seu jeito de conferir. E a `sem-gambiarra`.
- No Livro (`docs/plano/DECISOES.md`, ramo único): as linhas inteiras das decisões acima.
- `relatorios/construcao-2026-12-01/skills-2026-12-08/ORDEM-volta2.md` e o ONDE-PAREI das skills (seção "Volta 2").
- Os nomes dos campos que a trava confere: `regras_dos_agentes/trava/comum/ordem_lida.py` (`CAMPOS`) e
  `regras_dos_agentes/formulario.py` (`CAMPOS`), no ramo `trava-pecas-2026-12-08`; e a tabela "papel → skills" da peça 2.

## Tamanho da conferência
Completa: as nove skills e os quatro arquivos de agente.

## Plano
- **Completo:**
  1. Ler o guia.
  2. Para cada decisão da lista com destino em skill: achar a frase na skill e dizer cumprida / pela metade / não
     cumprida, com o arquivo e a linha e a frase do Livro ao lado.
  3. Procurar regra em dois lugares (mesma regra em duas skills, ou numa skill e copiada noutra) e regra que nenhuma
     decisão pediu.
  4. Conferir que os nomes dos campos da ordem e da entrega na skill `ordem-de-servico` são exatamente os que a trava
     confere, e que o `skills:` de cada arquivo de agente lista skills que existem e cobre a tabela da peça 2.
  5. Escrever o relatório com `relatorio.gravar` nos três arquivos do Pode mexer; guardar e enviar.
- **Resumo:** um conferente novo confere se as skills seguem as decisões do Samuel, sem regra repetida nem
  contradição com a trava.
- **Sim do Samuel:** D-1028

## Entrega
O relatório nos três arquivos do Pode mexer, no seu ramo: o veredito ("PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO"), a
tabela das decisões (cumprida / pela metade / não cumprida, com a prova) e os achados, cada um com o caso concreto
(D-1000). Commit "Item N do plano: ..." a cada item e push.
