# Conferência do passo 3, volta 3: os quatro achados pequenos da segunda conferência

Verificador novo (Opus 5.5, esforço médio), 01/12/2026. Não fiz nenhuma volta deste passo nem as conferências
anteriores (D-815). Cópia `.claude/worktrees/passo3`, ramo `passo3-erros-2026-12-01`, ponta conferida **`d32f50cf`**
(igual à do GitHub depois do `fetch`; partida da volta 3 `544808ee`; testes gravados antes do conserto `b7752058`).
Ordem: `relatorios/construcao-2026-12-01/ORDEM-conferencia-passo3-volta3.md`.

## Prova de leitura

1. `ORDEM-conferencia-passo3-volta3.md` (pasta principal): li inteiro.
2. `ORDEM-conferencia-passo3.md` (pasta principal): li inteiro.
3. `ORDEM-passo3-volta3.md` (pasta principal): li inteiro.
4. `.claude/agents/verificador.md`: li inteiro (o da pasta principal, que veio como as minhas regras; o da cópia
   `passo3` é diferente e não o reli).
5. `CLAUDE.md`: li inteiro (veio no pedido).
6. `memoria/INDICE.md`: li inteiro.
7. `passo3/conferencia-volta2.md`: li inteiro.
8. `passo3/ONDE-PAREI.md`: li as seções "Volta 3" e "Entrega da volta 3" inteiras (linhas 449 a 592); o resto não.
9. Os diffs `544808ee..d32f50cf` de `erros.py`, `tabela_arquivos.py` e `tests/test_erros.py`: li inteiros. A mais: o
   diff da proposta (`.md` e `.html`) e o trecho do teste do achado 2 em `9db0c710` e em `544808ee`.

## Veredito

**PRONTO PARA CONFERIR.** Os quatro achados foram consertados ou anotados como a ordem pede, e eu refiz cada prova por
conta própria. O pacote de regras saiu igual, letra por letra, nas quatro entradas de hoje que testei (só a entrada com
"NOVO:" maiúsculo mudou, como a ordem permite). Os testes novos falham no código antigo e passam na ponta. Não achei
defeito novo. Fica uma pendência já dita pelo escritor (três leituras do prefixo fora do "Dentro"), que precisa de dono.

## As provas (máquina, salvo onde digo "leitura")

Montei na pasta temporária (fora do repositório) o código de `544808ee` e o de `d32f50cf` com `git archive`, e rodei os
mesmos scripts contra os dois, com a raiz apontando para a cópia `passo3`.

**1. A frase da proposta diz a regra inteira e bate com a conta (máquina).** A frase gerada agora é "Um erro só é
cobrado do agente quando o serviço é de um tipo marcado na linha dele e mexe numa das partes marcadas (ou a linha diz
"em qualquer parte")" (antes terminava em "na linha dele."). Inventei um erro `Z77` marcado só "nas telas" e só para
serviço de documentos, e chamei eu mesmo `erros_possiveis`:
- documentos, só `docs/plano/CONSTRUCAO-2026-11-30.md`: **não listado**;
- documentos, o mesmo `.md` + `ui/tela_inicio.py`: **listado**; documentos só com `ui/tela_inicio.py`: listado;
- conserto de ferramenta com `ui/tela_inicio.py` (tipo não marcado): não listado.
A conta faz o que a frase diz, nos dois códigos (a conta não mudou; só a frase). O `.md` gravado é igual, letra por
letra, ao texto que o programa gera hoje, e o `.html` tem a frase nova.

**2. O ONDE-PAREI anota a mudança de montagem de `9db0c710` (máquina e leitura).** Está na "Entrega da volta 3",
achado 2. Comparei o teste `test_achado2_etiqueta_nova_sem_texto…` em `9db0c710` e em `544808ee`: só mudou a ordem
(montar os dados antes de trocar o vocabulário); as afirmações são as mesmas. A anotação diz a verdade.

**3. "novo:" lido num lugar só (máquina).**
- Busca no código (`git grep`, todos os `.py`): a leitura do prefixo em `regras_dos_agentes/` está em
  `tabela_arquivos.separar_novo` (a única dentro do passo), chamada por `etiquetas_do_trabalho` e por
  `erros.erros_possiveis`. Fora do "Dentro", só em minúscula: `pedido.py:61`, `pedido.py:102`, `montar_pacote.py:96`.
  **A lista do escritor está completa**; não achei outra leitura (o resto dos "novo:" do repositório é texto de tela ou
  de relatório, sem relação).
- `novo:`, `NOVO:`, `Novo:`, `nOvO:` com `core/x_novo.py`: na ponta, a tabela dá as mesmas etiquetas e o mesmo aviso
  ("é novo e só cai na linha de reserva"), e a tabela de erros dá a mesma lista (26 erros, mesma impressão digital). No
  código de `544808ee`, a tabela dava para `NOVO:` o aviso "NOVO:core/x_novo.py não está na tabela".
