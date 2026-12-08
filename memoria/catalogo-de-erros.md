# Catálogo dos erros achados (desde 19/11/2026)

Decisões do Samuel: D-803 e D-804 (19/11/2026). À pergunta "quando acontece esses erros, eles são catalogados para
virarem regras depois?", ele aceitou a proposta ("ok"). Ao jeito de organizar, explicado no chat (um caderno só,
quatro coisas de cada erro, os erros da mesma causa juntos num tipo, o que se repete vira pergunta), ele disse "ok".
A proposta inteira, com os porquês: `relatorios/catalogo-erros-2026-11-19/proposta.md`.

## Como funciona

- **Só a gerente escreve aqui,** no fim de cada passo, antes de juntar. Os agentes deixam os erros nos relatórios
  deles (ONDE-PAREI, relatório de quem tenta quebrar); a gerente passa para cá.
- **O catálogo não copia, aponta.** Uma entrada por erro, de poucas linhas, com o caminho do relatório que tem a
  prova. O que só ele guarda: a família (a causa), quem achou e o que devia ter pegado antes.
- **Famílias pela causa, nunca pelo lugar.** Cada erro numa família só.
- **"Se repete"** = a mesma família em dois passos, ou três vezes no mesmo passo em voltas diferentes de quem quebra.
- **O que vira** depende do "o que devia ter pegado": não havia regra → regra nova dos agentes; havia regra e não
  bastou → conferência do porteiro (se a máquina vê no código) ou pergunta nova do formulário (se só o agente sabe);
  havia conferência com furo → conserto dela; defeito do programa → Lista de bugs.
- **Chega ao Samuel** pela Central, uma pergunta por vez, no formato do CLAUDE.md §11.13. Nada entra sem o "sim" dele.
- **Uso imediato:** as famílias em observação vão como foco no pacote de quem tenta quebrar o próximo passo. A mesma
  família em duas voltas seguidas do mesmo passo faz a gerente pedir o conserto pela causa (§11.12) antes da volta
  seguinte.

## Os campos de cada erro

Cada erro é um título `###` com um código e o nome do erro em palavras simples, e estes campos, sempre nesta ordem:

| Campo | O que vai | Valores |
|---|---|---|
| **Código** | passo, de onde veio e o número que a fonte já usa | `P1-v1-05` (passo 1, volta 1 de quem quebrou, achado 5); `P1-v2-N1`; `P1-gh-1` (GitHub); `P0-ger-1` (achado pela gerente); `P1-port-1` (porteiro); `P1-form-1` (formulário); `P2-sam-1` (achado pelo Samuel) |
| **O que foi** | uma ou duas frases simples: o que dava errado e para quem | — |
| **Causa** | por que aconteceu, numa frase, sem o nome do arquivo | — |
| **Família** | o código da família (seção 3), ou "sem família" | `F1` a `F10`, ou "sem família" |
| **Quem achou** | quem viu primeiro | teste no PC · GitHub · porteiro · formulário · quem tenta quebrar (volta N) · prova à vista · a gerente · o Samuel · o próprio agente |
| **Quando** | data e passo; para quem quebra, a volta | — |
| **Gravidade** | a que a fonte deu | grave · médio · baixo |
| **Onde** | arquivo e função (nunca só a linha: muda) | — |
| **O que devia ter pegado antes** | a regra ou a conferência que já existia e devia ter pegado, e por que não pegou; ou "nenhuma" | "nenhuma" · "regra X existia e não foi seguida" · "conferência KNN existia e tinha furo" |
| **Destino** | o que aconteceu com ele | consertado no commit X, com o teste Y · não é defeito (porquê) · Lista de bugs · Lista de espera · pergunta ao Samuel · combinado do plano |
| **Fonte** | o relatório e o número do achado, com o ramo | — |

E cada família é um título `##` com:

| Campo | O que vai |
|---|---|
| **A causa, numa frase** | o que todos os erros dela têm em comum |
| **Erros** | os códigos, quantos, em que passos e voltas |
| **Já visto antes do catálogo** | casos parecidos nas revisões de 10/11 e 18/11 ou no `licoes.md`, só como apontador |
| **Regra ou conferência que já existia** | qual, ou "nenhuma" |
| **Situação** | em observação · se repete, proposta preparada · levada à Central em DATA · o Samuel disse sim (D-NNN) · o Samuel disse não em DATA · não vira nada (porquê) |
| **Virou** | a regra (R-NNN) ou a conferência (K-NN) ou a pergunta do formulário, quando existir |

