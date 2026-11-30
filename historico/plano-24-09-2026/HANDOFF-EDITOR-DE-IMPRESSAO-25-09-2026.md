# HANDOFF — Editor de Impressão (25/09/2026)

Documento único, para dar a outra conversa do Claude o contexto completo do projeto. **Ele resume, não substitui:** a fonte oficial é o `PLANO-DEFINITIVO.md` (pasta `D:\programas\EditorImpressao-arquivos\plano-24-09-2026\`). Se algo aqui divergir do plano, vale o plano.

---

## 1. O que é o projeto

- **Programa de Windows que restaura PDFs de livros antigos escaneados** e monta os cadernos para reimpressão.
- **De quem:** Instituto São Bento, do Pe. Rosenei. É um instituto católico de preservação de livros esgotados, ainda sem sede, apoiado pela empresa Sementes Ponto Alto.
- **Quem usa:** o **Kaique**, impressor do instituto, sem formação técnica. Hoje ele usa o **CamScanner no celular**. A interface é toda em português, sem jargão.
- **Quem decide:** o **Samuel**, que coordena a parte digital. Ele é professor e editor de vídeo e está aprendendo a programar.
- **Como ele quer ser tratado:**
  - respostas curtas e em português simples;
  - em toda decisão técnica, 2 ou 3 opções com prós e contras e uma recomendação;
  - **não decidir por ele** e não inventar detalhes que ele não deu.
- **Critério final, nas palavras do Samuel:** *"Eu quero que o papel saia branco, e o desenho também saia perfeito."*
- **Resultado-alvo:** o filtro **Mágico Pro do CamScanner**. Nas palavras do Kaique, ele *"removeu o amarelado do fundo, manteve apenas as letras e imagens preservando suas cores originais, e alinhou a página que estava inclinada"*.

### Tecnologia e regras técnicas fixas

- Python 3.14 (não rebaixar), **PySide6** (nunca tkinter/customtkinter), PyMuPDF, OpenCV, numpy, Pillow, DoxaPy, scikit-image.
- **Uma página por vez na memória.** Há livros de 300 MB.
- A tela nunca congela: o processamento roda em segundo plano, com barra de progresso e botão de cancelar.
- Nenhum erro fecha o programa. O erro vira aviso em português, e o detalhe técnico vai para `erros.log`.
- **Nenhum modelo que desenhe pixel** (IA generativa). IA só pode apontar onde as coisas estão, nunca desenhar.
- Textos da tela com acento. Caminhos de disco sem acento. Nenhum emoji na interface.
- **Licença:** código GPL liberado desde 17/09 (se um dia distribuir, é grátis e com código aberto).

### Onde ficam as coisas

| O quê | Onde |
|---|---|
| Código (git + GitHub `Samuel-Bottini-BR/EditorImpressao`) | `D:\programas\EditorImpressao` |
| Material de apoio | `D:\programas\EditorImpressao-arquivos\` |
| **Plano e documentos atuais** | `D:\programas\EditorImpressao-arquivos\plano-24-09-2026\` |
| Livros de teste (somente leitura) | `D:\programas\EditorImpressao-arquivos\TESTES EDITOR DE IMPRESSAO\LIVROS PARA TESTE\` |
| Testes do ScanTailor de 24/09 | `D:\programas\Scan Tailor\Testes de ajuste\` |
| Fotos do CamScanner (gabarito) | `...\plano-24-09-2026\camscanner\` |
| Fotos de referência de layout (UPDF) | `...\plano-24-09-2026\referencias-layout\` |

**Não confundir** com o **ExtratorPDF** (em `D:\programas\Scan Tailor\ExtratorPDF`), que é outro programa do Samuel.

**Máquinas:**
- PC do Samuel (desenvolvimento): placa GTX 1650 4 GB.
- Notebook do Kaique: Samsung Galaxy Book2, i5-1235U, 32 GB, SSD NVMe, **placa de vídeo integrada** (Iris Xe). É um bom computador, então a lentidão que ele sente é do programa, não da máquina.

---

## 2. Por que o projeto parou (mais de 1 mês sem sair do lugar)

- O trabalho foi para a tela (alças, atalhos, configurações), e não para a imagem.
- Muita coisa por vez: a sessão acabava antes do Samuel testar, e o trabalho acumulava sem commit.
- Testar era difícil: um atalho antigo abria código velho e janelas antigas ficavam abertas.
- O plano mudava a cada conversa: 5 versões de handoff, uns 110 itens e **nenhum aprovado pelo Samuel**.
- O seletor de gravura do ScanTailor foi **recriado** duas vezes a partir da descrição (31/07 e 16/09), e as duas falharam.

Hoje: 434 testes automáticos passam, mas isso só prova que o programa "não quebra", não que "ficou bom".

---

## 3. O que o Samuel quer que o programa faça

Fonte: documento "Vamos recapitular..." (12/09), com páginas reais de exemplo.

| # | Resultado | Página de exemplo |
|---|---|---|
| R1 | Papel branco, letras e gravuras intactas | Palatino 5, 7, 9 |
| R2 | Sumir com a mancha do verso (texto da folha de trás) | Palatino 10, Marial 862 |
| R3 | Margens iguais em todas as páginas, centralizando o texto, pensando na costura (esquerda e direita diferentes) | Palatino 57, Graduale 222-223, Horas 14 |
| R4 | Tirar manchas vermelhas e marrons sem mexer no título | Palatino 66, 76 |
| R5 | Endireitar linhas tortas | Graduale 221, Escola de Jesus 7 |
| R6 | Manter cores de verdade (tinta vermelha, iluminura, borda dourada) | Horas 11, 13, 47 |
| R7 | Tamanho final A4 com margem de encadernação | Siebmacher 7 |
| R8 | Apagar texto repetido em todas as páginas (ex.: endereço de site) | Escola de Jesus 7 |
| R9 | Seleção de letra, gravura e cor que funcione de verdade | — |

E também: OCR, camadas no PDF, montar cadernos, seleção no nível do Photoshop, layout estilo Photoshop/After Effects, e rodar rápido em qualquer PC.

---

## 4. As decisões já tomadas (24 e 25/09)

1. **Separar o escrito do fundo, automaticamente, como o Internet Archive faz.**
   - O Archive usa o programa aberto `archive-pdf-tools` (AGPL).
   - Primeiro o OCR marca onde está cada linha de texto. Só dentro dessas linhas ele procura a tinta (Sauvola), guardando a cor original. O fundo fica numa camada separada.
   - Por isso uma mancha fora das linhas nunca vira "letra".
   - Os PDFs do Opus Majus e do Palatino já vêm do Archive com essas duas camadas.
2. **Seletor de gravura: usar o código original do ScanTailor Advanced**, compilado e ligado ao programa (caminho A), e não uma tradução para Python.
   - Testado de verdade em 24/09: funciona bem em livro impresso com gravura (Escola de Jesus, Palatino, Horas 47).
   - Falha em página toda iluminada e transforma texto colorido em preto.
3. **As duas ferramentas juntas** (ScanTailor + OCR): uma cobre o ponto fraco da outra.
4. **Tudo automático, com botão de ligar e desligar** em cada função.
5. **PDF de saída pode sair em duas camadas** (letra em cima, fundo embaixo).
6. **Seleção manual no nível do Photoshop**, mas depois do automático, para corrigir onde ele errar.
7. **OCR:**
   - Primeiro, vários já treinados, só para achar o texto: Tesseract (modelos normais e os históricos da UB Mannheim), docTR, PaddleOCR, Kraken. Ficam os 2 melhores.
   - Depois, **treinar mais de um** para transcrever: Tesseract, Calamari e Kraken (no Windows, o Kraken precisa do WSL).
   - Nunca usar OCR com IA generativa sem decisão do Samuel (ver seção 8).
8. **Desempenho:** o Samuel testa no PC dele. Um teste de velocidade roda **uma vez** no notebook do Kaique para medir a diferença entre as máquinas.
9. **As mudanças de 17 a 23/09 ficam no programa** (aba Bordas, Configurações, três tipos de preto e branco, aba Marcar, página nova em "Original"). Cada uma está marcada como "a aperfeiçoar" na fase dela. O ramo `trabalho-17-a-23-09` é só cópia de segurança.
10. **Código comentado em tudo**, para manutenção futura (pedido do Samuel). Os comentários de 22/09 entram no programa.
11. **Página nova começa em "Original".**
12. **Modelo:** Opus 5.5 no dia a dia (precisa do Claude Code 2.1.280 ou mais novo). O Fable fica para problemas difíceis.

---

## 5. Como o trabalho é feito

- **No Claude Code:** uma conversa "gerente" com 4 agentes (arquivos em `.claude/agents/`):
  - **implementador**: código de processamento (`core/`);
  - **verificador**: testa, gera antes/depois, abre todas as imagens, pilota a janela real do programa, nunca marca aprovado;
  - **pesquisador**: estuda o ScanTailor, OCRs etc.;
  - **layout**: só mexe nos arquivos de tela (`ui/`), na própria cópia do projeto (git worktree).
- **Layout em paralelo:** o layout é discutido numa conversa separada do claude.ai. O resultado vira documento, e o Samuel entrega ao Claude Code para o agente de layout.
- **Toda decisão vira documento.** As conversas não enxergam umas às outras.

### Regras que impedem o plano de mudar de novo

1. Uma fase de cada vez. Só avança com tudo aprovado `[x]` ou descartado `[-]` pelo Samuel.
2. Ideia nova vai para a **Lista de espera**, nunca para a fase atual.
3. **Só o Samuel muda o plano**, e cada mudança fica no Registro de mudanças, com data.
4. Todo item termina com uma página de antes/depois que o Samuel confere em 10 minutos. Se aprovar, o commit é feito na hora.
5. **Bugs:** o que impede a tarefa atual é consertado na hora. O resto vai para a Lista de bugs, resolvida **no começo de cada fase**.
6. Nenhum item pode deixar o programa mais lento.
7. Só o Samuel marca "APROVADO". Os agentes escrevem, no máximo, "PRONTO PARA CONFERIR".

---

## 6. As fases

- **Fase 0 — Arrumar a casa** (em andamento no Claude Code, ordem 0.1 → 0.7 → 0.3 + 0.5 → 0.4 → 0.6 → 0.2):
  - 0.1: cópia de segurança do trabalho de 17-23/09 num ramo, e depois salvar esse trabalho no programa principal;
  - 0.2: o Samuel apaga à mão o atalho antigo `C:\Users\Public\Desktop\Editor de Impressao.lnk`;
  - 0.3: pasta `gabarito/` com as páginas fixas (as do "Vamos recapitular", as do teste do ScanTailor, Opus Majus 11 + 4, e as fotos do CamScanner: Horas 26 e 27, Escola de Jesus 37);
  - 0.4: script `conferencia.py <item>` que gera a página de antes/depois;
  - 0.5: teste de velocidade (abrir e analisar o livro, trocar de página, processar 10 páginas; livro fixo com as 300 primeiras páginas do Marial);
  - 0.6: teste de velocidade num pendrive para o notebook do Kaique;
  - 0.7: agentes criados e `CLAUDE.md` atualizado.
- **Fase 1 — Separar o escrito do fundo (automático):**
  - tirar o fundo de PDF que já vem com camadas;
  - seletor de gravura do ScanTailor (código original);
  - comparar os OCRs;
  - máscara de tinta com a cor original;
  - juntar os dois detectores e montar a página;
  - PDF em duas camadas.
- **Fase 2 — As outras 19 ferramentas do ScanTailor Advanced:**
  - refazer dividir folha, endireitar e girar (hoje funcionam mal);
  - margens iguais, alinhamento, guias e tamanho final em cm;
  - limpar pontinhos, Sauvola/Wolf, texto claro em fundo escuro;
  - separar em camadas, reduzir cores;
  - desentortar página curva;
  - detectar a página dentro da borda preta, preencher fora da página;
  - destacar páginas diferentes, usar todos os núcleos, normalizar iluminação;
  - editar as zonas de gravura à mão;
  - unidades, perfis, tema claro/escuro.
- **Fase 3 — Seleção manual no nível do Photoshop:**
  - selecionar objeto com um clique, seleção rápida;
  - varinha mágica com tolerância, intervalo de cores;
  - laço magnético, refinar borda;
  - somar, tirar e cruzar seleções; salvar seleção;
  - consertar o zoom;
  - testar com mouse de verdade.
- **Fase 4 — Layout Photoshop/After Effects**, pelo agente de layout. Referências:
  - os desenhos aprovados em 08/08 (`layout-tela-de-trabalho.png`, `layout-tela-inicial.png`, `prompt-layout-e-projetos.md`);
  - o pedido "botões pequenos embaixo, como no After Effects";
  - o layout limpo do UPDF e a grade com todas as páginas (fotos em `referencias-layout/`).
- **Fase 5 — Desempenho** no notebook do Kaique, sem placa de vídeo dedicada.
- **Fase 6 — O resto:**
  - mancha do verso (subtrair usando frente e verso);
  - manchas vermelhas;
  - tinta vermelha não virar preto;
  - apagar texto repetido;
  - cadernos (caminho rápido, marca de alceamento, numeração);
  - decidir sobre chapas vermelho/preto;
  - comparação final com o CamScanner;
  - instalador.
- **Fase 7 — Treinar os OCRs para transcrever.**

---

## 7. Listas abertas

**Bugs (resolvidos no começo de cada fase):**
- travamento ao usar muito o zoom na aba Marcar (15-16/09);
- zoom que às vezes não funciona (24/09).

**Lista de espera:**
- grade com todas as páginas, como o UPDF (Fase 4?);
- layout limpo como o UPDF (Fase 4?);
- **um aviso que o Kaique pediu**: ainda sem descrição, porque o áudio enviado era outro.

---

## 8. Decisões que ainda são do Samuel

- A regra da IA no OCR, que trava a Fase 7:
  - (a) nenhuma IA;
  - (b) IA corrige o texto;
  - (c) IA só escolhe entre as leituras dos OCRs (recomendação).
- Manuscritos (Graduale, Palatino) entram no OCR?
- Separar chapas vermelho/preto para as prensas de duas cores?
- Barra de rolagem preta ou cinza (fica para o layout).
- O que é o aviso que o Kaique pediu.
- Confirmar a Fase 4 para os itens de layout da Lista de espera.

---

## 9. Documentos de referência

Na pasta `plano-24-09-2026\` (também no projeto "EDITOR DE IMPRESSÃO" do claude.ai):

- `PLANO-DEFINITIVO.md` — **o plano oficial**;
- `ESTADO-ATUAL.md` — estado real e contradições entre documentos antigos já resolvidas;
- `TESTE-SCANTAILOR-MISTO.md` — teste do ScanTailor e como o Internet Archive separa as camadas;
- `OCR-PESQUISA.md` — pesquisa e teste real de OCR nos livros do acervo;
- `COLAR-NO-CLAUDE-CODE-FASE-0.md` — o texto que iniciou a Fase 0.

Documentos antigos (handoffs de julho e agosto, relatórios, `PEDIDOS.md`, `genesis`, `Instalar_Editor_Impressao`) são **só histórico**. Vários estão desatualizados ou falam da versão velha em customtkinter.
