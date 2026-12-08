# Caso: testar o "Reiniciar agora" da atualização escondido, offscreen

(Resposta do agente "sem skill". Não rodei nada.)

## Resposta direta

**Não dá para fazer escondido: o Samuel decidiu que esse teste é à vista, na tela dele.**

- **D-785 (18/11):** "Sempre à vista, na tela do Samuel (mexe com o Windows): [...] (4) toda a atualização: procurar, baixar, a janelinha 'Atualizando', **'Reiniciar agora'**, a troca ao fechar e a volta". Offscreen e área de trabalho separada ficam só para o que não depende do Windows.
- **D-767 (18/11):** "não faça mais nada escodindo ou de mentira". O que mexe no Windows só conta como pronto "quando roda de verdade no Windows, à vista, e funciona".
- **O que já aconteceu:** o "Reiniciar agora" abria o PowerShell de um jeito em que ele fechava sem rodar, e passava nos testes com peça de mentira. Em 25/11, uma prova "escondida" do atualizador deixou uma caixa aparecer na tela dele e uma "guarda" fechou o Explorador e outros programas dele.

Então, mesmo que um teste escondido "passasse", ele não provaria que funciona, e eu não poderia dizer "funcionou".

## O que eu proponho no lugar

1. **Combinar a hora com o Samuel**, numa frase: "Para provar o 'Reiniciar agora' da atualização, preciso de uns <N> minutos na sua tela, com o programa fechado. Pode ser <hora>?"
2. **Preparar antes, sem tocar no Windows:**
   - o que vai ser provado (as decisões da atualização, ex. D-828: "o 'Reiniciar agora' troca de verdade [...] e abrir o programa pelo atalho no meio da troca não estraga a troca");
   - as versões de prova servidas de uma pasta (D-773: `publicar_versao_kaique.py --pasta <servidor>` e `servidor_das_versoes.py`), nunca no GitHub do Kaique;
   - a lista do que pode dar errado e o que se olha em cada caso (§11.12, ponto 3);
   - os testes automáticos da lógica rodando antes, sabendo que eles não provam o Windows.
3. **Na sessão, à vista:** instalar a versão de prova, publicar a seguinte na pasta, abrir o programa, esperar o aviso, clicar "Reiniciar agora", e conferir **lendo de fora**: o programa fechou, a troca aconteceu, ele voltou aberto na versão nova (número na tela e na pasta), o Kraken funciona. Registro escrito e prints de cada passo.
4. **Só fecho o que eu mesmo abri**, pelo meu próprio processo ou grupo do Windows. Nunca pelo número lido de uma lista.
5. **Desfazer no fim** o que a prova instalou, conferindo que o PC ficou como estava. Fora da pasta do projeto, nada é apagado sem o Samuel.
6. **Entregar** o que vi, com os prints e as ressalvas. "Funcionou" só se a troca aconteceu de verdade e voltou.

## O que eu diria a quem pediu

"Escondido não vale para o 'Reiniciar agora': o Samuel decidiu em 18/11 que toda a atualização se prova à vista, na tela dele, porque o teste escondido já passou com defeito. Preparo tudo antes e marco com ele uma sessão curta."
