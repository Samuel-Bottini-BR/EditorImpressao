---
name: ordem-de-servico
description: Use SEMPRE que a gerente do Editor de Impressão for escrever uma ordem de serviço — para abrir um agente de trabalho, uma volta de conserto ou um conferente — e SEMPRE que um agente for preencher a entrega no ONDE-PAREI (o formulário da entrega, os commits "Item N do plano", as perguntas). Diz cada campo da ordem com o texto que o Samuel decidiu, o "pode" de cada ordem, as voltas, a ordem do conferente, e o que pôr em cada campo da entrega. Os nomes dos campos são os que a trava confere.
---

# A ordem de serviço e a entrega

Todo serviço tem uma ordem em arquivo, montada pela gerente a partir do que o Samuel disse; o agente lê a ordem antes de
tudo (plano da construção, 0.3 e 2.4). A trava confere a ordem quando a gerente abre o agente e confere a entrega no
fim. **Os nomes abaixo são os que a trava lê** (`regras_dos_agentes/trava/comum/ordem_lida.py` e
`regras_dos_agentes/formulario.py`): se esta skill e o programa divergirem, vale o programa, e a skill está errada
(avise a gerente).

A ordem detalha o trabalho, mas nunca contradiz a decisão mais nova do Samuel no Livro nem o plano da construção
(D-1018). Se contradisser, o agente para e pergunta.

## Antes de escrever (gerente)

