# Conferência das skills e dos arquivos dos agentes — volta 2 (11/12/2026)

*Relatório em andamento: o veredito vem no último item do plano.*

## O que foi conferido e como

- **Ordem:** `relatorios/construcao-2026-12-01/skills-2026-12-08/ORDEM-conferencia-volta2.md` ("pode": D-1028).
  Continua a ordem `ORDEM-volta2.md` (as skills, ramo `skills-2026-12-08`, ponta `1756fd6f`).
- **Conferente:** verificador novo, Opus 5.5, esforço alto; cópia
  `.claude/worktrees/skills-conferencia-2026-12-11`, ramo `skills-conferencia-2026-12-11`, partida `1756fd6f` (a
  mesma ponta do ramo das skills). Só leitura: gravei só os três arquivos deste relatório.
- **Conferido:** as nove `SKILL.md` (`.claude/skills/*/SKILL.md`) e os quatro arquivos de agente
  (`.claude/agents/*.md`) da ponta `1756fd6f`; a trava pelo ramo `trava-pecas-2026-12-08`, ponta `45a136dd` (com o
  ajuste da D-1027).
- **Tipo de prova da ordem:** texto (cada achado com o arquivo e a linha, e a frase do Livro ao lado).
- **Máquina ou olho:**
  - *máquina* — `quick_validate.py` da criadora nas nove skills; a peça 2 da trava
    (`c02_papel.problemas_das_skills`) rodada contra os quatro arquivos; os nomes dos campos da skill
    `ordem-de-servico` comparados por programa com `ordem_lida.CAMPOS`/`OPCIONAIS`, `LINHAS_DO_CABECALHO` e
    `formulario.CAMPOS`; o formato de duas linhas de ordem testado contra a trava (`ler_lista` e a peça 26); buscas de
    frase nas skills;
  - *olho* — cada linha das skills lida contra a coluna "o que quer dizer" da linha do Livro (o texto que o Samuel
    aprovou) e contra as palavras dele.
- **Velocidade:** não se aplica (nenhum arquivo do programa mudou).

## Item 1 do plano — a leitura

Lidos inteiros: `.claude/agents/verificador.md`, `CLAUDE.md`, `memoria/INDICE.md`, a ordem; as skills
`conferir-a-entrega` e `sem-gambiarra` (o jeito de conferir, pelo arquivo: fui aberto com o arquivo do verificador da
pasta principal, sem `skills:`); as linhas inteiras do Livro D-962, D-963 e D-989 a D-1028; `ORDEM-volta2.md` (na pasta
principal: não está no ramo das skills) e o ONDE-PAREI das skills, seção "Volta 2"; na trava: `comum/ordem_lida.py`
inteiro, `formulario.py` (linhas 1-200, os `CAMPOS`), as peças 2, 3, 24, 26, 27, 30, 31 e 32, `comum/programa.py`,
`falha_na_partida.py` (o começo) e o `__main__.py` (o comando `montar`); o plano da construção, seção 3; a
documentação do Claude Code sobre subagentes (campo `skills` e `tools`), lida hoje.