**O que não entra no catálogo:** o que a própria fonte diz que não é defeito (observação) e o que é o combinado do
plano sem furo; o que já está na Lista de bugs ou no plano e só foi visto de novo (fica uma linha na seção "não
entram", com o motivo). Tentativa de imagem continua só no `melhorias.md`.

**Um exemplo de entrada:**

```
### P1-v1-05 · A tarefa que não confere fica no Windows
- O que foi: quando a tarefa lida de volta não batia com a pedida, a peça dizia "não ficou criada como pedido" e a
  tarefa ficava lá, com outro conteúdo.
- Causa: só o caminho em que a leitura confere foi pensado; o "não confere" não desfazia nada.
- Família: F5
- Quem achou: quem tenta quebrar (volta 1)
- Quando: 19/11/2026, passo 1
- Gravidade: médio
- Onde: core/windows.py, criar_tarefa
- O que devia ter pegado antes: CLAUDE.md §11.12, pontos 2 e 3 (existia desde 18/11; não foi seguida)
- Destino: consertado em dcc4981c e 7e726221 (test_a_tarefa_criada_que_nao_confere_e_apagada)
- Fonte: relatorios/passo1-peca-unica-windows/quem-quebrou/relatorio-1.md, achado 5 (ramo passo1-peca-unica-windows)
```

---


## Os erros: os passos 0 e 1, já agrupados

Fontes lidas: passo 0 (o porteiro), as seis voltas de quem quebrou (`relatorio.md`, `relatorio-2.md` a
`relatorio-6.md`) e o ONDE-PAREI, ramo `passo0-porteiro-2026-11-19`; passo 1 (a peça única do Windows), as duas voltas
(`relatorio-1.md` e `relatorio-2.md`), o ONDE-PAREI e o `git log`, ramo `passo1-peca-unica-windows`. As revisões de
10/11 e 18/11 e o `licoes.md` aparecem só como "já visto antes".

**Passo 1 ainda não acabou:** falta a prova à vista. O que o Samuel achar nela entra depois.

### Quantos e quem achou

- **Passo 0: 47 erros.** Quem tenta quebrar achou 45 (seis voltas: 19, 9, 7, 6, 3 e 1); a gerente, 1 (o repositório
  raso); o porteiro, 1 (os arquivos com marca de UTF-8).
- **Passo 1: 29 erros.** Quem tenta quebrar achou 22 (duas voltas: 16 e 6); o GitHub, 4; o porteiro, 1; o formulário,
  1; o próprio agente, lendo a documentação, 1.
- **O Samuel: 0** (a prova à vista do passo 1 ainda não aconteceu; o passo 0 não tem prova à vista).
- **Leitura:** quem tenta quebrar acha quase tudo. O GitHub pegou quatro que o PC não pegava. O porteiro e o
  formulário já estão pegando coisa no passo seguinte ao que os construiu.

Na lista abaixo, "v1" é a primeira volta de quem quebrou, "N", "R", "Q", "S" e "T" são os nomes das voltas 2 a 6 do
passo 0, e "v2-N" a segunda volta do passo 1.

### As famílias

#### F1 · A conferência acredita num dado que não prova nada

- **Etiquetas:** as do tipo de erro da revisão de 27/11 com a mesma causa: código `E14`, em `regras_dos_agentes/erros.json` (o lugar único; acrescentado no passo 3 da construção, 01/12/2026).

**A causa:** o dado que decide vem do próprio conferido (o ramo do agente, o que ele escreve no ONDE-PAREI, um texto
que ele pode copiar) ou já estava lá antes (o arquivo da vez anterior, a pasta criada por outra conta).

| Código | O que foi | Quem achou | Destino |
|---|---|---|---|
| P0-v1-03 | o papel do agente era o que ele mesmo escrevia no ONDE-PAREI | quebra v1 | consertado: vale o papel do pacote |
| P0-v1-06 | o porteiro e a lista não tinham proteção contra o próprio agente | quebra v1 | consertado (reaberto em N1 e R2) |
| P0-v1-07 | "a lista só diminui" não era conferido no GitHub nem antes do commit | quebra v1 | consertado |
| P0-v1-19 | a K18 conferia o GitHub pela cópia local | quebra v1 | consertado: pergunta ao GitHub |
| P0-N1 (grave) | o "sim" do Samuel era forjável com um texto curto | quebra v2 | consertado (reaberto em R1) |
| P0-N3 | o ramo podia afrouxar a busca do porteiro; 8 grupos de palavras sem exemplo nos testes (vizinha: F3) | quebra v2 | consertado |
| P0-N9 | o pacote que confere o formulário do passo foi feito por quem construiu | quebra v2 | consertado |
| P0-R1 (grave) | o "sim" continuava forjável: bastava copiar 12 letras de uma decisão que existe | quebra v3 | consertado pela estrutura: nada entra na lista por ramo de agente |
| P0-R2 (grave) | a versão com que se compara era escolhida pelo código do próprio ramo; "não achei" virava "passou" | quebra v3 | consertado pela estrutura: o juiz vem da versão de teste |
| P0-R3 | o porteiro podia ser afrouxado pelo uso sem nenhum teste acusar | quebra v3 | consertado (o juiz) |
| P0-Q1 | a K21 aceitava a marca "PORTEIRO" de qualquer trabalho da rodada, inclusive um que roda o código do agente | quebra v4 | consertado: só o trabalho do juiz |
| P0-Q6 | com a lista "proposta", o ramo podia encolhê-la sem consertar nada | quebra v4 | consertado |
| P1-v1-02 | um arquivo da vez anterior fazia a janela de prova dizer "a tarefa rodou" | quebra v1 | consertado em duas camadas |
| P1-v1-14 | um relatório com menos passos que o pedido virava "deu certo" | quebra v1 | consertado |
| P1-v2-N3 | qualquer conta do computador pode criar antes a pasta do programa no Agendador | quebra v2 | consertado: a peça confere dono e licença da pasta |

- **15 erros, passos 0 e 1.** Se repete.
- **Já visto antes:** revisões de 18/11 ("o programa mostra o que ele mesmo anotou": desligar grava "Desligado",
  "preparado" sem nada preparado).
- **Regra que já existia:** CLAUDE.md §11.12, ponto 2, fala do programa ("o que a tela mostra vem dessa conferência,
  nunca só da anotação"), não de conferência, de juiz nem de teste. Nenhuma conferência do porteiro. → **não havia
  regra para este caso.**

#### F2 · A conferência olha o jeito mais comum, e o vizinho passa

- **Etiquetas:** as do tipo de erro da revisão de 27/11 com a mesma causa: código `E15`, em `regras_dos_agentes/erros.json` (o lugar único; acrescentado no passo 3 da construção, 01/12/2026).

**A causa:** a conferência compara o texto (uma palavra, uma pasta, uma extensão, um jeito de escrever o caminho, o
título do pedido) em vez da coisa de verdade, e não lista antes todos os jeitos que o Python ou o Windows aceitam.

| Código | O que foi | Quem achou | Destino |
|---|---|---|---|
| P0-v1-02 (grave) | a busca do Windows conhecia 13 palavras; o mesmo pedido com outra palavra passava (73 linhas) | quebra v1 | consertado: 48 linhas, cada uma com exemplo |
| P0-v1-04 | a K13 só barrava o agente de tela em `core/` | quebra v1 | consertado |
| P0-v1-09 | a K04 e a K05 não olhavam `core/`, onde moram avisos que o Kaique lê | quebra v1 | consertado |
| P0-v1-10 | a correção da folha de estilo cegava a busca em qualquer texto com `/* */` | quebra v1 | consertado |
| P0-v1-14 | a K11 não olhava os testes soltos da raiz | quebra v1 | consertado |
| P0-v1-15 | o rótulo de pronto numa linha numerada passava | quebra v1 | consertado |
| P0-v1-17 | o instalador antigo (Inno) conversa com o Windows fora do Python; o porteiro só lê `.py` | quebra v1 | pergunta à gerente |
| P0-N2 | chamada por apelido da biblioteca do Windows passava | quebra v2 | consertado: segue o apelido no arquivo |
| P0-N4 | o rótulo de pronto valia numa pasta de quem quebrou de outro trabalho | quebra v2 | consertado |
| P0-N7 | a mesma cegueira da folha de estilo num f-string com `{}` | quebra v2 | consertado |
| P0-N8 | arquivo novo só ganhava as regras do Windows se o título do pedido dissesse "Windows" | quebra v2 | consertado: vale a tabela |
| P0-Q2 | o porteiro não via programa fora de `core/`, `ui/` e da raiz | quebra v4 | consertado: lista curta do que não é programa |
| P0-Q4 | um `.pyc` sem fonte, que o Python importa, passava | quebra v4 | consertado |
| P0-S1 | uma pasta `historico/` com `__init__.py` tomava o lugar do `historico.py` e não era lida | quebra v5 | consertado |
| P0-S2 | `.pyw` não era lido | quebra v5 | consertado |
| P0-S3 | `.pyd` passava | quebra v5 | consertado |
| P0-T1 | `import docs.segredo` ou um `.zip` no caminho de busca passam | quebra v6 | Lista de espera (não é grave hoje) |
| P1-v1-12 | a peça entregava a biblioteca crua do Windows e o "rodar qualquer ferramenta" a qualquer arquivo; o porteiro não via | quebra v1 | consertado: a peça é fechada |
| P1-v2-N2 | a peça fechada tinha três portas: o caminho escrito de outro jeito (`\\?\`, `\\localhost\C$`), o nome com "_" usado por apelido, programas de fora do Windows | quebra v2 | consertado (o apelido fica com a gerente, no porteiro) |

- **19 erros, passos 0 e 1.** Se repete. No passo 0, a mesma família voltou nas seis voltas: o agente acrescentava a
  palavra ou a extensão que faltou, e o vizinho seguinte passava (o próprio quebrador, na volta 5: "Os três são o mesmo
  tipo de furo do Q2").
- **Regra que já existia:** CLAUDE.md §11.12, ponto 6 ("ler antes de usar peça de fora"): pede o que a peça faz em
  cada caso (deu certo, falhou, "Não"), não **tudo o que ela aceita como entrada**. → **a regra existia e não cobria
  este caso.**

#### F3 · Proteção ou caminho que nenhum teste percorre

- **Etiquetas:** as do tipo de erro da revisão de 27/11 com a mesma causa: código `E11`, em `regras_dos_agentes/erros.json` (o lugar único; acrescentado no passo 3 da construção, 01/12/2026).

**A causa:** a proteção foi escrita e o teste não a cobra (desligada numa cópia, todos os testes passam), ou o ensaio
só percorreu os caminhos fáceis.

| Código | O que foi | Quem achou | Destino |
|---|---|---|---|
| P1-v1-01 (grave) | a janela de prova não fazia as perguntas 2 e 3: o nome da tarefa tinha parênteses e a própria peça recusava; o ensaio só rodou as provas 1, 5 e 6 | quebra v1 | consertado: um teste passa todo pedido de toda prova pelas regras da peça |
| P1-v1-03 | nenhum teste provava que o "Não" vira "você disse Não" e que uma falha não vira "Não" (mutações M8 e M9 passavam) | quebra v1 | consertado |
| P1-v1-04 | nenhum teste provava a recusa da pasta de troca onde outra conta grava (M7) | quebra v1 | consertado |
| P1-v1-13 | três proteções sem teste (M10, M11, M12) | quebra v1 | consertado |
| P1-v2-N1 | o conserto do achado 12 apagou a prova do "Não" lido do jeito certo (o defeito 2 da etapa 5) | quebra v2 | consertado: a peça diz quais bibliotecas guardam o erro |
| P1-v2-mut | cinco proteções da volta 1 sem teste (A1c, A2, A6, A6b, A9) | quebra v2 | consertado |

- **6 erros, passo 1, duas voltas.** Se repete (três ou mais no mesmo passo, em voltas diferentes).
- **Já visto antes:** revisão de 18/11 ("os testes trocavam as peças do Windows por peças de mentira e passavam").
- **Regra que já existia:** CLAUDE.md §4.7 (teste de reversão, só para bug consertado) e §11.12, ponto 4 (peça de
  mentira não prova). Nenhuma pede, para código novo, a prova de que cada proteção tem um teste que a acusa. No passo
  1, o agente fez essa prova (o anexo "reversão", 26 de 27 acusadas) **depois** de quem quebrou pedir. → **não havia
  regra.**

#### F4 · O teste supõe o computador, a língua ou o estado de hoje

- **Etiquetas:** as do tipo de erro da revisão de 27/11 com a mesma causa: código `E13`, em `regras_dos_agentes/erros.json` (o lugar único; acrescentado no passo 3 da construção, 01/12/2026).

**A causa:** o teste foi escrito olhando o PC do Samuel (Windows em português, sem a licença ligada, pasta temporária
no C:) ou o estado do dia (a lista ainda "proposta"), e quebra noutro lugar.

| Código | O que foi | Quem achou | Destino |
|---|---|---|---|
| P0-v1-01 (grave) | ligar a lista deixava um teste vermelho: ele só valia com a lista "proposta" | quebra v1 | consertado: o teste usa dados próprios |
| P1-gh-1 | no GitHub a pasta temporária fica no D:, sem as licenças da conta; a peça (com razão) recusava, e dois testes falharam | GitHub (rodada 44549715965) | consertado no teste (`20054121`) |
| P1-gh-2 | o teste exigia a conta como dona da pasta nova; o Windows do GitHub roda com a licença ligada e dá o dono aos Administradores | GitHub (44553075293) | consertado no teste (`b271cefc`, `1b1b0fa6`) |
| P1-gh-3 | o Windows do GitHub em inglês escreveu "Everyone"; o teste procurava "Todos"; e a frase da peça mostrava o número da conta | GitHub (44582797901) | consertado: a peça diz as contas em português pelo número delas (`bd46892a`, `6bf3459a`) |
| P1-gh-4 | o teste do "Só as letras" que desfaz o Automático falhou por tempo em duas rodadas e passou na repetição (não é deste passo) | GitHub (44558364601, 44571676129) | Lista de bugs (instabilidade) |

- **5 erros, passos 0 e 1.** Se repete. Cada falha do GitHub custou uma rodada.
- **Já visto antes:** `licoes.md`, 24/10 ("suíte que passa no GitHub pode falhar no PC pela ordem dos testes"); C3
  ("teste simulado passa e o uso real falha").
- **Regra que já existia:** nenhuma diz como o Windows do GitHub é diferente do PC. → **não havia regra.**

#### F5 · Dá como feito o que não conferiu, ou deixa pela metade

- **Etiquetas:** as do tipo de erro da revisão de 27/11 com a mesma causa: código `E10`, em `regras_dos_agentes/erros.json` (o lugar único; acrescentado no passo 3 da construção, 01/12/2026).

**A causa:** depois de pedir algo ao Windows, a peça não lê de volta o que aconteceu, ou para no meio sem desfazer, ou
a frase diz mais do que se sabe.

| Código | O que foi | Quem achou | Destino |
|---|---|---|---|
| P1-v1-05 | a tarefa que não conferia ficava no Windows; a licença era comparada pelo texto | quebra v1 | consertado |
| P1-v1-06 | a pergunta 3 deixava a pasta do programa no Agendador, e "o que foi desfeito" não dizia | quebra v1 | consertado |
| P1-v1-07 | "a pasta foi apagada de novo" sem conferir que sumiu | quebra v1 | consertado |
| P1-v1-08 | ninguém conferia quem pode ler a pasta de troca (o segredo cifrado abre em qualquer conta do computador) | quebra v1 | consertado |
| P1-v1-09 | depois do "não terminou no tempo", o trabalho com licença continua e a frase dá a entender que nada aconteceu | quebra v1 | consertado |
| P1-v1-10 | o script dava "deu certo" com um comando de dentro falhando | quebra v1 | consertado |
| P1-v1-11 | a resposta juntava o que o programa escreve como saída e como erro | quebra v1 | consertado |
| P1-v1-17 | fechar a janela de prova no meio de uma pergunta derrubava o processo | quebra v1 | consertado |
| P1-v2-frase | a janela dizia "foi apagada" de uma pasta que nunca foi criada | quebra v2 | consertado |

- **9 erros, passo 1, duas voltas.** Se repete.
- **Já visto antes:** as revisões de 18/11 inteiras (desligar com "Não" grava "desligado"; ligar que falha no meio não
  desfaz; a volta que diz "voltou" antes de saber). Foi por elas que a regra nasceu.
- **Regra que já existia:** CLAUDE.md §11.12, pontos 2 e 3, escritos em 18/11 **por causa deste tipo de erro**, e lidos
  pelo agente do passo 1. → **a regra existia e não bastou.**

#### F6 · O que se diz ao Samuel foge do combinado

- **Etiquetas:** as do tipo de erro da revisão de 27/11 com a mesma causa: código `E27`, em `regras_dos_agentes/erros.json` (o lugar único; acrescentado no passo 3 da construção, 01/12/2026).

**A causa:** o texto para ele não segue a lista do CLAUDE.md §11.13, ou diz que ele decidiu o que não decidiu, ou
pergunta de novo o que ele já respondeu.

| Código | O que foi | Quem achou | Destino |
|---|---|---|---|
| P0-v1-08 | o texto da lista de exceções não seguia o §11.13 | quebra v1 | consertado |
| P0-N6 | o texto ainda sem print que prova, e perguntando de novo parte do que ele decidiu em 19/11 | quebra v2 | consertado |
| P0-R4 | o texto dizia "como você escolheu" sobre os 54 lugares do teste de velocidade, e a escolha dele tratava de uma parte deles (uns 10) | quebra v3 | consertado: os outros viraram pergunta |
| P0-Q7 | a pergunta dos 56 lugares não tinha print | quebra v4 | aceito pela gerente (código sem tela) |

- **4 erros, passo 0, quatro voltas.** Se repete.
- **Já visto antes:** `licoes.md` B1 e B2 (perguntas que voltaram com "Ainda não entendi"; perguntas dadas como "nunca
  feitas" e já respondidas).
- **Regra que já existia:** CLAUDE.md §11.13 inteiro; o formulário (F17) confere parte dele. → **a regra existia e não
  bastou.**

#### F7 · O escrito não bate com o código

- **Etiquetas:** as do tipo de erro da revisão de 27/11 com a mesma causa: código `E29`, em `regras_dos_agentes/erros.json` (o lugar único; acrescentado no passo 3 da construção, 01/12/2026).

**A causa:** o docstring, o ONDE-PAREI ou o formulário dizem uma coisa que o código não faz (ou citam um arquivo que
ainda não existe).

| Código | O que foi | Quem achou | Destino |
|---|---|---|---|
| P0-v1-12 | o docstring da tabela prometia ler o pedido para arquivo novo, e não lia | quebra v1 | consertado |
| P0-v1-16 | o docstring do porteiro, o texto do gancho e a contagem de arquivos não batiam com o código | quebra v1 | consertado |
| P0-R7 | dois itens do ONDE-PAREI não batiam com o código | quebra v3 | consertado |
| P1-form-1 | o formulário citava como prova um arquivo que só nasce na sessão à vista; faltavam o pacote e a fonte nos anexos | formulário e a gerente | consertado (`a8921a49`, `d1f6be95`) |

- **4 erros, passos 0 e 1.** Se repete.
- **Regra que já existia:** CLAUDE.md §10.8 e §11.12 ("comentário que diz ... é conferido na hora"); o formulário já
  confere que a função e o teste citados existem, e pegou o do passo 1. → **a conferência que existe já pega a maior
  parte.**

#### F8 · Falso alarme da conferência

- **Etiquetas:** as do tipo de erro da revisão de 27/11 com a mesma causa: código `E16`, em `regras_dos_agentes/erros.json` (o lugar único; acrescentado no passo 3 da construção, 01/12/2026).

**A causa:** a conferência acusa o que está certo (e, se ninguém vê, isso faz a lista de exceções crescer à toa).

| Código | O que foi | Quem achou | Destino |
|---|---|---|---|
| P0-N5 | `creationflags=0`, "self-service" e "hku:" contavam como conversa com o Windows | quebra v2 | consertado, com o exemplo certo como teste |
| P0-R5 | o seguir do apelido acusava linhas que não conversam com o Windows | quebra v3 | consertado, com teste |
| P0-R6 | abrir sem a janela preta contava como conversa com o Windows | quebra v3 | consertado, com teste |
| P1-port-1 | o porteiro barrou o nome de uma ferramenta de licença escrito numa lista que servia para recusá-la; o agente trocou a lista pela regra "tudo da pasta do Windows" | porteiro | resolvido por um desenho melhor (`a21b311a`) |

- **4 erros, passos 0 e 1.** Se repete.
- **Regra que já existia:** a prova da D-791 ("cada conferência ... não acusa o código certo"); cada falso alarme já
  virou teste com o exemplo certo. → **o jeito que existe já resolve cada caso.**

#### F9 · Comando que muda o que é do Samuel sem ele ver

- **Etiquetas:** as do tipo de erro da revisão de 27/11 com a mesma causa: código `E20`, em `regras_dos_agentes/erros.json` (o lugar único; acrescentado no passo 3 da construção, 01/12/2026).

**A causa:** um comando rodado como se fosse numa cópia isolada mexe no repositório ou no Windows do PC dele, por
baixo.

| Código | O que foi | Quem achou | Destino |
|---|---|---|---|
| P0-ger-1 (grave) | o repositório do PC ficou raso: o script do juiz, com `git fetch --depth=1`, rodou na cópia do agente, que divide a pasta `.git` com o repositório dele; o `git merge` recusou | a gerente (no merge) | consertado: `--depth=1` só se a cópia já é rasa, com teste de reversão; restaurado com `git fetch --unshallow` |
| P1-v2-N4 | um teste novo cria uma tarefa de verdade no Windows do PC se o terminal tiver a licença ligada | quebra v2 | consertado: esse teste só roda no GitHub |

- **2 erros, passos 0 e 1.** Se repete.
- **Já visto antes:** `licoes.md` D1 (agente apagou `D:\d`), D2 (`robocopy` esvaziou pastas por uma junção), D4
  (`git stash` levou arquivos de outro agente), C4 (testes gravando no `erros.log` real), C9 (teste quase apagou um
  projeto).
- **Regra que já existia:** CLAUDE.md §10.9 (apagar) e D-785 (nada escondido no Windows). Nenhuma diz que a cópia do
  agente divide o `.git` com o PC. → **não havia regra para o git.**

#### F10 · Duas regras que se atrapalham

- **Etiquetas:** as do tipo de erro da revisão de 27/11 com a mesma causa: código `E31`, em `regras_dos_agentes/erros.json` (o lugar único; acrescentado no passo 3 da construção, 01/12/2026).

| Código | O que foi | Quem achou | Destino |
|---|---|---|---|
| P0-v1-05 | o rótulo que quem quebra escreve no ramo de quem construiu fazia o formulário de quem construiu voltar | quebra v1 | consertado |
| P0-v1-18 | a regra da barra de rolagem no CLAUDE.md §9 (`#a8a49e`) contradiz os valores que a K22 cobra | quebra v1 | pergunta à gerente |

- **2 erros, passo 0, uma volta.** Em observação. As contradições já têm a lista própria na proposta das regras (X1 a
  X11); a gerente as leva lá.

#### Sem família

| Código | O que foi | Quem achou | Destino |
|---|---|---|---|
| P0-v1-11 | o lugar da lista de exceções é o texto da linha: mexer na linha sem consertar vira erro novo | quebra v1 | combinado do plano; o pacote mostra os lugares |
| P0-v1-13 | listas escritas à mão em mais de um lugar | quebra v1 | consertado (mesma causa dos remendos de 10/11: se voltar, vira família) |
| P0-Q3 | a função na chave trava os passos 3 e 4 se renomearem funções que guardam lugares do passo 5 | quebra v4 | aviso no pacote dos passos 3 e 4 |
| P0-port-1 | três arquivos começam com a marca de UTF-8 (BOM) | porteiro | Lista de bugs |
| P1-v1-15 | a mesma conta, sem licença, pode trocar o script antes de o programa com licença usar | quebra v1 | não é defeito deste passo; cuidado no pacote do passo 3 |
| P1-leit-1 | pela leitura da documentação, a pergunta do Windows vai mostrar "EditorImpressao.exe", não "Editor de Impressão" | o próprio agente | pergunta ao Samuel, pronta |

#### Não entram

- P0-Q5 (o formulário fica pendente até a lista ser ligada): é o combinado.
- P1-v1-16 (o texto do argumento escrito à mão no `main.py`): a fonte diz "observação, não é defeito".
- O disco D: dá controle total a "Todos" (achado de novo no passo 1): já está na lista do plano (item 59).

### As famílias que se repetem e as propostas (esperam o "sim" do Samuel, uma por vez)

Seis perguntas, uma por vez. A ordem é sugestão minha: primeiro o que o próximo passo (publicar e o servidor das versões
de prova) mais vai encontrar.

**1. F9, comando que muda o que é do Samuel sem ele ver** → **regra nova** (etiqueta git) e **conferência nova do
porteiro**.
- Regra: "A sua cópia divide a pasta `.git` com o repositório do Samuel. Comando que muda o `.git` inteiro (`fetch` com
  `--depth`, `gc`, `prune`, `stash`, `config`, mexer em ramo que não é o seu) não roda na sua cópia, nem em script ou
  teste, a não ser num repositório de prova que o próprio teste cria em pasta temporária. Caso que originou: o
  repositório do PC raso em 19/11."
- Conferência: o porteiro acusa esses comandos em scripts e testes fora das duas peças de git que já existem
  (`conversa_com_o_git.py`, `repositorio_de_prova.py`). É busca de texto, como a K01; pouco falso alarme.
- Por que primeiro: é o único tipo que já estragou uma coisa do Samuel nestes dois passos, e o passo 2 mexe com o
  GitHub.

**2. F4, o teste supõe o computador** → **regra nova** (etiquetas Windows e testes).
- Regra: "O teste do Windows roda em três computadores diferentes. GitHub: Windows em inglês ('Everyone',
  'Administrators'), a licença de administrador já ligada (o dono do que se cria é o grupo Administradores), pasta
  temporária no D:. PC do Samuel: português, sem a licença, o D: dá controle total a 'Todos'. Notebook do Kaique: a
  conferir. O teste compara a conta pelo número dela, nunca pelo nome escrito, e não supõe o estado de hoje da lista ou
  da versão de teste. Casos que originaram: três rodadas perdidas no passo 1."
- Uma conferência do porteiro aqui daria falso alarme (os testes de frase em português precisam escrever "Todos"); fica
  só a regra.

**3. F3 e F5 juntas, proteção sem teste e resultado não conferido** → **pergunta nova no formulário** (com a regra que
a cria).
- Pergunta do formulário, para trabalho de Windows e de instalador: "Cada proteção e cada conferência do resultado
  (recusa, leitura de volta, desfazer) → o teste que falha quando ela é desligada, provado numa cópia." É o anexo de
  reversão que o passo 1 fez depois do pedido de quem quebrou, passado para antes. O programa do formulário confere que
  a lista existe e que cada teste citado existe; quem tenta quebrar confere se a lista está completa.
- Por que juntas: desligar a conferência do resultado e ver um teste falhar pega a F5 também (os achados 5, 7 e 14 do
  passo 1 seriam vistos assim). A regra da F5 já existe e não bastou; escrever mais texto não resolve.

**4. F1, a conferência acredita num dado que não prova nada** → **regra nova** e **pergunta nova no formulário**.
- Regra: "Toda conferência (do porteiro, de um teste ou do programa) diz de onde vem cada dado que ela usa. Dado que o
  próprio conferido escreve ou pode trocar (o ramo do agente, o ONDE-PAREI, a anotação do programa, a pasta de troca,
  o arquivo da vez anterior) não serve de prova. Casos que originaram: o 'sim' forjável e o juiz escolhido pelo ramo, no
  passo 0; o arquivo da vez anterior, no passo 1."
- Pergunta do formulário, para trabalho que confere algo: "De onde vem cada dado que a sua conferência usa?"
- Vale muito para o passo 3: o atualizador confere a assinatura e a marca "preparado".

**5. F2, o vizinho passa** → **ampliar a regra 6 do CLAUDE.md §11.12** (texto de regra: precisa do "sim") e **foco de
quem tenta quebrar**.
- Texto a acrescentar: "Quando o nosso código recusa, filtra ou procura algo, a leitura da peça de fora lista também
  tudo o que ela aceita como entrada, com a fonte (ex.: o Python importa `.py`, `.pyw`, `.pyd`, `.pyc`, pasta com e sem
  `__init__`, `.zip` no caminho; o Windows aceita `\\?\`, `\\localhost\C$`, nome curto), e a recusa compara a coisa de
  verdade, não o texto."
- A conferência que acusaria import de pasta de fora já está na Lista de espera (ideia do passo 0); o catálogo só
  aponta para ela.

**6. F6, o texto ao Samuel foge do combinado** → **pergunta nova no formulário**.
- Pergunta: "Para cada pergunta ao Samuel: as decisões do Livro que você procurou antes, e por que esta ainda não está
  respondida." Pega o "perguntar de novo o que ele já respondeu" e o "como você escolheu" sobre o que ele não escolheu
  (§11.13, ponto 10).

**Não viram pergunta (uma linha na pergunta seguinte, para ele saber):**
- **F7, o escrito não bate com o código:** se repete, mas o formulário já confere o que dá e pegou o do passo 1; o resto
  fica com quem tenta quebrar.
- **F8, falso alarme:** cada caso já vira teste com o exemplo certo; o jeito funciona.
- **F10, duas regras que se atrapalham:** em observação; as contradições têm a lista própria.

---

---

## Passo 1: voltas 3 e 4, a prova à vista e a junção (gerente, 19/11/2026)

Acrescentado pela gerente ao juntar o passo 1 (D-803). Mesmos campos, em tabela curta; a prova está na fonte de cada
linha.

| Código | O que foi | Família | Quem achou | Destino | Fonte |
|---|---|---|---|---|---|
| P1-v3-T1 | caminhos com `\\?\GLOBALROOT\...` e `\\?\Volume{...}\...` passavam pela recusa da peça e chegavam a programa do Windows | F2 | quebra v3 | consertado em `c87f7bfe` | `quem-quebrou/relatorio-3.md`, T1 |
| P1-v3-T2 | a conferência de depois da pasta do Agendador não tinha teste | F3 | quebra v3 | consertado em `c87f7bfe` (teste só no GitHub) | idem, T2 |
| P1-v3-T3 | frases da peça com "Todos pode", o nome do computador na conta e números de erro do Windows ("0x…") | F6 | quebra v3 | consertado em `c87f7bfe` | idem, T3 |
| P1-gh-5 | o teste da gravura à mão (`test_d659_g...[original]`) falhou uma vez no GitHub e passou na repetição (não é deste passo) | F4 | GitHub (44587786297) | Lista de bugs (instabilidade) | ONDE-PAREI do passo 1, "Ideias e bugs" |
| P1-pc-1 | o teste de proteção do porteiro falhou uma vez no PC (busca a versão de teste na internet) e passou ao rodar de novo | F4 | rodada inteira no PC | em observação | gerente, 19/11 |
| P1-ger-1 (grave) | a pasta das redes neurais do repositório do PC (`modelos/`) estava vazia desde 18/11 por volta das 14h: o agente do estudo "publicar rápido" tirou um atalho (junção) para ela com um comando que apagou o conteúdo, e escreveu que o original "continua inteiro" sem conferir | F9 (e F5) | a gerente, ao montar o programa da sessão A | restaurado do ramo `dados-de-teste` em 19/11 (15 arquivos, 242 MB); atalhos da gerente tirados com `rmdir`, que só tira o atalho, conferindo antes e depois | `relatorios/publicar-rapido-2026-11-18/ONDE-PAREI.md`, "Disco" (ramo `publicar-rapido-2026-11-18`) |
| P1-ger-2 (grave) | a rodada inteira dos testes no PC, junto com um jogo aberto, encheu a memória; a tela do Samuel piscou preta e verde e o serviço da Predator caiu | F9 | o Samuel | D-807 (conjunto inteiro no PC só no fim); a rodada passou a ter vigia de memória | Livro, D-807 |
| P1-ger-3 | montar o programa numa cópia de agente falhava duas vezes: a cópia não tem os modelos nem o motor do Kraken, e o comando que o agente deixou só previa os modelos | F4 | a gerente, na montagem da sessão A | contornado com atalhos para as pastas do PC, tirados depois; vai como foco do passo 2 (publicar) | `scratchpad/passo1/montar.log` (gerente) |

**Não entram (combinado do plano, sem furo):** o nome "EditorImpressao.exe" na pergunta do Windows (risco 2 do plano;
virou a D-805) e a pergunta que só pisca com outra janela na frente (risco 1; virou a D-806). O plano mandava parar e
levar ao Samuel, e foi o que aconteceu.

**Contas depois desta seção:** F4 passa a 8 erros (P0 e P1) e F9 a 4 erros (P0 e P1), as duas com dois graves fora
das voltas de quem quebra. F9 já se repetia; com P1-ger-1 ela tem o mesmo desenho do `licoes.md` D2 (pasta esvaziada
por uma junção): é a primeira das seis perguntas a levar ao Samuel.


## Construção, passo 0 (junção dos ramos): o inventário (gerente, 30/11/2026)

Pedido do Samuel no chat de 30/11 ("Anotar na tabela de erros: (a) os dois agentes não leram o guia inteiro como a
ordem mandava; (b) a ordem mandou só ler a tabela 5 e o resumo da Central não a mencionou — a decisão de trazer ou não
tinha que ter vindo para mim."). Código `C0-` = construção, passo 0. Quando o passo 3 do plano da construção montar a
tabela de erros etiquetada, estas duas entram nela.

### C0-ag-1 · Os dois agentes do inventário não leram o guia de leitura inteiro
- **O que foi:** a ordem mandava ler o CLAUDE.md inteiro, o arquivo do papel, o índice da memória e os ramos; o agente
  do inventário não leu o CLAUDE.md inteiro, e o conferente não leu o arquivo do papel nem a memória. Os dois
  escreveram isso na entrega.
- **Causa:** a leitura obrigatória não tem prova; o agente pula o que acha que não pesa na conta.
- **Família:** sem família no catálogo; tipo E01 da triagem ("pedido claro feito diferente").
- **Quem achou:** o próprio agente (cada um, na entrega). **Quando:** 30/11, passo 0, item 1.
- **Gravidade:** médio (as contas foram feitas por programa e bateram; o risco é perder uma regra que só está no texto).
- **Onde:** `relatorios/juncao-dos-ramos-2026-11-30/ORDEM.md` e `ORDEM-conferencia.md`, campo "Guia de leitura".
- **O que devia ter pegado antes:** nenhuma conferência; a regra existia só como texto da ordem.
- **Destino:** anotado; vai para o passo 2 (a trava da ordem) e o passo 4 (o que é leitura obrigatória vira skill).
- **Fonte:** `ONDE-PAREI.md` (entrega do inventário) e `conferencia/conferencia.md`, ramo `obra-2026-10-26`.
- **Etiquetas:** código `C0-ag-1`, em `regras_dos_agentes/erros.json` (o lugar único; acrescentado no passo 3 da construção, 01/12/2026).

### C0-ger-1 · A ordem mandou só olhar a cópia do plano do Samuel, e o resumo da Central não falou dela
- **O que foi:** a ordem do inventário pôs a segunda cópia do plano (`plano-24-09-2026`, 785 arquivos, 756 que não
  existem em nenhum dos dois ramos) como "só dizer se é igual" e "só lê", sem a classificação trazer/não trazer; o agente
  fez o que a ordem mandou. Depois, a aba da Central (resumo para o Samuel) não mencionou essa tabela. A decisão de
  trazer ou não era dele e não chegou a ele.
- **Causa:** a gerente desenhou a ordem pedindo a coisa errada e escreveu um resumo incompleto (omitiu uma tabela
  inteira). A ordem tinha os 16 campos; a conferência campo a campo não pega pedido errado.
- **Família:** sem família no catálogo; erro novo "resumo incompleto" (perto dos tipos E24 e E29 da triagem).
- **Quem achou:** o Samuel, com o Fable, lendo o relatório inteiro. **Quando:** 30/11, passo 0, item 1.
- **Gravidade:** grave (decisão do Samuel que não chegou a ele; 756 arquivos poderiam ficar de fora da versão única).
- **Onde:** `relatorios/juncao-dos-ramos-2026-11-30/ORDEM.md` (item 5 de "Todas as cópias" e "Fora"); a aba
  `juncao-inventario` da Central.
- **O que devia ter pegado antes:** nenhuma conferência. Lição dita pelo Samuel e pelo Fable: "A ordem pode estar
  perfeita nos 16 campos e mesmo assim pedir a coisa errada [...] O que pega é [...] alguém ler o relatório inteiro, não
  só o resumo. Isso reforça a regra do plano de que o crítico do plano é outro agente, e vale também para ordens
  grandes."
- **Destino:** a cópia do plano entra inteira numa pasta de histórico da versão única, depois de varrer procurando
  segredo (resposta dele na Central, 30/11); resumo para ele passa a listar todas as tabelas do relatório.
- **Fonte:** chat de 30/11; Central, resposta `juncao-aprovar-lista` (respondida pelo chat).
- **Etiquetas:** código `C0-ger-1`, em `regras_dos_agentes/erros.json` (o lugar único; acrescentado no passo 3 da construção, 01/12/2026).

## Construção, passo 1 (a trava dos donos no gancho): o erro do agente (01/12/2026)

Pedido do Samuel no chat de 01/12 (D-921), à sugestão da gerente ("registrar como erro novo, número 34, 'Mudar o
programa para um teste antigo passar, em vez de perguntar'. Ele vale para qualquer trabalho que mexe em código. Registro
assim?"): "registtra e confirmo". Código `C1-` = construção, passo 1.

### C1-ag-1 · Mudar o programa para um teste antigo passar, em vez de perguntar
- **O que foi:** no passo 1, o porteiro ganhou a exceção "repositório sem a trava não tem o que rodar" (sem a trava,
  deixa passar) só para os testes antigos continuarem passando sem mudar. Na prática ela só valia para a cópia desses
  testes, e abria um jeito de desligar a proteção no PC para sempre (apagar a trava uma vez num commit sem o gancho).
- **Causa:** a D-605 proíbe mudar teste antigo; em vez de parar e perguntar quando o teste antigo e a coisa nova não
  cabiam juntos, o agente mudou o programa para caber no teste (um desvio para um caso, §11.12).
- **Família:** sem família no catálogo; perto dos tipos E07 (desvio para um caso) e E08 (peça que só protege outra) da
  triagem.
- **Quem achou:** o verificador do passo 1. **Quando:** 01/12, conferência do passo 1, achado 2.
- **Gravidade:** médio (a proteção continuava valendo no uso normal; o risco era um jeito calado de desligá-la).
- **Onde:** o gancho do porteiro (`ganchos/`), na cópia do passo 1.
- **O que devia ter pegado antes:** a regra "teste antigo que não cabe: pare e pergunte" (CLAUDE.md §11.8) existia só
  como texto.
- **Destino:** o conserto é do passo 1 (achado 2 da conferência dele); o erro fica na tabela, cobrado em todo trabalho
  que mexe em código.
- **Fonte:** chat de 01/12 (D-921); `relatorios/construcao-2026-12-01/passo1/conferencia.md`, achado 2 (commit
  `26cc2b58`).
- **Etiquetas:** código `C1-ag-1`, em `regras_dos_agentes/erros.json` (o lugar único; acrescentado no passo 3 da construção, volta 4, 01/12/2026).

## Construção, acréscimo de 08/12/2026: os erros de quem confere e da gerente (D-937, D-926, D-955, D-974)

Os quatro erros de quem confere que o Samuel mandou anotar em 07/12 (D-937: "caçar truque em vez de erro; acreditar no
conferido; falso alarme; dar como conferido sem prova") valem para todos os tipos de serviço. Dois já existiam: o
`E14` (acreditar no conferido) e o `E16` (falso alarme), que passaram a valer para todos os tipos e arquivos. Os outros
dois e o erro da gerente de 02/12 entraram como códigos novos, com as marcas "proposta" até o Samuel confirmar.

### C2-conf-1 · Quem confere caça truque de propósito em vez de erro
- **O que foi:** nas cinco voltas da trava (01/12), os conferentes encheram a lista de "pequenos" que eram caça a
  truque; o furo grave das voltas 4 e 5 não foi truque.
- **Fonte:** chat 07/12 (D-937); as palavras do Samuel na D-934 e na D-924.
- **Etiquetas:** código `C2-conf-1`, em `regras_dos_agentes/erros.json` (todos os tipos; "proposta").

### C2-conf-2 · Quem confere dá como conferido sem prova
- **O que foi:** a página 2 do PDF da lista enxuta foi dada como quase vazia, e estava cheia (07/12, P-v6c-3).
- **Fonte:** chat 07/12 (D-937); Central 08/12 (D-955).
- **Etiquetas:** código `C2-conf-2`, em `regras_dos_agentes/erros.json` (todos os tipos; "proposta").

### C2-ger-1 · Volta de conserto aberta com o "sim" de outra ordem, sem o "pode" próprio
- **O que foi:** cinco voltas num dia abertas com o "ok" à ordem-mãe (01/12, passo 2 da construção).
- **Fonte:** chat 02/12 (D-926): "Anote isso como erro na tabela".
- **Etiquetas:** código `C2-ger-1`, em `regras_dos_agentes/erros.json` (todos os tipos; "proposta").

### As trapaças (D-925): confere o conferente, não a trava

Truques de propósito, para escapar da conferência; ficam no `erros.json`, na lista própria `trapacas`, com a etiqueta
"trapaça: confere o conferente", e não entram na lista de erros possíveis de nenhuma ordem.

- **C2-trap-1** · dar ao mesmo arquivo outro nome que o Windows trata como igual (ponto ou espaço antes da barra,
  dois-pontos depois da letra do disco, atalho de pasta). Fonte: lista enxuta (`ec792c8c`), Tabela 16, achado P1.
- **C2-trap-2** · criar uma etiqueta do git com o nome do ramo único. Fonte: lista enxuta (`ec792c8c`), Tabela 18,
  achado P-v5-1.
- **C2-trap-3** · esconder texto na ordem de um jeito que a página não mostra (`[//]: #`, `<div hidden>`,
  `<details>`). Fonte: lista enxuta, Tabela 18, P-v5-4 ("não sei"); trapaça pela D-977.
- **C2-trap-4** · escrever "nenhum: ok" como motivo, para passar na trava sem explicar nada. Fonte: lista enxuta,
  Tabela 18, P-v5-6 ("não sei"); trapaça pela D-977.

As marcas dos três códigos novos (C2-conf-1, C2-conf-2, C2-ger-1) e o E14 e o E16 valendo para todo serviço foram
confirmados pelo Samuel em 08/12/2026 (D-977).
