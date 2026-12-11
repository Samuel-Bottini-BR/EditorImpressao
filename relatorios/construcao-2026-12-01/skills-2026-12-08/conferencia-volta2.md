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

## Item 2 do plano — Pergunta 1: faz o que foi pedido? (cada decisão da ordem)

"Livro" = a coluna "o que quer dizer" da linha da decisão, o texto que o Samuel aprovou com "ok". Linhas das skills
contadas no arquivo da ponta `1756fd6f`.

| decisão | situação | prova (arquivo:linha) |
|---|---|---|
| D-963 (formato da criadora; nenhuma regra nova; skills pequenas) | cumprida | `quick_validate.py`: "Skill is valid!" nas nove (máquina, rodado hoje); a maior `SKILL.md` tem 155 linhas; são nove, e a D-1014 autoriza a nona; nenhuma regra sem decisão achada (ver Observação 5) |
| D-989 (commit de partida é o número) | cumprida | `ordem-de-servico:76` "o número do commit (7 letras ou mais) de onde o ramo sai" = Livro |
| D-992 (toda ordem só abre com o "pode") | cumprida | `ordem-de-servico:19-21`; `investigar-e-planejar:14-15` "Ela espera o 'pode' do Samuel, como toda ordem"; a frase antiga "não espera o 'sim'" não existe mais (busca nas nove) |
| D-995 (relatório em três arquivos no Pode mexer) | cumprida | `ordem-de-servico:53-55` = Livro; `:151` ("o PDF não foi gerado"); `conferir-testes-visuais:81-83` aponta |
| D-996 (plano numerado; commit "Item N do plano") | cumprida | `ordem-de-servico:78-82` e `:147-149` = Livro; o mesmo formato que a peça 32 procura (`^Item (\d+) do plano:`) |
| D-997 (conferir o PDF; "Páginas de teste") | cumprida, com o achado 4 | `conferir-testes-visuais:116-131` (os dois casos e os cinco passos = Livro); `ordem-de-servico:67-69` |
| D-998 (skills no arquivo do papel) | cumprida no que se confere lendo; falta a prova rodando | os quatro arquivos têm `skills:` (linhas 7-9/10); a peça 2 da trava passa nos quatro (máquina); a prova "abrindo o agente pela ferramenta" que o Livro diz que falta não foi feita; ver achado 1 |
| D-999 (onde o conferente grava) | cumprida | `ordem-de-servico:99-101` = Livro; `conferir-a-entrega:27-28` aponta |
| D-1000 (sem conferente de plano; o texto do conferente) | cumprida | `conferir-a-entrega:16-25` = texto aprovado, inteiro; `:8-12` (Opus 5.5, esforço alto); a pasta `criticar-plano` não existe; `investigar-e-planejar:84-91` (a sequência nova) |
| D-1001 (as voltas) | cumprida | `ordem-de-servico:92-95` = Livro |
| D-1002 (onde roda; peça de mentira) | cumprida | regra 1: `tela-do-programa:14-21`, a lista item a item igual à do Livro; regra 2: `sem-gambiarra:96-105`, os cinco pontos = Livro; o campo da entrega: `ordem-de-servico:133` = `formulario.CAMPOS` F24 |
| D-1003 (abrir cada imagem, "Abri N de N") | cumprida | `conferir-testes-visuais:27-32` = Livro |
| D-1004 (o caminho da página e a legenda) | cumprida | `conferir-testes-visuais:104-107` = Livro; `perguntar-ao-samuel:41-43` aponta |
| D-1005 (o tipo de prova) | cumprida | `ordem-de-servico:57-62` (a linha "- **Tipo de prova:** print \| teste \| texto", igual à peça 27); `perguntar-ao-samuel:37-40` (os três tipos) |
| D-1007 (o teste que falha antes) | cumprida | `conferir-a-entrega:32-35` = Livro |
| D-1008 (a prova de cada decisão) | cumprida | `conferir-a-entrega:36-40` = Livro, com o exemplo certo e o errado |
| D-1010 (número que piorou) | cumprida | `conferir-testes-visuais:138-139` = Livro |
| D-1011 (sem medida) | cumprida | `conferir-testes-visuais:145-146` = Livro |
| D-1012 (uma pergunta por mensagem; a lista) | cumprida | `perguntar-ao-samuel:18-22`, as seis condições = Livro |
| D-1013 (as páginas que valem) | cumprida | `conferir-testes-visuais:97-98` = Livro |
| D-1014 (a skill sem-gambiarra; gambiarra segura a entrega) | cumprida | `sem-gambiarra:16-91`, os 13 tipos na ordem e com os nomes do Livro; `conferir-a-entrega:41-42` (tipo, lugar e efeito); os quatro arquivos listam `sem-gambiarra`; "rodada já conferida" e "grave/pequeno" não existem mais (busca) |
| D-1015 (o "ao redor" calculado) | cumprida | `conferir-a-entrega:43-46` = Livro; `ordem-de-servico:106-107`, a linha "Lista ao redor" igual à peça 30 |
| D-1016 (sai o "ligar e desligar") | **pela metade** | saiu de `tela-do-programa` (diff `70402b19..1756fd6f`); continua em `layout.md:63` → achado 3 |
| D-1017 (qualquer dúvida, para e devolve) | **pela metade** | `conferir-a-entrega:47-48` e `ordem-de-servico:153-155` seguem o Livro; a linha dos quatro arquivos diz "pare o que depende dela" → achado 2 |
| D-1018 (quem manda quando dois textos discordam) | cumprida (a parte que vai para skill) | `ordem-de-servico:14-15` |
| D-1020 (a gerente confere a ordem à mão até a trava ligada) | cumprida | `ordem-de-servico:22-23` = Livro |
| D-1024 (sem teste separado das skills) | cumprida | nenhuma skill manda fazer o teste "com e sem"; as pastas `evals/` são só o formato da criadora |
| D-1025 (dados do computador; a comparação dos PDFs à parte) | **pela metade** | (4) `investigar-e-planejar:51-52` aponta para o CLAUDE.md §3; (1) `conferir-testes-visuais:130-131` não foi acertada → achado 4 |
| D-1027 (a parte da gerente) | cumprida, com o texto do achado 2 | `skills:` e a linha da D-1017 nos quatro arquivos (diff `40f3372c..1756fd6f`); o plano da construção, §3, com os mesmos nomes de campo da trava e da skill |

