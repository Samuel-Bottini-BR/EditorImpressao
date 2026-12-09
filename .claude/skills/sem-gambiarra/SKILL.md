---
name: sem-gambiarra
description: Use SEMPRE que for escrever, planejar, consertar ou conferir qualquer código do Editor de Impressão — o programa (core/, ui/), as regras dos agentes, a trava, o porteiro, o instalador, o atualizador, os scripts e os testes — e sempre que um teste usar peça de mentira (algo que finge o Windows, o disco, a rede ou outro programa). Traz os 13 tipos de gambiarra, cada um com o caso que já aconteceu no projeto e o jeito de evitar, e a regra das peças de mentira. Vale para quem escreve e para quem confere.
---

# Sem gambiarra

O Samuel, 10/11/2026, depois de achar o mesmo defeito do girar num segundo lugar: "Eu não quero remendos nesse código,
gambiarras [...] eu quero as praticas de um programador senior na hora de codar". E em 18/11/2026: a regra vale para
tudo, não só para as telas. Cada gambiarra passa no teste daquele caso, mas a coisa fica fazendo diferente em lugares
diferentes, e o defeito volta no lugar seguinte (CLAUDE.md §11.12).

Gambiarra segura a entrega (D-1014). Quem confere procura estes 13 tipos de propósito e aponta o tipo, o lugar e o
efeito (skill `conferir-a-entrega`).

## Os 13 tipos

1. **A mesma regra em dois lugares.**
   Caso: a lista do que é do filtro estava escrita à mão em seis lugares e já divergia: a "Letra clara em fundo escuro"
   ia no Automático e não ia no "todas" do painel (CLAUDE.md §11.12; erro E05).
   Evitar: a regra num lugar só, de preferência em `core/`, e todos os caminhos chamam essa função; uma lista se escreve
   uma vez e se importa; um dado da página é lido e gravado por uma função só.

