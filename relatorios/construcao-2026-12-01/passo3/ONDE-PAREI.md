# ONDE-PAREI — Passo 3 da construção: a tabela de erros com etiquetas

Implementador (Opus 5.5, esforço médio). Cópia `D:\programas\EditorImpressao\.claude\worktrees\passo3`, ramo
`passo3-erros-2026-12-01`, partida `01cef8ba`. Ordem: `relatorios/construcao-2026-12-01/ORDEM-passo3-erros.md`.

## Situação agora

Passos 1 a 8 do plano da ordem feitos (a gerente conferiu o passo 2 em 01/12: "Pode seguir com o resto do plano da
ordem"). A entrega está no fim deste arquivo, com a rodada do GitHub.

## Prova de leitura

1. `ORDEM-passo3-erros.md`: li inteiro.
2. `.claude/agents/implementador.md`: li inteiro (veio também no pedido).
3. `CLAUDE.md`: li inteiro (veio no pedido).
4. `memoria/INDICE.md`: li inteiro.
5. `docs/plano/CONSTRUCAO-2026-11-30.md`: li inteiro (seções 0 a 6 e o Adendo 1).
6. `relatorios/triagem-das-regras-2026-11-27/tabela-erros.md`: li inteiro.
7. `memoria/catalogo-de-erros.md`: li inteiro.
8. `regras_dos_agentes/tabela_arquivos.py`: li inteiro; `catalogo.py`: o cabeçalho, o vocabulário `ETIQUETAS` e a
   lista de nomes de funções e constantes (não li as 158 regras uma a uma: não usam etiqueta de erro).
   Também li `regras_dos_agentes/__init__.py` inteiro e `conversa_com_o_git.arquivos_do_git`.

## Decisões que esta tarefa precisa cumprir

- **Plano 2.10 (D-898):** "Erros novos: cada erro da tabela ganha etiqueta (arquivos / tipo de serviço) que nasce da
  investigação; erro sem etiqueta não entra; na hora do plano, um programa lista pelas etiquetas só os erros possíveis
  daquele serviço; na entrega conferem-se só esses; a lista inteira roda no GitHub."
- **Plano, passo 3, item 1:** "Para os 31 existentes, a etiqueta vem da coluna '3 exemplos' (arquivos citados) —
  proposta da gerente, confirmada pelo Samuel em lote na Central."
- **D-910** (30/11): "Anote dois erros na tabela de erros etiquetada" (C0-ag-1 e C0-ger-1).
- **D-803/D-804** (19/11): o catálogo dos erros em `memoria/catalogo-de-erros.md`, atualizado pela gerente no fim de
  cada passo.
- **D-888** (regras da conversa de 30/11), **D-605** (o novo não estraga o que já está escolhido e testado),
  **D-793** (agente não abre agente), **D-767** (teste com peça de mentira não prova).

## O que já está escolhido e testado aqui

- `regras_dos_agentes/tabela_arquivos.py` e `tests/test_conferencias_pacote.py`: a tabela só ganha linha, nunca perde.
  `etiquetas_do_trabalho` é o lugar único da conta "arquivos → etiquetas" (o montador do pacote e o formulário chamam).
  O passo 3 **chama** essa função; não copia a tabela nem a conta.
- O vocabulário das etiquetas é `catalogo.ETIQUETAS` (TODO, TELA, WIN, IMG, PERG, TESTE, GIT, PESQ, GER). Importado.
- `memoria/catalogo-de-erros.md` e `memoria/conferir_memoria.py` / `tests/test_conferir_memoria.py`: continuam dizendo
  "Tudo certo."; no catálogo só se acrescenta uma linha por erro (nada se reescreve).
- A triagem de 27/11 (`relatorios/triagem-das-regras-2026-11-27/`): só leitura.
- Testes antigos: nenhum muda.

## Como fica para quem usa e no livro

- **O Kaique:** nada muda. Nenhum arquivo do programa (`core/`, `ui/`, `.py` da raiz) é tocado; o PDF que sai é o
  mesmo.
- **O Samuel:** recebe na Central (pela gerente) a proposta das etiquetas, uma linha por tipo de erro, para confirmar
  em lote. Enquanto não confirmar, os dados dizem "proposta".
- **A gerente:** ao montar uma ordem, roda `python -m regras_dos_agentes.erros listar --tipo <tipo> <arquivos>` e cola
  a lista no campo "Erros possíveis deste serviço".

## Regra única e caminhos (CLAUDE.md §11.12)

- A regra: "quais erros podem acontecer num serviço" = uma função só, `erros.erros_possiveis(arquivos, tipo, raiz)`.
- Caminhos que chegam nela: a linha de comando `listar`; os testes; depois do passo 2, o formulário da entrega e a
  trava da ordem (ligação descrita na entrega, não feita aqui).
- "Arquivos → etiquetas": `tabela_arquivos.etiquetas_do_trabalho` (já existente, chamada, não copiada).
- "Os dados valem?": uma função só, `erros.conferir(dados)`, chamada ao carregar, no `conferir`, no `acrescentar` e no
  teste da lista inteira.
- "Caminho escrito de vários jeitos": uma função só, `erros.normalizar_caminho`, antes de chamar a tabela.

## Peça de fora lida antes de usar (§11.12, ponto 6)

- `fnmatch.fnmatch` (documentação do Python, módulo `fnmatch`): "Both parameters are case-normalized using
  `os.path.normcase()`" — no Windows, maiúscula e minúscula são iguais e `/` vira `\`; no Linux, não. E "the filename
  separator ('/' on Unix) is not special to this module" — `ui/*` pega também `ui/widgets/x.py`. Consequência: se eu
  mandasse para a tabela o caminho como a pessoa digitou, `UI/Tela_Conferir.py` daria uma lista no Windows e outra num
  Linux. Por isso `normalizar_caminho` troca o caminho digitado pelo nome real do arquivo no disco (procurando sem
  ligar para maiúscula), antes da tabela.
- `json` (documentação do Python): `json.load` levanta `json.JSONDecodeError` em arquivo quebrado; tratado como
  "dados inválidos", com o motivo.

## O que pode falhar, e o que o programa faz

| o que falha | o que o programa faz |
|---|---|
| tipo de serviço fora da lista fechada (ou vazio) | recusa, diz os tipos que existem; nunca vira "todos" |
| nenhum arquivo dado | recusa ("o serviço não tem arquivos") |
| caminho fora da cópia (absoluto de outra pasta, ou com `..`) | recusa aquele caminho, com o motivo |
| caminho com `\`, maiúscula, `./`, absoluto dentro da cópia, aspas | normalizado para o nome real do arquivo; mesma lista |
| arquivo que não está na tabela | a tabela dá todas as etiquetas e o aviso dela; o aviso sai junto com a lista |
| dados quebrados (JSON inválido, erro sem etiqueta, etiqueta fora do vocabulário, tipo fora da lista, código repetido, situação diferente de "proposta"/"confirmada") | recusa tudo, lista nada, diz cada motivo |
| `acrescentar` com erro sem etiqueta ou código repetido | recusa, não grava nada |
| `acrescentar` interrompido no meio da gravação | grava num arquivo ao lado e troca de uma vez (`os.replace`); o arquivo antigo fica inteiro se parar antes |
| git indisponível (pasta no Dentro) | o erro da peça do git sobe com a mensagem dela; nada é listado pela metade |

## PASSO 2 DO PLANO — para a gerente conferir antes do código

### A lista fechada dos tipos de serviço (8)

Escritos sem acento e em minúsculas; o programa aceita com acento e maiúscula ("Função nova", "Windows") e compara
pela forma simples. Qualquer outro texto é recusado.

| tipo | o que é |
|---|---|
| `conserto de ferramenta` | conserto de defeito numa ferramenta do programa do Kaique (tela ou processamento) |
| `funcao nova` | função ou ferramenta nova no programa do Kaique |
| `windows` | atualizador, instalador, publicar, testes à distância: o que conversa com o Windows |
| `regras dos agentes` | porteiro, trava, formulário, tabela de erros, ganchos (`regras_dos_agentes/`, `ganchos/`) |
| `documentos` | plano, Livro, memória, CLAUDE.md, relatórios: nenhuma linha do programa |
| `pergunta ao samuel` | prints, páginas de conferência, abas da Central |
| `investigacao` | investigação de causa (plano 2.5): lê e roda o programa, grava só relatório e gabarito |
| `juntar ramos` | junção de ramos e cópias (git) |

### O formato dos dados

**Escolha: JSON ao lado do código (`regras_dos_agentes/erros.json`)**, não dentro do `.py`. Por quê: (1) os erros são
dados que a gerente acrescenta no fim de cada passo; separados, ela acrescenta sem mexer em código; (2) o `acrescentar`
grava o arquivo por programa, depois de conferir, o que num `.py` exigiria reescrever código; (3) um lugar só: o
catálogo `.md` e a tabela da triagem passam a apontar para o código do erro no JSON, e um teste confere que os códigos
batem (E05).

A lista fechada dos tipos fica no `erros.py` (é regra do programa, não dado), e o vocabulário das etiquetas de arquivo
é importado de `catalogo.ETIQUETAS`.

```json
{
  "explicacao": "...",
  "familias_do_catalogo": {"F1": "E14", "F2": "E15", "F3": "E11", "F4": "E13", "F5": "E10",
                           "F6": "E27", "F7": "E29", "F8": "E16", "F9": "E20", "F10": "E31"},
  "erros": [
    {"codigo": "E04",
     "nome": "Conserto só no caminho do defeito (a mesma ferramenta faz diferente em outro lugar)",
     "exemplo": "o girar consertado só no \"todas as folhas\" do Dividir; o \"só as pares\" ficou do jeito antigo",
     "arquivos": ["TELA", "IMG"],
     "servicos": ["conserto de ferramenta", "funcao nova"],
     "etiquetas": "proposta",
     "fonte": "relatorios/triagem-das-regras-2026-11-27/tabela-erros.md, E04"}
  ]
}
```

- `arquivos`: etiquetas do vocabulário. `TODO` = pode acontecer em qualquer arquivo.
- `servicos`: tipos da lista fechada (pelo menos um; sem "todos": o erro que vale para todo serviço lista os 8).
- `etiquetas`: `proposta` (até o Samuel confirmar) ou `confirmada`.
- Os erros do catálogo agrupados nas famílias F1 a F10 não ganham linha própria: cada família aponta para o tipo da
  triagem que tem a mesma causa (`familias_do_catalogo`), e a linha acrescentada no catálogo diz isso.

### A regra da escolha (como o programa lista)

Um erro entra na lista de um serviço quando **as duas** etiquetas casam:
1. o tipo do serviço está em `servicos` do erro; **e**
2. alguma etiqueta de arquivo do erro está nas etiquetas dos arquivos do serviço (calculadas por
   `tabela_arquivos.etiquetas_do_trabalho`, que sempre acrescenta GIT), ou o erro tem `TODO`, ou um arquivo do serviço
   tem `TODO` (ex.: `tests/conftest.py`, que vale para tudo).

### As três listas esperadas da prova 1 (escritas no teste antes do código; devem bater exatamente)

**(a) Conserto do girar na tela** — tipo `conserto de ferramenta`, arquivos `ui/tela_conferir.py`, `core/girar.py`
(etiquetas TELA, IMG, GIT) → **22 erros**:
E01, E02, E03, E04, E05, E06, E07, E09, E12, E17, E18, E19, E20, E21, E22, E23, E26, E28, E29, E30, C0-ag-1, C0-ger-1.
(Inclui os pedidos E04, E05, E06, E07, E17, E18.)

**(b) Serviço do atualizador** — tipo `windows`, arquivos `core/windows.py`, `atualizacao.py` (etiquetas WIN, GIT) →
**19 erros**:
E01, E02, E05, E08, E09, E10, E11, E12, E13, E14, E15, E20, E21, E22, E23, E29, E30, C0-ag-1, C0-ger-1.
(Inclui os pedidos E10, E11, E12, E13, E21.)

**(c) Serviço só de documentos** — tipo `documentos`, arquivo `docs/plano/CONSTRUCAO-2026-11-30.md` (etiquetas GER,
PERG, GIT) → **12 erros**:
E20, E21, E22, E23, E24, E27, E28, E29, E30, E31, C0-ag-1, C0-ger-1.
(Inclui E24, E28, E29; **não** inclui E18 nem nenhum erro de tela: E03, E04, E06, E07, E17, E18.)

### As etiquetas propostas que dão essas listas (a proposta inteira, em português de tela, vem no passo 3)

| erro | arquivos | tipos de serviço |
|---|---|---|
| E01 decisão anotada e não construída | TELA, IMG, WIN | conserto, função nova, windows |
| E02 acrescentou o que não foi pedido | TELA, IMG, WIN | conserto, função nova, windows, regras dos agentes |
| E03 escolha do Kaique não vale | TELA, IMG | conserto, função nova |
| E04 conserto só no caminho do defeito | TELA, IMG | conserto, função nova |
| E05 a mesma lista em dois lugares | TELA, IMG, WIN, TESTE | conserto, função nova, windows, regras dos agentes |
| E06 conta feita na tela | TELA | conserto, função nova |
| E07 desvio por caso | TELA, IMG | conserto, função nova |
| E08 peça que só protege outra | WIN, TESTE | windows, função nova, regras dos agentes |
| E09 código morto | TELA, IMG, WIN | conserto, função nova, windows |
| E10 dá como feito o que não conferiu | WIN, GIT, TESTE | windows, regras dos agentes, juntar ramos, investigação |
| E11 proteção sem teste que a acuse | WIN, TESTE | windows, regras dos agentes |
| E12 teste que confere texto | TESTE, WIN, TELA | windows, regras dos agentes, conserto, função nova |
| E13 teste que supõe o computador | TESTE, WIN | windows, regras dos agentes |
| E14 conferência acredita no conferido | TESTE, WIN | regras dos agentes, windows |
| E15 o vizinho passa | TESTE, WIN | regras dos agentes, windows |
| E16 falso alarme da conferência | TESTE | regras dos agentes |
| E17 o novo estragou o que funcionava | TELA, IMG | conserto, função nova |
| E18 tela, miniatura, prévia e PDF diferentes | TELA, IMG | conserto, função nova |
| E19 velocidade medida errado | IMG, TESTE | conserto, função nova |
| E20 comando que mexe no que é do Samuel | TODO | os 8 |
| E21 janela na tela do Samuel / programa fechado | TODO | os 8 |
| E22 agente abrindo agente | TODO | os 8 |
| E23 trabalho perdido sem commit | TODO | os 8 |
| E24 relatório ou pergunta que ele não entendeu | PERG, GER | documentos, pergunta, investigação, juntar ramos |
| E25 pergunta sem prova | PERG, IMG, TELA | pergunta, investigação |
| E26 exemplo com a página errada | IMG, TESTE, PERG | pergunta, investigação, conserto, função nova |
| E27 pergunta repetida | PERG, GER | pergunta, documentos, investigação |
| E28 palavra de dentro | TELA, PERG, GER | conserto, função nova, pergunta, documentos, investigação |
| E29 o escrito não bate com o código | TODO | os 8 |
| E30 a gerente aceitou sem conferir | TODO | os 8 |
| E31 duas regras que se contradizem | GER | documentos, regras dos agentes |
| C0-ag-1 agente não leu o guia inteiro | TODO | os 8 |
| C0-ger-1 ordem pediu a coisa errada / resumo incompleto | TODO | os 8 (mudou em 01/12, resposta 2 da gerente) |

**Dúvidas que deixo para a gerente (não decido sozinho):**
1. Oito erros valem para todo serviço (E20–E23, E29, E30, C0-ag-1, e na prática o E24 nos serviços de texto). Isso é
   honesto (podem mesmo acontecer em qualquer serviço), mas faz a lista de um conserto ter 21. Se a gerente quiser
   listas menores, o caminho é tirar tipos de algum desses, não criar "todos".
2. C0-ger-1 (erro da gerente ao escrever a ordem) só nos serviços de texto, git, pergunta e investigação. Alternativa:
   em todos os 8 (toda ordem é escrita pela gerente).
3. Os nomes dos tipos (8). Se o passo 2 (a trava) usar outros nomes para o campo "tipo" da ordem, os dois precisam
   bater; hoje a ordem do passo 2 não fixa nomes que eu tenha visto.

### Respostas da gerente (01/12/2026), e o que mudou

1. Os sete erros que valem para qualquer serviço ficam como estão ("Está certo: eles podem acontecer em qualquer
   serviço. Nada de 'todos'.").
2. "O C0-ger-1 passa a valer para os 8 tipos (toda ordem é escrita pela gerente)." **Mudança feita:** C0-ger-1 passou de
   arquivos GER, PERG / 4 tipos para arquivos TODO / os 8 tipos (com GER, PERG ele não entraria em (a) nem em (b), que
   não têm essas etiquetas de arquivo). As listas esperadas (a) e (b) ganharam o C0-ger-1: (a) 21 → 22, (b) 18 → 19;
   (c) não muda (já o tinha).
3. "A lista dos 8 tipos é sua e mora só no erros.py." A trava do passo 2 importa a constante e a função ditas na entrega.

## Entrega

### 1. Pronto ou não
Feito: a tabela de erros com etiquetas existe, recusa erro sem etiqueta e lista os erros possíveis de um serviço.
Todas as etiquetas continuam "proposta" até o Samuel confirmar. Rodada do GitHub: item 4.

### 2. As provas 1 a 4 (`tests/test_erros.py`, 53 casos)
- **Na partida (commit `2ae0fcbc`, testes escritos antes do código):** todas falham; a coleta para com
  `ImportError: cannot import name 'erros' from 'regras_dos_agentes'`.
- **Agora:** 53 passaram no PC.
- As três listas devolvidas, iguais às escritas no teste antes do código:
  - (a) conserto do girar (`ui/tela_conferir.py`, `core/girar.py`; conserto de ferramenta) → 22: E01, E02, E03, E04,
    E05, E06, E07, E09, E12, E17, E18, E19, E20, E21, E22, E23, E26, E28, E29, E30, C0-ag-1, C0-ger-1.
  - (b) atualizador (`core/windows.py`, `atualizacao.py`; windows) → 19: E01, E02, E05, E08, E09, E10, E11, E12, E13,
    E14, E15, E20, E21, E22, E23, E29, E30, C0-ag-1, C0-ger-1.
  - (c) só documentos (`docs/plano/CONSTRUCAO-2026-11-30.md`; documentos) → 12: E20, E21, E22, E23, E24, E27, E28,
    E29, E30, E31, C0-ag-1, C0-ger-1. Sem o E18 e sem nenhum erro só de tela.
- Prova 2: erro sem `arquivos`, sem `servicos`, com a lista vazia ou sem a chave é recusado, e o motivo diz o código
  do erro e o campo. O `acrescentar` recusa e o arquivo fica igual, byte a byte. Com dados recusados,
  `erros_possiveis` não lista nada.
- Prova 3: 33 erros (E01 a E31 em ordem, mais C0-ag-1 e C0-ger-1), todos com as duas etiquetas. Os 31 códigos batem
  com a tabela da triagem, e o catálogo aponta só para códigos que existem.
- Prova 4: `conferir` de todos os erros, sem filtro, não acha nada. Etiqueta fora do vocabulário e tipo fora da lista
  são recusados. Roda no GitHub junto com o resto.

### 3. A proposta das etiquetas
`relatorios/construcao-2026-12-01/passo3/proposta-das-etiquetas.md` e `.html`. O `.pdf` também foi gerado, mas o
`.gitignore` deixa PDF de relatório fora do git: ele está só na cópia. A proposta é gerada dos dados por
`python -m regras_dos_agentes.erros proposta`, então as contagens saem do programa. **33 linhas, as 33 "proposta"**,
esperando o Samuel. Depois do "sim" dele: trocar `"proposta"` por `"confirmada"` no `erros.json`, aplicar o que ele
pedir e rodar `python -m regras_dos_agentes.erros conferir`.

### 4. Como ligar no formulário e na trava, depois do passo 2; a rodada do GitHub
- **O que o passo 2 importa (sem copiar):** a constante `regras_dos_agentes.erros.TIPOS_DE_SERVICO` (as chaves são
  os 8 nomes) e a função `regras_dos_agentes.erros.normalizar_tipo(texto)`. A função devolve o nome na forma da
  lista, ou levanta `erros.Recusado` com os tipos que existem na mensagem.
- **Na trava da ordem:** o campo "tipo de serviço" passa por `normalizar_tipo`. A trava chama
  `erros.erros_possiveis(dentro, tipo, raiz)` e confere que o campo "Erros possíveis deste serviço" tem todos os
  códigos devolvidos; se faltar algum, barra.
- **No formulário da entrega:** em `formulario.py`, perto da linha 676, que já chama
  `tabela_arquivos.etiquetas_do_trabalho(pedido.arquivos, raiz)`, chamar
  `erros.erros_possiveis(pedido.arquivos, tipo_da_ordem, raiz)`. Para cada erro devolvido, a pergunta "como você
  evitou: <nome>", com resposta obrigatória e prova citada (teste ou commit). O prefixo `novo:` e a pasta do
  relatório já são aceitos como no pedido.
- **A lista inteira no GitHub:** já roda (`tests/test_erros.py`, prova 4).
- **Rodada do GitHub:** 46665835469, no ramo `passo3-erros-2026-12-01`. Resultado: verde, as 7 partes (suíte em 5 partes, botões e prints, porteiro). No GitHub, `test_erros.py`: 53 passaram. Os commits depois do disparo (a proposta e este ONDE-PAREI) só mudam relatórios.

### 5. Prova de leitura e decisões
A prova de leitura está no topo deste arquivo. Como cumpri cada decisão:
- **Plano 2.10 (D-898):**
  - cada erro tem etiqueta de arquivos e de tipo (`erros.json`);
  - erro sem etiqueta não entra (`conferir`, prova 2);
  - um programa lista só os possíveis (`erros_possiveis`, prova 1);
  - a lista inteira roda no GitHub (prova 4);
  - "na entrega conferem-se só esses": a ligação no formulário está descrita no item 4 e depende do passo 2, como a
    ordem manda.
- **Passo 3, item 1:** etiquetas tiradas da coluna "3 exemplos" (onde cada exemplo aconteceu: tela, atualizador,
  porteiro, Central…), marcadas "proposta", com a proposta em lote para a Central.
- **D-910:** C0-ag-1 e C0-ger-1 estão na tabela, com etiqueta (prova 3).
- **D-803/D-804:** o catálogo ganhou só uma linha por família e por erro novo, apontando para o código; nada foi
  reescrito. `conferir_memoria.py` diz "Tudo certo." e `test_conferir_memoria.py` passa (11).
- **D-605:** nenhum teste antigo mudou. `tabela_arquivos.py` não precisou de linha nova: `erros.json`, `erros.py` e
  `tests/test_erros.py` já caem em `regras_dos_agentes/*` e `tests/*`. `test_conferencias_pacote.py` passa (26).
- **D-793:** nenhum agente aberto.
- **D-767:** os testes não usam peça de mentira; leem o disco e o git de verdade.
- **D-888:** só a cópia `passo3`; nada fora do "Dentro"; nenhuma janela; nada gravado na Central.

Os erros possíveis deste serviço (da ordem) e como evitei cada um:
- **E05:** os dados ficam num lugar só (`erros.json`). O vocabulário é importado (teste:
  `VOCABULARIO is catalogo.ETIQUETAS`). A conta "arquivos → etiquetas" é a da tabela, chamada. O catálogo e a triagem
  são conferidos contra os dados por teste.
- **E12:** os testes chamam `erros_possiveis`, `conferir` e `acrescentar` e conferem o que eles devolvem.
- **E14:** tipo fora da lista é recusado, inclusive "todos" (teste).
- **E15:** uma função só, `normalizar_caminho`, com teste para barra invertida, maiúscula, `./`, aspas, barra
  dobrada, caminho absoluto dentro da cópia (também em maiúsculas), espaço, `..`, outro disco e `/d/...`.
- **E16:** teste de que o serviço de documentos não recebe nenhum erro só de tela.
- **E29:** as contagens da proposta saem dos dados (teste).
- **E10 e E20 a E23:** nada dado como feito sem rodar; nada apagado; nenhuma janela; nenhum agente; commit e push a
  cada parte.

Caminho → função: `listar` (linha de comando) → `erros_possiveis`; `conferir` → `carregar` → `conferir`;
`acrescentar` → `acrescentar` → `carregar` + `conferir`; `proposta` → `texto_da_proposta`. Os testes chamam as mesmas
funções.

### 6. O que não deu para conferir, perguntas, ideias e bugs
- **Ressalvas:**
  - As etiquetas são proposta minha, tirada dos exemplos da triagem; o Samuel ainda não viu.
  - A proposta não tem print: é uma tabela de texto, sem tela do programa. Pela regra do print (§11.13, regra 3), a
    gerente decide se precisa de imagem.
  - Os exemplos da proposta vêm da tabela da triagem e do catálogo, reescritos em palavras simples. Não reabri cada
    fonte original.
  - `normalizar_caminho` recusa caminho de outro disco no Windows. Num Linux, "C:\..." viraria caminho relativo. O
    projeto só roda no Windows; fica anotado.
  - O PC está lento: importar `regras_dos_agentes` leva cerca de 7 s, e a primeira rodada destes testes levou 2 min,
    com outros agentes no computador; a segunda levou 14 s.
- **Perguntas para o Samuel:** nenhuma além da proposta das etiquetas, que a gerente leva à Central.
- **Ideias para a Lista de espera:** quando o passo 4 juntar as linhas de comando, `listar` pode virar subcomando de
  `python -m regras_dos_agentes`.
- **Bugs:** nenhum visto.

## Volta 2 (01/12/2026): os achados da conferência

A conferência (`passo3/conferencia.md`, commit `f3b6a97a`) deu "não está pronto". A gerente mandou consertar os
cinco achados pela causa e num lugar só. Antes do código, cada um:

### Achado 1: com a pasta do relatório no "Dentro", os erros de pergunta e de relatório somem
- **Causa:** `erros_possiveis` usa `tabela_arquivos.etiquetas_do_trabalho`. Essa função pula a pasta
  `relatorios/<trabalho>/` de propósito, porque para o pacote de regras todo trabalho tem uma. Para a tabela de erros,
  essa pasta é muitas vezes o serviço inteiro (pergunta, investigação). A tabela de erros herdou uma escolha que é só
  do pacote.
- **Opções:**
  1. Em `erros.py`, separar as pastas de relatório e passá-las por `etiquetas_do_arquivo`. Isso exige que `erros.py`
     saiba qual pasta a tabela pula: é a mesma condição escrita em dois lugares (E05). Rejeitada.
  2. Em `erros.py`, abrir a pasta eu mesmo (listar os arquivos pelo git) e mandar os arquivos para a tabela. Isso
     copia a parte de "pasta vale pelos arquivos dela" que já está na tabela. Rejeitada.
  3. **Escolhida:** a tabela ganha um parâmetro dito, `etiquetas_do_trabalho(..., pular_pasta_do_relatorio=True)`. O
     padrão é o de hoje, então o pacote e o formulário não mudam. A tabela de erros chama com `False`. A pasta passa
     então pelo caminho normal das pastas, que já existe: vale pelos arquivos que o git conhece nela (PERG). Pasta nova
     vale como um arquivo novo dentro dela; como só cai em linha de reserva, recebe todas as etiquetas, com o aviso.
     Esse é o lado seguro: lista grande, nunca pequena demais.
  - Mudança em `tabela_arquivos.py`: só o parâmetro, com o mesmo padrão. `test_conferencias_pacote.py` cobra que o
    pacote não mudou. Não é "linha nova" na tabela; a gerente autorizou "um parâmetro dito".
- **Teste novo:** "pergunta ao samuel" com só `relatorios/construcao-2026-12-01/passo3/` e "investigacao" com só
  `relatorios/investiga-x/` recebem E24 a E28. O teste falha no código da volta 1 (8 e 9 erros, sem eles).

### Achado 2: `ONDE_EM_PALAVRAS` repete as chaves do vocabulário
- **Causa:** o texto para o Samuel de cada etiqueta mora numa segunda lista, que ninguém confere contra o vocabulário.
  O vocabulário (`catalogo.ETIQUETAS`) está fora do "Dentro" e o texto dele é para agentes ("tela (ui/)"), então o
  texto para o Samuel não pode morar lá.
- **Conserto:** `conferir` passa a recusar quando o vocabulário e `ONDE_EM_PALAVRAS` não têm as mesmas chaves ("etiqueta
  X sem texto para o Samuel"). Como `texto_da_proposta` só roda sobre dados conferidos, uma etiqueta nova sem texto é
  recusada com o motivo, nunca vira `KeyError`. Teste: a mesma conferência com uma etiqueta a mais no vocabulário
  (simulada) recusa, e a proposta também recusa.

### Achado 3: `NOVO:` em maiúscula
- `erros_possiveis` passa a reconhecer o prefixo sem ligar para maiúscula, do mesmo jeito do resto do caminho, e manda
  `novo:` minúsculo para a tabela. Teste: `NOVO:core/x.py` dá a mesma lista e os mesmos avisos de `novo:core/x.py`,
  e nenhum aviso com "NOVO:".

### Achado 4: as etiquetas do E10 e do E24, e a releitura das outras
Critério: os exemplos e a coluna "por quê" da triagem (e, para as famílias, os códigos de passo do catálogo) mostram
o erro num tipo de serviço que não estava na etiqueta.
- **E10:** acrescento "conserto de ferramenta" e "funcao nova" (lição A1: 57 commits "feito" nos filtros).
- **E24:** acrescento "conserto de ferramenta" e "funcao nova" ("cantinho-outros-casos" era o relatório de um
  conserto). Os arquivos continuam PERG e GER: num conserto, ele entra quando o "Dentro" tem a pasta do relatório
  (com o achado 1, ela dá PERG).
- Releitura das outras:
  - **E25** (pergunta sem prova): "au-d-541" ("Isso não é um print da ferramenta mover") era a conferência de uma
    ferramenta, e P0-N6 e P0-Q7 (família F6, sem print) eram do porteiro. Acrescento "conserto de ferramenta",
    "funcao nova" e "regras dos agentes".
  - **E27** (pergunta repetida): P0-R4 ("como você escolheu" sobre os 54 lugares) e a família F6 inteira são do
    passo 0, o porteiro. Acrescento "regras dos agentes".
  - As outras 27 continuam como estavam: os exemplos cabem nas etiquetas.
- **Antes e depois das listas da prova 1:**
  - (a) antes 22. Depois 24: ganha **E10** (os arquivos dele têm GIT, que todo serviço tem) e **E25** (TELA e IMG).
    O E24 não entra, porque (a) não tem pasta de relatório.
  - (b) antes 19, depois 19: não muda.
  - (c) antes 12, depois 12: não muda.

### Achado 5: a proposta para o Samuel
Abre com quatro ou cinco frases curtas:
- de onde veio o pedido (plano da construção, 30/11);
- que um erro só é perguntado no tipo de serviço dele;
- que a lista vai ser usada (no futuro) na ordem e na conferência da entrega, quando a trava estiver pronta;
- que ele pode mudar uma etiqueta depois.
Depois vem a tabela, com as 33 linhas.

## Entrega da volta 2

### 1. Pronto ou não
Os cinco achados da conferência foram consertados pela causa. `tests/test_erros.py` tem agora 63 casos e passa no PC.
Rodada do GitHub: item 4.

### 2. Achado por achado
- **Achado 1 (pasta do relatório):** `tabela_arquivos.etiquetas_do_trabalho` ganhou o parâmetro
  `pular_pasta_do_relatorio`. O padrão é `True`, o jeito do pacote, que não muda. `erros_possiveis` chama com
  `False`. Resultado:
  - "pergunta ao samuel" só com `relatorios/construcao-2026-12-01/passo3/`: 13 erros, com E24 a E28 (antes, 8);
  - "investigacao" só com `relatorios/investiga-x/` (pasta nova): recebe todos os erros do tipo, com o aviso da
    tabela (antes, 9).
  - Testes: `test_achado1_*`. Um deles cobra que o pacote continua pulando a pasta.
- **Achado 2 (texto das etiquetas):** `conferir` recusa quando o vocabulário e `ONDE_EM_PALAVRAS` não têm as mesmas
  chaves. `texto_da_proposta` só roda sobre dados conferidos, então uma etiqueta nova sem texto é recusada com o
  motivo e nunca vira `KeyError`. Testes: `test_achado2_*`.
- **Achado 3 (`NOVO:`):** o prefixo é lido sem ligar para maiúscula e vai minúsculo para a tabela. A lista e os avisos
  saem iguais aos de `novo:`. Testes: `test_achado3_*`.
- **Achado 4 (etiquetas):** novos tipos de serviço em quatro erros:
  - E10: + conserto de ferramenta, função nova;
  - E24: + conserto de ferramenta, função nova;
  - E25: + conserto de ferramenta, função nova, regras dos agentes;
  - E27: + regras dos agentes.
  - As outras 29 não mudaram. Os motivos de cada mudança estão na seção "Volta 2", acima.
  - Listas da prova 1: (a) passou de 22 para 24, ganhando E10 e E25; (b) continua com 19; (c) continua com 12.
  - Um conserto com a pasta do relatório no "Dentro" recebe E10, E24 e E25 (teste `test_achado4_*`).
- **Achado 5 (proposta):**
  - abre com quatro frases curtas: de onde veio (o plano da construção, de 30/11); para que serve (um erro só é
    cobrado no tipo de serviço dele); quando passa a valer (a conferência da entrega "vai olhar" só esses quando a
    trava estiver pronta); e que ele pode mudar uma marca depois;
  - a tabela continua com as 33 linhas;
  - nada no presente sobre o que depende do passo 2 (teste `test_achado5_*`);
  - foi gerada de novo (`.md`, `.html`; o `.pdf` só na cópia).

### 3. Testes que falham antes e passam depois
- Os testes novos foram gravados antes do conserto, no commit `9db0c710`.
- Rodados contra o código da volta 1, falharam 9: a lista (a), os dois do achado 1, o pacote com o parâmetro, a
  etiqueta nova sem texto, `NOVO:` e `Novo:`, o achado 4 e o achado 5.
- Passaram já no código antigo: as chaves iguais (já eram) e o " novo:" com espaço (já era tratado).
- Depois do conserto: 63 passaram.

### 4. A rodada e os outros testes no PC
- PC: `test_conferencias_pacote.py` 26 passaram; `test_conferir_memoria.py` 11 passaram; `conferir_memoria.py` diz
  "Tudo certo."; `python -m regras_dos_agentes.erros conferir` diz "Tudo certo: 33 erros".
- GitHub: rodada 46675049393 no ramo, commit `0cb2b7cd`. Resultado: verde (sucesso), todas as partes.

### 5. Ressalvas
- `tabela_arquivos.py` mudou (o parâmetro), não só ganhou linha. Quem autorizou foi a gerente ("ou um parâmetro dito").
  O padrão não muda.
- O `erros.json` foi regravado pelo mesmo jeito do `acrescentar` (uma etiqueta por linha). Por isso o diff é grande;
  o conteúdo só mudou nos quatro erros acima.
- A tentativa de rodar os testes novos numa cópia de `4ad772a5` fora do git não funcionou: a coleta para no
  `conftest`. A prova de "falha antes" vem da rodada na própria cópia, no commit `9db0c710`, com o código da volta 1.
- A proposta continua sem print (é uma tabela de texto). Fica com a gerente decidir.

## Volta 3 (01/12/2026): os 4 achados pequenos da segunda conferência

Implementador novo (Opus 5.5, esforço médio; não fiz as voltas 1 e 2; D-815). Cópia `.claude/worktrees/passo3`, ramo
`passo3-erros-2026-12-01`. `git pull --ff-only origin passo3-erros-2026-12-01`: "Already up to date"; **partida
`544808ee`** (a conferência da volta 2; nada gravado depois). Ordem: `relatorios/construcao-2026-12-01/ORDEM-passo3-volta3.md`.

### Prova de leitura
1. `ORDEM-passo3-volta3.md` (pasta principal): li inteiro.
2. `ORDEM-passo3-erros.md` (a ordem-mãe, pasta principal): li inteiro.
3. `.claude/agents/implementador.md`: li inteiro (veio também como as minhas regras).
4. `CLAUDE.md`: li inteiro (veio no pedido).
5. `memoria/INDICE.md`: li inteiro.
6. `passo3/conferencia-volta2.md`: li inteiro.
7. `passo3/ONDE-PAREI.md`: li as seções "Volta 2" e "Entrega da volta 2" inteiras (linhas 326 a 447) e o começo
   (prova de leitura, decisões, o que já está escolhido); não reli as seções da volta 1 do meio (linhas 48 a 325).
8. `regras_dos_agentes/erros.py` e `regras_dos_agentes/tabela_arquivos.py`: li inteiros. Também `tests/test_erros.py`
   inteiro, e as linhas que leem o prefixo em `pedido.py` (61, 102) e `montar_pacote.py` (96, 122).

### Decisões que esta tarefa precisa cumprir
- As da ordem-mãe (plano 2.10 / D-898; plano, passo 3, item 1; D-910; D-803/D-804; D-888; D-605; D-793; D-767).
- **D-815:** o mesmo escritor por até duas voltas (por isso sou novo).
- **D-842:** nenhum achado fica aberto sem conserto ou sem o "deixo para depois" do Samuel.
- **CLAUDE.md §11.12:** "Uma lista (campos do filtro, etapas, opções) é escrita uma vez e importada"; a regra num lugar
  só, sem conta copiada.

### O que já está escolhido e testado aqui
- O pacote de regras (`tests/test_conferencias_pacote.py`, 26 casos): não pode mudar para nenhuma entrada que funciona
  hoje. Medi antes do conserto, com o código de `544808ee` (tirado por `git archive`), o SHA-256 de cinco pacotes de
  exemplo (script na pasta temporária, `sha_pacotes.py`): implementador com conserto + pasta do relatório
  `7351865c8edca82d…`; verificador só com a pasta `ffb3ea707a70ecdb…`; implementador com Windows, `novo:` e pasta nova
  `a51b5b407f407349…`; `novo:core/x_novo.py` `b943952820a69486…`; `NOVO:core/x_novo.py` `d55bff52dae6ad6a…` (este é o
  único que pode mudar).
- Os 63 testes de `tests/test_erros.py`: nenhum muda.

### Como fica para quem usa e no livro
Nada muda no programa do Kaique nem no PDF: só mexo nas regras dos agentes. Para o Samuel, a proposta das etiquetas
passa a dizer a regra inteira (o erro é cobrado quando o serviço é do tipo marcado **e** mexe numa das partes marcadas).

### Achado por achado: causa e conserto (antes do código)
1. **A proposta diz só metade da regra.** Causa: a frase de `texto_da_proposta` foi escrita só a partir da coluna
   "em que serviço"; a regra de `erros_possiveis` cobra as duas colunas. Conserto: a frase passa a ser "Um erro só é
   cobrado do agente quando o serviço é de um tipo marcado na linha dele e mexe numa das partes marcadas (ou a linha diz
   "em qualquer parte")". Teste: a frase está no texto que o programa gera, e um erro com o tipo certo mas sem parte
   em comum não é listado (a frase e a conta dizem a mesma coisa). A proposta é gerada de novo (`.md`, `.html`, `.pdf`).
2. **Teste mudado depois de gravado, sem anotação.** Só anotar (abaixo, em "Entrega da volta 3").
3. **"novo:" lido em dois lugares.** Causa: o conserto da volta 2 pôs a leitura sem maiúscula em `erros.py`, e a tabela
   (`tabela_arquivos.etiquetas_do_trabalho`, a função que o pacote, o formulário e a tabela de erros chamam) continuou
   com `startswith("novo:")`. Conserto: a tabela ganha `separar_novo(entrada) -> (novo, caminho)`, a única leitura do
   prefixo (sem ligar para maiúscula; o que vem depois fica como foi escrito); `etiquetas_do_trabalho` e `erros.py`
   chamam essa função, e `erros.py` deixa de ter a sua. Para entrada sem prefixo ou com `novo:` minúsculo o resultado
   é idêntico ao de hoje (a mesma conta); só `NOVO:`/`Novo:` muda, e muda para o jeito certo.
   - Leituras do prefixo fora do "Dentro" (achadas com busca; **pendência dita, não mudadas**): `pedido.py:61`
     (`Pedido.bloco`, escreve "(novo)" só com `novo:` minúsculo), `pedido.py:102` (`coberto`, tira só `novo:`
     minúsculo), `montar_pacote.py:96` (os lugares da lista de exceções, tira só `novo:` minúsculo). Com `NOVO:`, essas
     três continuam tratando o texto como caminho com o prefixo (o arquivo não é achado, o bloco não diz "(novo)").
     Quando o passo 2 puder mexer nesses arquivos, as três passam a chamar `tabela_arquivos.separar_novo`.
4. **Etiqueta nova sem texto trava a tabela inteira.** Causa: é o lado seguro escolhido na volta 2 (a conferência
   recusa os dados), mas ninguém que mexe no vocabulário é avisado. Conserto: comentário no cabeçalho do `erros.py` e
   junto de `VOCABULARIO` e `ONDE_EM_PALAVRAS` (o `catalogo.py` está fora): uma etiqueta nova em `catalogo.ETIQUETAS`
   sem texto em `ONDE_EM_PALAVRAS` faz `listar`, `conferir`, `acrescentar` e `proposta` recusarem tudo (e a trava das
   ordens, quando ligada) até ganhar texto; por quê: nunca uma proposta sem texto, nunca lista pela metade. Teste: com
   uma etiqueta a mais no vocabulário, `erros_possiveis` recusa, com o motivo.

### O que pode falhar, e o que faço
- O pacote mudar para uma entrada de hoje: medido por SHA-256 antes e depois (os cinco acima) e por teste que compara
  a tabela com a leitura antiga (minúscula) nas entradas de hoje.
- Entrada que não é texto: `erros.py` continua recusando com "caminho vazio", como hoje.
- Caminho que começa com "novo:" de verdade (pasta chamada "Novo:"): não existe no Windows (":" é proibido no nome).

## Entrega da volta 3

### 1. Pronto ou não
Os quatro achados pequenos da segunda conferência foram consertados (três no código e no texto, um só anotado), cada um
num lugar só. `tests/test_erros.py` tem agora 72 casos (63 antigos, nenhum mudado, e 9 novos) e passa no PC. Rodada do
GitHub: item 4.

### 2. Achado por achado
- **Achado 1 (a proposta diz só metade da regra):** a frase gerada por `texto_da_proposta` passou a ser "Um erro só é
  cobrado do agente quando o serviço é de um tipo marcado na linha dele e mexe numa das partes marcadas (ou a linha diz
  "em qualquer parte")". A proposta foi gerada de novo (`.md` e `.html` no git; `.pdf` só na cópia, porque o
  `.gitignore` não guarda PDF). O `.md` gravado é igual, letra por letra, ao texto que o programa gera.
  Prova: `test_volta3_achado1_…` confere a frase no texto gerado e que a conta faz o que ela diz (um erro de tela com o
  tipo "documentos" não entra num serviço só de documentos, e entra quando o serviço mexe numa tela).
- **Achado 2 (teste mudado depois de gravado, sem anotação):** anoto aqui. O teste
  `test_achado2_etiqueta_nova_sem_texto_e_recusada_e_nao_vira_keyerror` foi gravado em `9db0c710` (antes do conserto da
  volta 2) e mudou depois, no commit do conserto: **só a montagem**. Na versão de `9db0c710` ele trocava o vocabulário
  antes de montar os dados, e o `carregar` novo já recusava ali; a versão final monta os dados antes ("montado antes de
  a etiqueta existir") e troca o vocabulário depois. **A afirmação é a mesma** (a conferência recusa com o motivo, a
  proposta levanta `DadosInvalidos`, nada de `KeyError`). O verificador da volta 2 rodou as duas versões: a antiga falha
  no código antigo pelo motivo certo, e no código novo só ela falha, pela montagem. Daqui em diante nenhum teste da
  volta 3 mudou depois do commit `b7752058` onde foi gravado.
- **Achado 3 ("novo:" lido em dois lugares):** a leitura passou para `tabela_arquivos.separar_novo(entrada) ->
  (novo, caminho)`, com a constante `PREFIXO_NOVO`, sem ligar para maiúscula. `etiquetas_do_trabalho` (a função que o
  pacote, o formulário e a tabela de erros chamam) usa essa função; `erros.py` perdeu a sua e chama a mesma.
  - Provas: `NOVO:`, `Novo:` e `nOvO:` dão as mesmas etiquetas e os mesmos avisos na tabela e a mesma lista de erros
    que `novo:` (`test_volta3_achado3_a_tabela_dos_arquivos_…`); a tabela de erros passa pela função da tabela
    (`test_volta3_achado3_a_tabela_de_erros_usa_…`, com um espião); e, para três listas de hoje, a tabela e o pacote
    inteiro saem iguais aos da leitura antiga (`test_volta3_achado3_o_pacote_nao_muda_…`).
  - **Pacote igual (SHA-256), antes (`544808ee`) e depois (`05ca8bb2`):** implementador com conserto + pasta do
    relatório `7351865c8edca82d…` = igual; verificador só com a pasta `ffb3ea707a70ecdb…` = igual; implementador com
    Windows, `novo:` e pasta nova `a51b5b407f407349…` = igual; `novo:core/x_novo.py` `b943952820a69486…` = igual.
    Só `NOVO:core/x_novo.py` mudou (`d55bff52…` → `82d4ed8a…`), como a ordem permite: agora recebe as etiquetas de
    arquivo novo, como `novo:`.
  - **Pendência dita (fora do "Dentro", não mudada):** três lugares do passo 2 ainda leem o prefixo por conta própria,
    só em minúscula: `pedido.py:61` (`Pedido.bloco`: com `NOVO:` escreve `` `NOVO:core/x_novo.py` `` em vez de
    `` `core/x_novo.py` (novo) ``), `pedido.py:102` (`coberto`) e `montar_pacote.py:96` (lugares da lista de
    exceções). Conferi: entre o pacote de `novo:core/x_novo.py` e o de `NOVO:core/x_novo.py`, a única linha diferente
    agora é a do bloco do pedido. Quando o passo 2 puder, as três passam a chamar `tabela_arquivos.separar_novo`.
- **Achado 4 (etiqueta nova sem texto trava tudo):** escrito no cabeçalho do `erros.py` (parágrafo em negrito), junto
  de `VOCABULARIO` e de `ONDE_EM_PALAVRAS`: quem acrescenta etiqueta em `catalogo.ETIQUETAS` põe o texto em
  `ONDE_EM_PALAVRAS` no mesmo commit; sem isso `listar`, `conferir`, `acrescentar`, `proposta` e a trava das ordens
  param, com o motivo; por quê (o lado seguro da volta 2) e o que é arriscado ("consertar" ignorando a etiqueta). O
  `catalogo.py` está fora e não foi tocado. Prova de que o comentário diz a verdade:
  `test_volta3_achado4_etiqueta_nova_sem_texto_trava_a_tabela_inteira` (`erros_possiveis` e `conferir` recusam).

### 3. Testes que falham antes e passam depois
- Os 9 testes novos foram gravados no commit `b7752058`, com o código ainda o de `544808ee`. Lá: **8 falharam, 1
  passou**. Falharam o do achado 1 (a frase), os três de maiúscula na tabela (as etiquetas diferiam), o do espião e os
  três do pacote igual (estes porque `separar_novo` não existia: provam o "depois", não o "antes"; o "antes" do pacote
  é a medida SHA-256 acima). Passou já antes o do achado 4: ele prova um comportamento que já existia e que só faltava
  escrever.
- Depois do conserto (`05ca8bb2`): `tests/test_erros.py` **72 passaram**.

### 4. Os outros testes no PC e a rodada
- PC, um arquivo por vez: `test_conferencias_pacote.py` **26 passaram**; `test_conferir_memoria.py` **11 passaram**;
  `memoria/conferir_memoria.py` diz "Tudo certo."; `python -m regras_dos_agentes.erros conferir` diz "Tudo certo: 33
  erros, todos com etiqueta."
- GitHub: rodada **46686073097** no ramo, commit `05ca8bb2`. Resultado: **verde (sucesso)**: as cinco partes da suíte, os botões e prints e o porteiro; velocidade e antes/depois não pedidos. As partes dizem "código trocado pelo de passo3-erros-2026-12-01 (05ca8bb2…)". De `05ca8bb2` até a ponta só muda o `ONDE-PAREI.md`.

### 5. Decisões → como cumpri
- **§11.12 (uma lista escrita uma vez e importada):** o prefixo agora tem uma leitura no código deste passo
  (`separar_novo`), provada pelo espião; as três leituras de fora do "Dentro" estão listadas como pendência.
- **D-605:** nenhum teste antigo mudou (os 63 passam como estavam); o pacote saiu igual por SHA-256 e por teste.
- **D-842:** os quatro achados fechados; a única coisa que fica é a pendência dita do achado 3, fora do "Dentro", que
  a ordem manda listar e não mudar.
- **D-815:** escritor novo. **D-793:** não abri agente. Nenhuma janela, nada na Central, nenhum `git config`.

### 6. Ressalvas, ideias e bugs
- O `.pdf` da proposta foi gerado de novo, mas não o abri para olhar.
- A frase do achado 1 tem um parêntese a mais que a sugestão do verificador ("ou a linha diz "em qualquer parte"") para
  cobrir as linhas com essa marca; não cobre o caso raro de um arquivo do serviço valer para tudo (`tests/conftest.py`),
  que está no comentário do `erros.py`.
- O PC estava lento (um arquivo de teste levou 2 min 44 s; gerar a proposta, mais de 2 min).
- Ideias: nenhuma nova. Bugs: nenhum além da pendência do achado 3.

## Volta 4 (01/12/2026): as 33 marcas confirmadas e o erro novo

O mesmo implementador da volta 3 (D-815). `git pull --ff-only origin passo3-erros-2026-12-01`: "Already up to date",
**partida `5688da58`** (a conferência da volta 3). Ordem: `relatorios/construcao-2026-12-01/ORDEM-passo3-volta4.md`.

### Prova de leitura
1. `ORDEM-passo3-volta4.md` (pasta principal): li inteiro.
2. `ORDEM-passo3-erros.md`: li inteiro (na volta 3; reli o "Dentro", o "Fora" e as provas).
3. `passo3/ONDE-PAREI.md`, a "Volta 3": fui eu que escrevi; reli a entrega. Li também o fim de
   `passo3/conferencia-volta3.md` (os dois achados dela, que esta ordem não pede para consertar).
4. `memoria/catalogo-de-erros.md`: li as entradas C0-ag-1 e C0-ger-1 inteiras (linhas 432 a 472) e o índice das
   seções; não reli as famílias F1 a F10.
5. Para o exemplo do erro novo: `relatorios/construcao-2026-12-01/passo1/conferencia.md` do commit `26cc2b58` (não está
   nesta cópia), achado 2 e a prova 4; e as linhas D-920 e D-921 do Livro da pasta principal.

### Decisões que esta tarefa precisa cumprir
- **D-920** (Samuel, 01/12): "registtra e confirmo" (as marcas dos 33 erros).
- **D-921** (Samuel, 01/12): "registtra e confirmo" (o erro novo número 34, "Mudar o programa para um teste antigo
  passar, em vez de perguntar").
- **D-842**, **D-815**.

### O que já está escolhido e testado aqui
- Os 72 testes de `tests/test_erros.py`. Só mudam, como a ordem permite, as listas e contagens que o erro novo muda
  (abaixo, antes e depois). O pacote de regras não muda: o erro novo não mexe na tabela dos arquivos.
- `erros.py` e `tabela_arquivos.py` não mudam.

### Como fica para quem usa e no livro
Nada muda no programa do Kaique nem no PDF. A proposta para o Samuel passa a ter 34 linhas, todas confirmadas.

### Plano
1. Teste da prova 3 (o erro novo nos serviços certos e só neles), gravado antes, falhando.
2. Trocar "proposta" por "confirmada" nos 33 erros, gravando no mesmo formato do `acrescentar` (JSON com 2 espaços,
   sem escapar acento, uma linha no fim).
3. Acrescentar o C1-ag-1 pelo `acrescentar` (que confere antes de gravar).
4. A entrada no catálogo, no modelo das C0.
5. As listas e a contagem dos testes; a proposta gerada de novo; testes no PC; rodada do GitHub.

## Entrega da volta 4

### 1. Pronto ou não
Pronto: as 33 marcas estão confirmadas e o erro novo C1-ag-1 entrou, nos dados e no catálogo. `tests/test_erros.py` tem
78 casos e passa no PC. Rodada do GitHub: item 4.

### 2. As provas
1. `python -m regras_dos_agentes.erros conferir` diz **"Tudo certo: 34 erros, todos com etiqueta."**, e todas estão
   "confirmada" (teste `test_volta4_todas_as_marcas_estao_confirmadas`). A troca dos 33 foi gravada no mesmo formato do
   `acrescentar` (conferi antes que o arquivo de hoje é exatamente esse formato): o diff só tem as 33 linhas
   `"etiquetas"` trocadas.
2. O C1-ag-1 entrou pelo comando `acrescentar` (que confere antes de gravar), com os campos da ordem: o nome, o exemplo
   (a exceção "sem a trava, deixa passar" do porteiro, conferência do passo 1, 01/12), arquivos TELA, IMG, WIN, TESTE,
   serviços conserto de ferramenta, função nova, windows, regras dos agentes, "confirmada", fonte "chat 01/12 (D-921);
   relatorios/construcao-2026-12-01/passo1/conferencia.md, achado 2". Teste
   `test_volta4_o_erro_novo_c1_ag_1_esta_nos_dados_como_o_samuel_confirmou`.
3. O erro novo entra num conserto de ferramenta e num trabalho no Windows, e não entra num trabalho só de documentos nem
   numa pergunta ao Samuel (`test_volta4_o_erro_novo_so_entra_…`, 4 casos). Gravados em `badf91d2` com os dados de
   `5688da58`: **4 falharam** (o erro não existia; as marcas eram "proposta") e **2 passaram** (os dois "não entra",
   que já eram verdade sem o erro). Depois: passam.
4. PC, um arquivo por vez: `test_erros.py` **78 passaram**; `test_conferencias_pacote.py` **26**;
   `test_conferir_memoria.py` **11**; `memoria/conferir_memoria.py` diz "Tudo certo.".

### 3. As listas e contagens dos testes (antes → depois)
- Lista (a), conserto do girar na tela: 24 → **25** (ganha C1-ag-1).
- Lista (b), atualizador: 19 → **20** (ganha C1-ag-1).
- Lista (c), só documentos: 12 → **12** (não muda).
- `test_prova3_…`: a contagem dos erros, 33 → **34**.
Nenhuma outra linha de teste antigo mudou. O pacote de regras não muda (o erro novo não mexe na tabela dos arquivos;
`test_conferencias_pacote.py` passa).

### 4. Catálogo e proposta
- `memoria/catalogo-de-erros.md`: seção nova "Construção, passo 1", com a entrada `C1-ag-1` no modelo das C0 (o que foi,
  causa, família, quem achou, gravidade, onde, o que devia ter pegado, destino, fonte, etiquetas).
- A proposta foi gerada de novo: 34 linhas, "0 estão como proposta". `.md` e `.html` no git; `.pdf` só na cópia.

### 5. Ressalvas
- **A proposta continua com o texto de pergunta:** diz "0 estão como proposta, esperando você" e mantém "O que você
  escolhe". O texto vem do `erros.py`, que esta ordem deixa fora. Se a gerente quiser que, com tudo confirmado, ela vire
  só um registro, é uma mudança pequena no `texto_da_proposta`, numa próxima ordem.
- **O exemplo diz "três testes antigos", como a ordem.** A conferência do passo 1 (`26cc2b58`) fala em "12 testes
  antigos" numa "cópia pequena". Não sei qual número é o certo para o caso; usei o da ordem. Na entrada do catálogo não
  pus número.
- O "Destino" da entrada do catálogo diz só que o conserto é do passo 1; não sei em que volta.
- O `.pdf` da proposta não foi aberto.
- O `"explicacao"` no topo do `erros.json` ainda diz "'etiquetas' é 'proposta' até o Samuel confirmar em lote na
  Central"; continua verdadeiro como regra e não mudei (fora do que a ordem pede).

### 6. A rodada do GitHub
Rodada **46733164832** no ramo, commit `af2ff285`. **Verde na segunda tentativa.**
- Tentativa 1: tudo verde menos a parte 5 da suíte, por **1 teste** que não tem a ver com este passo:
  `tests/test_publicar_versao.py::test_volta3_achado7_o_gh_que_baixa_e_fechado_pela_vigia` ("a vigia não fechou o
  gh": levou 60 s, o limite é 20 s; é do publicar, que esta volta não tocou; o mesmo teste passou na rodada
  46686073097 da volta 3). `test_erros.py` ali: 78 passaram.
- Tentativa 2 (só a parte que falhou, `gh run rerun --failed`): verde; `test_publicar_versao.py` 125 passaram. Essa
  parte rodou com a ponta `ad9a3148`, que só difere de `af2ff285` no `ONDE-PAREI.md`.
- **Bug para a Lista de bugs (não consertado, fora do Dentro):** 01/12/2026, rodada 46733164832, tentativa 1, parte 5:
  o teste da vigia do `gh` no publicar falhou uma vez por tempo (60 s contra o limite de 20 s) e passou na repetição.
  Parece teste que depende da folga da máquina do GitHub.
