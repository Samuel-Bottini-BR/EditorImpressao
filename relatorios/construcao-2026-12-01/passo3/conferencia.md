# Conferência do passo 3: a tabela de erros com etiquetas

Verificador (Opus 5.5, esforço médio), 01/12/2026. Eu não fiz o passo 3. Cópia `.claude/worktrees/passo3`, ramo
`passo3-erros-2026-12-01`, ponta conferida `4ad772a5`. Ordem: `relatorios/construcao-2026-12-01/ORDEM-conferencia-passo3.md`.

## Prova de leitura

1. `ORDEM-conferencia-passo3.md` (pasta principal): li inteiro.
2. `.claude/agents/verificador.md`: li inteiro (veio também como as minhas regras).
3. `CLAUDE.md`: li inteiro.
4. `memoria/INDICE.md`: li inteiro.
5. `ORDEM-passo3-erros.md` (a ordem-mãe): li inteiro.
6. `passo3/ONDE-PAREI.md` do implementador: li inteiro (324 linhas, da prova de leitura à entrega).
7. `relatorios/triagem-das-regras-2026-11-27/tabela-erros.md`: li inteiro.
8. `regras_dos_agentes/erros.py`, `erros.json`, `tests/test_erros.py`: li os três inteiros.
   A mais: o trecho de `tabela_arquivos.etiquetas_do_trabalho` (linhas 175 a 215), o `ETIQUETAS` de `catalogo.py`, e
   do `memoria/catalogo-de-erros.md` os títulos, as linhas 320 a 345 e 405 a 472.

## Veredito

**NÃO ESTÁ PRONTO.** As provas 1, 2, 3, 4, 7 e 8 passam, refeitas por mim. Achei um defeito: quando o serviço lista no
"Dentro" a pasta do relatório (como as ordens costumam fazer), os erros de pergunta e relatório ao Samuel somem da
lista. Por isso um serviço de pergunta recebe só os 8 erros que valem para tudo. O conserto parece pequeno, mas pela
D-842 achado aberto não fica: ou se conserta, ou o Samuel diz "deixo para depois".

## As provas, uma por uma (todas por máquina; a 5 e a 9 também por leitura minha)

**1. As três listas de exemplo — passa (máquina).** Chamei eu mesmo `erros.erros_possiveis` (módulo carregado da cópia
`passo3`):
- (a) `ui/tela_conferir.py`, `core/girar.py`, conserto de ferramenta: etiquetas TELA, IMG, GIT → 22 erros, E01, E02,
  E03, E04, E05, E06, E07, E09, E12, E17, E18, E19, E20, E21, E22, E23, E26, E28, E29, E30, C0-ag-1, C0-ger-1. Tem os
  seis pedidos (E04, E05, E06, E07, E17, E18).
- (b) `core/windows.py`, `atualizacao.py`, windows: WIN, GIT → 19 erros, E01, E02, E05, E08, E09, E10, E11, E12, E13,
  E14, E15, E20, E21, E22, E23, E29, E30, C0-ag-1, C0-ger-1. Tem os cinco pedidos (E10, E11, E12, E13, E21).
- (c) `docs/plano/CONSTRUCAO-2026-11-30.md`, documentos: GER, PERG, GIT → 12 erros, E20, E21, E22, E23, E24, E27, E28,
  E29, E30, E31, C0-ag-1, C0-ger-1. Tem E24, E28, E29; não tem E18 nem nenhum erro só de tela.
- Os cinco arquivos existem na cópia; nenhum aviso de "arquivo fora da tabela".
- Teste de reversão: tirei `2ae0fcbc` com `git archive` para uma pasta temporária e rodei `tests/test_erros.py` lá. A
  coleta para com `ImportError: cannot import name 'erros'`, importando da pasta temporária (conferi o caminho). Na
  ponta: **53 passaram** (34 s). O `tests/test_erros.py` não mudou entre `2ae0fcbc` e a ponta (`git diff --stat` vazio):
  as listas foram mesmo escritas antes do código.

**2. Erro sem etiqueta é recusado, e o arquivo fica igual — passa (máquina).** Numa cópia do `erros.json` na pasta
temporária, chamei `acrescentar` com três erros ruins: `arquivos` vazio, sem a chave `arquivos`, e `servicos` vazio.
Os três foram recusados, com o código e o motivo ("sem etiqueta em 'arquivos' (erro sem etiqueta não entra)"). Depois
de cada recusa, o arquivo ficou **igual byte a byte** e não sobrou o arquivo `.gravando`. Um erro bom, pela linha de
comando, foi aceito (saída 0, o arquivo mudou). O `erros.json` de verdade não mudou (mesmo SHA-256 antes e depois).

