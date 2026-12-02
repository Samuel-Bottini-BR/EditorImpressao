# Conferência do passo 3, volta 2: os cinco achados da primeira conferência

Verificador novo (Opus 5.5, esforço médio), 01/12/2026. Eu não fiz o passo 3 nem a primeira conferência. Cópia
`.claude/worktrees/passo3`, ramo `passo3-erros-2026-12-01`, ponta conferida **`b92abbe1`** (a ordem dizia `5af9937d`;
a gerente corrigiu: entre os dois só mudou uma linha do `ONDE-PAREI.md`, conferido com `git diff --stat`).
Ordem: `relatorios/construcao-2026-12-01/ORDEM-conferencia-passo3-volta2.md`.

## Prova de leitura

1. `ORDEM-conferencia-passo3-volta2.md` (pasta principal): li inteiro.
2. `ORDEM-conferencia-passo3.md` (pasta principal): li inteiro.
3. `.claude/agents/verificador.md`: li inteiro (veio também como as minhas regras).
4. `CLAUDE.md`: li inteiro (veio no pedido).
5. `memoria/INDICE.md`: li inteiro.
6. `ORDEM-passo3-erros.md` (a ordem-mãe): li inteiro.
7. `passo3/conferencia.md` (a primeira conferência): li inteiro.
8. `passo3/ONDE-PAREI.md`: li inteiro (447 linhas, inclusive "Volta 2" e "Entrega da volta 2").
9. Os diffs `4ad772a5..b92abbe1` de `erros.py`, `tabela_arquivos.py`, `tests/test_erros.py`: li inteiros. O de
   `erros.json` comparei por programa (o arquivo foi todo regravado): só mudaram os tipos de serviço de E10, E24, E25 e
   E27; o resto, igual. A mais: as linhas de E08, E10, E19, E24 a E27 e E31 da `tabela-erros.md` da triagem e a linha
   P1-ger-2 do catálogo.

## Veredito

**PRONTO PARA CONFERIR.** Os cinco achados foram consertados pela causa, e eu refiz cada prova por conta própria. O
pacote de regras dos agentes saiu igual, letra por letra, nos três pedidos de exemplo. Os testes novos falham no código
da volta 1 e passam na ponta. Achei quatro coisas pequenas (lista no fim). Pela D-842, cada uma precisa de conserto ou
de um "deixo para depois" do Samuel. Nenhuma muda o que a tabela lista hoje.

## As provas (máquina, salvo onde digo "leitura")

**1. Achado 1, pasta do relatório: consertado (máquina).** Chamei eu mesmo `erros.erros_possiveis`, carregado da cópia:
- "pergunta ao samuel" só com `relatorios/construcao-2026-12-01/passo3/`: **13** (antes 8), com E24, E25, E26, E27, E28.
  Igual com a barra invertida, sem a barra do fim e com `RELATORIOS/` em maiúscula.
- "investigacao" só com `relatorios/investiga-x/` (pasta nova): **14** (antes 9), com E24 a E28, e o aviso da tabela
  de que é pasta nova.
- "investigacao" com uma pasta que existe (`relatorios/triagem-das-regras-2026-11-27/`): 14, sem aviso.
- Rodei o código da volta 1 (tirado com `git archive 4ad772a5` para a pasta temporária) com as mesmas chamadas: 8 e 9,
  sem E24 a E28. O defeito existia e saiu.
- **O pacote de regras não mudou:** montei três pacotes (implementador com conserto + pasta do relatório; verificador
  só com a pasta; implementador com Windows, arquivo novo e pasta nova) com o código da volta 1 e com o da ponta. Os
  três textos são iguais (mesmo tamanho e mesmo SHA-256: `6fed9746…`, `6f5446de…`, `f3c15d5c…`).
- **O parâmetro novo é regra dita, não desvio por caso (E07).** `etiquetas_do_trabalho(..., pular_pasta_do_relatorio=True)`
  continua sendo a única conta "arquivos → etiquetas". O padrão é o de antes, a docstring diz por que existe e o que é
  arriscado mudar. Quem chama, achado com busca no repositório: `montar_pacote.py:122` e `formulario.py:676` (padrão,
  sem mudar) e `erros.py:250` (com `False`). Mais ninguém, fora os testes.

**2. Achado 2, texto das etiquetas: consertado (máquina).** Acrescentei em memória uma etiqueta `NOVAETQ` ao vocabulário
(`catalogo.ETIQUETAS`, que é o mesmo objeto que `erros.VOCABULARIO`) e usei-a num erro:
- na volta 1: `conferir` aceitava e a proposta quebrava com `KeyError: 'NOVAETQ'`;
- na ponta: `conferir` recusa ("etiqueta 'NOVAETQ' sem texto para o Samuel em ONDE_EM_PALAVRAS") e a proposta levanta
  `DadosInvalidos` com o motivo. Nenhum `KeyError`.

