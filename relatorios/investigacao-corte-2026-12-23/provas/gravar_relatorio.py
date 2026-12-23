"""Grava o relatório "corte" (as imagens vão em JPEG reduzido, provas/relatorio/, para o PDF não pesar 50 MB;
as originais, em PNG, ficam em provas/) da investigação nos três formatos
(relatorio.gravar: .md, .html e .pdf), em relatorios/investigacao-corte-2026-12-23/.

Uso: python provas/gravar_relatorio.py
"""

from __future__ import annotations

import comum  # noqa: F401  (põe a raiz da cópia no caminho)

import relatorio  # noqa: E402

TEXTO = r"""# Por que o número da página e o cabeçalho sumiram em dois livros editados

**Do que se trata.** Na edição de 22/12, o Automático cortou dois livros com a caixinha **"Cortar seguindo o conteúdo
(como o ScanTailor)"**, da etapa "Cortar as bordas". No **"Comentário aos Versos Áureos"** (texto digitado) sumiu o
número da página em 10 páginas. Na **"Análise dialéctica do marxismo"** (escaneado em tons) sumiu a linha de cima, com o
título e o número, em 6 páginas. Refiz as 16 páginas numa cópia, com as mesmas opções: o programa faz exatamente o mesmo
corte, número por número, e perde as mesmas coisas. Nada mudou no programa nem nos livros.

**A resposta curta.**

1. Quem decide o que é texto e o que é sujeira, nesse jeito de cortar, é a conta do ScanTailor que o programa usa. Ela
   joga fora uma linha solta perto da beirada da página (o número sozinho no pé, o cabeçalho sozinho no alto) quando
   essa linha fica mais perto da beirada do que do resto do texto.
2. **Nos Versos**, o corte seguiu essa conta e o número ficou de fora em 10 das 112 páginas.
3. **No Marxismo**, o corte guardou o cabeçalho, mas a opção "Achar a página dentro da borda preta do scanner", com
   "até a moldura" e "pintar de branco", pinta de branco tudo o que essa conta deixou de fora. O cabeçalho foi pintado.
4. O aviso "Corte deixou algo de fora", que devia aparecer nessas páginas, apareceu em 5 das 16.
5. É **defeito do programa**, não escolha de quem editou (explico abaixo).

## Versos Áureos: o número fica fora do corte

![Versos Áureos: o pé das 10 páginas, o scan com o corte (azul) e a página editada](provas/relatorio/versos-resumo.jpg)

Em azul, o corte que o programa fez; em vermelho, o número que ficou de fora. À direita, a página editada, sem o número
(na página 2, só sobrou a metade de cima dele).

O corte é a caixa que o ScanTailor achou, mais 1 mm, aumentada até o tamanho da maior página do livro, metade para cada
lado. Nas outras 102 páginas a caixa do ScanTailor pega o número, e ele fica. Nestas 10 a caixa o deixou de fora, e o
aumento não chega até ele: nas de pouco texto (a folha de rosto, o fim do índice, o fim de um capítulo, o poema da
página 18) o corte fica encostado no alto da página e acaba antes do pé.

![Versos Áureos, página 18: o scan com a caixa do ScanTailor (laranja) e o corte (azul), a página feita agora na cópia e a página editada](provas/relatorio/versos-p018.jpg)

## Análise dialéctica do marxismo: o cabeçalho é pintado de branco

![Análise dialéctica: o alto das 6 páginas, o scan com o corte (azul) e a área que fica sem pintar (roxo), e a página editada](provas/relatorio/marxismo-resumo.jpg)

Aqui o corte (azul) vai até o alto da página e pega o cabeçalho. Mas a borda preta estava ligada com "até a moldura" e
"pintar de branco", para tirar a sombra preta da beirada do livro. Essa opção pinta de branco tudo o que fica fora do
retângulo roxo, que é a caixa do ScanTailor mais 1 mm. O cabeçalho está fora do roxo e foi pintado junto com a sombra.

![Análise dialéctica, página 143: o scan, a página feita agora na cópia e a página editada](provas/relatorio/marxismo-p143.jpg)

## Por que o ScanTailor joga fora a linha solta (a prova)

Pus papel branco a mais entre a linha que sumiu e a beirada da página, numa cópia, e passei de novo pela mesma conta do
programa. **No Marxismo, com 1 cm a mais em cima, o cabeçalho passou a entrar na caixa nas 4 páginas que testei. Nos
Versos, com 1 cm a mais embaixo, o número entrou em 3 de 4** (na página 2 só entrou com 2 cm). E o número levado para
perto da última linha do texto entrou também. Quem decide é a distância até a beirada: é a regra do ScanTailor de
tratar como sujeira o que fica isolado perto da borda da folha (como a sombra do scanner).

## O aviso que devia aparecer

Para esse caso o programa tem o aviso "Corte deixou algo de fora", com o botão de usar o corte aumentado. Você decidiu
em outubro que, quando esse corte deixa tinta de fora, o programa "Só avisa". O aviso apareceu em 5 das 16 páginas
(Versos 7, 21, 22, 27 e 72), e não apareceu nas outras por três motivos:

- **O aviso só olha o corte, nunca a pintura de branco.** No Marxismo o cabeçalho estava dentro do corte, e quem o
  apagou foi a pintura: nenhuma das 6 páginas avisou do cabeçalho.
- **Página com pouco texto.** Nos Versos 2, 3 e 54, o programa acha que a página "quase não tem tinta" e não procura o
  que ficou de fora.
- **Número no canto.** O aviso só conta a peça que está embaixo ou em cima do texto. Nos Versos 1 e 18 o corte ficou
  mais para a esquerda e o número, no canto direito, ficou "de lado".

E o aviso só aparece quando a página é desenhada (na tela ou no PDF), não logo depois do Automático. Por isso quem editou
viu 1 aviso no "Para revisar" dos Versos, e os outros só foram gravados quando o PDF foi feito.

## Defeito ou escolha

- A conta do ScanTailor deixar de fora uma linha solta é o jeito do ScanTailor; o programa já sabia disso desde outubro
  (o número "[ 115 ]" do Opus Majus).
- **Defeito 1:** a pintura de branco usa uma caixa e o corte usa outra. O corte guardou o cabeçalho e a pintura o apagou,
  sem aviso nenhum.
- **Defeito 2:** o aviso falha nas páginas de pouco texto, no número do canto e em tudo o que a pintura apaga.
- Os dois vão contra o que você decidiu: "não comer conteúdo" e, quando o corte deixa algo de fora, "Só avisa".

## Acontece com os outros jeitos de cortar?

Mesmas páginas, outros jeitos (na cópia; nos 2 livros):

| Jeito de cortar | Versos: o número | Marxismo: o cabeçalho |
|---|---|---|
| O da edição (seguindo o conteúdo; no Marxismo, com a borda preta pintando) | some nas 10 | some nas 6 |
| Só "Cortar as bordas" (sem "seguindo o conteúdo", sem borda preta) | **some em VERSOS_COMUM das 112** (pior) | fica nas 6 (na 124 o cabeçalho já está meio fora do scan) |
| Seguindo o conteúdo, sem a borda preta | some nas 10 | fica nas 6 |
| Seguindo o conteúdo, com a borda preta **cortando** em vez de pintar | (não se aplica) | fica nas 6 |
| Só a borda preta "até a moldura", pintando | (não se aplica) | some nas 6 |
| Só a borda preta "só o preto", pintando | (não se aplica) | SO_PRETO |

Duas coisas que o quadro mostra:
- **Só "Cortar as bordas" é pior nos Versos:** a conta de sempre do programa joga fora a peça pequena e solta perto
  da beirada, e o número do canto cai nela. É um defeito que já está anotado na Lista de bugs desde 22/10 ("Corte
  automático deixa de fora peças pequenas e soltas"), esperando provas em páginas de verdade: estas são.
- **O que apaga o cabeçalho do Marxismo é o "até a moldura" pintando**, com ou sem "seguindo o conteúdo".

![Marxismo, as 6 páginas com a borda preta cortando em vez de pintar: o cabeçalho fica](provas/relatorio/tipos-marxismo-cortar.jpg)

## E nos outros tipos de livro da planilha?

Com "seguindo o conteúdo" (a receita de cada tipo), olhei o livro inteiro por programa e, a olho, cada página que o
programa apontou e outras com cabeçalho e número:

| Tipo | Livro | O número e o cabeçalho |
|---|---|---|
| Fundo separado | Obres de Ramon Lull, vol. 3 (páginas 1 a 150) | ficam |
| Já em preto e branco | Artificium sive ars brevis (90) | ficam |
| Duas páginas por folha | Filosofia Concreta, tomo 3 (194 páginas) | ficam |
| Em tons | Análise dialéctica do marxismo | o cabeçalho some em 6 (com a borda preta pintando) |
| Texto digitado | Comentário aos Versos Áureos (112) | o número some em 10 |

Nos três primeiros, o cabeçalho e o número têm margem de papel até a beirada do scan, e a conta do ScanTailor os
guarda (as marcas vermelhas que o programa apontou eram ciscos e riscos da beirada, não texto).

![Duas páginas por folha (Filosofia Concreta): o cabeçalho fica](provas/relatorio/tipos-tipo-d.jpg)

## O que dá para fazer (você escolhe; nada foi mudado)

- **Nos dois livros já editados:** refazer as 16 páginas. Nos Versos, com o corte à mão (o botão "usar o corte aumentado"
  do aviso só existe nas 5 páginas que avisaram); no Marxismo, cortando em vez de pintar nessas páginas. Ou refazer o livro com outro
  jeito de cortar.
- **No programa (precisa de pedido e aprovação seus):** a pintura de branco usar a mesma caixa do corte; o aviso olhar
  também o que a pintura apaga, as páginas de pouco texto e o número no canto; e o corte não jogar fora uma linha solta
  com tamanho de letra (número, cabeçalho) que está na coluna do texto.
- **Nos próximos livros, enquanto não houver conserto:** no texto digitado, nenhum dos jeitos de cortar guarda o número
  do canto em todas as páginas (é a pergunta 4 da edição, "passar pelo programa ou não"); nos escaneados com sombra,
  "cortar" em vez de "pintar" guardou o cabeçalho nas 6 páginas, mas não testei se tira a sombra tão bem quanto.

**Situação:** só investigação. Nada mudou no programa nem nos livros de "Livros para imprimir".

## Como foi feito e o que fica de ressalva

- Os livros foram copiados para uma pasta de rascunho e passados pelas funções do próprio programa, sem abrir a janela,
  com as opções que a edição deixou gravadas no projeto dela. O corte refeito é igual ao da edição nas 16 páginas.
- As 16 páginas foram olhadas uma por uma (imagens `provas/versos-pNNN.png` e `provas/marxismo-pNNN.png`).
- A contagem do livro inteiro é por programa (a tinta que não chega à página que sai). No digitado ela é exata; nos
  escaneados ela aponta também ciscos e riscos, e por isso cada página apontada foi olhada a olho.
- Nos outros tipos usei um livro de cada, com o filtro desligado (o corte e a pintura são medidos antes do filtro); no
  Marxismo, os outros jeitos foram medidos nas páginas 100 a 215; nas Obres, nas páginas 1 a 150.
- Não testei se "cortar" em vez de "pintar" deixa mais sombra preta no Marxismo.
"""


if __name__ == "__main__":
    import json
    import sys
    texto = TEXTO
    trocas = json.loads(sys.argv[1]) if len(sys.argv) > 1 else {}
    for chave, valor in trocas.items():
        texto = texto.replace(chave, valor)
    feito = relatorio.gravar(texto, comum.PROVAS.parent / "corte",
                             titulo="Por que o número da página e o cabeçalho sumiram")
    print({k: str(v) for k, v in feito.items()})