## Item 3 do plano — regra em dois lugares e regra que nenhuma decisão pediu

- **Regra repetida que já diverge:** a da D-1017 está em seis lugares — os quatro arquivos de agente (de propósito: "uma
  linha no arquivo do agente"), `investigar-e-planejar:94` e `ordem-de-servico:153` — e o texto dos arquivos não é o
  das skills (achado 2). Cada arquivo de agente ainda tem também a versão antiga, "Na dúvida, pare e pergunte (seção
  'Perguntas para o Samuel' do ONDE-PAREI...)" (`implementador.md:136`, `layout.md:137`, `pesquisador.md:111`,
  `verificador.md:163`), que só sai com as cópias (D-1021).
- **Repetidas sem divergência** (não seguram a entrega; Observação 6): "Opus 5.5, esforço alto" em
  `conferir-a-entrega:12` e `ordem-de-servico:108`; "não há crítica do plano" em `conferir-a-entrega:8`,
  `investigar-e-planejar:84` e `ordem-de-servico:84`; o "segundo 'não entendi', pergunte no chat" em
  `central:57-58` e `perguntar-ao-samuel:86` (da volta 1, a central diz "o mesmo da skill").
- **As demais regras de 09/12 estão num lugar só:** busca por frase-chave de cada uma ("Abri N de N", "por mensagem",
  "Item N do plano", "Lista ao redor", "150 DPI", "lombada", "peça de mentira", "D-1007", "D-1004"); onde aparece em
  outra skill, é apontador ("skill `x`").
- **Regra que nenhuma decisão pediu:** nenhuma que mude o que o Samuel decidiu. Os "Evitar" dos 13 tipos da
  `sem-gambiarra` foram pedidos pela ordem da volta 2 ("e como evitar"); dois deles vão um pouco além da fonte
  (Observação 5).

## Item 4 do plano — os campos da ordem e da entrega, e o `skills:` dos papéis

- **Nomes dos campos da ordem (máquina):** os 18 títulos da skill `ordem-de-servico` (`:34-51`) são exatamente os 16
  de `ordem_lida.CAMPOS` mais os 2 de `OPCIONAIS` ("Continua a ordem", "Páginas de teste"); nada sobra de um lado nem
  do outro.
- **As sete linhas do Cabeçalho (máquina):** iguais a `ordem_lida.LINHAS_DO_CABECALHO`.
- **Os campos da entrega (máquina):** os 22 títulos da tabela (`:118-141`) e os 5 citados depois (`:143-145`) são
  exatamente os 27 de `formulario.CAMPOS`, inclusive o novo "Testes com peça de mentira" (F24).
- **O `skills:` de cada papel (máquina, peça 2 da trava rodada contra a cópia):** implementador, layout e pesquisador
  ("trabalho": exige `sem-gambiarra`) e verificador ("conferente": exige `sem-gambiarra` e `conferir-a-entrega`) —
  "OK" nos quatro; toda skill listada existe em `.claude/skills/<nome>/SKILL.md` e nenhuma tem
  `disable-model-invocation`.
- **O formato de duas linhas da ordem** não está na skill (Observação 2): testado contra a trava, a linha do Pode
  mexer com explicação entre parênteses e a linha de "Páginas de teste" sem os dois-pontos são recusadas.
