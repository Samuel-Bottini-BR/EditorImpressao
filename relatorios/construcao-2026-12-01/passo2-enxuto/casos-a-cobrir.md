# Casos a cobrir — a lista enxuta da trava, depois da conferência da volta 6

Escrito pela gerente em 08/12/2026, pela D-953. Vale junto com o relatório `lista-enxuta.md` (ponta `1c8f64b4`, ramo
`passo2-enxuto-volta6-2026-12-07`) e com a conferência da volta 6 (`conferencia-volta6.md`, ponta `ec792c8c`, ramo
`passo2-enxuto-volta6-conferencia-2026-12-07`). Este arquivo faz parte da lista que vai ao "sim" do Samuel. Quando sair a
ordem do escritor da trava, esta lista entra nela inteira, como exigência.

**D-953** (Samuel, 08/12/2026, à pergunta "abro a sétima rodada, ou paro aqui? [...] Fica a 1?"): "Fica a 1. Os 6 entram
na lista como casos a cobrir e na ordem do escritor como exigência, cada um com o seu teste tem que barrar / não pode
barrar. A aba já vem com o bloco fechado das seções e tabelas"

**Como ler.** As letras dos casos são as da Tabela 37 do relatório, caso 5. C é uma ordem entregue. V1 continua C e foi
parada pelo Samuel. R é a ordem que continua V1 (quando ele escolhe continuar) ou que continua C (quando ele escolhe
refazer). "Tem que barrar" e "não pode barrar" são os dois testes que o escritor escreve em `tests/` para cada caso, como
os outros pares da lista (seção 2 do relatório: um caso que tem que barrar e um que não pode).

**Os testes do escritor não podem usar peça de mentira para o git ou para o Livro onde o caso depende deles** (CLAUDE.md
§11.12, item 4): a fila, as marcas e os números do Livro são lidos de arquivos e de um repositório git de teste de verdade.

---

## Caso 1 — A ordem que a trava recusou não entra na fila (médio M-v6c-1)

**O defeito.** O sinal do "refazer" contava também uma ordem que a trava recusou e que ficou gravada na pasta. Exemplo: V1
parada, o Samuel escolhe continuar, R continua V1 e é entregue. A gerente grava por engano V3 dizendo "Continua a ordem C";
a trava recusa V3, mas V3 já parecia "outra filha de C com o 'sim' maior": V1 passava a contar como refeita. Se depois a
gerente pedisse a "parada" de V3, a trava recusaria continuar R (o jeito certo) e deixaria passar continuar V3 (o errado).

**A regra que entra (a gerente propôs em 07/12; o Samuel escolheu a opção 1 em 08/12, D-953).**
- Quando a trava deixa o agente abrir, ela escreve na ordem uma marca de "aberta pela trava", do mesmo jeito que já
  escreve a marca de "entregue" na entrega (D-935): só o programa da trava a calcula; a marca escrita à mão é recusada.
- **Só ordem com essa marca conta na fila**: como filha, como "última da fila" e como "refazer".
- **Ordem sem a marca não pode ser "parada"**: nenhum agente trabalhou nela. A trava recusa registrar a parada dela.
- Consequência: a variante k da Tabela 37 muda. A ordem recusada que fica gravada na pasta deixa de travar as outras
  ordens da pasta. Ela fica como arquivo, sem efeito, até a gerente corrigi-la ou tirá-la da pasta.

**Tem que barrar.**
1. Com V3 recusada e gravada, a gerente registra a parada de V3: a trava recusa e diz que V3 nunca foi aberta.
2. Com V3 recusada e gravada, uma ordem que diz "Continua a ordem V3": recusada (V3 não está na fila).
3. Uma ordem com a marca de "aberta pela trava" escrita à mão: recusada.

**Não pode barrar.**
1. Com V3 recusada e gravada na pasta, a ordem que continua R (o caminho que o Samuel escolheu): passa.
2. Com V3 recusada e gravada, V1 continua sendo vista como continuada (e não como refeita): a mensagem de nenhuma recusa
   cita V3.

## Caso 2 — A parada registrada depois do "pode" da ordem que refaz (pequeno P-v6c-1)

**O defeito.** A trava vê o "refazer" pelos números do Livro, que só crescem na ordem em que se registra. Se a parada de V1
entrar no Livro depois do "pode" de R (as duas coisas na mesma mensagem do Samuel, registradas na ordem errada), o "sim" de
R fica com número menor que o da parada, a trava não vê o refazer, e o engano "Continua a ordem V1" passa. No Livro já há
linhas registradas fora da ordem das datas (D-654, D-669, D-692).

