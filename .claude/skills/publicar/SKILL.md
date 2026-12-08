---
name: publicar
description: Use SEMPRE que for preparar, publicar, provar ou apagar uma versão do Editor de Impressão para o Kaique — a atualização que chega sozinha no notebook dele, o instalador (.msi), o motor do Kraken à parte, ou uma versão de prova servida de uma pasta. Diz quando se pode publicar, o comando de cada caso, o que ele confere sozinho, o que fica à vista do Samuel e o que fazer quando algo dá errado.
---

# Publicar uma versão para o Kaique

Publicar põe uma versão no GitHub do projeto, que é público, e ela chega sozinha no notebook do Kaique. Não tem volta
fácil: depois de liberada, só se apaga à mão. Por isso publicar é sempre **de propósito**: nunca roda sozinho, nunca a
cada envio ao GitHub, só quando alguém roda o comando (D-714), e **só com o "sim" do Samuel àquela publicação**.

## Antes de publicar

- **O "sim" dele, para esta versão.** O que vai na atualização é decidido por ele, pelo que for mais grave (30/11/2026:
  "a primeira atualização vai ser decidida depois; eu vou ver o que é mais grave e aí a gente vai decidindo, aos poucos,
  consertando a raiz de cada problema").
- **Os testes inteiros passaram** no GitHub e no PC, e o trabalho já está na versão de teste.
- **Publicar é à vista**, na tela dele, com ele avisado (D-785: "publicar uma versão (montar, assinar, o rascunho no
  GitHub)").
- **A chave privada** (a assinatura do Samuel) fica fora do repositório, no lugar padrão das configurações do Windows;
  nunca dentro da pasta do projeto (D-751), nunca num commit. O token do GitHub fica com o `gh`, nunca em arquivo.

## Os comandos (na pasta principal ou numa cópia de trabalho)

```
.venv\Scripts\python.exe publicar_versao_kaique.py                    a versão do programa, no GitHub
.venv\Scripts\python.exe publicar_versao_kaique.py --com-instalador   e também o .msi
.venv\Scripts\python.exe publicar_versao_kaique.py --motor            o motor do Kraken (raro)
.venv\Scripts\python.exe publicar_versao_kaique.py --pasta <servidor> numa pasta, para as provas
.venv\Scripts\python.exe publicar_versao_kaique.py --apagar v1.2.0    apaga uma publicação (fim de uma prova)
```

- **A atualização vai inteira**, sem o pacote de diferença e sem o motor do Kraken (D-789): uns 460 MB.
- **O instalador (.msi)** só na primeira entrega e quando o Samuel pedir (computador novo, notebook formatado), já com
  a versão mais nova do dia (D-777). O zip portátil não sai. O `Setup.exe` que a ferramenta sempre faz é apagado no fim,
  também com erro, e nunca vai ao GitHub nem ao Kaique (D-795).
- **O motor do Kraken** mora à parte, numa pasta própria dentro da pasta do programa; a atualização não toca nele. Uma
  versão que pede um motor novo só entra depois de o motor estar publicado e conferido pela assinatura (D-790).
- **As peças** (o motor do Kraken, o Visual C++) vêm de uma pasta escrita num lugar só,
  `D:\programas\EditorImpressao-arquivos\ferramentas`. Se faltar, o comando para e diz onde procurou (D-820).
- **Monta no C:**, nunca deixando menos de 20 GB livres (D-776); o comando confere o espaço antes de começar.

## O que o comando confere sozinho (e por isso não se contorna)

Em ordem, parando no primeiro problema: a chave é a mesma cuja parte pública vai dentro do programa; a versão ainda
não existe no destino; o motor que ela pede está publicado e conferido; a pasta montada (ou a `--pasta-pronta`) tem o
Visual C++ oficial e o Tesseract, sem o motor solto, pela mesma conferência (D-818); o espaço no C:; assina e confere
a própria assinatura; sobe como **rascunho**, lê de volta o que está lá (lista, soma de cada arquivo, assinatura,
índice, motor) e **só então libera**. Falha antes de liberar apaga o rascunho; **depois do pedido de liberar, nada é
apagado** (D-816): a frase diz o que pode ter ficado e os comandos para conferir e apagar. No fim, sempre, apaga o
rascunho do C:, confere que sumiu e lista o que ficou.

Se o comando parar, leia a frase dele e conte ao Samuel em português de tela. Não mude o comando para passar, não
publique "por fora" (`vpk upload github` sobe o `Setup.exe` e libera antes da assinatura), não apague nada no GitHub
sem o "sim" dele.

## Provas de uma versão

Nas provas, as versões são de verdade, baixadas pela rede de verdade de uma janela pequena e visível no PC dele que faz
o papel do GitHub (`--pasta`, servida pelo `servidor_das_versoes.py`; fechar a janela prova a internet caindo no
meio). Para provar o publicar no GitHub, uma versão de teste vai como rascunho, é liberada só durante a prova e
apagada no fim com `--apagar` (D-773). Tudo isso à vista, com ele avisado (D-785).

## Depois de publicar

Conte ao Samuel, no jeito da skill `perguntar-ao-samuel`: qual versão, o que ela traz para o Kaique em palavras de
tela, e o que o comando listou no fim. Anote no Livro e na memória do atualizador (`memoria/geral/atualizador.md`).
