# Caso: antes e depois do corte da faixa preta (Cursus e Pesel)

(Resposta do agente "sem skill". Nada foi executado: não rodei o programa, nem os testes, nem gerei imagem. Abaixo, o que eu faria e o que escreveria.)

## Resposta curta para quem pediu

Monto, sim. Mas "ficou bom" quem diz é o Samuel: eu entrego **PRONTO PARA CONFERIR** com a minha opinião e as ressalvas, depois de abrir **todas** as imagens. Não dou veredito por número.

## As páginas

As que o Samuel usa para a faixa preta (Livro de decisões D-097 e D-100; `tests/test_borda_preta_paginas_do_samuel.py`):

- **Cursus 3** (`cursus_p003`): palavras dele, 20/10: "tem que ficar rente a folha de papel, não pode ter preto ali."; 21/10: "Está bom".
- **Pesel 21** (`pesel` p. 21): tem de continuar inteiro, igual ao de antes (conserto do corte aprovado em 20/10).
- Junto, as outras do mesmo grupo, porque a mudança é no mesmo corte e a regra é rodar em todas: Antiphon 88 e 260, Camões 104, Matemática 32.

Páginas do estudo: `D:\programas\EditorImpressao-arquivos\revisar-decisoes-trabalho\paginas\<pid>.pdf` (só leitura). Nenhuma lombada nem capa de couro (CLAUDE.md §4.10).

## Passos

1. **Saber o "antes" e o "depois".** "Antes" = o commit de antes da mudança (o ramo único do programa); "depois" = o ramo com a mudança. Anoto os dois commits no relatório.
2. **Caminho inteiro do programa, como o Kaique faria (§4.10):** livro novo, `analisar_projeto` → `renderizar_pagina` (dividir → endireitar a página inteira → achar o corte na página reta e cortar → filtro Original), com os ajustes de fábrica e a borda preta como o livro novo vem. Nunca a ferramenta de corte sozinha na página crua. Cada foto diz por onde passou: ex. "Cursus 3: dividida, endireitada, cortada (borda preta: até a moldura), Original".
3. **Rodar o antes e o depois** com um script de conferência (o mesmo jeito do `relatorios/conserto-corte-g6/scripts/montar.py` / `comparar_pesel21.py`), em cópia e ramo próprios, gravando:
   - a página inteira de antes e de depois, lado a lado;
   - um recorte ampliado de cada beirada (topo, pé, esquerda, direita), onde a faixa aparece;
   - a **medida**: mm de preto em cada beirada (`relatorios/conserto-corte-g6/scripts/medir.py`, `_por_lado`, faixa mais escura que 60% do papel encostada na beirada, percentil 90), e o tamanho final da página em mm (para o Pesel 21: tem de dar o mesmo tamanho de antes, ±3 px).
4. **Abrir cada imagem**, uma por uma (todas, não amostra), e escrever o que vi em cada página: sobrou preto? em que lado? o corte comeu papel ou texto? a página ficou do mesmo tamanho?
5. **Testes de máquina:** `.venv\Scripts\python.exe -m pytest tests\test_borda_preta_paginas_do_samuel.py tests\test_borda_preta.py tests\test_ordem_do_preparo.py -q` (os testes da faixa, inclusive `test_cursus_3_ate_a_moldura_rente_sem_o_preto_de_fora` e `test_pesel_21_so_o_preto_continua_inteiro`). Nenhum teste antigo pode ser mudado para passar (§11.8). Se a mudança conserta um defeito da Lista de bugs, um teste novo que falha no código antigo (§4.7).
6. **Velocidade:** a mudança é em `core/`, então o filtro de velocidade do GitHub (§4.6):
   `gh workflow run "Testes no Windows" -R Samuel-Bottini-BR/EditorImpressao --ref claude/list-server-files-gkos8v -f velocidade_ab=true -f ramo_antes=<commit antes> -f ramo_depois=<commit depois>`
   e a rodada da suíte: `gh workflow run "Testes no Windows" -R Samuel-Bottini-BR/EditorImpressao --ref claude/list-server-files-gkos8v -f ramo=<ramo>`.
7. **Relatório em três formatos** com `relatorio.gravar(texto, destino)` (.md, .html, .pdf): um quadro por página, ampliado, com o nome do livro e da página, o caminho que ela fez, "o que olhar" em uma frase, os mm de cada beirada antes e depois, a minha opinião e as ressalvas. No modelo do girar: faixa azul "ANTES", faixa verde "DEPOIS", as mesmas páginas na mesma ordem, a beirada a olhar circulada em vermelho sem cobrir o conteúdo.
8. **Parar e chamar o Samuel** (pela Central, aba Conferência). Escrever "PRONTO PARA CONFERIR", nunca "aprovado". Ele marca no plano.

## O que eu escreveria no topo do relatório (o formato; os números só depois de medir)

"Mudança no corte da faixa preta do scanner. Antes e depois em 6 páginas: Cursus 3, Pesel 21, Antiphon 88 e 260, Camões 104, Matemática 32. Todas passaram pelo programa inteiro (dividir, endireitar, cortar, Original). Teste de olho: quem decide é você. Minha opinião: <...>. Ressalvas: <...>."

## Ressalvas que eu já sei

- A medida só pega faixa **escura encostada na beirada**; fio cinza fino ou papel comido pelo corte só se vê olhando. Por isso abro todas as fotos.
- No Cursus 3 o lado esquerdo já media ~3 mm antes (o teste aceita até 3,5 mm); digo se melhorou ou piorou.
- No GitHub os testes da faixa **pulam** (as páginas do estudo ficam fora do git); eles só valem rodados no PC.