**A regra que entra.** A ordem que continua a mãe de uma parada (o refazer) precisa ter o "pode" com número maior que o da
decisão que parou. Se for menor, a trava recusa e diz: "registre a parada no Livro antes do 'pode' desta ordem".

**Tem que barrar.** V1 parada pela D-961; R continua C com o "pode" na D-960: recusada, com a mensagem acima.

**Não pode barrar.**
1. V1 parada pela D-961; R continua C com o "pode" na D-962: passa, e V1 sai da fila.
2. A parada e o "pode" vindos da mesma mensagem do Samuel, registrados na ordem certa (parada D-961, "pode" D-962): passa.

## Caso 3 — Os números do Livro comparados como número (pequeno P-v6c-2)

**O defeito.** "Igual ou maior" comparado como texto põe "D-1000" antes de "D-999" e "D-990" depois de "D-1000". O Livro
está em D-953; passa de D-999 em algumas semanas.

**A regra que entra.** A trava lê o número depois de "D-" como número inteiro e compara números.

**Tem que barrar.** V1 parada pela D-999; o Samuel escolhe refazer; R continua C com o "pode" na D-1000. Depois, uma ordem
diz "Continua a ordem V1": recusada (V1 foi refeita e saiu da fila). Comparando como texto, ela passaria.

**Não pode barrar.** V1 (com o "pode" na D-990) parada pela D-997; R refaz com o "pode" na D-998; R também para, pela
D-1000; o Samuel escolhe continuar R. A ordem que continua R passa. Comparando como texto, "D-990" pareceria depois de
"D-1000", R pareceria refeita por V1, e a trava recusaria o jeito certo.

## Caso 4 — Pasta de trabalho fechado cujo ramo foi apagado (pequeno P-v6c-5)

**O defeito.** A lista diz "quem continua o trabalho continua a última da fila". Se a gerente apagou o ramo da última ordem
depois de fechar o trabalho (a lista só proíbe apagar antes), a continuação é recusada porque a trava não consegue
conferir o ramo, e a pasta não aceita mais ordem nenhuma. É o lado seguro, mas a lista não diz o que fazer.

**A regra que entra.** Nesse caso, a recusa diz: "o trabalho desta pasta está fechado e o ramo da última ordem não existe
mais; o trabalho segue numa pasta nova" (D-936: o trabalho é a pasta onde mora a ordem).

**Tem que barrar.**
1. Pasta de trabalho todo fechado, ramo da última ordem apagado; ordem com "Continua a ordem <a última>": recusada, com a
   mensagem acima.
2. Na mesma pasta, ordem sem "Continua": recusada, com a mesma mensagem.

**Não pode barrar.** A ordem nova do mesmo assunto numa pasta nova, sem "Continua": passa.

## Casos 5 e 6 — Erros de anotação do agente, sem teste de trava (pequenos P-v6c-3 e P-v6c-4)

Estes dois não são comportamento da trava: são erros no caderno do agente da volta 6 (o `ONDE-PAREI.md`). Nenhuma
conferência da trava os pega, e um teste "tem que barrar / não pode barrar" na trava não tem o que barrar.

- **P-v6c-3 — Página do PDF dada como quase vazia sem estar.** O ONDE-PAREI lista as páginas 2, 8, 43, 50, 63 e 74 como
  quase vazias; a página 2 está cheia. As quase vazias são 8, 43, 50, 63 e 74. Tipo de erro: dar como conferido o que não
  conferiu.
- **P-v6c-4 — Aspas em palavras que não são do Samuel.** O ONDE-PAREI põe entre aspas, como da D-936, "trabalho novo, pasta
  nova". As palavras dele na D-936 são "opção 1". Tipo de erro: citar como dele o que ele não disse.

**Decidido (D-955, Samuel, 08/12/2026, na Central):** "Vão para a tabela de erros (sugestão)". Os dois vão para o serviço
da tabela de erros, como exemplos reais desses dois tipos de erro, e não viram teste da trava. Os testes "tem que barrar /
não pode barrar" ficam nos casos 1 a 4.

**"Sim" à lista (D-954, Samuel, 08/12/2026, na Central):** "Sim à lista (sugestão)".