**3. Todos os erros com etiqueta, e os códigos batem — passa (máquina).** 33 erros: E01 a E31, em ordem, mais
C0-ag-1 e C0-ger-1. Nenhum sem etiqueta de arquivo ou de serviço; os 33 estão "proposta" (nenhum "confirmada"). Os 31
códigos da `tabela-erros.md` da triagem são os mesmos 31 dos dados. O catálogo aponta para 12 códigos (as famílias F1 a
F10 → E14, E15, E11, E13, E10, E27, E29, E16, E20, E31, e os dois erros novos), e todos existem nos dados. Conferi pelo
título de cada família no catálogo que o tipo apontado tem a mesma causa (ex.: F1 "a conferência acredita num dado" →
E14; F9 "comando que muda o que é do Samuel" → E20).

**4. A conferência de todos os erros passa; fora do vocabulário é recusado — passa (máquina).** `conferir` em todos os
erros, sem filtro: nenhum motivo. Etiqueta `TELAS` e `tela` (minúscula): recusadas, com a lista das que existem. Tipo
`todos`: recusado. Tipo `todos`, `""` e `conserto` em `normalizar_tipo`: recusados; `Windows ` e `Função Nova` viram
`windows` e `funcao nova`.
E05: `erros.VOCABULARIO is catalogo.ETIQUETAS` é verdade (o mesmo objeto, importado). A lista dos 8 tipos só existe em
`erros.py` (busquei no repositório: fora dela, só os dados que a usam e um teste que fixa os 8 nomes).

**5. Cinco etiquetas contra a coluna "3 exemplos" da triagem (leitura minha).**
- **E05 (lista em dois lugares):** exemplos são a página girada desenhada em cinco lugares, os campos do filtro em seis,
  e o "motor de contagem" (tela e processamento). Etiquetas TELA, IMG, WIN, TESTE. **Cobre.**
- **E12 (teste que confere texto ou peça de mentira):** exemplos no atualizador (Windows), nos testes da etapa 5
  (Windows) e o clique simulado (tela). Etiquetas TESTE, WIN, TELA. **Cobre.**
- **E14 (a conferência acredita no conferido):** o "sim" forjável e o juiz escolhido pelo ramo (conferências dos
  agentes) e o arquivo da vez anterior no atualizador. Etiquetas TESTE, WIN; regras dos agentes e windows. **Cobre.**
- **E18 (tela, miniatura, prévia e PDF diferentes):** os três exemplos são tela e desenho da página. Etiquetas TELA,
  IMG; conserto e função nova. **Cobre.**
- **E10 (dá como feito o que não conferiu):** os três exemplos são do Windows e do git, e as etiquetas cobrem os três.
  **Mas** a coluna "por quê" da mesma linha cita a lição A1 (os 57 commits marcados "feito" sem conferir, nos filtros),
  e o tipo "conserto de ferramenta" e "função nova" não recebem o E10. Um conserto de filtro não é avisado deste erro.
  É escolha de etiqueta, não defeito do programa: vai como ressalva para o Samuel ver na proposta.
- Também olhei o **E24** (relatório que ele não entendeu): os três exemplos são respostas da Central e relatórios
  (PERG). As etiquetas cobrem, mas o "cantinho-outros-casos" ("esse teste é totalmente inconclusivo") era o relatório de
  um conserto, e o E24 não vale para "conserto de ferramenta". Mesma ressalva do E10.

**6. Um serviço inventado por mim — passa em parte (máquina).**
- `core/filtros.py`, conserto de ferramenta: 19 erros (de 33). Faz sentido: tem E03, E04, E05, E07, E17, E18, E19
  (velocidade) e E26; não tem E06 (conta na tela) nem E28 (palavra na tela), que são de tela; não tem os do Windows.
- `core/cadernos.py` + `tests/test_cadernos.py`, função nova: 21. `regras_dos_agentes/porteiro.py`, regras dos
  agentes: 19 (E14, E15, E16, E31; sem os de tela). `ui/tela_conferir.py` com o tipo "documentos": 9 (o tipo pesa,
  certo). Caminho escrito como `CORE\WINDOWS.PY`, `Atualizacao.py`: a mesma lista de 19 da (b).
- **O defeito:** serviço "pergunta ao samuel" com o "Dentro" = `relatorios/construcao-2026-12-01/passo3/` (a pasta):
  **8 erros, só os que valem para tudo**. Somem E24, E25, E26, E27, E28, que são justamente os de pergunta. O mesmo
  serviço com um arquivo dentro da pasta (`.../proposta-das-etiquetas.md`) dá 13, com eles. "Investigação" com
  `relatorios/investiga-x/` também perde E24, E25, E26, E27, E28 (dá 9).
  **Causa:** `erros_possiveis` usa `tabela_arquivos.etiquetas_do_trabalho`, que de propósito pula a pasta
  `relatorios/<trabalho>/` ("todo trabalho tem uma", certo para o pacote de regras). Para a tabela de erros, essa
  pasta é muitas vezes o serviço inteiro. Resultado: lista pequena demais, o lado perigoso (a própria tabela dos
  arquivos diz "pacote grande, nunca pequeno demais"). O conserto é do implementador e da gerente, num lugar só
  (§11.12); eu não mexi.

