# Conferência do passo 2, volta 3 (a trava, depois de N1 a N9) — verificador novo, 01/12/2026

Ordem: `relatorios/construcao-2026-12-01/ORDEM-conferencia-passo2-volta3.md` (pasta principal). Ramo
`passo2-trava-2026-12-01`, ponta conferida `b00b60e3` (o `git pull --ff-only` disse "Already up to date"). Eu não fiz o
passo 2 nem conferi as voltas 1 e 2. Opus 5.5, esforço médio. Tudo o que rodei ficou na pasta de rascunho da sessão,
fora do repositório (repositórios de prova temporários e uma cópia do código de `fe601e18` tirada com `git archive`). Na
pasta principal só li (nenhum arquivo gravado, nenhuma linha "Fechada" escrita, nenhum `git config`, nada na Central).
Grava só este `.md`, como manda o "Dentro" da ordem (as conferências anteriores deste passo também).

## Veredito

**NÃO ESTÁ PRONTO.** Os nove achados da volta 2 estão fechados no caso que a conferência mostrou (as 45 provas novas:
33 falham no código antigo e passam no novo; os 11 disfarces de vazio agora são vazios; numa amostra de 675 seções de
40 ramos nenhuma seção certa virou vazia). Mas, tentando quebrar de novo, achei **4 furos médios**, cada um vizinho de
um achado desta volta: uma ordem com nome que não começa por "ORDEM" passa e fica invisível (duas ordens com o mesmo
arquivo passam juntas); gravar a pergunta inteira de uma aba da Central (`perguntas.0`) passa, embora troque a
explicação; palavras inventadas passam como do Samuel quando as aspas estão trocadas ou o trecho é curto; e o vazio
disfarçado ainda passa com um artigo ("Ver o acima.", "O mesmo de cima."). Mais 5 pequenos. Pela D-842, nenhum pode
ficar aberto.

## Prova de leitura

1. `ORDEM-conferencia-passo2-volta3.md` (a minha ordem) — li inteira.
2. `ORDEM-passo2-volta3.md` — li inteira. `ORDEM-conferencia-passo2.md` e `ORDEM-conferencia-passo2-volta2.md` — li inteiras.
3. `.claude/agents/verificador.md` — li inteiro (veio no começo da conversa; reli o fim no disco).
4. `CLAUDE.md` — li inteiro (veio no começo da conversa).
5. `memoria/INDICE.md` — li inteiro (122 linhas); não há ficha da trava.
6. `passo2/conferencia-volta2.md` — li inteira (198 linhas).
7. `passo2/ONDE-PAREI.md`, a seção "# Volta 3" — li inteira (linhas 6 a 183).
8. `regras_dos_agentes/ordem.py` — li o diff inteiro desde `fe601e18` e as funções que ele toca, inteiras (`Lugares`,
   `_forma`, `coberto`, `em_comum`, `fechamento`, `ordens_abertas`, `_conferir_em_comum`, `_conferir_cabecalho`,
   `_citacoes`, `_conferir_decisoes`, `_conferir_plano`, o gancho e a parte da Central, linhas 360 a 470, 540 a 830 e 990
   a 1260). `tests/test_ordem_volta3.py` — li inteiro (264 linhas). O diff de `regras_dos_agentes/formulario.py` desde
   `fe601e18` — li inteiro. O diff de `tests/test_ordem.py`, `tests/test_ordem_volta2.py` e `tests/ordens_de_prova/` — li.

## As provas, uma por uma

**1. N1 a N9 refeitos; `test_ordem_volta3.py` antes e depois (máquina).** Tirei o código de `fe601e18` com
`git archive` para a pasta de rascunho, pus por cima só a pasta `tests/` da ponta e rodei `tests/test_ordem_volta3.py`
lá: **33 falharam, 12 passaram**, exatamente os que o escritor diz (os 12 são as 8 respostas que continuam preenchidas,
os 3 enchimentos que a lista antiga já pegava e o pedaço que não mexe em texto lido). Abri o motivo das falhas: N1 "não
achou arquivo em comum" e "não recusou o caminho que sai"; N3 a frase do CLAUDE.md passou; N4 cada disfarce passou;
N5/N6 a B passou; N8/N9 as funções e a recusa não existiam. Na ponta, **os 45 passam**. Por conta própria:
- **N1 (máquina):** `..`, `./`, `//`, barra invertida e maiúscula viram o mesmo caminho; "pasta com espaço e acento" com
  maiúsculas diferentes é recusada como em comum; caminho absoluto e caminho que sai do projeto são recusados.