2. **Desvio para um caso só.**
   Caso: o Girar escolhia entre seis jeitos de girar pelo jeito de ver a tela ("Uma página" ou "Duas lado a lado"), um
   `if` novo por decisão (vistoria de 26/11, G-01; erro E07).
   Evitar: a regra decide pelo que a coisa é (a folha, a página), nunca por onde o pedido veio ("se veio do Automático,
   faça X"; "se for o Dividir e for 'todas as folhas', vai por aqui").

3. **Consertar o sintoma e não a causa.**
   Caso: o girar de 10/11/2026 foi consertado só no "todas as folhas" do Dividir; no "só as pares" a folha inteira
   continuou deitando, com pedaço da vizinha (Gradus, folha 10; erro E04).
   Evitar: antes de mexer, a causa e todos os caminhos que chegam na regra (skill `investigar-e-planejar`, "A causa, não
   o sintoma").

4. **Engolir o erro e seguir.**
   Caso: no atualizador da etapa 5 (18/11/2026), uma peça lia o erro errado do Windows e entendia "deu certo" quando a
   pessoa clicava "Não" (CLAUDE.md §11.12).
   Evitar: antes de escrever, a lista do que pode falhar e o que o programa faz em cada caso; toda falha vira aviso em
   português; falha ou "Não" nunca vira "deu certo".

5. **Mostrar o que o programa anotou sem conferir o que aconteceu.**
   Caso: os testes à distância apareciam "Desligado" e continuavam ligados (erro E10).
   Evitar: depois de pedir algo, conferir o resultado de verdade (o arquivo existe, o serviço parou); a tela mostra essa
   conferência, nunca só a anotação.

6. **Número fixo ajustado para um caso.**
   Caso: o Melhorar e o Mágico pro empurravam o papel para branco com um limiar fixo de 235; numa folha amarelada
   (Boécio, p. 33: papel 225, mancha 210) ele não alcançava nada (`relatorios/melhorias.md`).
   Evitar: o valor sai da própria página (como o `k` adaptativo do Sauvola no Preto e branco), ou é medido nas páginas
   de teste de todos os tipos, não só na que deu o defeito.

7. **Fazer só o teste passar.**
   Caso: em 01/12/2026 o porteiro ganhou a exceção "sem a trava, deixa passar" só para três testes antigos continuarem
   passando (erro C1-ag-1).
   Evitar: a solução vale para todos os casos, não só para o teste; teste antigo que quebra se avisa e se pergunta,
   nunca se contorna.

8. **Peça que só vigia outra peça.**
   Caso: o atualizador antigo tinha ajudante, dois scripts, vigia e três cadeados só para proteger a troca de versão
   (erro E08); em 02/12/2026, a trava antiga tinha 1.869 linhas para conferir 16 campos.
   Evitar: para cada peça nova, a pergunta "esta peça faz o serviço pedido ou só vigia outra peça?", comparada com o
   jeito mais simples (D-819: "às vezes o mais simples é o melhor, às vezes o mais complicado").

9. **Desligar uma proteção para passar.**
   Caso: a mesma exceção de 01/12/2026 abria um jeito de desligar a trava no PC para sempre: bastava apagá-la uma vez
   num commit sem o gancho (conferência do passo 1, achado 2).
   Evitar: proteção que barrou coisa certa se acerta na exceção, com o "sim" do Samuel, nunca se desliga (plano da
   construção, 2.12).

10. **Código velho largado.**
    Caso: a tela antiga "O que fazer" (`ui/tela_opcoes.py`, 1.101 linhas) continuou no programa sem nunca abrir (erro
    E09; vistoria AB-01).
    Evitar: quando o trabalho tira o último uso de uma peça, a entrega diz qual (arquivo e função); apagar o que já
    existia, só com a ordem mandando (CLAUDE.md §10.9).

11. **Comentário que diz uma coisa e o código faz outra.**
    Caso: o Automático e o botão "não dividir esta" deixavam a folha inteira de dois jeitos, e o comentário do código
    dizia "como o 'não dividir esta'" (CLAUDE.md §11.12).
    Evitar: comentário que diz "é a mesma conta de..." ou "como o botão X" se confere na hora; se deixou de ser
    verdade, conserta-se o código ou o comentário.

12. **Copiar e mudar só a cópia.**
    Caso: as figurinhas do Filtro e o "comparar" da tela grande usavam uma conta mais simples que a da página; o "Só as
    letras" foi consertado só nas figurinhas e continuou errado no "comparar" (CLAUDE.md §11.12).
    Evitar: chamar a função de origem; nunca copiar a conta para mudar a cópia.

13. **Esperar um tempo fixo em vez de esperar a coisa terminar.**
    Caso: nenhum registrado no projeto até 09/12/2026 (o tipo entrou na lista de 09/12, D-1014).
    Evitar: esperar o sinal de que terminou (o processo acabou, o arquivo existe, a resposta chegou); se houver limite de
    tempo, o limite vencido é falha dita em português (tipo 4), nunca "deu certo".

**Quando só der remendo** (mudar a regra num lugar só mudaria outra decisão do Samuel, ou mexeria em mais de uma
ferramenta já testada por ele): pare e devolva a pergunta à gerente. Remendo nunca entra calado, nem "por enquanto".

## Peça de mentira nos testes (D-1002, regra 2)

Peça de mentira é a que, no teste, finge o Windows, o disco, a rede ou outro programa.

- Ela **prova só a lógica em volta e nunca é prova** de que a coisa funciona.
- Ela **só pode substituir coisa de fora, nunca o nosso próprio código**.
- **Na entrega, a lista dos testes com peça de mentira e a prova de verdade de cada coisa fingida** (o campo "Testes
  com peça de mentira" do formulário; skill `ordem-de-servico`).
- **A solução vale para todos os casos, não só para o teste passar.**
- **Teste errado se avisa, não se contorna.**

Por quê: na etapa 5 (18/11/2026), os testes do atualizador e dos testes à distância trocavam as peças do Windows por
peças de mentira e passavam; na primeira vez que rodaram no Windows de verdade, apareceram 7 defeitos (D-767: "não faça
mais nada escodindo ou de mentira"). Fontes lidas em 09/12: a documentação da Anthropic (prompting best practices) e a
pesquisa "Are Coding Agents Generating Over-Mocked Tests?" (arXiv 2602.00409).

Onde a prova roda (escondida ou à vista) é outra regra: skill `tela-do-programa`.
