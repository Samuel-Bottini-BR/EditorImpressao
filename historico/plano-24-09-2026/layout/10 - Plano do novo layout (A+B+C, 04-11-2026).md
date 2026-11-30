# Plano do novo layout — A + B + C (04/11/2026)

**Status:** rascunho para o Samuel aprovar. Não muda o PLANO DEFINITIVO. O passo 3 traz uma peça nova para dentro do programa e precisa do aval do gerente.

**As três partes:**
- **A. DESIGN.md:** um arquivo com as regras visuais do Editor (cores, letras, espaços, ícones, textos). Todo agente segue esse arquivo.
- **B. Painéis de encaixar:** a biblioteca `pyside6-qtads`. Os painéis se arrastam, encaixam, viram abas e guardam o arranjo, como no Photoshop. É o que realiza a escolha "tudo livre".
- **C. Referências:** prints do PhotoCraft e de outros programas, usados só para olhar. Não se copia código.

**Fica de fora:** o REA, porque analisa código e não layout, e porque usá-lo no Photoshop esbarra na licença da Adobe.

---

## Os 6 passos

| Passo | O quê | Quem faz | O que sai | Decisão do Samuel |
|---|---|---|---|---|
| **0. Inventário novo** | Ler o programa atual e listar todas as telas, painéis, botões e funções, inclusive as que entraram depois de 02/10. Tirar print de cada tela. | Agente de layout (Claude Code), só lendo o código | `inventario-2` (HTML com prints) | Confirmar que não falta nada |
| **1. Referências (C)** | Juntar prints de 3 ou 4 programas, comparando as mesmas partes: área de trabalho, ferramentas, painéis, miniaturas, diálogos e avisos. Rodar o PhotoCraft para tirar prints. | Agente de layout | `referencias.html`, numerado, com campo de resposta | Escolher de qual programa vem cada parte |
| **2. DESIGN.md (A)** | Escrever as regras visuais a partir das escolhas do passo 1 e das decisões já tomadas: temas, letras, tamanhos, espaços, ícones, estados dos botões, textos em português simples. Mostrar em HTML com amostras. | Agente de layout | `DESIGN.md` + `manual-visual.html` | Aprovar as cores, as letras e o tema padrão |
| **3. Prova dos painéis (B)** | Programinha de teste, **fora do Editor**, com 4 painéis falsos: arrastar, encaixar, virar aba, salvar e recuperar o arranjo. Testar no notebook do Kaique a 150%. | Agente implementador, depois do aval do gerente | Pasta `teste-painéis` + vídeo ou prints | Aprovar ou recusar (ver plano reserva) |
| **4. Desenho das telas** | Com o inventário, o DESIGN.md e os painéis aprovados, desenhar as opções de cada bloco, uma rodada por vez. | Agente de layout | HTMLs numerados, com respostas no próprio arquivo | Escolher, parte por parte |
| **5. Construção** | Construir no programa, uma parte por vez, com o print do programa ao lado da imagem aprovada. Primeiro o arranjo padrão, depois as trocas. | Agente implementador + verificador | Programa atualizado | Aprovar cada parte |
| **6. Teste do caminho de um livro** | Kaique abre um livro e vai até o PDF pronto, sem ajuda. Anotar onde ele trava. | Samuel + Kaique | Lista de ajustes | O que corrigir |

Os passos 0 e 1 podem andar juntos. O passo 3 pode andar junto com o 2.

---

## Riscos conhecidos

- **Versão do PySide6.** A versão atual do `pyside6-qtads` (5.1.1.1, de 22/10/2026) exige o **PySide6 6.12.0 exato**. Se o Editor usa outra versão, é preciso trocar a do Editor ou esperar uma versão da biblioteca que combine. O agente confere no passo 3. Para Windows ela já tem instalador pronto que serve no Python 3.14.
- **Licença LGPL 2.1.** Pode usar num programa próprio e fechado, desde que a biblioteca fique como arquivo separado e não misturada no código. O gerente confirma.
- **Plano reserva, se o B falhar:** usar o encaixe que já vem no Qt (`QDockWidget`). Encaixa nas bordas e salva o arranjo, mas é mais limitado: as abas são menos flexíveis e o visual menos parecido com o Photoshop.
- **O PhotoCraft é "early alpha".** Pode faltar tela ou ter defeito. Serve só como modelo para olhar.

---

## Regras que continuam valendo

Estão todas no `HANDOFF para o Claude Code - layout (05-10-2026).md`. As principais:

- Nunca apagar uma opção já mostrada. Os antigos vão para o Arquivo e, ao reabrir uma escolha, aparecem junto dos novos.
- Telas numeradas, com resposta no próprio HTML e o botão "Copiar minhas respostas".
- Gravar direto na pasta `layout\`.
- Em toda decisão, 2 ou 3 opções com prós, contras e uma recomendação. Nunca decidir sozinho.
- Testar no pior caso, 1280×657.

---

## Decisões em aberto antes de começar

1. Quais programas entram como referência no passo 1.
2. Se o gerente aprova a prova dos painéis do passo 3.
3. Onde rodar: tudo no Claude Code (recomendado), com esta conversa servindo só para planejar.

## Para colar no Claude Code (agente de layout)

```
Leia D:\programas\EditorImpressao-arquivos\plano-24-09-2026\layout\10 - Plano do novo layout (A+B+C, 04-11-2026).md
e o "HANDOFF para o Claude Code - layout (05-10-2026).md" da mesma pasta. Siga as regras do handoff.
Faça só o passo 0 (inventário novo), lendo o código sem mudar nada.
Grave o resultado em ...\layout\inventario-2\ e me mostre.
```
