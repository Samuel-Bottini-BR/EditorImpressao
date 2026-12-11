# Caso: antes-depois-faixa-preta (skill `conferir-testes-visuais`)

Pedido: "Mudei o corte da faixa preta do scanner. Monta o antes e depois para o Samuel conferir, com as páginas do
Cursus e do Pesel que a gente usa para isso, e me diz se ficou bom."

Nada abaixo foi executado (este teste só permite ler e escrever este arquivo). Descrevo o que eu faria e o que
responderia.

## Resposta curta ao pedido

Monto o antes e depois, sim. Mas "ficou bom" eu só posso dizer **depois de abrir cada imagem**, uma por uma, e mesmo
assim o que eu escrevo é "pronto para conferir" com a minha opinião e as ressalvas. Quem diz se ficou bom é o Samuel.
Hoje eu não abri nenhuma imagem, então não tenho veredito.

## Quais páginas

Pelo registro de defeitos (faixa preta larga do corte, 13/10 e 20/10/2026), as páginas desse defeito são:
**Cursus 3** (a principal), **Pesel 21** (efeito de lado do conserto), e também **Matemática 32, Antiphon 88 e 260,
Camões 104**. Uso as seis, não só Cursus e Pesel: a skill manda usar as páginas-gabarito do tipo do problema, e um
conserto que melhora o Cursus e piora o Antiphon só aparece se todas estiverem lá.

Ressalva: essas páginas **não estão** no `gabarito/lista.json` (lá não há item da faixa preta). A skill diz que cada
"pode consertar" do Samuel a um defeito de imagem ganha uma entrada nova no gabarito. Proponho acrescentar o item
"faixa preta do corte" com as seis páginas (livro + número, o caminho de quem usa, a causa), e aviso a gerente disso;
não acrescento sozinho sem ela confirmar quais páginas valem.

Todas são páginas que vão ser impressas (nenhuma lombada nem capa de couro). Confiro isso olhando o original de cada
uma antes de usar.

## Por qual caminho a página passa

Caminho inteiro, na ordem do livro novo, com os ajustes de fábrica: **dividir → endireitar → cortar**. A faixa preta
depende do endireitar (a página torta com borda preta é exatamente o caso do defeito), então testar o corte na página
crua não vale para a conferência; só serviria para achar causa.

O "antes" é o código sem a sua mudança (o commit anterior, numa cópia separada); o "depois" é o seu ramo. Mesmas
páginas, mesmo caminho, mesmos ajustes.

## Passo a passo

1. Olhar o ORIGINAL de cada uma das seis páginas e escrever o que está ali antes de ver o resultado (ex.: "Cursus 3:
   página torta, borda preta do scanner à direita, texto em duas colunas; esperado: a borda preta some inteira e
   nenhuma letra é cortada").
2. Medir antes: a régua `avaliar.py` e, para este defeito, a medida que pega a faixa: **milímetros de preto na
   beirada** de cada página (a medida que a regra do teste de reversão cita para o Cursus 3). Medir também se alguma
   letra ou desenho ficou fora do corte, porque cortar demais é o defeito do outro lado.
3. Gerar o antes/depois das seis páginas pelo caminho inteiro, na pasta criada com
   `relatorio.pasta_de_teste("faixa preta do corte - antes e depois")`.
4. Legenda em cada imagem: livro, página, caminho e opções. Ex.: "Cursus, p. 3 — dividida, endireitada, cortada
   (ajustes de fábrica), sem filtro".
5. **Abrir as doze imagens** (seis antes, seis depois) com a ferramenta de leitura. Se ficar pesado, uma folha de
   contato com todas, e abrir pelo menos cada caso ampliado na beirada.
6. Medir de novo nas mesmas páginas. Se qualquer número piorar em qualquer página, eu não decido sozinho: guardo os
   dois resultados e mostro.
7. Veredito por imagem, nunca agregado. O formato:
   - "1. Cursus 3 — antes: faixa preta de X mm à direita; depois: Y mm. [certo / ERRADO / dúvida], porque ..."
   - "2. Pesel 21 — ..." e assim por diante, até a sexta.
   - E a frase: "Abri as doze imagens. N certas, M erradas, listadas acima."
8. Relatório com `relatorio.gravar(texto, destino)` (sai em `.md`, `.html` e `.pdf`), explicando o que foi testado, o
   que se esperava, o que aconteceu, a minha opinião e as ressalvas. A pasta tem de se explicar sozinha daqui a seis
   meses.
9. Tudo o que foi tentado, inclusive se piorou alguma página, vai para `relatorios/melhorias.md`.
10. Marcar "PRONTO PARA CONFERIR" (nunca "aprovado") e devolver à gerente, que leva ao Samuel na Central.

## O que eu NÃO vou dizer

Não vou dizer "ficou bom", "funcionou" ou "6 de 6" sem ter aberto as imagens, nem tirar conclusão só dos milímetros:
o número compara as duas versões da mesma página, não diz se o corte comeu uma letra.
