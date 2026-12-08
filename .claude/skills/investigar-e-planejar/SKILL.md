---
name: investigar-e-planejar
description: Use SEMPRE que um defeito, pedido ou ideia do Editor de Impressão precisar ser entendido antes de mexer — investigar a causa de um defeito, estudar como outro programa (ScanTailor, Internet Archive, OCRs, Velopack) faz algo, ou escrever o plano de um conserto ou função nova antes de qualquer código. Diz os passos da investigação, as gavetas, como estudar código de fora, o que o plano precisa dizer e o que fica com o Samuel decidir.
---

# Investigar e planejar

Os consertos de outubro e novembro de 2026 foram feitos caso a caso: cada conserto tratou o lugar onde o defeito
apareceu e deixou cópias e remendos. A vistoria de 26–27/11 achou 259 desses lugares, em 31 raízes. Por isso **todo
problema começa pela investigação, antes de qualquer código**, e o plano vem antes de mexer.

## Investigar um defeito

A investigação não grava código: só lê, roda o programa numa cópia e escreve na pasta do relatório. Ela não espera o
"sim" para começar. Os passos (plano da construção, 2.5):

1. **A página:** o livro e o número.
2. **O caminho de quem usa:** o que foi clicado, ligado e escolhido, à mão ou pelo Automático (lido do Histórico; o
   que faltar, perguntado).
3. **Refazer o defeito** numa cópia do livro, no programa de verdade. Não reproduziu: não se conserta; volta ao Samuel.
4. **A causa:** a função onde nasce, e o achado da vistoria ligado a ela (`relatorios/vistoria-gambiarras-2026-11-26/`).
   Daqui sai também a etiqueta do erro na tabela de erros.
5. **A gaveta**, com todas as letras: **defeito simples**, **gambiarra** (a mesma regra escrita em mais de um lugar,
   desvio para um caso) ou **capacidade que falta**. Ninguém ganha gaveta antes da investigação.
6. Na terceira gaveta, **as soluções possíveis, da mais simples à maior**, cada uma com o custo e o que o Kaique ganha.

O resultado vai inteiro para a Central, no jeito da skill `perguntar-ao-samuel`: print no modelo do girar, a causa em
português de tela, a gaveta, e as soluções em "O que você escolhe". **O Samuel escolhe a solução ali, antes de
qualquer conserto** (D-962: contra o viés de quem investiga e depois conserta).

### A causa, não o sintoma (CLAUDE.md §11.12)

Escreva no relatório:
1. **por que** o defeito aconteceu (a causa, não só onde apareceu);
2. qual é **a regra da ferramenta**: a função que decide o comportamento;
3. **todos os caminhos** que chegam nela, achados com busca no código pelo campo e pela função: botões, menus, teclas,
   painéis; cada item do "aplicar em"; Automático, grade "Todas as páginas", tela cheia, "comparar"; "só neste
   pedaço", desfazer, refazer; prévia, figurinhas, miniaturas e PDF;
4. para cada caminho, **se ele usa essa mesma função ou tem conta própria**.

A pergunta e o conserto são sempre sobre **a ferramenta inteira**, nunca sobre um item da lista dela (Samuel,
10/11/2026: "se mudou a ferramenta, muda em todos os lugares").

## Estudar código e documentação de fora

- **Não repita caminho fechado:** leia antes `relatorios/melhorias.md`, `docs/pesquisa/`,
  `docs/plano/TESTE-SCANTAILOR-MISTO.md` e `docs/plano/OCR-PESQUISA.md`.
- **Resuma com as próprias palavras.** Pode citar arquivo, função e trecho curto para localizar.
- **Diga a licença** de cada coisa (GPL, AGPL, LGPL, Apache, BSD, MIT...) e o que ela obriga. Desde 17/09/2026 o
  Samuel liberou incorporar GPL, mas a licença tem de estar escrita.
- **Diga se roda aqui e no notebook do Kaique:** Windows, Python 3.14 (nunca sugerir outra versão), GTX 1650 de 4 GB
  sem tensor cores; o notebook do Kaique é um i5-1235U com 32 GB e vídeo integrado Iris Xe, sem placa dedicada.
- **Separe o que foi lido na fonte do que é dedução sua.**
- **Peça de fora que vamos usar** (Velopack, uma função do Windows, o PowerShell, uma biblioteca): leia a documentação
  e, se não bastar, o código dela, e escreva o que ela faz em cada caso que usamos (deu certo, falhou, a pessoa disse
  "Não", foi interrompida), com a fonte (CLAUDE.md §11.12, ponto 6).
- Nenhum modelo que desenhe pixel ou invente texto: rede neural aqui só aponta onde está a coisa.

## Planejar o conserto

Depois que o Samuel escolhe a solução, o plano vem antes de qualquer código (D-709). Duas versões: **completa** (para
quem vai escrever: cada passo exatamente) e **resumida** (para o Samuel: como vai ser feito). O plano diz:

- **por que** o erro acontece (remendo, conta repetida, falta de processamento, duas regras que se cruzam...);
- o conserto: **uma regra, num lugar só**, de preferência em `core/`, e todos os caminhos chamando a mesma função; um
  dado da página lido e gravado por uma função só; uma lista escrita uma vez e importada;
- **cada peça nova e para que serve**, comparada ao **jeito mais simples** (D-819: "às vezes o mais simples é o
  melhor, às vezes o mais complicado"), com a pergunta "esta peça faz o serviço pedido ou só vigia outra peça?" (peça
  que só protege outra é erro de programação: o caso do atualizador antigo);
- os arquivos que muda;
- **os erros possíveis daquele serviço**, tirados da tabela de erros pelo programa
  (`python -m regras_dos_agentes.erros listar --tipo "<tipo>" <arquivos>`), e como evitar cada um;
- **para o que fala com o Windows, o disco, a rede ou outro programa:** a lista do que pode falhar (sem licença, sem
  internet, disco cheio, a pessoa clica "Não", outro programa segura o arquivo, desligar no meio) e o que o programa faz
  em cada caso, sem deixar nada pela metade;
- **as provas:** o teste que falha antes e passa depois (escrito antes do código quando der; em conserto de defeito, o
  teste cita o defeito e prova que falha no código antigo); toda proteção com um teste que falha quando ela é
  desligada; a prova que cobra o mesmo resultado por todos os caminhos;
- **como fica para quem usa e no livro:** o que o Kaique vê e faz, passo a passo, antes e depois, e o que muda (ou não)
  no PDF (D-637);
- **o que já está escolhido e testado ali:** as decisões do Livro e os testes que já existem (regra do Samuel de
  03/11/2026). Se a coisa nova mudaria uma delas, pare e pergunte. Nunca "por enquanto".

O plano passa por um conferente novo, com a skill `criticar-plano`, antes de chegar ao Samuel; o resumo diz o que o
crítico achou e o que mudou. **O plano espera o "sim" do Samuel, sempre.** Mexer em estrutura ou em tela, criar ou
tirar filtro, trocar biblioteca, mudar desfazer ou o formato dos arquivos de dados: só com o "sim" dele.

## A sequência de uma raiz

investigação → o Samuel escolhe a solução → plano → crítica → resumo → "sim" do Samuel → ordem de serviço → código →
conferência de quem não fez → GitHub → o Samuel testa e diz "deu certo".