**3. Achado 3, `NOVO:`: consertado (máquina).** `novo:`, `NOVO:`, `Novo:`, `nOvO:` e ` NOVO:` (com espaço) dão a mesma
lista (26, "funcao nova") e o mesmo aviso, sem o prefixo no caminho. Na volta 1, `NOVO:` dava 23 e o aviso mostrava
"NOVO:core/x_novo.py não está na tabela".

**4. Achado 4, etiquetas (máquina e leitura).**
- Comparei os dados por programa: só mudaram os tipos de serviço de E10 (+ conserto, função nova), E24 (+ conserto,
  função nova), E25 (+ conserto, função nova, regras dos agentes) e E27 (+ regras dos agentes). Nenhuma etiqueta de
  arquivo mudou, nenhum erro entrou ou saiu.
- Contra a triagem (leitura): E10 cita a lição dos 57 commits "feito" nos filtros, o que justifica conserto e função
  nova. No E24, o "cantinho-outros-casos" era relatório de conserto. No E25, o "au-d-541" é a conferência da ferramenta
  Mover. No E27, o P0-R4 é do porteiro. **Batem.**
- As listas da prova 1, chamando eu mesmo a função: (a) **24**, com E10 e E25 a mais; (b) **19**, igual; (c) **12**,
  igual. São iguais às do teste.
- Três das outras 29, escolhidas por mim, contra a coluna "3 exemplos":
  - **E08** (peça que só protege outra): os exemplos são o atualizador e a vistoria. Etiquetas Windows e testes; serviços
    windows, função nova, regras dos agentes. **Cobre.**
  - **E31** (duas regras que se contradizem): catálogo das regras, a cor da barra no CLAUDE.md contra a conferência, a
    obra contra "uma fase por vez". Etiqueta GER; serviços documentos, regras dos agentes. **Cobre.**
  - **E19** (velocidade medida errado): a lição C2 e o F9 cabem em conserto e função nova. O terceiro exemplo, P1-ger-2
    (rodada inteira no PC com um jogo aberto), aconteceu num serviço do Windows, que não recebe o E19. Mas o catálogo põe
    o P1-ger-2 na família F9, que aponta para o E20, e o E20 vale em todo serviço. **Cobre, pelo E20.** Não é defeito.

**5. Achado 5, a proposta para o Samuel: consertado, com um ponto pequeno (leitura).** O texto que o programa gera
hoje (`python -m regras_dos_agentes.erros proposta`) é igual ao `.md` gravado. O `.html` e o `.pdf` têm a mesma hora do
`.md`, e o `.html` tem a frase nova.
- Nada no presente que só vale depois do passo 2: "A conferência da entrega **vai** olhar só esses erros quando a trava
  das ordens estiver pronta". "olha só esses" não aparece mais em nenhum dos três.
- De onde veio: "o plano da construção, de 30/11, pede que...". Sim.
- Que ele pode mudar depois: "dá para mudar a marca de um erro depois, a qualquer hora". Sim.
- Que um erro só é cobrado no tipo dele: "Um erro só é cobrado do agente quando o serviço é de um tipo marcado na linha
  dele". Sim, mas **incompleto**: o programa exige também que o serviço mexa numa das partes da coluna "onde costuma
  acontecer" (ou que ela diga "em qualquer parte"). Lida assim, a frase faz a coluna "onde" parecer só informação. Achado
  pequeno 1.
- Continua sem imagem. A primeira conferência já tinha dito isso e o escritor deixou para a gerente decidir.

**6. Testes que falham antes e passam depois (máquina).** Para rodar o `tests/test_erros.py` de `9db0c710` (os testes
gravados antes do conserto) contra o código da volta 1, montei na pasta temporária só o teste, apontando a raiz para a
cópia `passo3` (git, triagem e catálogo) e importando `regras_dos_agentes` de `git archive 4ad772a5`. Os dados vêm de
junto do código, então são os da volta 1. Resultado:
- testes de `9db0c710` × código da volta 1: **9 falham, 54 passam**. São os nove que o ONDE-PAREI cita: a lista (a), os
  dois do achado 1, o do pacote com o parâmetro (`TypeError`: o parâmetro não existia), a etiqueta nova sem texto, `NOVO:`
  e `Novo:`, o achado 4 e o achado 5. Cada um falha pelo motivo certo (li as mensagens).
- testes da ponta × código da ponta (também tirado por `git archive`): **63 passam**.
- testes da ponta × código da volta 1: 9 falham.
- Na própria cópia, um arquivo por vez: `tests/test_erros.py` **63 passaram**, `tests/test_conferencias_pacote.py`
  **26**, `tests/test_conferir_memoria.py` **11**. `memoria/conferir_memoria.py` diz "Tudo certo." e
  `python -m regras_dos_agentes.erros conferir` diz "Tudo certo: 33 erros, todos com etiqueta."