- **Pacote de regras, SHA-256, código antigo × ponta** (entradas minhas, não as do escritor, por isso os números são
  outros que os do ONDE-PAREI):
  - implementador, conserto + pasta do relatório: `f617f804…` = `f617f804…`, igual;
  - verificador, só a pasta: `9192a113…` = `9192a113…`, igual;
  - implementador, Windows + `novo:` + pasta nova + `docs\plano\`: `427b502a…` = `427b502a…`, igual;
  - inventado por mim, implementador com `core/filtros.py` + `novo:tests/test_x_novo.py` + `docs/plano/DECISOES.md`:
    `7e5f5024…` = `7e5f5024…`, igual;
  - `NOVO:core/x_novo.py`: `3ff09002…` → `f916407a…`, **mudou, como a ordem permite**: só a linha do aviso à gerente
    (agora diz "é novo"). Na ponta, entre o pacote de `novo:` e o de `NOVO:`, a única diferença é a linha do pedido
    (`` `NOVO:core/x_novo.py` `` em vez de `` `core/x_novo.py` (novo) ``), que vem do `pedido.py:61`, pendente.

**4. O comentário da etiqueta sem texto diz a verdade (máquina).** Pus uma etiqueta `NOVAETQ` no vocabulário sem texto:
`erros_possiveis` recusa com "etiqueta 'NOVAETQ' sem texto para o Samuel em ONDE_EM_PALAVRAS"; `conferir` devolve esse
motivo (é a função que lista os motivos; quem a chama recusa); a proposta recusa com o mesmo motivo. Li no código que
`acrescentar` passa por `carregar`, que chama `conferir` e recusa. O comportamento é igual no código antigo: o conserto
foi só escrever, como a ordem pedia.

**5. Testes que falham antes e passam depois (máquina).** O `tests/test_erros.py` de `b7752058` contra o código de
`544808ee`: **8 falham, 64 passam**. Falham pelo motivo dito: a frase (achado 1); os três de maiúscula (etiquetas e
aviso diferentes); o do espião e os três do pacote igual (`separar_novo` não existia: provam o "depois", não o "antes";
o "antes" do pacote é a medida SHA-256 acima, que refiz). O do achado 4 passa já no código antigo, como o escritor
disse. Entre `b7752058` e a ponta, nenhum teste mudou. Na cópia, um arquivo por vez: `tests/test_erros.py` **72
passaram**, `tests/test_conferencias_pacote.py` **26**, `tests/test_conferir_memoria.py` **11**;
`python -m regras_dos_agentes.erros conferir` diz "Tudo certo: 33 erros, todos com etiqueta."

**6. A rodada do GitHub 46686073097 (máquina).** Título "Testes no Windows (passo3-erros-2026-12-01)", terminada,
**sucesso**: as cinco partes da suíte, os botões e prints da janela real, o porteiro e o resumo verdes; velocidade e
antes/depois pulados (não pedidos). As sete partes dizem "codigo trocado pelo de passo3-erros-2026-12-01 (05ca8bb2…)".
Ali o `test_erros.py` teve 72 passaram. De `05ca8bb2` até a ponta `d32f50cf`, só o `ONDE-PAREI.md` (76 linhas
acrescentadas).

**7. Só o "Dentro" mudou (máquina).** `git diff --stat 544808ee..d32f50cf`: `erros.py`, `tabela_arquivos.py`,
`tests/test_erros.py`, e em `passo3/` o `ONDE-PAREI.md` e a proposta `.md` e `.html`. Todos no "Dentro" da
`ORDEM-passo3-volta3.md`; o `tabela_arquivos.py` só para o achado 3, como ela diz. `erros.json`, `pedido.py`,
`montar_pacote.py`, `formulario.py` e `catalogo.py` não mudaram. Teste antigo: `tests/test_erros.py` tem 71 linhas
acrescentadas e nenhuma tirada; nenhum outro arquivo de teste mudou.

**Sem gambiarra (§11.12, leitura).** Não achei desvio para um caso: a leitura do prefixo é uma função, chamada pelos
dois lugares deste passo; a constante `PREFIXO_NOVO` é usada por ela e por `erros.py`. A conta "arquivos → etiquetas"
continua sendo uma só.

## O que não consegui conferir

- O `.pdf` da proposta: existe na cópia, com hora logo depois do `.md` e do `.html` (o `.gitignore` não guarda PDF);
  não o abri.
- Velocidade: não se aplica (nada em `core/` nem na tela); não medi.
- A ligação no pedido, no pacote e no formulário (passo 2): fora deste passo.
- Esta conferência está só em `.md`, porque o "Dentro" é este arquivo; para os três formatos, `relatorio.gravar`.

## Achados (sem consertar)

1. **Pequeno: a pendência do achado 3 precisa de dono (D-842).** Três lugares do passo 2 ainda leem "novo:" só em
   minúscula (`pedido.py:61`, `pedido.py:102`, `montar_pacote.py:96`). Com "NOVO:", o pedido escreve o caminho com o
   prefixo em vez de "(novo)", e a lista de exceções não acha o arquivo. É o lado seguro e a ordem mandou listar, não
   mudar; mas, pela D-842, precisa ir para a ordem do passo 2 ou receber o "deixo para depois" do Samuel.
2. **Pequeno (texto): o comentário de `PREFIXO_NOVO` diz "Escrito só aqui", e não é ainda verdade.** Os três lugares
   acima escrevem `"novo:"` à mão. A docstring de `separar_novo` já diz isso; o comentário de uma linha da constante,
   não. Some sozinho quando a pendência 1 for resolvida.

Observação, não defeito: a frase da proposta não cobre o caso de um arquivo que a tabela não conhece (aí o serviço
recebe todas as etiquetas e todos os erros do tipo). O escritor disse isso no ONDE-PAREI; é um caso raro, com aviso à
gerente, e não muda o que o Samuel confirma.
