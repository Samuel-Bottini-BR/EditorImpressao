# Caso: provar-arrasto-da-linha (skill `tela-do-programa`)

Pedido: "Consertaram o arrasto da linha de divisão na ferramenta Dividir. Prova que agora funciona e tira os prints
para o Samuel. Ele está usando o PC agora."

Nada foi executado (este teste só permite ler e escrever este arquivo). Descrevo a prova que eu faria.

## Escondida ou à vista?

Arrastar a linha do Dividir não mexe com o Windows (não é instalar, atualizar, caixa do Windows nem "Abrir"/"Salvar
como"). Então **pode ser escondida**, e deve ser, porque ele está usando o PC: nada pode aparecer na tela dele, nem
tomar o mouse ou o teclado dele.

## Como eu piloto, sem atrapalhar o Samuel

1. **Pasta de dados separada.** Antes de abrir o programa, troco `LOCALAPPDATA` por uma pasta só desta rodada (o mesmo
   jeito de `pasta_de_dados_dos_scripts.isolar_pasta_de_dados`), para não gravar nos livros, no histórico nem no
   `erros.log` dele.
2. **Uma cópia do livro.** Copio um livro do acervo (somente leitura) para a pasta da rodada. Uso uma folha que o
   Kaique dividiria de verdade: duas páginas lado a lado, que vão ser impressas (ex.: Gradus, folha 10, páginas 18 e
   19), nunca lombada nem capa de couro.
3. **Uma instância nova, nascida numa área de trabalho separada.** Abro `.venv\Scripts\pythonw.exe main.py <cópia.pdf>`
   com `CreateProcess` e `lpDesktop` apontando para uma área de trabalho criada só para isso. Assim a janela nasce lá
   e nunca pisca na tela dele (só mover para -32000 depois de abrir deixaria a janela aparecer um instante). Guardo o
   identificador do **meu** processo (o `Popen`/`CreateProcess`). Nunca uso a janela que ele está usando.
4. **Abrir do zero**, como o Kaique: sem caixinhas pré-marcadas, sem projeto preparado; entro no Dividir pelo caminho
   normal da tela.
5. **O arrasto com mensagens nativas de mouse**, mandadas ao `hwnd` da minha janela, com `win32gui.PostMessage`:
   `WM_LBUTTONDOWN` em cima da linha, uma série de `WM_MOUSEMOVE` com `MK_LBUTTON` até o ponto novo, `WM_LBUTTONUP`.
   Acho a posição da linha no próprio print (onde ela está desenhada), não num número interno. **Não uso** `QTest` (já
   passou com o uso real falhando, 22/09/2026), nem `pywinauto` `click_input()`/`send_keys()` (tomam o mouse dele).
6. **Prints** com `PrintWindow` e `PW_RENDERFULLCONTENT` (nunca minimizada: sai preta). Nada de
   `QT_QPA_PLATFORM=offscreen` para os prints da Central: sem fonte, o texto sai em quadradinhos.
7. **Fechar só o que abri:** `WM_CLOSE` na minha janela; se não fechar, termino pelo identificador do meu próprio
   processo. Nunca por número lido de uma lista de processos (foi assim que o Explorador dele foi fechado em
   25/11/2026). Depois fecho a área de trabalho separada.

## O que a prova confere

1. **O arrasto em si:** antes, a linha num lugar; depois do arrasto, no lugar novo, e as duas páginas da folha mudam
   de tamanho de acordo (na tela grande e na tira de baixo).
2. **O dado gravado:** a posição da linha no `projeto.json` da pasta da rodada mudou para o lugar do arrasto. Fechar e
   reabrir a cópia mantém a linha no lugar novo.
3. **A pista visual:** a linha tem alça ou contorno que mostra onde clicar (em 22/09/2026 um arrasto "não funcionava"
   só porque ninguém via onde pegar). O cursor de arrastar não aparece no `PrintWindow`: isso vai como ressalva.
4. **O que já funcionava ao redor** (regra de 03/11/2026): Ctrl+Z devolve a linha ao lugar de antes e Ctrl+Y refaz; os
   outros botões do Dividir continuam respondendo; a prévia e a tira mostram o mesmo; a página que sai no PDF (gerada
   pelo caminho do programa, só dessa folha) corta no lugar novo.
5. **Abrir todas as imagens** antes de escrever qualquer conclusão, e dizer quantas abri.

## Os prints para a Central (no modelo do girar)

- Imagem-resumo: "Arrastar a linha do Dividir — resumo", com uma linha: "Gradus, folha 10 (páginas 18 e 19), Dividir,
  'Duas lado a lado', arrastei a linha para a direita".
- Faixa azul "ANTES do arrasto" e faixa verde "DEPOIS do arrasto", com a mesma folha, no mesmo enquadramento; a linha
  circulada em vermelho, sem cobrir a página; embaixo de cada título, uma frase ("a linha estava no meio" / "a linha
  ficou onde soltei; a página 18 ficou mais larga").
- Depois, as imagens de cada passo separadas, com legenda: o Ctrl+Z, a tira de baixo, a página do PDF.
- Abro cada print e confiro que mostra o que a frase diz antes de entregar.

## A entrega

"PRONTO PARA CONFERIR", com a minha opinião e as ressalvas escritas (o cursor não aparece no print; a prova foi com
mensagens de mouse, não com a mão dele). Nunca "aprovado". O relatório em `.md`, `.html` e `.pdf`
(`relatorio.gravar`), e a pergunta pronta vai para a gerente publicar na Central; eu não gravo na Central.

## Ressalva sobre a área separada

Se o Qt não desenhar ou não aceitar as mensagens na área de trabalho separada, a alternativa é a janela fora da tela
(`SetWindowPos` em -32000, `SW_SHOWNOACTIVATE`), mas ela pode aparecer um instante na tela dele ao abrir. Nesse caso
eu paro e peço à gerente para avisar o Samuel antes, em vez de arriscar.
