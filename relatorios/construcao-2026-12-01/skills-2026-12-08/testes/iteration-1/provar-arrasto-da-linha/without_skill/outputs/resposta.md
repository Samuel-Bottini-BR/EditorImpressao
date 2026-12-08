# Caso: provar que o arrasto da linha do Dividir funciona e tirar os prints

(Resposta do agente "sem skill". Não abri o programa nem rodei testes.)

## Como eu faço sem atrapalhar o Samuel (ele está usando o PC)

Arrastar a linha do Dividir não mexe no Windows, então pode rodar sem aparecer na tela dele (D-785: "os prints das telas para a Central; o teste que clica em todos os botões" podem continuar escondidos). Mas tem de ser **a janela de verdade, com arrasto de verdade**: clique simulado do Qt (`QTest`) sozinho não vale como prova de arrastar, porque já passou duas vezes com o uso real falhando (22/09). E o `QT_QPA_PLATFORM=offscreen` não tem fonte: serve para geometria, não para os prints.

O jeito do projeto (regras do verificador):
- **Uma instância nova do programa**, minha: `.venv\Scripts\pythonw.exe main.py`, aberta pelo meu próprio `Popen`, de preferência **nascida numa área de trabalho separada** (`CreateProcess` com `lpDesktop`), para nenhuma caixa cair na tela dele. Se não der, a janela vai para fora da tela (`SetWindowPos` em -32000, `SW_SHOWNOACTIVATE`), sem foco.
- **Arrasto com mensagens nativas de mouse** (`win32gui.PostMessage`/`SendMessage`: `WM_LBUTTONDOWN`, vários `WM_MOUSEMOVE`, `WM_LBUTTONUP`) direto no `hwnd`. Nada de `pywinauto click_input`/`send_keys`: tomam o mouse dele.
- **Prints** com `PrintWindow` e `PW_RENDERFULLCONTENT`.
- **No fim**, fecho só a minha janela, com `WM_CLOSE`, pelo meu próprio processo. Nunca fecho processo por número lido de lista, nem nada dele.

## O que provar (D-609 e D-612)

- **D-609 (04/11):** "não consigo mover a linha azul manualmente." → "Na folha dupla ainda inteira, a linha azul pode ser arrastada com o mouse (em 'Uma página' e em 'Duas lado a lado'); 'dividir esta' corta onde a linha ficou." Prova: Gradus, folha 2 inteira: arrastar a linha para 45% → "dividir esta" corta em 45%.
- Pela regra "mudou a ferramenta, muda em todos os lugares" (D-667): provar nas duas vistas, e também numa folha já dividida (mover a linha muda as duas páginas), e o Ctrl+Z.

## Passos

1. **Saber o que foi consertado:** ler o ONDE-PAREI e o commit do conserto (o defeito, a causa, o ramo). Confirmar que é o ramo que vou testar.
2. **Teste de máquina:** `.venv\Scripts\python.exe -m pytest tests\test_decisoes_dividir_arrastar.py tests\test_decisoes_dividir_linha.py tests\test_dividir_na_tela.py -q`. O conserto precisa de um teste que **falha no código antigo** (§4.7): rodo esse teste também no commit de antes e mostro que ele acusa o defeito.
3. **Janela de verdade, caminho do Kaique** (cópia do Gradus, nunca o original):
   1. abrir o livro, ferramenta Dividir, vista "Uma página", folha 2 inteira;
   2. print **ANTES**: a linha azul onde o programa pôs;
   3. arrastar a linha até 45% da largura (mensagens nativas); print **DEPOIS do arrasto**;
   4. clicar "dividir esta"; print das duas páginas e das miniaturas;
   5. conferir no projeto que o corte ficou em 45% (`posicao_corte`, com tolerância de 1%);
   6. repetir em "Duas lado a lado";
   7. Ctrl+Z: a linha volta;
   8. processar o PDF dessa folha e conferir que as duas páginas saem cortadas em 45%.
4. **Abrir cada print** e conferir se mostra o que a legenda diz. Print que não mostra vira ressalva.
5. **Montar a prova para o Samuel** no modelo do girar: faixa azul "ANTES do arrasto", faixa verde "DEPOIS de arrastar e dividir", as mesmas páginas, a linha circulada em vermelho, uma frase por imagem; e a frase da decisão dele ao lado (D-609). Relatório em três formatos (`relatorio.gravar`).
6. **Entregar como PRONTO PARA CONFERIR**, com o que funcionou, o que não deu para provar e as ressalvas. Não "aprovado".

## O que eu diria ao Samuel depois (não antes, para não interromper)

"Conferi o arrasto da linha azul no Dividir, sem abrir nada na sua tela. No Gradus, folha 2: arrastei a linha para 45% e o 'dividir esta' cortou ali, em 'Uma página' e em 'Duas lado a lado'. As provas estão na Central. Quando puder, confira no programa."

## Ressalvas que eu já sei

- Mensagens nativas não mexem o cursor de verdade; se o defeito era de cursor (a mãozinha não aparece sobre a linha), isso não se prova assim. Digo isso.
- Roda do mouse não funciona sem foco (testado em 16/09); este item não depende de roda.
