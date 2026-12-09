---
name: conferir-testes-visuais
description: Use SEMPRE que for preparar ou julgar qualquer teste que produza imagem no Editor de Impressão — antes/depois de filtro, detecção de regiões, máscara, recorte, divisão, prévia, cadernos, o PDF de antes e depois de uma mudança no programa, ou uma mudança no processamento da imagem. Diz quais páginas usar, por qual caminho a página passa, o que cada foto tem de dizer, o passo a passo de conferir o PDF, o que fazer quando um número piora ou não há medida, e obriga a abrir cada imagem, uma por uma, antes de dar veredito (percentual não é veredito). Dispara com "testar detector", "comparar filtro", "gerar prints", "antes e depois", "ver resultado", "quantas acertou", ou qualquer relatório do tipo "N de N corretas".
---

# Conferir teste visual antes de dizer que funcionou

## Por que esta regra existe

Em 30/07/2026 eu rodei o detector de regiões em dez páginas do acervo, olhei
**uma** imagem, vi que dez percentuais batiam com expectativas que eu mesmo
tinha escrito, e reportei "10 de 10 corretas".

Estavam erradas seis delas. Uma capa de couro lisa marcada como gravura de
página inteira. Uma página inteira de poema com só o título marcado. Uma
partitura tratada como uma grande ilustração. O Samuel abriu os arquivos e
achou tudo em cinco minutos.

O erro não foi de algoritmo. Foi ter julgado por número quando o que estava em
questão era imagem, e ter conferido contra a minha própria expectativa em vez
de contra a página.

## O que fazer

### 1. Abrir cada imagem, uma por uma (D-1003)

Quem confere imagens abre cada imagem gerada, uma por uma, com a ferramenta de
ler arquivo; a folha com as imagens pequenas juntas só serve para comparar,
nunca no lugar; escreve "Abri N de N" e uma linha por imagem. Não amostrar.
Não "a primeira estava boa, as outras devem estar". A trava conta as imagens da
pasta do relatório contra as que você abriu de verdade, e recusa a entrega se
faltar alguma.

### 2. A expectativa vem da página, não da sua cabeça

Antes de julgar um caso, olhe o ORIGINAL e descreva o que está ali:

> "página de couro marrom, sem texto e sem gravura, com uma etiqueta no canto"

Só então compare com o que o programa marcou. Escrever `esperado="gravura
alta"` para uma capa em branco e depois confirmar contra isso é confirmar o
próprio engano.

### 3. Veredito por imagem, não agregado

Errado:

> 10 de 10 corretas

Certo:

> 1. capa marrom — 90,7% gravura. ERRADO, a página está vazia.
> 2. Boécio texto — só o título marcado, corpo do poema fora. ERRADO.
> 3. catecismo — gravura no quadro, letra no texto. certo.

Um número agregado esconde exatamente o caso que interessa.

### 4. Percentual não é veredito

`28,9% de gravura` não diz se a área certa foi marcada. Uma página pode ter o
percentual perfeito com a marcação no lugar errado. O percentual serve para
comparar duas versões do mesmo caso, nunca para decidir se um caso está certo.

### 5. Ao reportar, diga quantas você abriu

> "Abri 10 de 10. Seis certas, quatro erradas, listadas abaixo."

Se não abriu todas, diga isso em vez de dar veredito:

> "Abri 3 de 10. Do que vi, duas certas e uma errada. Falta conferir sete."

## O que nunca fazer

- Dizer "funcionou", "está bom", "N de N" sem ter aberto as imagens
- Concluir a partir de percentuais, contagens ou tempo de execução
- Usar expectativa escrita por quem implementou como critério de acerto
- Reportar sucesso quando abriu uma imagem de um conjunto

## O relatório do teste

Vai **sempre** um relatório explicando o que foi testado, o que se esperava e o
que aconteceu, gravado onde a ordem manda, nos três arquivos do "Pode mexer"
(D-995; skill `ordem-de-servico`). Ele precisa se explicar sozinho daqui a seis
meses, sem ninguém para perguntar.

## Antes de gerar as imagens: quais páginas e por qual caminho

### As páginas da ordem