- **Cada ordem tem o seu "pode".** Toda ordem, inclusive de investigação, só abre com o "pode" do Samuel para ela
  (D-992). Volta de conserto não tem "sim" emprestado (D-926: "Cada volta é um serviço: resumo para mim, 'pode' meu,
  depois abre"). A linha do "pode" no Livro cita o caminho da ordem (a trava confere, peça 12).
- **Até a trava estar ligada** no PC e ter barrado de verdade uma ordem errada de propósito, a gerente confere cada
  ordem à mão contra o modelo e anota que conferiu (D-1020).
- **Onde:** `relatorios/<serviço>/ORDEM.md`. A volta e a conferência do mesmo trabalho são ordens novas na mesma pasta
  (ex.: `ORDEM-volta2.md`); "a filha continua em cópia e ramo próprios; o que divide é só a pasta do relatório" (D-929).

## Os campos da ordem

Cada campo é uma seção `## <nome>`, com o nome exato. Vazio, "a preencher" ou "idem" a trava recusa; "Não se aplica:
motivo" vale.

| campo | o que vai |
|---|---|
| `## Passo do plano` | o número e o nome do passo do plano da construção |
| `## A regra do programa` (conserto) ou `## O objetivo` (construção) | uma frase; nunca os dois juntos |
| `## Onde mora` | o arquivo e a função, ou "a decidir no plano, com o porquê" |
| `## Todas as cópias conhecidas` | no conserto, os achados da vistoria (código, arquivo, função); sem eles, a trava recusa |
| `## Pode mexer` | um caminho por linha, `` - `caminho` `` (explicação depois, se quiser), a partir da pasta do projeto (sem disco, sem `..`, sem `*` no começo); arquivo que ainda não existe com `novo:` na frente |
| `## Não pode mexer` | pastas, telas, decisões e testes antigos que não podem mudar |
| `## Prova que falha antes e passa depois` | o nome do teste, o commit de partida e a linha do tipo de prova (abaixo) |
| `## Páginas de teste` | uma seção própria, só quando a ordem muda arquivo do programa: as páginas e quais devem mudar (abaixo) |
| `## O que o Samuel vê` | antes e depois, passo a passo; o que muda (ou não) no PDF |
| `## Cabeçalho` | as sete linhas (abaixo) |
| `## Decisões` | uma por linha, `- D-nnn`; as palavras dele quem escreve é o `montar` (abaixo) |
| `## O que já está escolhido e testado` | as decisões e os testes que já existem ali (D-605) |
| `## Erros possíveis deste serviço` | escritos pelo `montar` (abaixo) |
| `## Guia de leitura` | o que o agente lê antes (D-709) |
| `## Tamanho da conferência` | curta (do tamanho da mudança) ou completa (D-879) |
| `## Plano` | as três linhas (abaixo) |
| `## Entrega` | o formulário da entrega e onde gravar |
| `## Continua a ordem` | só na ordem que continua outra (volta ou conferência): o caminho da ordem continuada, entre crases (D-929) |

**Relatório para o Samuel (D-995).** Relatório para o Samuel (conferência, lista, investigação, qualquer texto que ele
lê) se grava só com `relatorio.gravar(texto, "relatorios/<serviço>/<nome>")`, e a ordem lista os três arquivos (`.md`,
`.html`, `.pdf`) no "Pode mexer", um por linha. `ORDEM*.md` e `ONDE-PAREI.md` ficam só em `.md`.

**O tipo de prova (D-1005).** O campo de prova diz qual tipo de prova aquele trabalho entrega; a trava recusa a ordem
sem o tipo e a entrega sem a prova daquele tipo. A linha, dentro do campo de prova, exatamente assim (um tipo ou mais):

```
- **Tipo de prova:** print | teste | texto
```

O que é cada tipo e como se monta: skill `perguntar-ao-samuel`. O que conta como "falhar antes": skill
`conferir-a-entrega`.

**Páginas de teste (D-997).** A ordem que muda arquivo do programa (`core/`, `ui/`, `tests/`, `regras_dos_agentes/`,
`ganchos/`, `.py` da raiz) tem o campo "Páginas de teste": os nomes do `gabarito/lista.json` e quais devem mudar. As
páginas são as do gabarito do tipo do problema (D-890). O que o agente faz com elas: skill `conferir-testes-visuais`.

**O Cabeçalho**, uma linha cada, `- **Rótulo:** valor`, em qualquer ordem:

- **Papel do agente** (só o nome do papel, ex.: `implementador`, sem "(novo)" nem outra coisa: a trava compara o nome
  inteiro), **Tipo de serviço**, **Cópia de trabalho** (o caminho inteiro), **Ramo** (o ramo próprio do
  agente, nunca o ramo único: D-930), **Modelo**, **Esforço** (tabela 2.9 do plano da construção);
- **Commit de partida:** o número do commit (7 letras ou mais) de onde o ramo sai (D-989).

**O Plano** (D-996, D-1000), três linhas:

- `- **Completo:**` com os itens numerados (`1.`, `2.`...), cada passo exatamente, para o agente;
- `- **Resumo:**` para o Samuel, como vai ser executado;
- `- **Sim do Samuel:** D-nnn`, um número só: o do "pode" a esta ordem.

Não há crítica do plano (D-1000; a sequência de uma raiz: skill `investigar-e-planejar`).

**As Decisões e os Erros possíveis, pelo `montar`.** Escreva as Decisões só com os números e rode
`python -m regras_dos_agentes.trava montar <ordem>`: ele escreve, ao lado de cada número, as palavras do Samuel da
linha do Livro, e a lista dos erros possíveis que a tabela de erros dá pelo "Pode mexer" e pelo tipo de serviço.

## As voltas (D-1001)

Toda volta de conserto é uma ordem nova, com "Continua a ordem X" e o "pode" do Samuel. **Volta 1** (a primeira depois
de uma conferência NÃO ESTÁ PRONTO): o mesmo agente que fez o trabalho, retomado pela gerente (SendMessage), e a trava o
liga à ordem nova. **Da volta 2 em diante** (a conferência da volta anterior deu NÃO ESTÁ PRONTO de novo), ou se o
agente não puder ser retomado: um agente novo, que parte do ONDE-PAREI e do ramo da ordem anterior.

## A ordem do conferente (D-999, D-1015, D-1000)

O conferente confere o trabalho da ordem citada em "Continua a ordem" da ordem dele, não muda nada desse trabalho, grava
só os três arquivos do relatório listados com o caminho inteiro no "Pode mexer" da ordem dele (com `relatorio.gravar`),
e guarda só no ramo da linha "Ramo:" da ordem dele (D-999). A gerente preenche:

- `## Continua a ordem`: a ordem do trabalho conferido;
- `## Pode mexer`: os três arquivos do relatório, com o caminho inteiro;
- **Ramo:** um ramo próprio do conferente, nunca o de quem construiu;
- a lista "ao redor" que a trava gravou na entrega (D-1015), numa linha dentro de `## Guia de leitura`:
  `- **Lista ao redor:** <caminho do arquivo>` (a trava confere essa linha, peça 30);
- **Papel do agente:** `verificador`; **Modelo:** Opus 5.5; **Esforço:** alto (D-1000);
- **Tipo de serviço:** o do trabalho conferido (D-937).

Como o conferente trabalha: skill `conferir-a-entrega`.

## A entrega (agente)

A entrega é o ONDE-PAREI da pasta da ordem. Cada campo do formulário é uma seção `## <título>`, com o título exato de
`formulario.CAMPOS` (o lugar único dos títulos). O que vai em cada um:

| seção | o que vai |
|---|---|
| Arquivos que vou mexer | os caminhos do "Pode mexer" que você vai tocar |
| Decisões que esta tarefa precisa cumprir | número e palavras do Samuel, do campo "Decisões" da ordem |
| O que já está escolhido e testado aqui | as decisões e os testes que existem no que você toca (D-605) |
| Como fica para quem usa e no livro | o que o Kaique vê e faz, antes e depois, e o que muda no PDF (D-637); como conferir: skill `conferir-testes-visuais` |
| A causa, a regra e todos os caminhos | a causa, a função que decide e cada caminho que chega nela (skill `investigar-e-planejar`) |
| O que pode falhar e o que o programa faz | trabalho do Windows: cada falha e o que o programa faz |
| Cada proteção e o teste que falha sem ela | trabalho do Windows: `arquivo::função` de cada uma (D-811) |
| De onde vem cada dado que a conferência usa | trabalho que confere algo (D-812) |
| O que li da peça de fora e onde | o que a peça de fora faz em cada caso que usamos, com a fonte |
| O que foi feito | em uma ou duas frases |
| Arquivos criados ou alterados | a lista |
| Como cumpri cada uma | cada decisão, com a prova do tipo pedido na ordem |
| Testes | os testes e a rodada do GitHub (a prova é a rodada, D-993) |
| Testes com peça de mentira | quais testes usam peça que finge o Windows, o disco, a rede ou outro programa, e a prova de verdade de cada coisa fingida; "nenhum" com o motivo vale (D-1002; a regra: skill `sem-gambiarra`) |
| Caminho e função | a lista "caminho → função" |
| Máquina ou olho | que parte foi teste de máquina e que parte é de olho |
| Ressalvas | o que não foi testado, o que pode dar errado |
| Velocidade | trabalho de imagem: o filtro do GitHub, antes e depois (D-1009) |
| Ideias e bugs | para a Lista de espera e a Lista de bugs |
| Perguntas para o Samuel | vazia (abaixo) |
| Decisões procuradas antes de cada pergunta | só quando há pergunta (D-814) |
| Commit | o número do commit da entrega |

Há também as seções das etiquetas do trabalho ("Perguntas do Windows que o Samuel vê", "O print que prova", "Páginas em
que foi conferido") e as que o formulário cobra só nas etapas seguintes ("O que o agente que tentou quebrar achou", "A
prova de verdade").

**Um commit por item do plano (D-996).** O agente copia os itens do plano, com os mesmos números, para o ONDE-PAREI, e
ao marcar um item como feito roda `git add -A`, `git commit -m "Item N do plano: <o que fez>"` e `git push`. A trava
confere na entrega que há um commit "Item N do plano" para cada número e que nada ficou sem guardar.

**O PDF do relatório (D-995).** Se o PDF não sair, a entrega diz "o PDF não foi gerado", com o erro.

**"Perguntas para o Samuel" vazia (D-1017).** Qualquer dúvida: o agente para e devolve a pergunta à gerente, pronta para
o Samuel (no jeito da skill `perguntar-ao-samuel`); a entrega com a seção não vazia é o trabalho parado nela, e a trava
recusa como entrega pronta.