- **Um teste mudou depois de gravado:** o `test_achado2_etiqueta_nova_sem_texto…` de `9db0c710` falha no código novo.
  A causa é a montagem do teste, não a conta: ele trocava o vocabulário antes de carregar os dados, e o `carregar` novo
  já recusa. O conserto inverteu a ordem; a afirmação ficou igual. Rodei a versão antiga contra o código da ponta: só
  ele falha (1 falha, 62 passam). A mudança é honesta, mas não está anotada no ONDE-PAREI. Achado pequeno 2.

**7. A rodada do GitHub 46675049393 (máquina).** Título "Testes no Windows (passo3-erros-2026-12-01)", terminada,
**sucesso**. As cinco partes da suíte, os botões e prints e o porteiro saíram verdes; a velocidade e o antes/depois não
rodaram (não foram pedidos). As sete partes dizem "trocado pelo de passo3-erros-2026-12-01 (0cb2b7cd…)". Ali o
`test_erros.py` teve 63 passaram. De `0cb2b7cd` até a ponta `b92abbe1` só mudou o `ONDE-PAREI.md` (56 linhas
acrescentadas).

**8. Só o "Dentro" mudou (máquina, com uma ressalva).** `git diff --stat 4ad772a5..b92abbe1`: 8 arquivos. São eles
`erros.py`, `erros.json`, `tabela_arquivos.py`, `tests/test_erros.py`, e na pasta `passo3/` o `ONDE-PAREI.md`, o
`conferencia.md` (da primeira conferência) e a proposta em `.md` e `.html`. Todos estão no "Dentro" da ordem-mãe.
**Ressalva:** a ordem-mãe só deixava mexer em `tabela_arquivos.py` para "acrescentar linha; nunca tirar". O parâmetro
novo vai além disso. O ONDE-PAREI diz que a gerente autorizou ("ou um parâmetro dito"), mas não achei essa autorização
escrita no repositório: a gerente confirma. O catálogo de erros não mudou na volta 2.

## O que não consegui conferir

- A autorização da gerente para o parâmetro em `tabela_arquivos.py`: a palavra dela não está em nenhum arquivo que eu
  achei.
- O `.pdf` da proposta: vi só que tem a mesma hora do `.md`; não abri.
- A ligação no formulário e na trava (passo 2): fora deste passo, como a ordem-mãe manda.
- Esta conferência foi gravada só em `.md`: o "Dentro" da ordem é este arquivo. Se a gerente quiser os três formatos,
  é só rodar `relatorio.gravar`.

## Achados (sem consertar)

1. **Pequeno: a proposta diz só metade da regra.** "Um erro só é cobrado do agente quando o serviço é de um tipo
   marcado na linha dele." O programa cobra quando o tipo bate **e** o serviço mexe numa das partes da coluna "onde
   costuma acontecer". Sugestão: "quando o serviço é de um tipo marcado na linha dele e mexe numa das partes marcadas".
   É uma frase do `texto_da_proposta`, depois a proposta é gerada de novo.
2. **Pequeno: um teste gravado antes do conserto mudou depois, sem anotação.** É a montagem do
   `test_achado2_etiqueta_nova_sem_texto…`, explicada na prova 6. A afirmação é a mesma e ele falha no código antigo
   pelo motivo certo. Falta só anotar no ONDE-PAREI.
3. **Pequeno: o "novo:" em maiúscula só é entendido pela tabela de erros.** O conserto ficou em `erros.py`. O pacote
   de regras e a tabela dos arquivos (`tabela_arquivos.etiquetas_do_trabalho`, `pedido.py`) continuam lendo só
   `novo:` minúsculo: lá, `NOVO:core/x.py` vira "não está na tabela" e recebe tudo, que é o lado seguro. São dois jeitos
   de ler o mesmo prefixo. Consertar na tabela mudaria o pacote, que esta ordem proíbe (D-605). Por isso é pergunta para
   a gerente, a deixar para depois, e não defeito deste passo.
4. **Pequeno: uma etiqueta nova no vocabulário sem texto para o Samuel trava toda a tabela de erros, não só a
   proposta.** Na simulação da prova 2, o `listar` também recusou tudo ("dados recusados"). O defeito aparece na hora (o
   teste das chaves iguais pega no GitHub), e isso é o lado seguro. Mas quem acrescentar uma etiqueta em `catalogo.py`,
   em outro passo, precisa lembrar de pôr o texto em `erros.ONDE_EM_PALAVRAS`, senão a trava das ordens para. Vale uma
   linha no comentário do `catalogo.ETIQUETAS` ou no pacote desse serviço.

Observação, não defeito: o E10 tem "GIT" nos arquivos, e todo serviço recebe "GIT". Então o E10 vale em todo serviço
dos tipos dele, qualquer que seja o arquivo. O escritor disse isso no ONDE-PAREI. É escolha de etiqueta, para o Samuel
ver na proposta.