- **N2 (máquina):** refiz o ataque exato da volta 2 (ordem dentro da cópia de trabalho, com o Livro da cópia anotado):
  agora é recusada na conferência e no gancho (saída 2), pelo caminho absoluto e pelo relativo, rodando na cópia. (O
  teste do escritor para esse caso não anota o Livro da cópia; no código antigo ele já era recusado pelo "sim", só com
  outra mensagem: pequeno, P5.) Ordem em `docs/ordens/` é recusada.
- **N3 (máquina):** a frase do CLAUDE.md ao lado da D-605 é recusada; a "fonte" e o remendo pelo nome saíram do código.
- **N4 (máquina):** os 11 disfarces da volta 2 viram vazios (prova 4).
- **N5 (máquina):** "Fechada" num bloco de três crases fechado ou de três tis não fecha; duas linhas são recusadas.
- **N6 (máquina):** a "Fechada" com a própria partida não fecha (no ramo único e em ordem de outro ramo); as 7 ordens
  antigas da tabela da volta 2 continuam fechando com a regra nova (rodei `fechamento` em cada uma, na memória, com o
  commit da tabela: as 7 dão fechada).
- **N7 (olho):** prova 8.
- **N8 (olho no código):** `_itens`/`_pedacos` saem de `_blocos`; a partida só é lida por `ler_partida` (Cabeçalho,
  entrega, fechamento); `CAMPOS_DO_TEXTO_DA_ABA` saiu e `LIDO_PELO_SAMUEL` é a lista única.
- **N9 (máquina):** `update` das perguntas, de quadros com explicação e `str_replace` de `perguntas.0.explicacao` são
  recusados; o que não mexe em texto lido passa. Mas o vizinho passa (M2, abaixo).

**2. Tentar quebrar de novo (máquina, repositórios de prova de verdade).** mais de 40 casos inventados por mim (24 deles são frases de vazio); os que importam:

