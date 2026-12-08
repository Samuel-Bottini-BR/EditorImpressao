---
name: tela-do-programa
description: Use SEMPRE que for abrir, clicar, arrastar, tirar print ou testar a janela do Editor de Impressão, ou mexer em qualquer tela dele (ui/) — conferir um botão, provar um item de tela, montar prints para a Central, ou mudar uma tela. Diz quando a janela pode ficar escondida e quando tem de aparecer na tela do Samuel, como pilotar sem tomar o mouse dele, o que não funciona, e as regras de quem mexe na tela.
---

# A tela do programa: pilotar a janela e mexer nela

O Samuel usa o mesmo PC enquanto os testes rodam. Pilotar a janela errado já tomou o mouse dele, abriu caixa na tela
dele e, em 25/11/2026, fechou o Explorador e outros programas dele. E clique simulado já passou em teste enquanto o
uso de verdade falhava. Esta skill junta o que se aprendeu.

## Escondida ou à vista?

**Podem ficar escondidos** (não dependem do Windows): os testes automáticos do código, os prints das telas para a
Central, o teste que clica em todos os botões (`teste_botoes.py`), os testes de imagem, filtros e PDF.

**Sempre à vista, na tela do Samuel** (D-785, 18/11/2026), porque mexem com o Windows: instalar e desinstalar; a
pergunta "Deseja permitir...?"; a primeira abertura com o preparo; toda a atualização; os testes à distância; as
tarefas do Windows; qualquer coisa que mude o Windows; publicar uma versão; as janelas do próprio Windows dentro do
programa quando o teste é sobre elas ("Abrir", "Salvar como", arrastar o arquivo, imprimir). Isso só se faz com ele
avisado, na prova à vista, nunca por conta própria. **Na dúvida, vale "à vista" e se pergunta antes.**

Teste com peça de mentira não prova o que mexe no Windows: só conta rodando de verdade, à vista, e funcionando (D-767).

## Como pilotar sem atrapalhar o Samuel

- **Abra uma instância nova** do programa (`.venv\Scripts\pythonw.exe main.py`). Nunca use a janela que ele está usando.
- **Pasta de dados separada:** o teste nunca grava na pasta de dados de verdade do Samuel
  (`%LOCALAPPDATA%\EditorImpressao`: os livros abertos, o histórico, as configurações, o `erros.log`; regra de
  29/09/2026). O pytest já cuida disso (`tests/conftest.py`); script de teste que abre a janela chama
  `isolar_pasta_de_dados("<nome>")` (de `pasta_de_dados_dos_scripts.py`) antes de abrir qualquer coisa.
- **Só feche o que você mesmo abriu**, pelo identificador do seu próprio processo (o `Popen`) ou por um grupo do Windows
  criado na hora. Nunca por um número lido de uma lista de processos, nem pela lista de quem abriu quem: o Windows
  reaproveita números, e foi assim que o Explorador dele foi fechado em 25/11/2026. Ao terminar, feche a sua janela com
  `WM_CLOSE`.
- **Clique e arrasto:** mensagens nativas de mouse (`win32gui.SendMessage` / `PostMessage`, do `pywin32`) direto para o
  `hwnd` da janela. Funcionam sem foco e não roubam o mouse dele.
- **Não use** `pywinauto` `click_input()` / `send_keys()`: tomam o mouse e o teclado dele.
- **Clique simulado do Qt (`QTest`) sozinho não vale como prova** de clicar ou arrastar: em 22/09/2026 ele passou
  enquanto o uso real falhava, duas vezes.
- **Print sem aparecer na tela:** mova a janela para fora da tela (`SetWindowPos` em -32000, `SW_SHOWNOACTIVATE`) e
  capture com `PrintWindow` e `PW_RENDERFULLCONTENT`. Janela minimizada sai preta.
- **Caixa ou janela de verdade numa prova escondida:** só com o processo inteiro **nascido** dentro de uma área de
  trabalho separada (`CreateProcess` com `lpDesktop`), nunca entrando nela depois. Em 25/11/2026 só a linha principal
  estava na área separada, e uma caixa "Atualização" apareceu na tela dele.

## O que não funciona (não finja que testou)

- **Roda do mouse** (`WM_MOUSEWHEEL` por `PostMessage`) não funciona sem a janela em foco (testado 100 vezes em
  16/09/2026). Se o item depende da roda, diga isso na ressalva.
- **`QT_QPA_PLATFORM=offscreen` não tem fonte:** o texto sai como quadradinhos. Serve para geometria e imagem, não para
  conferir texto.

## Item de tela: a prova

- Pilote a **janela real** e tire prints; o print mostra exatamente o que a frase diz.
- Confira também o que já funcionava ao redor (os outros botões da mesma tela, o desfazer, a prévia), não só o item
  novo (regra do Samuel de 03/11/2026, "coisas novas não podem criar novos problemas").
- Abra o programa **do zero**, sem caixinhas pré-marcadas nem livro preparado, como o Kaique abriria.

## Quem mexe numa tela

- **A tela não faz conta própria.** Botões, menus, teclas e painéis que fazem a mesma coisa chamam a mesma função, de
  preferência em `core/`; nada de desvio na tela para um caso (CLAUDE.md §11.12). Se a regra precisa ir para `core/`,
  só os arquivos de `core/` nomeados na ordem de serviço (D-796).
- **Toda área de clicar ou arrastar tem pista visual** (cursor, alça, contorno): em 22/09/2026 um arrasto "não
  funcionava" só porque ninguém via onde clicar.
- **Toda função automática tem botão de ligar e desligar.**
- **A interface nunca congela:** processamento em `QThread`, com barra de progresso e cancelar que funciona.
- **Português do Brasil, sem jargão** (o Kaique vê "Força do preto", nunca "Sauvola"); textos com acento; **nenhum
  emoji em rótulo** (quebrou no Windows numa versão anterior). PySide6, nunca tkinter nem customtkinter.