**7. Só o "Dentro" mudou — passa (máquina).** `git diff --stat 01cef8ba..4ad772a5`: 7 arquivos, todos do "Dentro" da
ordem-mãe (`erros.py`, `erros.json`, `tests/test_erros.py`, `memoria/catalogo-de-erros.md` e três em `passo3/`), 1661
linhas acrescentadas, nenhuma tirada. No catálogo: 22 linhas, só acrescentadas (12 linhas "Etiquetas" e 10 em branco).
`tabela_arquivos.py` não mudou. `memoria/conferir_memoria.py` diz "Tudo certo."; `tests/test_conferir_memoria.py`:
11 passaram.

**8. A rodada do GitHub — passa (máquina).** Rodada 46665835469: título "Testes no Windows (passo3-erros-2026-12-01)",
terminada, **sucesso**. As 7 partes (suíte 1 a 5, botões e prints, porteiro) dizem, todas, "código trocado pelo de
passo3-erros-2026-12-01 (132e8fcf...)". Ali, `test_erros.py`: 53 passaram. Entre `132e8fcf` e a ponta `4ad772a5`
mudaram só três arquivos de relatório (`ONDE-PAREI.md`, `proposta-das-etiquetas.md` e `.html`). A ponta está no
GitHub (`origin/passo3-erros-2026-12-01` = `4ad772a5`).

**9. A proposta para o Samuel no formato do §11.13 — quase (leitura minha).**
- O texto da proposta é exatamente o que o programa gera hoje (`python -m regras_dos_agentes.erros proposta`, comparado
  linha a linha: igual). As contagens (33, 33 proposta) saem dos dados.
- Bom: começa por "Do que se trata", diz a situação, tem "O que você escolhe" com três opções e a sugestão; um exemplo
  real por linha (conferi 8 contra a triagem: E01, E03, E09, E14, E16, E19, E31, C0-ger-1, todos batem); nenhum
  código no texto, só a correspondência no fim, para consulta (a regra 2 permite).
- O que a gerente precisa acertar antes de levar à Central:
  1. Não tem imagem (regra 3). O implementador já avisou; é uma tabela de texto, mas a regra pede print ou o motivo de
     não ter.
  2. Diz no presente que "a conferência da entrega olha só esses", e isso só vale depois do passo 2 (a ligação no
     formulário ainda não existe). Escrever "vai olhar".
  3. Não diz que ele pode trocar uma etiqueta depois (regra 8), nem de onde veio o pedido (regra 9: o plano da
     construção, passo 3).
  4. Não avisa o efeito de uma etiqueta estreita: erro que não tem o serviço não é perguntado ao agente. Os dois casos
     que eu acharia que ele quer ver: o E10 e o E24 fora do "consertar uma ferramenta" (prova 5).
  5. É longa (33 linhas de cinco colunas). Num lote, é o esperado; vale conferir no celular.

## O que não consegui conferir

- O formulário da entrega e a trava da ordem perguntarem só por esses erros: depende do passo 2, como a ordem-mãe
  manda. Conferi só a função que lista.
- A proposta em `.html` e `.pdf`: não abri. Conferi só o `.md` (o `.pdf` está fora do git).
- Os exemplos da proposta contra as fontes originais (Livro, Central): conferi contra a tabela da triagem, não reabri
  cada fonte.
- Os erros "sem família" do catálogo (P0-v1-11, P0-v1-13, P0-Q3, P0-port-1, P1-v1-15, P1-leit-1) não ganharam
  etiqueta. A ordem-mãe só pedia os 31 tipos e os dois erros novos, então não é falha do passo; fica anotado.
- Esta conferência foi gravada só em `.md`: a ordem limita o "Dentro" a este arquivo. Se a gerente quiser os três
  formatos, é só rodar `relatorio.gravar`.

## Bugs vistos (sem consertar)

1. **01/12/2026 — pasta de relatório no "Dentro" apaga os erros de pergunta.** `erros_possiveis(["relatorios/x/"],
   "pergunta ao samuel")` devolve só os 8 erros que valem para tudo; faltam E24, E25, E26, E27, E28. Causa na prova 6.
   Sem print (não é tela); a prova é a chamada acima.
2. **01/12/2026 (pequeno) — a lista das etiquetas em palavras é uma segunda lista com as mesmas chaves.**
   `ONDE_EM_PALAVRAS` em `erros.py` repete as nove chaves de `catalogo.ETIQUETAS`, e nenhum teste confere que as duas
   têm as mesmas chaves. Simulei em memória (sem mudar arquivo) uma etiqueta nova no vocabulário usada num erro: a
   conferência aceita e a proposta para o Samuel quebra (`KeyError`). Um teste que cobre as duas listas iguais resolve.
3. **Observação, não defeito:** `NOVO:core/x.py` (o "novo:" em maiúscula) não é lido como arquivo novo. Cai no lado
   seguro (recebe tudo, com aviso), mas o aviso mostra o caminho com o "NOVO:" na frente.
