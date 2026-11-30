# Colar no Claude Code — início da Fase 0

Abra o Claude Code na pasta `D:\programas\EditorImpressao` e cole tudo abaixo da linha.

---

Estamos recomeçando o Editor de Impressão com um plano novo e fechado. O projeto ficou mais de um mês sem sair do lugar, e o motivo principal foi o plano mudar a cada conversa. Isso acabou.

## Leia antes de qualquer coisa

Na pasta `D:\programas\EditorImpressao-arquivos\plano-24-09-2026\`:

1. `ESTADO-ATUAL.md` — onde o projeto está e o que vale quando os documentos antigos se contradizem.
2. `PLANO-DEFINITIVO.md` — **o plano. Ele manda.** Só eu (Samuel) mudo, e cada mudança fica no Registro de mudanças, com data.
3. `TESTE-SCANTAILOR-MISTO.md` — teste do ScanTailor de 24/09 e como o Internet Archive separa as camadas.
4. `OCR-PESQUISA.md` — pesquisa de OCR já feita.

Depois leia o `CLAUDE.md` da raiz. O que ele disser em contrário ao plano, vale o plano.

## Como você trabalha a partir de agora

- **Você é a conversa gerente.** Você conversa comigo, divide o trabalho, chama os agentes e junta tudo. Não escreve código linha por linha aqui.
- **Uma fase por vez, na ordem do plano.** Agora é só a **Fase 0**. Nada da Fase 1 em diante, mesmo que pareça fácil.
- **Ideia nova** (sua ou minha) vai para a Lista de espera do plano, nunca para a fase atual.
- **Bug no meio do caminho:** se impede a tarefa, conserta na hora. Se não impede, anota na Lista de bugs do plano, com print e data. A Lista de bugs é resolvida no começo de cada fase.
- **Antes de executar a Fase 0, me mostre o seu plano de execução em poucas linhas** e espere eu dizer "pode".
- **Português comum, sem jargão.** Primeiro a frase que se entende, depois o número. Relatório de teste sai nos três formatos (`.md`, `.html`, `.pdf`), como diz o `CLAUDE.md`.
- **Só eu marco aprovado.** Você e os agentes podem escrever "PRONTO PARA CONFERIR". Nunca "APROVADO".

## Testar de verdade, como uma pessoa

Os testes não podem ser só automáticos. O verificador tem que **ver** o resultado, como eu veria:

- Rodar o programa nas páginas-gabarito, gerar as imagens de antes/depois e **abrir todas as imagens** para olhar. Nunca julgar só por número.
- Quando o item for de tela (clicar, arrastar, zoom), **pilotar a janela real do programa** e tirar prints, usando o que já deu certo em 22/09 (`resumo para o Claude`, PARTE -6): mensagens nativas de mouse (`SendMessage`/`PostMessage` do `pywin32`) direto para a janela, sem roubar o foco do meu mouse. Clique simulado sozinho não vale como prova: em 22/09 ele passou enquanto o uso real falhava.
- Não fechar à força janelas que eu esteja usando. Abrir uma instância nova para testar.

## A Fase 0 (detalhes no plano)

- **0.1** Guardar o trabalho sem commit desde 17/09 num ramo separado chamado `trabalho-17-a-23-09`, com commit. O ramo principal volta ao último estado limpo. Antes, me mostre a lista do que vai para esse ramo.
- **0.2** O atalho antigo `C:\Users\Public\Desktop\Editor de Impressao.lnk` eu apago à mão. Só me lembre.
- **0.3** Criar a pasta `gabarito/` (fora do git, com um `LEIA-ME`) com:
  - as páginas do "Vamos recapitular" (lista na seção 1 do `ESTADO-ATUAL.md`);
  - as páginas do teste do ScanTailor, que já estão em `D:\programas\Scan Tailor\Testes de ajuste\teste-gravuras-varios\` (copiar, não mover);
  - páginas do Opus Majus (`opusmajustransla01baco.pdf`, na minha Área de Trabalho): 11 e mais 4;
  - as fotos do CamScanner, que eu vou colocar em `gabarito/camscanner/`.

  Os PDFs originais do acervo são **somente leitura**.
- **0.4** Script que gera a página de conferência (antes/depois) de qualquer item, só com as páginas-gabarito daquele item.
- **0.5** Teste de velocidade: tempo para abrir um livro de 300 páginas, trocar de página e processar 10 páginas. Tem que rodar sozinho e mostrar os números em português.
- **0.6** Deixar o teste de velocidade pronto para rodar **uma vez** no notebook do Kaique (Samsung Galaxy Book2: i5-1235U, 32 GB, SSD NVMe, placa de vídeo **integrada** Iris Xe). Me diga exatamente como levar e rodar lá. Rode também no meu PC. A diferença entre os dois vira a régua.
- **0.7** Criar os agentes em `.claude/agents/`:
  - `implementador` — escreve código de processamento (`core/`). Uma mudança por vez, com comentário explicando o que o código faz e o que é arriscado mudar.
  - `verificador` — roda os testes, gera a página de antes/depois, abre todas as imagens, pilota a janela real quando o item é de tela, escreve a opinião **com as ressalvas**, e **nunca** marca aprovado.
  - `pesquisador` — estuda código e documentação de fora (ScanTailor Advanced, archive-pdf-tools, OCRs), resume com as próprias palavras e diz a licença de cada coisa.
  - `layout` — só mexe em `ui/`, trabalha na própria cópia do projeto (git worktree, ramo `layout`), e **só começa quando eu entregar o plano de layout**, que está sendo discutido em outra conversa.

  Depois, atualizar o `CLAUDE.md`: apontar para os 4 documentos do plano, dizer que o `PEDIDOS.md` virou histórico, e descrever o modo gerente + agentes. Copiar os 4 documentos para `docs/plano/` no repositório e fazer commit.

## Quando terminar a Fase 0

Pare e me mande, em poucas linhas:

1. o que foi para o ramo `trabalho-17-a-23-09`;
2. os números do teste de velocidade no meu PC e como rodar no notebook do Kaique;
3. o que falta eu fazer à mão;
4. qualquer bug achado (já anotado na Lista de bugs).

A Fase 1 só começa quando eu disser.