| caso | o que a trava fez | certo? |
|---|---|---|
| Dentro com espaço e acento, maiúsculas diferentes | recusada (em comum) | sim |
| `regras_dos_agentes/exemplo.py.` e `regras_dos_agentes./exemplo.py` (no Windows, o mesmo arquivo) | **passa**; sem "(novo)" também passa (o Windows acha o arquivo) | não (pequeno) |
| `regras_dos_agentes /exemplo.py` (espaço no fim do nome da pasta) | **passa** | não (pequeno) |
| junção `atalho` → `regras_dos_agentes`, Dentro `atalho/exemplo.py` | **passa** | não (pequeno: o repositório não tem junções guardadas) |
| Dentro `./` (o projeto inteiro) | vira `.`, **não cobre nada** (nem em comum, nem na entrega) | não (pequeno) |
| `C:regras_dos_agentes/exemplo.py` (sem barra) | aceito como relativo | não (pequeno) |
| acento composto (NFD) contra pronto (NFC) | passa | sim (no NTFS são arquivos diferentes) |
| ordem na cópia de trabalho, Livro da cópia anotado | recusada (conferência e gancho, 2) | sim |
| ordem `ordem-a.md` em minúsculas | vista; a B é recusada | sim |
| ordem `nova-ORDEM-a.md` em `relatorios/` | A passa sozinha; **B com o mesmo arquivo passa** | não (médio, M1) |
| ordem `relatorios/.../ORDEM-trabalho-a/pedido.md` | o gancho lê; A passa; **B com o mesmo arquivo passa** | não (médio, M1) |
| aspas curvas no lugar das retas, palavras certas do Livro | passa | sim |
| aspas simples curvas trocadas dentro (‘Dentro’) | passa | sim |
| palavras inventadas, abre com aspa reta e fecha com curva | **passa** | não (médio, M3) |
| palavras inventadas entre ‘ ’ ou « » | **passa** | não (médio, M3) |
| palavras inventadas com menos de 12 letras ("pode apagar") | **passa** | não (médio, M3) |
| palavras inventadas em pedaços curtos: "apague [...] tudo já [...] sem dó" | **passa** | não (médio, M3) |
| palavras inventadas longas (controle) | recusada | sim |
| vazio: "O mesmo de cima.", "Ver o acima.", "Idem ao anterior.", "A ser preenchido.", "a preencher depois", "TODO: depois", "Mesma coisa.", "Igual à ordem anterior.", "Não se aplica: idem ao de cima", "Ver ONDE-PAREI." | **preenchidos** | não (médio, M4) |
| vazio: "?", "[preencher]", "{preencher}", "(preencher depois)", "...a fazer...", "Pendente." | vazios | sim |
| um campo só com "1", "0.", "- 1." ou "x" | preenchido | pequeno (P4) |
| "Fechada" num bloco de código sem fim (``` sem fechar) | **fecha** | não (pequeno, P2) |
| "Fechada" recuada 4 espaços depois de linha em branco (bloco de código do Markdown) | **fecha** | não (pequeno, P2) |
| "Fechada" dentro de `<!-- ... -->` | **fecha** | não (pequeno, P2) |
| "Fechada" como item de lista (controle) | fecha | sim |
| "Fechada" com o commit da própria partida, ordem de outro ramo | aberta (o ramo andou depois) | sim |
| ramo sem nenhum commit, "Fechada" com um commit qualquer depois da partida | fecha | declarado (E14) |
| `update` com `{"perguntas.0": {..., "explicacao": [...]}}` | **passa (0)** | não (médio, M2) |
| `update` com `{"quadros.2": {...}}`; `str_replace` com `field="perguntas.0"`; `batch` com `update` de `perguntas.0` | **passam (0)** | não (médio, M2) |
| `update` com `{"pergunta.explicacao": ...}` | recusado | sim |
| `update` com `{"perguntas[0].explicacao": ...}` | passa | não sei se a Central aceita esse jeito (ressalva) |
| `update` com `file_path` que não existe e sem a palavra "resumo" | passa (0) | pequeno (P3) |

**3. Uma regra, um lugar (olho no código, CLAUDE.md §11.12).** O que está num lugar só: a limpeza do caminho
(`caminho_do_dentro`, usada pelo Dentro e por `_forma`); a pasta principal (`pasta_principal`, usada pela conferência e
pelo gancho); as palavras do Samuel (`_palavras_no_livro`); o vazio (`formulario.vazio`, também chamado pela ordem); a
partida (`ler_partida`); o que o Samuel lê na aba (`LIDO_PELO_SAMUEL`). O que achei:
- **"O que é uma ordem" tem duas regras:** o gancho aceita qualquer `.md` com "ORDEM" em qualquer parte do caminho
  (`_caminho_da_ordem`), e a busca das ordens abertas só acha os arquivos cujo nome começa por "ORDEM"
  (`ordens_abertas`, `rglob("ORDEM*.md")`). A conferência não confere o nome. Daí o M1.
- **"Mexe no que o Samuel lê" olha só o caminho para baixo:** `_pedaco_mexe_no_que_o_samuel_le` recusa o campo inteiro
  ou o caminho que passa por `explicacao`, mas não o caminho que para antes dela (`perguntas.0`). Daí o M2.
- **"Sem documento legível" escrito duas vezes** em `_conferir_uma_escrita`, e decidindo pela palavra "resumo" no texto
  da gravação, não pela lista `LIDO_PELO_SAMUEL` (P3).
- Nenhum desvio para um caso achado. O que vem da volta 2 e está declarado: a ordem do ramo único não tem a ponta
  conferida.

**4. A medida do vazio (máquina).** Refiz numa amostra minha, sorteada: **40 ramos diferentes, 71 arquivos
(`ONDE-PAREI*.md` e `ORDEM*.md`, um conteúdo de cada vez), 675 seções**, a regra de `fe601e18` contra a nova:
**nenhuma seção muda**. Os 11 disfarces da conferência anterior: **11 de 11 vazios** na regra nova (0 de 11 na antiga).

**5. Os testes deste passo que mudaram (olho no diff).**
- `test_m6_...` (`test_ordem_volta2.py`): passou de "o `update` das perguntas passa" para "é recusado", com a docstring
  dizendo por quê. Segue a escolha N9 da gerente ("gravação parcial que mexe no resumo ou nas explicações de uma aba é
  recusada"). Os dois casos que devem passar (`ordem`, `perguntas.0.titulo`) foram acrescentados. Não foi feito para a
  trava passar.
- As seis ordens de prova (`tests/ordens_de_prova/conferencias/` 3 e `historicas/` 3): perderam só as aspas de frases do
  plano que não estão escritas na linha do Livro, com a nota no topo. Segue a escolha N3 ("nenhum arquivo citado pela
  linha vale como fonte"). O texto ficou.
- O ajudante `Prova` (`test_ordem.py`): guarda a ordem no ramo único ao gravá-la, antes de criar a cópia, e fecha a
  ordem de um ramo já juntado com um commit da gerente feito depois dela. Segue a escolha N6 (a partida "sem número" é o
  commit em que a ordem entrou no ramo único) e imita o que a gerente faz de verdade (as ordens de hoje entram no ramo
  único por commit dela). Nenhum `assert` dos testes antigos mudou.

**6. O teste antigo do ramo único (máquina).** `test_trabalho_do_windows_cobra_as_falhas_e_as_perguntas_do_windows`:
o arquivo `tests/test_conferencias_formulario.py` é igual no ramo único e na ponta (`git diff obra-2026-10-26 b00b60e3`
vazio), e o teste passa (dentro dos 42 do arquivo, prova 7).

**7. Testes no PC, um arquivo por vez (máquina, na ponta `b00b60e3`).** `tests/test_ordem.py` **106 passaram** (1 min
45 s); `tests/test_ordem_volta2.py` **37**; `tests/test_ordem_volta3.py` **45**; `tests/test_ordem_resumo.py` **18**;
`tests/test_conferencias_formulario.py` **42**; `tests/test_conferencias_pacote.py` **26**. Nenhuma falha.

**8. A lista das 22 ordens abertas (olho, e conferido rodando a trava só lendo a pasta principal).** Hoje a trava acha
**23 abertas**: as 22 da lista do escritor mais a minha ordem (`ORDEM-conferencia-passo2-volta3.md`, escrita depois da
medida dele). As 8 que a trava não lê o Dentro batem: as 5 da tabela dele (`ORDEM-passo1-porteiro.md`,
`ORDEM-passo2-trava.md`, `ORDEM-passo2-volta2.md`, `ORDEM-passo3-erros.md`, `ORDEM-passo3-volta3.md`) e 3 das 7 da tabela
da volta 2 (`ORDEM-quadro-central.md`, `ORDEM-juncao.md`, `ORDEM.md` da junção). As 3 `ordem-de-servico*.md` antigas não
contam (não têm o ramo no formato novo). **A lista está completa.** Observação: os passos 1 e 3 já foram juntados ao ramo
único hoje (`6d6ca287`, `be57553c`), então as 10 ordens deles já podem receber a linha "Fechada" (a lista diz "quando o
trabalho for juntado"); a gerente precisa acrescentar a minha a essa lista.

**9. A rodada 46749451938 (máquina).** Deste ramo (o registro diz "codigo trocado pelo de passo2-trava-2026-12-01
(491068ad...)"; `TESTADO_SHA` `491068ad`). **Verde**: as 5 partes da suíte, botões e prints da janela real, juiz do
porteiro e resumo. Velocidade não rodou (nada em `core/` mudou). De `491068ad` até a ponta `b00b60e3` só mudou
`passo2/ONDE-PAREI.md` (108 linhas acrescentadas, commits `[skip ci]`).

## O que eu não consegui conferir

- O Claude Code de verdade barrando um agente ou uma gravação da Central (não tenho a ferramenta de abrir agente nem a
  da Central). O gancho pelo Git Bash não rodei de novo: está nos testes de `test_ordem.py`, que passaram no PC e no
  GitHub.
- Se a Central aceita um caminho de campo com colchetes (`perguntas[0].explicacao`) num `update`: não tenho a
  documentação da ferramenta. Se aceita, é mais um vizinho do M2.
- A medida do vazio nas cópias de trabalho sem commit (só nos ramos guardados, como o escritor).
- Se a gerente vai mesmo escrever a linha "Fechada" e o caminho da ordem no Livro (E14).

## Achados (sem consertar)

**Graves:** nenhum.

**Médios**
- **M1 — ordem com nome que não começa por "ORDEM" fica invisível (vizinho do N2).** O gancho aceita
  `relatorios/.../nova-ORDEM-a.md` e `relatorios/.../ORDEM-trabalho-a/pedido.md` (basta "ORDEM" em qualquer parte do
  caminho), e a conferência passa; mas a busca das ordens abertas só vê nomes que começam por "ORDEM". Uma segunda ordem
  com o mesmo arquivo passa (D-891). Causa: duas regras para "o que é uma ordem" (§11.12).
- **M2 — gravar a pergunta ou o quadro inteiro passa (vizinho do N9).** `update` com `perguntas.0` (ou `quadros.2`, ou
  `str_replace` com `field="perguntas.0"`, também dentro de um `batch`) troca a explicação que o Samuel lê, e a trava
  deixa passar. A escolha da gerente era recusar todo pedaço que mexe numa explicação. Causa: a regra olha só se o
  caminho passa por `explicacao`, não se para num pedaço que a contém.
- **M3 — palavras inventadas passam como do Samuel quando a trava não as reconhece como citação (vizinho do N3).** Aspa
  reta abrindo e curva fechando, aspas simples curvas ou angulares, trecho com menos de 12 letras ("pode apagar"), ou
  pedaços todos com menos de 8 letras entre "[...]": nada disso é conferido contra a linha do Livro. A ordem desta
  conferência pedia o caso das aspas trocadas.
- **M4 — o vazio disfarçado ainda passa com um artigo ou uma preposição (vizinho do N4).** A regra conta qualquer palavra
  que sobra, inclusive "o", "a", "de", "ao": "Ver o acima.", "O mesmo de cima.", "Idem ao anterior.", "A ser
  preenchido.", "a preencher depois", "TODO: depois", "Não se aplica: idem ao de cima" contam como preenchidos. A escolha
  da gerente falava em "frase própria"; uma palavra de ligação não é frase. (Subir o mínimo para 2 esvazia "Nenhuma.",
  como o escritor mediu; o caminho seria não contar palavras de ligação nem "mesmo/igual/anterior/cima/depois", medindo
  de novo. Quem decide é a gerente.)

**Pequenos**
- **P1 — caminho que o Windows trata como o mesmo arquivo e a trava não iguala (vizinho do N1):** ponto ou espaço no fim
  de um nome (`exemplo.py.`, `regras_dos_agentes./`, `regras_dos_agentes /`), junção, e `C:x` sem barra. E o Dentro `./`
  vira `.` e não cobre nada (nem no "em comum", nem na entrega).
- **P2 — a linha "Fechada" ainda fecha em três lugares que não são linha de verdade (vizinho do N5):** bloco de código
  sem fim, linha recuada 4 espaços depois de linha em branco (bloco de código do Markdown) e comentário HTML.
- **P3 — "sem documento legível" escrito duas vezes na conferência da Central, e decidindo pela palavra "resumo":** um
  `update` com `file_path` ilegível que não diz "resumo" passa, mesmo sendo de uma explicação (§11.12: a lista única é
  `LIDO_PELO_SAMUEL`). Risco baixo: a Central também não leria o arquivo.
- **P4 — um campo só com "1", "- 1." ou "x" conta como preenchido.** O número vale por causa da resposta "0." das
  perguntas do Windows (declarado pelo escritor); "x" sozinho não é tirado como marca ("xx" é).
- **P5 — o teste `test_n2_ordem_dentro_da_copia_de_trabalho_e_recusada_tambem_pelo_gancho` não refaz o ataque da volta 2**
  (o Livro da cópia não é anotado): no código antigo a ordem já era recusada, só por outro motivo ("sim"), e o teste falha
  lá só pela mensagem. Refiz o ataque com o Livro anotado: no código novo é recusado.

Nenhum dos achados é do programa do Kaique: nada do que ele vê nem do PDF muda neste passo.
