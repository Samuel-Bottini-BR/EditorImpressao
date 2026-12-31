# ONDE PAREI — Teste da ferramenta do Internet Archive (continuação)

Ordem: `relatorios/teste-internet-archive-2026-12-31/ORDEM-continuacao.md` (na pasta principal). Agente novo, 31/12/2026.

## Itens do plano
- [x] 1. Fazer a ferramenta deles rodar
- [x] 2. As páginas da lista, pelo caminho inteiro
- [x] 3. A ordem dos passos
- [ ] 4. Olhar todas as imagens
- [ ] 5. Tempo, memória e tamanho
- [ ] 6. O relatório e a entrega

## Arquivos que vou mexer
`relatorios/teste-internet-archive-2026-12-31/`: `ONDE-PAREI.md`, `teste.md`/`.html`/`.pdf`, `prints/`, `programas/`, `_tmp/`. E a pasta do
teste, fora do git.

## Andamento
- 31/12: leitura feita. A versão instalada (1.5.7) e a cópia baixada são iguais em `mrc.py`, `jpeg2000.py`, `const.py` e `bin/recode_pdf`; em
  `recode.py` só muda o número num aviso de andamento, e em `pagenumbers.py`, que não usamos, a leitura de números de página.

### Item 1 (feito, 31/12)
- **Fundo separado?** Relido o `conferir_camadas.json`: as 14 páginas têm uma imagem só, sem máscara; nenhuma é reconhecida com camadas; nenhum dos
  livros delas tem página com camadas. (Também o PDF do *Destino do socialismo*.)
- **Rodou** sem remendo: `archive-pdf-tools` 1.5.7, Python 3.12, Tesseract 5.4.0. Francês baixado do `tessdata_fast` oficial.
- Comandos: `tesseract --tessdata-dir <tessdata> -l por --dpi 200 <foto>.png <base> hocr` e depois
  `python recode_pdf --from-imagestack <foto>.png --hocr-file <base>.hocr --dpi 200 --mask-compression ccitt -J pillow --tmp-dir <tmp> -o <saida>.pdf`
- **O nosso programa reconhece**: `camadas_da_pagina` devolve as camadas (máscara de 1 bit, CCITT) e `tirar_fundo` devolve "fundo_tirado".
- O que cada opção faz (cópia baixada, igual à 1.5.7): `--from-imagestack` (`bin/recode_pdf` 48; `recode.py` 597, 339), `--dpi` = janela da conta, DPI/4
  (`mrc.py` 72-75), `--mask-compression ccitt` = não chama o `jbig2` (`mrc.py` 501-520), `-J pillow` = não chama programa de fora (`jpeg2000.py` 58-60),
  cor da letra 750 para 1 e do papel 500 para 1 (`bin/recode_pdf` 260-264), linha com confiança < 20 pulada (`mrc.py` 202), limpeza de pontinhos
  `fast` de fábrica (`bin/recode_pdf` 156, `mrc.py` 386-388).
- **Já visto na Escola 41:** pontos de "i" e o ponto final somem na máscara deles; a letra clareia na compressão da cor; o número 43 está no PDF
  deles e saiu no nosso "Cortar as bordas".

### Item 2 (feito, 31/12)
As 14 passaram pela ferramenta e pelo programa (dividir nas 4 folhas duplas, endireitar, cortar, "Tirar o fundo") e, à parte, pelo caminho de hoje
(Preto e branco de fábrica). Os 14 PDFs foram reconhecidos com camadas. "Tirar o fundo" tirou o papel de 13; o *Livro de Horas* 47 ficou como veio
("intacta"). Registro de cada passo: `passos.jsonl`, na pasta do teste. Falta olhar as imagens.
Pontos por polegada: `DPI` em `programas/passar.py`. Língua: português; *Marial* e *Boécio* português e latim; *Graduale* latim; *Horas* francês e latim.

### Item 3 (feito, 31/12): a ordem dos passos
Quadros 15, 16 e 17 em `prints/`. De olho, contra o original:
- *Destino* 18: letra igual nas duas ordens; com a ferramenta **depois** sobram menos pontinhos do verso entre as linhas.
- *Escola* 7: **pior depois**. Às iniciais já comidas ("meiros", "adoramos", "nos") somam-se "ças", "entreguemo-nos", "nossa", "progressos" e "cia".
- *Sabedoria* 31: não vi diferença.

**Sai melhor: a ferramenta antes** de dividir, endireitar e cortar, por pouco e por causa de uma página só. O número "9" some nas duas ordens (corte
nosso). Três páginas é pouco para fechar a questão.