As páginas são as do campo "Páginas de teste" da ordem, com as que devem mudar (D-997); a gerente as escolhe no
gabarito do tipo do problema (`gabarito/lista.json`), e a varredura de todos os livros fica para o GitHub (D-890,
30/11/2026). Cada "pode consertar" do Samuel a um defeito de imagem ganha uma entrada nova no gabarito: a página (livro +
número), o caminho de quem usa, a imagem refeita no programa de verdade e a causa.

### As páginas que valem (D-1013)

Vale nos testes toda página que sai no livro novo, inclusive capa de papel impressa, folha de rosto e guardas impressas;
não vale o que é de couro, pano ou papelão (a lombada e o lado de fora do livro); na dúvida, o agente pergunta. O
Samuel, 21/10/2026: "essa lombada de couro não seria impressa nunca, então não existe motivo para fazer teste nela e
ficou muito ruim, não faça mais testes com lombadas de livros".

### O caminho da página e a legenda (D-1004)

Toda foto de teste ou print de página: a página da lista das páginas de teste faz o campo "caminho" dela até o fim, como
sai no PDF; outra página (ex.: o caso real de uma pergunta) faz o caminho escrito na ordem, tirado do Histórico do
livro; sem caminho escrito, para e pergunta, não inventa. A legenda diz o caminho que a página fez (ex.: "Gradus, p. 19 —
dividida à mão, endireitada, cortada, Preto e branco").

Por quê: uma ferramenta depende da outra (a faixa preta só sai bem cortada depois de a folha ser endireitada). O Samuel,
21/10/2026: "as vezes o resultado de uma funcionalidade depende de ter passado por outra [...] e você faz os testes sem
pensar nisso". A página crua, só com a ferramenta, serve só para achar a causa de um defeito, nunca na conferência.

Em 09/12/2026 o `gabarito/lista.json` ainda não tem o campo "caminho" (D-997, "faltam"): até ele existir, cada página
cai no "sem caminho escrito, para e pergunta".

## Conferir o PDF (D-997)

**Não mexeu no programa** (`core/`, `ui/`, `tests/`, `regras_dos_agentes/`, `ganchos/`, `.py` da raiz): escreva "Nada
muda para o Kaique nem no PDF: nenhum arquivo do programa mudou", e a trava confere a lista do que mudou.

**Mexeu:**

1. as páginas que a ordem lista no campo "Páginas de teste", com as que devem mudar;
2. cada página faz exatamente o campo "caminho" dela em `gabarito/lista.json`, nem passo a mais nem a menos (sem o
   campo: para e pergunta);
3. PDF pelo comando de processar do programa, antes (cópia do commit de partida) e depois;
4. PNG a 150 DPI, abrir cada um, "Abri N de N", legenda com o caminho;
5. uma linha por página, "igual" ou "mudou: <o quê>", "esperado" ou "NÃO esperado".

O programa confere: mesmo número de páginas, as que não devem mudar idênticas pixel a pixel, toda página que mudou com a
sua linha. Em 09/12/2026 ainda falta conferir se existe o comando que processa uma página pelo caminho dela (D-997).

## Mudança no processamento da imagem: medir, mudar uma coisa, medir de novo

1. Medir antes (a régua `avaliar.py` e o antes/depois nas páginas-gabarito).
2. Mudar **uma** coisa.
3. Medir de novo, nas mesmas páginas.
4. Se algum número piorou, nunca entregue calado: mostre os dois resultados lado a lado e diga qual piorou; quem decide
   se fica é o Samuel (D-1010).
5. Tudo o que foi tentado, inclusive o que falhou, vai para `relatorios/melhorias.md`, para ninguém repetir caminho
   fechado.

Número que não pega o pior defeito não dá veredito: a régua já deu número bom enquanto a mancha do verso piorava.

**Sem medida (D-1011).** Sem medida para um defeito de imagem, a ressalva diz quais medidas o agente tentou e por que
nenhuma pega o defeito; a conferência passa a ser de olho, numa página de teste, com antes e depois.

## Vale também para

Comparação antes/depois de filtro, prévia de página, recorte de bordas,
divisão de folha, máscara de seleção, imposição de cadernos — qualquer coisa
cujo resultado uma pessoa julgaria olhando.
