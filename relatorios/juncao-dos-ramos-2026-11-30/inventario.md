# Inventário da junção dos ramos — passo 0, item 1 (30/11/2026)

Só leitura do git. Nada foi trazido de um ramo para o outro. Pontas: partida `66a91d44`; fase-1 `0c2ad709`; obra `48f1e09c`; triagem `3fbea37c`.

## Resumo (contagens tiradas do programa `scripts/inventario.py`)

| Tabela | Arquivos |
|---|---|
| 1 — fase-1 (mudou desde 66a91d44) | 1212 |
| 2 — scripts de documentos (dentro da tabela 1) | 47 |
| 3 — triagem | 10 |
| 4 — soltos fora do git | 4 |
| 5 — segunda cópia do plano | 785 |
| (referência) mudou na obra desde a partida | 2308 |

Classificação da tabela 1: dúvida para o Samuel = 1, juntar à mão = 3, não trazer = 8, trazer igual = 1200.


### Juntar à mão (3)

- `CLAUDE.md` — fase-1 +218/-2 linhas, obra +176/-0; hoje as duas versões diferem em +42/-2
- `docs/plano/PLANO-DEFINITIVO.md` — fase-1 +245/-1 linhas, obra +1/-0; hoje as duas versões diferem em +244/-1
- `memoria/itens/2.1.md` — fase-1 +2/-0 linhas, obra +9/-0; hoje as duas versões diferem em +2/-9

### Não trazer (proposta, 8)

- `.claude/agents/implementador.md` — mudou nos dois, mas ficou igual (mesma soma): nada a trazer
- `.claude/agents/layout.md` — mudou nos dois, mas ficou igual (mesma soma): nada a trazer
- `.claude/agents/pesquisador.md` — mudou nos dois, mas ficou igual (mesma soma): nada a trazer
- `.claude/agents/verificador.md` — mudou nos dois, mas ficou igual (mesma soma): nada a trazer
- `.claude/m.txt` — proposta: sobra de mensagem de commit (270 bytes), não é documento
- `relatorios/obra-auditoria-escolhas/auditoria.html` — mudou nos dois, mas ficou igual (mesma soma): nada a trazer
- `relatorios/obra-auditoria-escolhas/auditoria.md` — mudou nos dois, mas ficou igual (mesma soma): nada a trazer
- `relatorios/obra-etapa11/levantamento.md` — mudou nos dois, mas ficou igual (mesma soma): nada a trazer
- `relatorios/disco-c/` (4 arquivos soltos, fora do git) — tem segredo

### Dúvida para o Samuel

- `rodar_suite_por_arquivo.py` (raiz do fase-1)

### O que não deu para conferir

- Soltos: só a pasta principal foi olhada; as pastas ignoradas de propósito (`gabarito/`, `modelos/`) ficam fora, como a ordem manda.
- Arquivos do programa no diff do fase-1 (fora `rodar_suite_por_arquivo.py`): 0.

## Tabela 1 — fase-1

| Caminho | fase-1 | obra no mesmo caminho | Classificação | Nota |
|---|---|---|---|---|
| `.claude/agents/implementador.md` | M | M | não trazer | mudou nos dois, mas ficou igual (mesma soma): nada a trazer |
| `.claude/agents/layout.md` | M | M | não trazer | mudou nos dois, mas ficou igual (mesma soma): nada a trazer |
| `.claude/agents/pesquisador.md` | M | M | não trazer | mudou nos dois, mas ficou igual (mesma soma): nada a trazer |
| `.claude/agents/verificador.md` | M | M | não trazer | mudou nos dois, mas ficou igual (mesma soma): nada a trazer |
| `.claude/m.txt` | A | nada | não trazer | proposta: sobra de mensagem de commit (270 bytes), não é documento |
| `CLAUDE.md` | M | M | juntar à mão | fase-1 +218/-2 linhas, obra +176/-0; hoje as duas versões diferem em +42/-2 |
| `docs/pesquisa/fase1-1.4-como-o-internet-archive-faz.md` | A | nada | trazer igual | mudou só no fase-1 |
| `docs/pesquisa/inverter-letra-clara-2026-11-04.md` | A | nada | trazer igual | mudou só no fase-1 |
| `docs/plano/ESTADO-ATUAL.md` | M | nada | trazer igual | mudou só no fase-1 |
| `docs/plano/PLANO-DEFINITIVO.md` | M | M | juntar à mão | fase-1 +245/-1 linhas, obra +1/-0; hoje as duas versões diferem em +244/-1 |
| `docs/plano/central/conferencias/perg-girar-pagina.json` | A | nada | trazer igual | mudou só no fase-1 |
| `docs/plano/central/conferencias/perg-mover-rotulo.json` | A | nada | trazer igual | mudou só no fase-1 |
| `docs/plano/central/conferencias/perguntas-04-11.json` | A | nada | trazer igual | mudou só no fase-1 |
| `docs/plano/central/modelo-de-print/exemplo-girar-pergunta-3.png` | A | nada | trazer igual | mudou só no fase-1; atenção: a obra já tem cópia de mesma soma em relatorios/girar-capa-provas/q3-resumo.png (o Samuel decide se vira uma só) |
| `docs/plano/central/modelo-de-print/exemplo-girar-pergunta-4.png` | A | nada | trazer igual | mudou só no fase-1; atenção: a obra já tem cópia de mesma soma em relatorios/girar-capa-provas/q4-resumo.png (o Samuel decide se vira uma só) |
| `docs/plano/central/modelo-de-print/montar_provas_exemplo.py` | A | nada | trazer igual | mudou só no fase-1; atenção: a obra já tem cópia de mesma soma em relatorios/girar-capa-provas/montar_provas.py (o Samuel decide se vira uma só) |
| `historico/Editor de Impressao - resumo para o Claude.md` | M | nada | trazer igual | mudou só no fase-1 |
| `memoria/INDICE.md` | M | nada | trazer igual | mudou só no fase-1 |
| `memoria/LINHA-DO-TEMPO.md` | M | nada | trazer igual | mudou só no fase-1 |
| `memoria/bugs.md` | M | nada | trazer igual | mudou só no fase-1 |
| `memoria/conferencias.md` | M | nada | trazer igual | mudou só no fase-1 |
| `memoria/geral/ambiente.md` | M | nada | trazer igual | mudou só no fase-1 |
| `memoria/geral/atualizador.md` | A | nada | trazer igual | mudou só no fase-1 |
| `memoria/geral/paginas-claude-ai.md` | M | nada | trazer igual | mudou só no fase-1 |
| `memoria/geral/pc-e-github.md` | M | nada | trazer igual | mudou só no fase-1 |
| `memoria/geral/perguntas-abertas.md` | M | nada | trazer igual | mudou só no fase-1 |
| `memoria/geral/regras-de-trabalho.md` | M | nada | trazer igual | mudou só no fase-1 |
| `memoria/geral/testes-a-distancia.md` | A | nada | trazer igual | mudou só no fase-1 |
| `memoria/itens/1.1.md` | M | nada | trazer igual | mudou só no fase-1 |
| `memoria/itens/1.3.md` | M | nada | trazer igual | mudou só no fase-1 |
| `memoria/itens/1.5.md` | M | nada | trazer igual | mudou só no fase-1 |
| `memoria/itens/2.1.md` | M | M | juntar à mão | fase-1 +2/-0 linhas, obra +9/-0; hoje as duas versões diferem em +2/-9 |
| `memoria/itens/2.2.md` | M | nada | trazer igual | mudou só no fase-1 |
| `memoria/itens/2.3.md` | M | nada | trazer igual | mudou só no fase-1 |
| `memoria/itens/2.6.md` | M | nada | trazer igual | mudou só no fase-1 |
| `memoria/itens/6.8.md` | M | nada | trazer igual | mudou só no fase-1 |
| `memoria/licoes.md` | M | nada | trazer igual | mudou só no fase-1 |
| `memoria/ramos.md` | M | nada | trazer igual | mudou só no fase-1 |
| `relatorios/Editor-de-Impressao-resultados-2026-09-30.html` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/caderno-etapa7-versao-A4/LEIA-ME.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/caderno-etapa7-versao-A4/escolha-A-e-B-lado-a-lado.png` | A | nada | trazer igual | mudou só no fase-1; atenção: a obra já tem cópia de mesma soma em relatorios/caderno-tela-grande/escolha-A-e-B-lado-a-lado.png (o Samuel decide se vira uma só) |
| `relatorios/caderno-etapa7-versao-A4/escolha-A-folha-A4.png` | A | nada | trazer igual | mudou só no fase-1; atenção: a obra já tem cópia de mesma soma em relatorios/caderno-tela-grande/escolha-A-folha-A4.png (o Samuel decide se vira uma só) |
| `relatorios/caderno-etapa7-versao-A4/escolha-B-tamanho-do-scan.png` | A | nada | trazer igual | mudou só no fase-1; atenção: a obra já tem cópia de mesma soma em relatorios/caderno-tela-grande/02-folha-1-frente-e-verso.png (o Samuel decide se vira uma só) |
| `relatorios/caderno-etapa7-versao-A4/escolha.py` | A | nada | trazer igual | mudou só no fase-1; atenção: a obra já tem cópia de mesma soma em relatorios/caderno-tela-grande/escolha.py (o Samuel decide se vira uma só) |
| `relatorios/central-reescrita-2026-11-13/ONDE-PAREI.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru-p1.log` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru-p2.log` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru-p4.log` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/mencoes.txt` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p1/depois-indice-00.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p1/depois-indice-01.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p1/depois-indice-06.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p1/hoje-indice-00.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p1/hoje-indice-02.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p1/hoje-indice-05.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p1/menu-miniatura-1.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p1/notas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p2/a-mover-antes-depois.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p2/b-mover-uma-pagina.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p2/c-lado-de-fabrica.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p2/e-abas-no-alto.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p2/notas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p3/1-fabrica.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p3/2-menu-lado-direito.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p3/3-abas.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p3/4-abas-depois-de-redimensionar.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p3/notas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p4/a1-depois-do-dividir.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p4/a2-depois-de-desligar.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p4/b-pagina-9-auto.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p4/b-pagina-9-original.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p4/b-pagina-9-otsu.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p4/b-pagina-9-sauvola.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p4/b-pagina-9-wolf.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/p4/notas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/parte3-lista.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/parte3-texto.txt` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/cru/situacoes.txt` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/acrescentei-27-10.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/agora.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/auditoria-1-nao-funciona.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/auditoria-2-nao-feito.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/auditoria-3-com-ressalva.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/auditoria-4-funciona.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/auditoria-5-escolhas-da-gerente.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/auditoria-6-para-depois.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/dividir-03-11.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/duvidas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/nomes-28-10.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/perg-cantinho.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/perg-desfazer-fundo.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/perg-girar-capa.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/perg-girar-dividir-2.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/perg-girar-pagina.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/perg-gravura-a-mao.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/perg-mover-rotulo.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/perg-quadrados-brancos.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/perg-quadrados-provas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/perg-revisao-codigo.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/perguntas-04-11.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/respondidos.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/teste-kaique-funcoes.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/conferencias/teste-kaique-lusiadas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/espera.txt` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/nao_entendi.txt` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/211-215-aviso.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/211-215.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/211-letras.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/211-outras.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/211-reduzir.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/28-graduale.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/28-horas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/28-palatino-ferrugem.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/28-texto-comum.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/28.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/29-capa.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/29-cartoes.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/29-horas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/29-slide.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/29.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/a-212-desentortar.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/a-212-p1.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/a-212-p2.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/a-212-p3.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/a-212-p4.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/a-212-p5.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/a-212-p6.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/a-aviso-curto.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/a-botoes-cartoes.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/a-comer-pagina.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/a-contador-dividir.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/a-lombada-fora.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ac-aviso-cortado.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ac-desentortar-texto.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ac-fase-espacos.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ac-fase-manuscritos.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ac-fase-marcar-como.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ac-frase-pronto.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ac-grade-inserir.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ac-gravura-cinza.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ac-impressora-pergunta.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ac-letras.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ac-lombada-sozinha.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ac-margens-iguais.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ac-menu-ferramentas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ac-nome-sem-acento.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ac-receita-padrao.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ac-tampa.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ac-texto-pares.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-002-abrir.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-005.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-065.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-069.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-087.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-110.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-117.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-135.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-153.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-154.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-180.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-237.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-238.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-251.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-254.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-275.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-284.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-295.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-296.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-297.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-332.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-372.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-374.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-421.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-427.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-474.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-497.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-523.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-525.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-527.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-544.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-548.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-557.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-565.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-566.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-567.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-572.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-573.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-574.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-575.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/b-1-margens.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/b-10-contorno.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/b-11-nome.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/b-2-margens-na-tela.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/b-3-cadernos-antigo.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/b-4-girar-deitada.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/b-5-imprimir-direto.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/b-6-igualar-luz.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/b-7-chuvisco.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/b-8-tinta-com-cor.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/b-9-botoes-tinta.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/b-abas-nomes.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/b-pdf-desatualizado.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/b-pintar-outras.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/b-solto-icones.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/c-borda-e-tampa.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/c-girar-inteira.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/c-luz-area.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/c-recuperar.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/c-tampa-ao-abrir.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/caixinhas-endireitar-cortar-limpar.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/caixinhas-gravuras-sozinha.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/cantinho-outros-casos.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/cx-avisos-demais.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/cx-avisos.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/cx-etiqueta.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/cx-marial.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/cx-velocidade.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/cx22.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/d212-1.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/d212-2.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/d212-endireita.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/d212-janela.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/d212-protecao.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/d212-tela.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/d212.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/d574-folhas-de.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/d574-o-que-vai-sair.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/d574-porcentagem.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/d574-texto-enquanto-monta.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/d588-so-as-letras.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/d600-ferramentas-marcar.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/d600-sem-zoom.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/d602-arrastar.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/d602-aviso-nada.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/d602-conferidas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/d602-frase.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/d602-juntada.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/d602-lugar-botao.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/dv-211-215.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/dv-211-reduzir.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/dv-29-cartoes.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/dv-29-horas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/dv-29-ressalvas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/dv-29-slide.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/dv-cx-avisos.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/dv-cx-velocidade.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/dv-imp-2.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/dv-l67-acertos.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/dv-l67-livro-aberto.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/dv-l67-tela-cheia.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/dv-lu-tc-igual.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/dv-ly-filtro.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/dv-opus-20.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/dv-pr-antes.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/dv-pr-testes.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/dv-tela-igual.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/fr-210.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/fr-216.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/fr-217.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/fr-218-aviso.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/fr-218.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/fr-219.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/fr-24.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/fr-26-qual.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/fr-26.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/fr-chuvisco.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/fr22.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/fundo-desfazer-lugar.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/girar-aplicar-em-pagina.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/girar-capa-dividir-duas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/girar-capa-miolo-outras.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/girar-capa-teste-daqui.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/girar-capa-testes-antigos.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/girar-dividir-outros.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/girar-dividir-tela.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/gravura-a-mao-automatico.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/gravura-a-mao-testes.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/imp-1-folha-ou-pagina.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/imp-2-ajustar-no-livreto.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/imp-3-pagina-diminuida-onde.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/imp-4-ultimo-caderno.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/imp-5-arquivo-ou-impressora.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/imp-6-imprimir-como-imagem.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0611-aviso-velho-salvar.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0611-barra-cortada.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0611-codigo-g2.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0611-frase-tirou.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0611-ilustracao-some.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0611-laranja-mao.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0611-lista-sobe.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0611-mao-espremida.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0611-margens-de-fabrica.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0611-miniatura-branco.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0611-numeros.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0611-oito-de-funcao.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0611-pagina-suja.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0611-remendos.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0611-titulo-partido.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0711-auto-tira-fundo.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0711-cortar-antes-depois.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0711-f1-vazia.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0711-fechou.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0711-filtros-tela-cheia.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0711-grade-branco.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0711-inclinacao-conferida.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0711-inserida-qualidade.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0711-miniatura-pdf.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0711-mover-espremida.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0711-pronto-conta.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0711-reabre-cortar.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0711-rodinha.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0711-tirada-branco.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/k0711-voltar-inserida.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/l67-acertos.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/l67-config.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/l67-livro-aberto.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/l67-livros.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/l67-tela-cheia.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/lm-antes-de-processar.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/lm-azul.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/lm-miniaturas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/lm22.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/lu-barra.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/lu-escolha.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/lu-grade.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/lu-par.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/lu-tamanho.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/lu-tc-igual.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/lu-tc-opcoes.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/lu-tc-outros.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ly-4a5.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ly-6-7.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ly-angulo.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ly-cabecalho.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ly-editor.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ly-filtro.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ly-marcar.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ly-paineis.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ly-pares.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ly-pedaco.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ly-propriedades.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ly-todas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ly-ver.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/lyupdf.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/mover-rotulo-antes.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/n0411-caderno-pagina-em-branco.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/n0411-caixinhas-depois-de-rodar.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/n0411-folhas-de-todas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/n0411-inverter-letra-clara.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/n0411-o-que-vai-sair.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/n0411-recuperar.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ng-2-1-marcacao-travada.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ng-2-10-livreto-ao-processar.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ng-2-10-ver-o-livreto.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ng-2-11-automatico-ver-como-fica.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ng-2-12-aviso-de-memoria.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ng-2-2-tirada-fica-apagada.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ng-2-3-onde-vejo-o-fundo.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ng-2-4-so-esta-bom-assim.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ng-2-6-deixar-em-branco-em-qualquer-pagina.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ng-2-7-depois-do-esta-certo.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ng-2-8-ver-de-perto-demora.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/ng-2-9-voltar-para-os-livros.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/nm-desligar-marcadas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/nm-jeito-pb.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/nm-tela-livros.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pd-aviso-kaique.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pd-avisos-do-livro.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pd-chapas-vermelho-preto.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pd-escala-kaique.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pd-ia-no-ocr.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pd-idioma-ocr.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pd-sequencia.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pd-versos-em-branco.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr-antes-de-processar.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr-antiphon-260.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr-camoes-66.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr-contagens.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr-cursus-3.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr-duplo-clique.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr-esta-bom.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr-forca-sozinha.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr-janela-diferente.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr-letra-t.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr-marcar-sozinha.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr-medir-o-livro.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr-opus-20.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr-palatino-66.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr-parece-em-branco.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr-projeto-antigo.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr-sem-conteudo.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr-so-o-texto.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr-teclado.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr-tela-engana.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr-tela-igual-ao-pdf.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/pr.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/quadrados-provas-d659.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/quadrados-qual.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/tc23-1.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/tc23-janela.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/tc23-original.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/tc23-pb.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/tc23.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/teclado-botoes-painel.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/tp23-ajustes.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/tp23-cruzadas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/tp23-janela.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/tp23-original.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/tp23-pb.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/tp23.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/v-100.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/v-antes.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/v-capa-aviso.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/v-capa.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/v-lembrar.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/v-roda.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/v-zoom-pares.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/verif-juntada-motor.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/respostas/verif-juntar-todas-mexidas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/dados/todos_coment.txt` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/acrescentei-27-10.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/auditoria-3-com-ressalva.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/auditoria-4-funciona.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/auditoria-5-escolhas-da-gerente.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/auditoria-6-para-depois.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/enc_au-d-004.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/enc_au-d-476.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/enc_au-d-478.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/enc_au-d-480.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/enc_au-d-483.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/enc_au-d-486.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/enc_au-d-490.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/enc_au-d-547.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/imagens/b-abas-nomes-resumo.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/imagens/b-pdf-desatualizado-resumo.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/imagens/legendas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/imagens/mover-rotulo-antes-resumo.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/imagens/nm-desligar-marcadas-resumo.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/imagens/nm-jeito-pb-resumo.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/imagens/nm-tela-livros-resumo.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/imagens/v-capa-aviso-resumo.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/nomes-28-10.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/perg-mover-rotulo.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/perg-revisao-codigo.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/pub_acrescentei-27-10.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/pub_nomes-28-10.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/pub_perg-mover-rotulo.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/pub_perg-revisao-codigo.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/r_nm-desligar-marcadas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/r_nm-jeito-pb.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/novas/r_nm-tela-livros.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/partes/0-topo.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/partes/1-parte1.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/partes/2-parte2.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/partes/3-parte3.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/partes/4-pode-sair.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/relatorio.html` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/relatorio.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/scripts/comum.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/scripts/gravar_relatorio.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/scripts/livro.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/scripts/montar.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/scripts/montar_parte1.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/scripts/montar_parte2.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/scripts/p1_pares.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/scripts/p2_mover_abas.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/scripts/p3_abas.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/scripts/p4_nomes.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/scripts/parte1.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/scripts/parte2.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-reescrita-2026-11-13/scripts/parte3.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/central-respostas-esperando-2026-11-10.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/decisoes/d1-palatino57.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/decisoes/d2-capitulares.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/decisoes/d3-escola7-site.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/decisoes/d4-opus3-emblema.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/decisoes/d5-opus165-letrinhas.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/decisoes/d6-rhetorica-filetes.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/decisoes/d7-graduale-pauta.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/fotos-pb/p1-3-tons-de-cinza.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/fotos-pb/p1-4-pontilhado-floyd-steinberg.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/fotos-pb/p1-5-pontilhado-ordenado-bayer.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/fotos-pb/p1-6-meio-tom-jornal-60-linhas.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/gravuras/g1-o-que-fazer.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/gravuras/g2-opus20-tem-fotos.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/gravuras/g3-graduale222-pauta.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/gravuras/g4-horas13-moldura.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/gravuras/g5-imagens-claras.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/gravuras/o-que-fazer-fabrica.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/gravuras/o-que-fazer-tem-fotos.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/pb-novo/pb-graduale222.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/pb-novo/pb-horas011.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/pb-novo/pb-horas013.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/pb-novo/pb-horas026.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/pb-novo/pb-horas027.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/refazer/b4-marial7-borda-direita.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/refazer/b6-previa-igual-pdf.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/refazer/f6-cartao-tirar-o-fundo.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/vermelho/horas13-hoje.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/vermelho/simulacao/graduale_p221-hoje.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/vermelho/simulacao/graduale_p221-vermelho-preto.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/vermelho/simulacao/graduale_p222-hoje.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/vermelho/simulacao/graduale_p222-vermelho-preto.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/vermelho/simulacao/graduale_p223-hoje.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/vermelho/simulacao/graduale_p223-vermelho-preto.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/vermelho/simulacao/horas_p013-hoje.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/vermelho/simulacao/horas_p013-vermelho-preto.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/vermelho/vermelho-titulos-e-pauta.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/zonas/c-escola35-explica.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/zonas/c-escola35.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/zonas/c-escola7.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/zonas/c-graduale221.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/zonas/c-graduale222.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/zonas/c-graduale223.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/zonas/c-horas11-explica.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/zonas/c-horas11.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/zonas/c-opus165.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/zonas/z-horas13-explica.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/zonas/z-horas13.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/zonas/z-horas26-explica.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/zonas/z-horas26.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/zonas/z-horas27.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/zonas/z-horas47-explica.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/zonas/z-horas47.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/zonas/z-opus256.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-2-2026-09-30/zonas/z-rhetorica18.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-3-2026-09-30/d1-palatino57-resultado.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-4-2026-10-01/cartoes/mp1-horas13-dourado.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-4-2026-10-01/cartoes/mp2-horas26-dourado.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-4-2026-10-01/cartoes/mp3-horas47-faixa-cinza.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-4-2026-10-01/cartoes/mp4-horas11-iluminura.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-4-2026-10-01/cartoes/pb1-opus20-estatua.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-4-2026-10-01/cartoes/pb10-horas47-iluminura.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-4-2026-10-01/cartoes/pb11-graduale222-pauta.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-4-2026-10-01/cartoes/pb2-escola35-anjo.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-4-2026-10-01/cartoes/pb3-horas13-vermelho.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-4-2026-10-01/cartoes/pb4-horas27-letras-A.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-4-2026-10-01/cartoes/pb5-graduale223-vermelho.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-4-2026-10-01/cartoes/pb6-horas13-moldura.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-4-2026-10-01/cartoes/pb7-horas26-moldura.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-4-2026-10-01/cartoes/pb8-horas27-moldura.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-4-2026-10-01/cartoes/pb9-horas11-iluminura.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-4-2026-10-01/corte/corte-crista.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-4-2026-10-01/tela/caixinha.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-4-2026-10-01/tela/o-que-fazer.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-4-2026-10-01/tela/tela-caixinha.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/a1-horas47-jesus-dourado.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/a2-horas11-miolo-creme.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/a3-opus20-livre-ou-tem-fotos.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/a4-horas13-barra-de-baixo.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/a5-horas27-barra-de-cima.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/mp1-horas13-dourado.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/mp2-horas26-dourado.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/mp3-horas47-faixa-cinza.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/mp4-horas11-iluminura.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/pb1-opus20-estatua.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/pb10-horas47-iluminura.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/pb11-graduale222-pauta.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/pb2-escola35-anjo.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/pb3-horas13-vermelho.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/pb4-horas27-letras-A.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/pb5-graduale223-vermelho.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/pb6-horas13-moldura.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/pb7-horas26-moldura.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/pb8-horas27-moldura.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/pb9-horas11-iluminura.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/q1-horas011-cor-ou-traco.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/q1-horas047-cor-ou-traco.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/q2-pdf-pesado.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/q3-horas011-titulo.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/q3-horas026-titulo.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/x1-opus256-ultima-coluna.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/x2-graduale221-letras-raspadas.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/cartoes/x3-aviso-falso.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/corte/corte-crista.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/tela/caixinha.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/tela/o-que-fazer.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-5-2026-10-01/tela/tela-caixinha.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/cartoes/a1-horas47-pb.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/cartoes/a2-horas11-mp.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/cartoes/a2-horas11-pb.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/cartoes/f1-opus20-pb.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/cartoes/m1-horas13-mp.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/cartoes/m1-horas13-pb.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/cartoes/m2-horas26-pb.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/cartoes/m3-horas27-mp.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/cartoes/m3-horas27-pb.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/cartoes/n1-palatino5-mp.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/cartoes/n1-palatino5-pb.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/cartoes/n2-escola35-mp.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/cartoes/n2-escola35-pb.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/cartoes/n3-graduale222-mp.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/cartoes/n3-graduale222-pb.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/cartoes/p4-horas11-pb.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/cartoes/x1-horas11-ponto-azul.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/cartoes/x2-opus20-mp.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/corte/corte-escola_p007.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/corte/corte-escola_p035.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/corte/corte-palatino_p067.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-6-2026-10-01/corte/corte-rhetorica_p073.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-7-2026-10-02/cartoes/a1-horas47-pb.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-7-2026-10-02/cartoes/horas47-tamanho-real.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/conferencia-7-2026-10-02/cartoes/x2b-opus20-mp-com-referencia.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/escola_p007.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/escola_p035.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/graduale_p221.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/graduale_p222.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/graduale_p223.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/horas_p011.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/horas_p013.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/horas_p026.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/horas_p027.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/horas_p047.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/opusmajus_p003.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/opusmajus_p011.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/opusmajus_p020.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/opusmajus_p165.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/opusmajus_p256.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/palatino_p005.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/palatino_p007.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/palatino_p009.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/palatino_p010.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/palatino_p057.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/rhetorica_p018.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/siebmacher_p009.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/escola_p007.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/escola_p035.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/graduale_p221.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/graduale_p222.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/graduale_p223.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/horas_p011.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/horas_p013.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/horas_p026.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/horas_p027.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/horas_p047.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/ocr-zonas.json` | A | nada | trazer igual | mudou só no fase-1; atenção: a obra já tem cópia de mesma soma em gabarito/ocr-zonas.antes-2026-09-30.json (o Samuel decide se vira uma só) |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/opusmajus_p003.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/opusmajus_p011.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/opusmajus_p020.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/opusmajus_p165.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/opusmajus_p256.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/palatino_p005.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/palatino_p007.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/palatino_p009.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/palatino_p010.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/palatino_p057.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/rhetorica_p018.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/siebmacher_p009.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/frente-kaique-2026-11-16/plano.html` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/frente-kaique-2026-11-16/plano.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/obra-auditoria-escolhas/auditoria.html` | A | A | não trazer | mudou nos dois, mas ficou igual (mesma soma): nada a trazer |
| `relatorios/obra-auditoria-escolhas/auditoria.md` | A | A | não trazer | mudou nos dois, mas ficou igual (mesma soma): nada a trazer |
| `relatorios/obra-etapa11/levantamento.md` | A | A | não trazer | mudou nos dois, mas ficou igual (mesma soma): nada a trazer |
| `relatorios/obra-etapa11/nomes-28-10.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/para-o-fable-2026-11-23/arvore-e-dependencias.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/para-o-fable-2026-11-23/conferencia-dos-apontamentos.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/para-o-fable-2026-11-23/experimento-passo-1.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/para-o-fable-2026-11-23/parte-0-e-5.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/para-o-fable-2026-11-23/parte-1-programa.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/para-o-fable-2026-11-23/parte-2-3-atualizador-e-distancia.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/para-o-fable-2026-11-23/parte-4-central-e-jeito-de-trabalhar.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/para-o-fable-2026-11-23/relatorio-para-o-fable.html` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/para-o-fable-2026-11-23/relatorio-para-o-fable.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/para-o-fable-2026-11-23/relatorio-sessao-fable-2026-11-23.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/para-o-fable-2026-11-23/resposta-do-fable.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/pc-travou-2026-11-20/relatorio.html` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/pc-travou-2026-11-20/relatorio.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/pesquisa-internet-archive-2026-11-10/ONDE-PAREI.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/pesquisa-internet-archive-2026-11-10/como-o-internet-archive-faz.html` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/pesquisa-internet-archive-2026-11-10/como-o-internet-archive-faz.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/pesquisa-internet-archive-2026-11-10/imagens/01-cinco-jeitos-pagina-inteira.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/pesquisa-internet-archive-2026-11-10/imagens/02-beirada-da-lombada-ampliada.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/pesquisa-internet-archive-2026-11-10/imagens/03-travessoes-entre-palavras.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/pesquisa-internet-archive-2026-11-10/imagens/04-linhas-que-o-docTR-achou.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/antes-de-processar-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/antes-de-processar-pelo-ctrl-enter-janela-inativa.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/conferir-bordas-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/conferir-bordas-folha-a5-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/conferir-bordas-mover-conteudo-arrastando-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/conferir-bordas-mover-conteudo-depois-de-arrastar-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/conferir-bordas-mover-conteudo-ligado-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/conferir-endireitar-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/conferir-filtro-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/conferir-filtro-preto-e-branco-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/conferir-livro-c-sem-aba-marcar-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/conferir-marcar-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/conferir-onde-cortar-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/configuracoes-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/configuracoes-rolada-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/confirmar-e-processar-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/confirmar-e-processar-arquivo-ja-existe-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/confirmar-e-processar-depois-de-escolher-a-pasta-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/confirmar-nome-digitado-ja-existe.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/controle-ajuste-deslizante-grava-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/controle-menu-ir-para-a-pagina.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/ctrl-enter-janela-ativa-abre-direto-confirmar-e-processar.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/folhear-o-livro-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/folhear-o-livro-maximizada-neste-pc-1536x816.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/inicio-com-cartao-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/inicio-com-dois-cartoes-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/inicio-vazia-1280x657.png` | A | nada | trazer igual | mudou só no fase-1; atenção: a obra já tem cópia de mesma soma em relatorios/conferir/consertos-janela-2026-10-05/verificador/prints/01b-inicio-vazia.png (o Samuel decide se vira uma só) |
| `relatorios/prints-telas-2026-10-02/ja-existe-um-arquivo-com-esse-nome-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/lista-de-atalhos-f1.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menu-arquivo-livros-recentes.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menu-filtro-sem-marca-pagina-em-preto-e-branco.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menu-ver-paineis-desmarcados-mas-paineis-na-tela.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menu-ver-paineis-desmarcados-tela.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menus-antes-depois/menu-editar-mostrar-o-historico-antes.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menus-antes-depois/menu-editar-mostrar-o-historico-depois.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menus-antes-depois/menu-restaurar-pagina-apagada-antes.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menus-antes-depois/menu-restaurar-pagina-apagada-depois.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menus-antes-depois/menu-ver-afastar-antes.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menus-antes-depois/menu-ver-afastar-depois.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menus-antes-depois/menu-ver-ajustar-a-tela-antes.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menus-antes-depois/menu-ver-ajustar-a-tela-depois.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menus-antes-depois/menu-ver-aproximar-antes.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menus-antes-depois/menu-ver-aproximar-depois.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menus-antes-depois/menu-ver-modo-comparar-antes.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menus-antes-depois/menu-ver-modo-comparar-depois.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menus-antes-depois/menu-ver-painel-Filtro-da-pagina-antes.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menus-antes-depois/menu-ver-painel-Filtro-da-pagina-depois.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menus-antes-depois/menu-ver-painel-Historico-antes.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menus-antes-depois/menu-ver-painel-Historico-depois.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menus-antes-depois/menu-ver-painel-Marcar-como-antes.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menus-antes-depois/menu-ver-painel-Marcar-como-depois.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menus-antes-depois/menu-ver-painel-Para-revisar-antes.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menus-antes-depois/menu-ver-painel-Para-revisar-depois.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/menus-antes-depois/teclas-zoom-ctrl-mais-menos-zero-antes-e-depois-iguais.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/o-que-fazer-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/o-que-fazer-livro-c-sem-limpar-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/o-que-fazer-rolada-cadernos-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/painel-filtro-deslizante-antes-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/painel-filtro-deslizante-arrastando-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/painel-filtro-deslizante-depois-de-soltar-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/prints-e-conferencia-na-janela.html` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/progresso-olhando-o-livro-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/progresso-processando-o-livro-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/pronto-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/pronto-depois-de-salvar-como-2-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/referencia-conferir-filtro-preto-e-branco-1536x816-maximizada-neste-pc.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/scripts/caixas.py` | A | nada | trazer igual | mudou só no fase-1; atenção: a obra já tem cópia de mesma soma em relatorios/conferir/pedaco-em-original-2026-10-05/verificador/scripts/caixas.py (o Samuel decide se vira uma só) |
| `relatorios/prints-telas-2026-10-02/scripts/lancador.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/scripts/menus.py` | A | nada | trazer igual | mudou só no fase-1; atenção: a obra já tem cópia de mesma soma em relatorios/conferir/dividir-2026-10-06/verificador-2/scripts/menus.py (o Samuel decide se vira uma só) |
| `relatorios/prints-telas-2026-10-02/scripts/piloto.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/scripts/teste_menus.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/sem-aba-marcar-marcar-deixar-a-folha-em-branco-caixa.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/sem-aba-marcar-marcar-limpar-tudo-caixa.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/sem-aba-marcar-marcar-procurar-de-novo-caixa.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/sem-aba-marcar-tecla-r-caixa-de-erro-sessao-nova.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/sem-aba-marcar-tecla-r-caixa-de-erro.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/tamanho-da-folha-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/tamanho-da-folha-a5-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/tecla-o-antes-do-r-na-aba-onde-cortar-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/prints-telas-2026-10-02/tecla-r-na-aba-onde-cortar-1280x657.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/1-tampa-a-onde-fica-a-escolha.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/1-tampa-b-na-tela.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/1-tampa-c-no-pdf.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/1-tampa-d-preto-do-lado.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/2-cores-a-palavras-antes-e-hoje.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/2-cores-b-onde-ficam-as-caixinhas.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/3-caderno-a-gradus-dividido-sem-lugar-vazio.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/3-caderno-b-righetti-folha-com-lugar-sem-pagina.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/4-o-que-vai-sair-a-como-abre.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/4-o-que-vai-sair-b-rolado.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/5-pares-trocados-duas-lado-a-lado.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/ONDE-PAREI.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/legendas.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/relatorio.html` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/relatorio.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/scripts/comum.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/scripts/gravar_relatorio.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/scripts/montar.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/scripts/montar1.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/scripts/montar2.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/scripts/montar3.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/scripts/montar4.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/scripts/montar5.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/scripts/p1_tampa.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/scripts/p2_cores.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/scripts/p3_caderno.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/scripts/p4_o_que_vai_sair.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/scripts/p5_pares.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/scripts/p5b_mais_pares.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/provas-central-2026-11-13/scripts/tela-kaique.json` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img/1-papel-branco.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img/2-pintura-cor.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img/3-corte.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img/4-tirar-fundo.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img/5-moldura.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img/6-preto-e-branco.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img/7-partitura.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img/8-pergunta.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img/n1-iluminura.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img/n2-foto-pb.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img/n3-titulo-vermelho-pb.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img/n4-papel-atras-titulo.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/1-papel-branco.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/2-pintura-cor.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/3-corte.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/4-tirar-fundo.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/7-partitura.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/8-pergunta.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/corte-crista.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/escola7.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/graduale222.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/horas13.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/horas26.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/horas27.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/horas47.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/marial153.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/marial7.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/n1-iluminura.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/n2-foto-pb.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/n3-titulo-vermelho-pb.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/n4-papel-atras-titulo.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/opus165.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/opus20-fotos.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/opus256.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/palatino57.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/palatino67.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/pb-moldura.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/resultados-2026-09-30/img2/rhetorica18.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-1/img/antiphon260.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-1/img/boecio007.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-1/img/fecho-boecio007.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-1/img/fecho-escola197.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-1/img/fecho-graduale222.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-1/img/graduale222.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-1/img/graduale588.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-1/img/horas014.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-1/img/horas175.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-1/img/ljs47-103.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-1/img/marial454.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-1/img/matematica032.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-1/img/palatino010.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-1/img/palatino066.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-1/img/palatino067.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-1/img/palatino076.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-1/img/pesel021.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-1/img/rhetorica034.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-1/img/siebmacher007.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-2/img/criterio-tabela.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-2/img/fecho-palatino010.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-2/img/resp-graduale222.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-2/img/resp-graduale588-marcar.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-2/img/resp-horas014.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-2/img/resp-marial454-marcar.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-2/img/resp-matematica032.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-2/img/resp-palatino010-so-texto.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-2/img/righetti006d.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-2/img/righetti030e.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-2/img/righetti041e.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-2/img/righetti050d.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-2/img/righetti052d.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-2/img/righetti054e.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-2/img/righetti062e.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-2/img/righetti094d.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/aviso-so-texto.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/conserto-desenho-apagado.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/faixa-matematica032.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/faixa-righetti041e.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/graduale588-proposta.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/marial454-tirar.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-antiphonal1547-006.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-antiphonal1547-031.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-antiphonal1547-046.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-antiphonal1547-076.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-antiphonal1547-192.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-antiphonal1547-252.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-camoes-006.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-camoes-009.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-camoes-011.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-camoes-027.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-camoes-066.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-camoes-104.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-egenloff-003.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-egenloff-007.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-egenloff-012.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-egenloff-047.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-egenloff-121.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-egenloff-131.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-gladstone-005.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-gladstone-018.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-gladstone-055.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-gladstone-096.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-gladstone-116.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-gladstone-136.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-rariora-008.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-rariora-099.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-rariora-155.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-rariora-169.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-rariora-211.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/p-rariora-365.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/so-texto-graduale222.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-3/img/tela-para-revisar.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-4/img/aviso-todos.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-4/img/c1-desenho-antiphonal046.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-4/img/c4-texto-camoes027.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-4/img/c5-sem-conteudo.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-4/img/faixa-cortes.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-4/img/gravura-delineado-1.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-4/img/gravura-delineado-2.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-4/img/marial454-tirar.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-4/img/p-antiphonal1547-006.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-4/img/p-camoes-027.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-4/img/p-camoes-066.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-4/img/p-camoes-104.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-4/img/p-egenloff-003.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-4/img/p-egenloff-012.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-4/img/p-egenloff-047.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-4/img/p-rariora-008.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-4/img/p-rariora-169.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-4/img/resumo-regra4.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-4/img/so-texto-graduale222.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-5/img/c4-texto-camoes027.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-5/img/faixa-cortes.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-5/img/gravura-delineado-1.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-5/img/p-egenloff-003.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-5/img/r5-antes-de-processar.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-5/img/r5-avisos-separados.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-5/img/r5-delineado-ajustar.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-5/img/r5-desenho-o-que-acontece.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-5/img/r5-desenho-op-botao.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-5/img/r5-desenho-op-mao.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-5/img/r5-desenho-op-sozinho.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-5/img/r5-egenloff047-tarja.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-5/img/r5-seletor-2.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-5/img/r5-seletor.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-5/img/r5-sotexto-o-que-acontece.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-5/img/r5-sotexto-op-botao.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-5/img/r5-sotexto-op-mao.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-5/img/r5-vazia-o-que-acontece.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-5/img/r5-vazia-op-branco.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/revisar-decisoes/rodada-5/img/r5-vazia-op-tirar.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-28-sessao-2/s2-01-tirar-do-livro-fica-apagada.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-28-sessao-2/s2-02-capa-134-so-esta-bom-assim.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-28-sessao-2/s2-03-pagina-133-tem-deixar-em-branco.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-28-sessao-2/s2-04-esta-certo-faixa-continua.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-28-sessao-2/s2-05-ver-de-perto-preparando.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-28-sessao-2/s2-06-processando-o-livro.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-28-sessao-2/s2-07-montar-para-imprimir.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-28-sessao-2/s2-08-grande-demais-para-a-memoria.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-28-sessao-2/sessao-2.html` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-28-sessao-2/sessao-2.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-01-uma-pagina-marcacoes.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-02-antes-depois.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-03-zoom-tambem-mostra.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-05-desfez-tudo-marcacao-fica.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-06-filtro-em-cima-de-filtro.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-07-ver-como-fica-nao-muda-com-o-filtro.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-08-ver-como-fica-tela-cheia.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-09-caixinha-molduras-cinza.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-10-cortar-capa-colorida.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-11-ver-de-perto-capa-preto-e-branco.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-12-d577-linha-na-esquerda-depois-original.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-13-d577-linha-na-direita-antes-pb.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-14-d577-rotulo-antes-em-cima-do-depois.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-15-tela-cheia-pagina-4.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-16-linha-na-esquerda.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-17-linha-na-direita.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-18-comparar.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-19-so-as-letras-gravura-colorida.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-20-sem-so-as-letras-tudo-pb.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-22-mais-ajustes-tipos-de-preto.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-23-montar-cadernos-no-automatico.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-24-comparar-tudo-muito-junto.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-25-painel-filtro-cinza-nao-troca.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-26-automatico-respeitar-e-cinza-ligadas.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-27-automatico-so-cinza-sai-pb.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-28-automatico-so-letras-desligada-respeitar-desligada.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-29-automatico-so-letras-desligada-respeitar-ligada.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-30-automatico-so-as-letras-ligada-apaga-o-cinza.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-31-so-as-letras-marcada-apaga-respeitar-e-cinza.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-32-so-as-letras-desmarcada-respeitar-desligada.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-33-so-as-letras-desmarcada-respeitar-ligada.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-34-pagina-13-antes-reta.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-35-pagina-13-depois-letras-inclinadas.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-36-cinza-clicavel-respeitar-desligado.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-37-respeitar-ligado-cinza-desligado.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-38-respeitar-e-cinza-ligados.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-39-so-as-letras-apaga-respeitar-e-cinza.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-40-so-cinza-sem-respeitar-baleia-cinza.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-41-dividir-sem-linha-gradus.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-42-dividir-folha-inteira-com-linha.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-43-esta-certo-aviso-nao-sai.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-44-montar-cadernos-sem-ver-caderno.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-45-dividir-uma-pagina-sem-linha-folha-5.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-46-dividir-esta-cortou-sem-mostrar-linha.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-47-duas-lado-a-lado-linha-aparece.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-48-caderno-etapa7-folhas-nao-divididas.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-49-dividir-marcado-caderno-sem-divisao.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-50-duas-lado-a-lado-folha-inteira-sem-linha.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-51-margens-iguais-pagina-em-folha-deitada.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-52-caderno-folha-1-de-19-frente-verso.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-53-depois-de-rodar-dividir-e-margens-138-paginas.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-54-dividir-folha-2-inteira-linha-nao-arrasta.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-55-dividir-folha-1-dividida-botao-nao-dividir-esta.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-56-dividir-folha-1-duas-lado-a-lado-7-com-duvida.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-57-dividir-duas-lado-a-lado-tira-sem-pares.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-58-automatico-dividir-marcado-item-9.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-59-automatico-dividir-depois-metades.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-60-automatico-dividir-depois-colado.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-61-caderno-folha-1-capa.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-62-tira-mover-folhas.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-63-previa-escrever-numero.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-64-previa-margens-cortar-demora.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-65-pincel-roda-tamanho.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-66-tira-pares-pagina-1-sozinha.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-67-automatico-dividir-marcado-de-novo.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-68-cortar-qual-botao.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-69-cortar-para-o-livro-todo-qualidade.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-70-girar-pagina-dividida.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-71-girar-pagina-dividida.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-72-girar-pagina-dividida.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-73-girar-pagina-dividida.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-74-teste-mover-lado.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-75-teste-mover-lado.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-76-teste-mover-lado.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-77-teste-mover-lado.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/a-78-teste-mover-lado.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/automatico.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/k-01-montar-cadernos-desmarcada.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-10-29-automatico/k-02-painel-montar-cadernos-ligada.jpg` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-06-sessao-3/prints/print-1.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-06-sessao-3/prints/print-2.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-06-sessao-3/prints/print-3.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-06-sessao-3/prints/print-4.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-06-sessao-3/prints/print-5.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-06-sessao-3/prints/print-6.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-06-sessao-3/prints/print-7.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-06-sessao-3/relatorio.html` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-06-sessao-3/relatorio.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-09-sessao-4/prints/01-manual-pb-gravura-estragada.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-09-sessao-4/prints/02-automatico-pb-gravura-certa.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-09-sessao-4/prints/03-endireitar-girar-duas-lado-a-lado.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-09-sessao-4/prints/04-quadro-ja-feito-no-livro-todo.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-09-sessao-4/relatorio-completo.html` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-09-sessao-4/relatorio-completo.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-09-sessao-4/relatorio.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-10-sessao-5/prints/01-cantinho-aviso.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-10-sessao-5/prints/01b-beirada-antes-ampliada.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-10-sessao-5/prints/02-cantinho-depois-do-clique.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-10-sessao-5/prints/02b-beirada-depois-ampliada.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-10-sessao-5/prints/03-preto-e-branco-manchas-na-beirada.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-10-sessao-5/prints/04-original-mesma-pagina.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-10-sessao-5/prints/05-endireitar-canto.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-10-sessao-5/prints/05b-canto-ampliado.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-10-sessao-5/prints/06-girou-11-graus.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-10-sessao-5/prints/07-giro-leva-o-branco-junto.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-10-sessao-5/prints/08-giro-cortado.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-10-sessao-5/prints/09-melhorar-quadrados-brancos.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-10-sessao-5/prints/10-automatico-magico-pro-quadrados.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-10-sessao-5/prints/11-mudar-folha-de-lugar-recarrega.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-10-sessao-5/prints/12-dividir-sem-juntar-esta.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-10-sessao-5/prints/13-caixinhas-do-automatico-dificeis.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-10-sessao-5/prints/14-central-quadro-rolar-de-lado.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-10-sessao-5/relatorio-completo.html` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-10-sessao-5/relatorio-completo.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-10-sessao-5/relatorio.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-13-sessao-6/prints/13-01-preto-e-branco-capa-preta.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-13-sessao-6/prints/13-02-quadrado-branco-na-capa.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-13-sessao-6/prints/13-03-f1-lista-de-atalhos-mal-diagramada.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-13-sessao-6/prints/13-04-filtro-so-em-uma-pagina.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-13-sessao-6/prints/13-05-central-comentario-sumiu.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-13-sessao-6/relatorio.html` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-13-sessao-6/relatorio.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-14-sessao-7/prints/14-01-siebmacher-pagina-11-fundo-nao-saiu.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-14-sessao-7/prints/14-02-automatico-antes-com-papel-velho.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-14-sessao-7/relatorio.html` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/2026-11-14-sessao-7/relatorio.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/teste-como-kaique-plano/plano.html` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/testes-guiados/teste-como-kaique-plano/plano.md` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/piloto/base.py` | A | nada | trazer igual | mudou só no fase-1; atenção: a obra já tem cópia de mesma soma em relatorios/obra-etapa2/roteiro/base.py (o Samuel decide se vira uma só) |
| `relatorios/verificacao-04-11/piloto/comum.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/piloto/p1_girar.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/piloto/p1b_girar_pdf.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/piloto/p2_mover.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/piloto/p2b_antes_depois.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/piloto/p2c_obra.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/piloto/p3_painel.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/piloto/p4_desfazer.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/piloto/p4b_desfazer.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/piloto/p4c_voltar.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/piloto/p5_memoria.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/piloto/p6_caderno.py` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1-girar/01-caixa.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1-girar/02-abriu.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1-girar/03-dividir-folha-3.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1-girar/04-cortar-pagina-3-antes.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1-girar/05-cortar-pagina-4-antes.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1-girar/06-pagina-3-um-quarto-esquerda.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1-girar/07-pagina-4-depois.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1-girar/08-pagina-3-meia-volta-pelo-painel.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1-girar/09-pagina-3-canto-direita.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1-girar/10-pagina-3-ctrl-seta-direita.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1-girar/11-ctrl-z-tudo.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1-girar/12-folha-inteira-antes.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1-girar/13-folha-inteira-girada-cortar.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1-girar/14-folha-inteira-girada-mover.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1-girar/15-folha-inteira-girada-endireitar.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1-girar/16-dividir-duas-lado-a-lado.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1-girar/17-dividir-uma-pagina.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1-girar/18-endireitar-pagina-3-girada.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1-girar/19-endireitar-duas-lado-a-lado-pagina-3-girada.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1-girar/anotacoes.txt` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1b-girar-no-pdf/01-caixa.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1b-girar-no-pdf/02-confirmar.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1b-girar-no-pdf/anotacoes.txt` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1b-girar-no-pdf/pdf-pagina-3.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1b-girar-no-pdf/pdf-pagina-4.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1b-girar-no-pdf/pdf-pagina-5.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1b-girar-no-pdf/pdf-pagina-6.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1b-girar-no-pdf/pdf-pagina-7.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/1b-girar-no-pdf/pdf-paginas-3-a-7.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2-mover-lado/01-caixa.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2-mover-lado/02-mover-nos-pares.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2-mover-lado/03-mover-arrastou-a-5.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2-mover-lado/04-d622-clicou-no-cinza.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2-mover-lado/05-d622-clicou-na-pagina.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2-mover-lado/06-cortar-nos-pares.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2-mover-lado/07-retangulo-nos-pares.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2-mover-lado/08-endireitar-nos-pares.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2-mover-lado/09-antes-depois-mover.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2-mover-lado/10-antes-depois-mover-arrastado.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2-mover-lado/11-uma-pagina-mover.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2-mover-lado/12-mao-nos-pares.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2-mover-lado/13-caixa.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2-mover-lado/14-d611-dividir-duas-tira-pela-folha.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2-mover-lado/15-d611-clicou-miniatura-5.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2-mover-lado/16-d611-cortar-duas-tira.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2-mover-lado/anotacoes.txt` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2b-antes-depois/01-caixa.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2b-antes-depois/02-filtro-antes-depois.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2b-antes-depois/03-mover-antes-depois.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2b-antes-depois/04-mover-depois-de-arrastar-a-esquerda.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2b-antes-depois/anotacoes.txt` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2c-antes-depois-na-obra/01-caixa.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2c-antes-depois-na-obra/02-obra-filtro-antes-depois.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/2c-antes-depois-na-obra/anotacoes.txt` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/3-painel-livro/01-caixa.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/3-painel-livro/02-d619-quadro-cortar.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/3-painel-livro/03-d619-quadro-dividir.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/3-painel-livro/04-d619-quadro-endireitar.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/3-painel-livro/05-d620-barra-de-baixo-cortar.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/3-painel-livro/06-d620-menu-aberto.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/3-painel-livro/07-d620-alta-no-cortar.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/3-painel-livro/08-d620-alta-no-dividir.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/3-painel-livro/09-barra-duas-lado-a-lado.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/3-painel-livro/10-barra-1366.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/3-painel-livro/anotacoes.txt` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/4-memoria-pdf/01-confirmar-1.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/4-memoria-pdf/02-tela-final-1.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/4-memoria-pdf/03-antes-de-processar.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/4-memoria-pdf/04-confirmar-2.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/4-memoria-pdf/05-caixa.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/4-memoria-pdf/06-caixa.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/4-memoria-pdf/07-depois-do-entendi.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/4-memoria-pdf/08-antes-de-processar.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/4-memoria-pdf/09-confirmar-3.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/4-memoria-pdf/10-caixa.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/4-memoria-pdf/11-caixa.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/4-memoria-pdf/12-tela-final-depois-do-tentar-de-novo.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/4-memoria-pdf/anotacoes.txt` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5-desfazer-pagina/01-caixa.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5-desfazer-pagina/02-pagina-3-depois-do-automatico.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5-desfazer-pagina/03-pagina-3-menu.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5-desfazer-pagina/04-pagina-3-caixinhas.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5-desfazer-pagina/05-pagina-3-marcadas.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5-desfazer-pagina/06-pagina-3-desfeita.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5-desfazer-pagina/07-pagina-3-ctrl-y.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5-desfazer-pagina/08-miniatura-6-menu.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5-desfazer-pagina/09-miniatura-6-caixinhas.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5-desfazer-pagina/10-miniatura-6-marcadas.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5-desfazer-pagina/11-duas-lado-a-lado-botao-direito.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5-desfazer-pagina/12-pagina-em-branco-depois-da-6.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5-desfazer-pagina/13-pagina-em-branco-ctrl-z.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5-desfazer-pagina/anotacoes.txt` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5b-desfazer-complemento/01-caixa.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5b-desfazer-complemento/02-duas-lado-a-lado-menu.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5b-desfazer-complemento/03-duas-lado-a-lado-o-menu.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5b-desfazer-complemento/04-menu-item-em-destaque.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5b-desfazer-complemento/05-pagina-em-branco-6.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5b-desfazer-complemento/06-pagina-em-branco-6-ao-lado-da-5.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5b-desfazer-complemento/07-menu-item-em-destaque.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5b-desfazer-complemento/08-depois-de-tirar-do-livro.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5b-desfazer-complemento/anotacoes.txt` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5c-pagina-em-branco-voltar/01-menu-item-em-destaque.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5c-pagina-em-branco-voltar/02-pagina-6-em-branco-no-cortar.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5c-pagina-em-branco-voltar/03-pagina-6-depois-do-voltar.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5c-pagina-em-branco-voltar/04-pagina-6-como-sai.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5c-pagina-em-branco-voltar/05-pagina-5-como-sai.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5c-pagina-em-branco-voltar/06-antes-de-processar.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5c-pagina-em-branco-voltar/07-confirmar.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5c-pagina-em-branco-voltar/anotacoes.txt` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5c-pagina-em-branco-voltar/pdf-pagina-5.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/5c-pagina-em-branco-voltar/pdf-pagina-6.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/6-caderno-numeros/01-etapa7-folha-1.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/6-caderno-numeros/02-etapa7-folha-2.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/6-caderno-numeros/03-etapa7-folha-6.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/6-caderno-numeros/04-etapa7-folha-13.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/6-caderno-numeros/05-etapa7-folha-12.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/6-caderno-numeros/06-tela-grande-folha-1.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/6-caderno-numeros/07-tela-grande-folha-2.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/6-caderno-numeros/08-antes-de-processar.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/6-caderno-numeros/09-confirmar.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/6-caderno-numeros/10-tela-final.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/6-caderno-numeros/11-montar-para-imprimir-folha-1.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/6-caderno-numeros/12-montar-para-imprimir-folha-2.png` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/prints/6-caderno-numeros/anotacoes.txt` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/relatorio.html` | A | nada | trazer igual | mudou só no fase-1 |
| `relatorios/verificacao-04-11/relatorio.md` | A | nada | trazer igual | mudou só no fase-1 |
| `rodar_suite_por_arquivo.py` | A | nada | dúvida para o Samuel | ver tabela 2 (.py da raiz é 'programa' pelo Adendo 1, A1) |

## Tabela 2 — scripts de documentos (`.py` do diff do fase-1 fora do programa)

| Caminho | Classificação |
|---|---|
| `docs/plano/central/modelo-de-print/montar_provas_exemplo.py` | trazer igual (A1) |
| `relatorios/caderno-etapa7-versao-A4/escolha.py` | trazer igual (A1) |
| `relatorios/central-reescrita-2026-11-13/scripts/comum.py` | trazer igual (A1) |
| `relatorios/central-reescrita-2026-11-13/scripts/gravar_relatorio.py` | trazer igual (A1) |
| `relatorios/central-reescrita-2026-11-13/scripts/livro.py` | trazer igual (A1) |
| `relatorios/central-reescrita-2026-11-13/scripts/montar.py` | trazer igual (A1) |
| `relatorios/central-reescrita-2026-11-13/scripts/montar_parte1.py` | trazer igual (A1) |
| `relatorios/central-reescrita-2026-11-13/scripts/montar_parte2.py` | trazer igual (A1) |
| `relatorios/central-reescrita-2026-11-13/scripts/p1_pares.py` | trazer igual (A1) |
| `relatorios/central-reescrita-2026-11-13/scripts/p2_mover_abas.py` | trazer igual (A1) |
| `relatorios/central-reescrita-2026-11-13/scripts/p3_abas.py` | trazer igual (A1) |
| `relatorios/central-reescrita-2026-11-13/scripts/p4_nomes.py` | trazer igual (A1) |
| `relatorios/central-reescrita-2026-11-13/scripts/parte1.py` | trazer igual (A1) |
| `relatorios/central-reescrita-2026-11-13/scripts/parte2.py` | trazer igual (A1) |
| `relatorios/central-reescrita-2026-11-13/scripts/parte3.py` | trazer igual (A1) |
| `relatorios/prints-telas-2026-10-02/scripts/caixas.py` | trazer igual (A1) |
| `relatorios/prints-telas-2026-10-02/scripts/lancador.py` | trazer igual (A1) |
| `relatorios/prints-telas-2026-10-02/scripts/menus.py` | trazer igual (A1) |
| `relatorios/prints-telas-2026-10-02/scripts/piloto.py` | trazer igual (A1) |
| `relatorios/prints-telas-2026-10-02/scripts/teste_menus.py` | trazer igual (A1) |
| `relatorios/provas-central-2026-11-13/scripts/comum.py` | trazer igual (A1) |
| `relatorios/provas-central-2026-11-13/scripts/gravar_relatorio.py` | trazer igual (A1) |
| `relatorios/provas-central-2026-11-13/scripts/montar.py` | trazer igual (A1) |
| `relatorios/provas-central-2026-11-13/scripts/montar1.py` | trazer igual (A1) |
| `relatorios/provas-central-2026-11-13/scripts/montar2.py` | trazer igual (A1) |
| `relatorios/provas-central-2026-11-13/scripts/montar3.py` | trazer igual (A1) |
| `relatorios/provas-central-2026-11-13/scripts/montar4.py` | trazer igual (A1) |
| `relatorios/provas-central-2026-11-13/scripts/montar5.py` | trazer igual (A1) |
| `relatorios/provas-central-2026-11-13/scripts/p1_tampa.py` | trazer igual (A1) |
| `relatorios/provas-central-2026-11-13/scripts/p2_cores.py` | trazer igual (A1) |
| `relatorios/provas-central-2026-11-13/scripts/p3_caderno.py` | trazer igual (A1) |
| `relatorios/provas-central-2026-11-13/scripts/p4_o_que_vai_sair.py` | trazer igual (A1) |
| `relatorios/provas-central-2026-11-13/scripts/p5_pares.py` | trazer igual (A1) |
| `relatorios/provas-central-2026-11-13/scripts/p5b_mais_pares.py` | trazer igual (A1) |
| `relatorios/verificacao-04-11/piloto/base.py` | trazer igual (A1) |
| `relatorios/verificacao-04-11/piloto/comum.py` | trazer igual (A1) |
| `relatorios/verificacao-04-11/piloto/p1_girar.py` | trazer igual (A1) |
| `relatorios/verificacao-04-11/piloto/p1b_girar_pdf.py` | trazer igual (A1) |
| `relatorios/verificacao-04-11/piloto/p2_mover.py` | trazer igual (A1) |
| `relatorios/verificacao-04-11/piloto/p2b_antes_depois.py` | trazer igual (A1) |
| `relatorios/verificacao-04-11/piloto/p2c_obra.py` | trazer igual (A1) |
| `relatorios/verificacao-04-11/piloto/p3_painel.py` | trazer igual (A1) |
| `relatorios/verificacao-04-11/piloto/p4_desfazer.py` | trazer igual (A1) |
| `relatorios/verificacao-04-11/piloto/p4b_desfazer.py` | trazer igual (A1) |
| `relatorios/verificacao-04-11/piloto/p4c_voltar.py` | trazer igual (A1) |
| `relatorios/verificacao-04-11/piloto/p5_memoria.py` | trazer igual (A1) |
| `relatorios/verificacao-04-11/piloto/p6_caderno.py` | trazer igual (A1) |

Linha separada:

| Caminho | O que faz | Classificação |
|---|---|---|
| `rodar_suite_por_arquivo.py` | r"""Roda a suíte inteira um arquivo de teste por vez (um processo por arquivo, como o GitHub). Uso: .venv\Scripts\python.exe rodar_suite_por_arquivo.py <raiz da cópia> <pasta de saída> Por que existe (10/11/2026): num pr | dúvida para o Samuel (a obra tem igual ou parecido? não: nenhum arquivo com esse nome na obra) |

## Tabela 3 — triagem (`336d2a37` → `3fbea37c`)

Arquivos fora de `relatorios/triagem-das-regras-2026-11-27/`: **0**. Proposta: trazer igual.

| Caminho | Status | Já existe na obra? | Proposta |
|---|---|---|---|
| `relatorios/triagem-das-regras-2026-11-27/ONDE-PAREI.md` | A | não | trazer igual |
| `relatorios/triagem-das-regras-2026-11-27/ordem-de-servico-da-triagem.md` | A | não | trazer igual |
| `relatorios/triagem-das-regras-2026-11-27/ordem-de-servico.html` | A | não | trazer igual |
| `relatorios/triagem-das-regras-2026-11-27/ordem-de-servico.md` | A | não | trazer igual |
| `relatorios/triagem-das-regras-2026-11-27/resumo.html` | A | não | trazer igual |
| `relatorios/triagem-das-regras-2026-11-27/resumo.md` | A | não | trazer igual |
| `relatorios/triagem-das-regras-2026-11-27/tabela-erros.html` | A | não | trazer igual |
| `relatorios/triagem-das-regras-2026-11-27/tabela-erros.md` | A | não | trazer igual |
| `relatorios/triagem-das-regras-2026-11-27/tabela-regras.html` | A | não | trazer igual |
| `relatorios/triagem-das-regras-2026-11-27/tabela-regras.md` | A | não | trazer igual |

## Tabela 4 — soltos fora do git na pasta principal (só os nomes)

| Situação | Caminho | Proposta |
|---|---|---|
| `??` | `relatorios/disco-c/listagem.txt` | não trazer (plano, passo 0; tem segredo; não aberto) |
| `??` | `relatorios/disco-c/nao-existe.txt` | não trazer (plano, passo 0; tem segredo; não aberto) |
| `??` | `relatorios/disco-c/settings.json` | não trazer (plano, passo 0; tem segredo; não aberto) |
| `??` | `relatorios/disco-c/settings.local.json` | não trazer (plano, passo 0; tem segredo; não aberto) |

## Tabela 5 — segunda cópia do plano (`plano-24-09-2026`, fora do git)

| Arquivo | Em `docs/plano/` do fase-1 | Em `docs/plano/` da obra |
|---|---|---|
| `COLAR-NO-CLAUDE-CODE-FASE-0.md` | não existe | não existe |
| `DECISOES.antes-2026-11-10.md` | não existe | não existe |
| `DECISOES.md` | diferente | igual (só fim de linha) |
| `ESTADO-ATUAL.antes-2026-11-10.md` | não existe | não existe |
| `ESTADO-ATUAL.md` | igual | diferente |
| `HANDOFF-EDITOR-DE-IMPRESSAO-25-09-2026.md` | não existe | não existe |
| `OCR-PESQUISA.md` | igual | igual |
| `PLANO-DEFINITIVO.antes-2026-10-09.md` | não existe | não existe |
| `PLANO-DEFINITIVO.antes-2026-10-12-respostas.md` | não existe | não existe |
| `PLANO-DEFINITIVO.antes-2026-10-12.md` | não existe | não existe |
| `PLANO-DEFINITIVO.md` | igual (só fim de linha) | diferente |
| `TESTE-SCANTAILOR-MISTO.md` | igual | igual |
| `bugs/2026-09-25-instalador-sem-modelos.txt` | igual | igual |
| `bugs/2026-09-25-relatorio-pdf-faixas-e-pagina-vazia.png` | igual | igual |
| `bugs/2026-09-28-camadas-palatino10-moldura.jpg` | igual | igual |
| `bugs/2026-09-28-camadas-palatino66-titulo-oco.jpg` | igual | igual |
| `bugs/2026-09-28-camadas-remendo-rhetorica38.jpg` | igual | igual |
| `bugs/2026-09-28-camadas-siebmacher104-manuscrito-some.jpg` | igual | igual |
| `bugs/2026-09-28-corte-de-bordas-6-7.jpg` | igual | igual |
| `bugs/2026-09-28-corte-parte-pecas-de-tinta.jpg` | igual | igual |
| `bugs/2026-09-28-corte-previa-x-pdf.jpg` | igual | igual |
| `bugs/2026-09-28-escola35-roupa-azulada.jpg` | igual | igual |
| `bugs/2026-09-28-graduale-sobras-do-corte.jpg` | igual | igual |
| `bugs/2026-09-28-graduale222-tratado-como-texto.jpg` | igual | igual |
| `bugs/2026-09-28-horas11-iluminura-apagada.jpg` | igual | igual |
| `bugs/2026-09-28-marial7-faixa-escura-direita.jpg` | igual | igual |
| `bugs/2026-09-28-moldura-dourada-furinhos.jpg` | igual | igual |
| `bugs/2026-09-28-opus20-degrau-no-alto.jpg` | igual | igual |
| `bugs/2026-09-28-opus20-halo-e-estatua-clara.jpg` | igual | igual |
| `bugs/2026-09-28-palatino9-tira-creme.jpg` | igual | igual |
| `bugs/2026-09-28-papel-cinza-em-gravura-pequena.jpg` | igual | igual |
| `bugs/2026-09-28-quadradinhos-roupa-do-anjo.jpg` | igual | igual |
| `bugs/2026-09-28-rhetorica18-orla-cinza.jpg` | igual | igual |
| `bugs/2026-09-29-camadas-siebmacher106-escrita-some.jpg` | igual | igual |
| `camscanner/escola_p037_camscanner_magico_pro.jpg` | não existe | não existe |
| `camscanner/escola_p037_original.jpg` | não existe | não existe |
| `camscanner/horas_p026_NOVEMBRE_camscanner_magico_pro.jpg` | não existe | não existe |
| `camscanner/horas_p026_NOVEMBRE_original.jpg` | não existe | não existe |
| `camscanner/horas_p027_DECEMBRE_camscanner_magico_pro.jpg` | não existe | não existe |
| `camscanner/horas_p027_DECEMBRE_original.jpg` | não existe | não existe |
| `contato_horas.png` | não existe | não existe |
| `layout/10 - Plano do novo layout (A+B+C, 04-11-2026).md` | não existe | não existe |
| `layout/11 - Decisoes da conversa do novo layout.md` | não existe | não existe |
| `layout/12 - Regra para a gerente (avisos para o layout).md` | não existe | não existe |
| `layout/13 - Prompt para a gerente (16-11-2026).md` | não existe | não existe |
| `layout/ABRA-AQUI (antes da rodada 4).html` | não existe | não existe |
| `layout/ABRA-AQUI (antes da rodada 5).html` | não existe | não existe |
| `layout/ABRA-AQUI (antes da rodada 6).html` | não existe | não existe |
| `layout/ABRA-AQUI.html` | não existe | não existe |
| `layout/Botoes e funcoes para o layout.md` | não existe | não existe |
| `layout/HANDOFF para o Claude Code - layout (05-10-2026).md` | não existe | não existe |
| `layout/Plano de layout (rascunho).antes-2026-10-12.md` | não existe | não existe |
| `layout/Plano de layout (rascunho).antes-2026-10-20.md` | não existe | não existe |
| `layout/Plano de layout (rascunho).md` | não existe | não existe |
| `layout/avisos-para-o-layout/LEIA-ME.md` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/ja-01-estrutura.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/ja-02-automatico.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/ja-03-tema.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/ja-04-area.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/ja-05-miniaturas.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/ja-06-todas.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/ja-07-conferir.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/ja-08-menu-direita.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/ja-09-livre.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/ja-10-livro-tela-cheia.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/ja-11-folhear.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/ja-12-cartoes.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/ja-13-abrir-pdf.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/ja-14-livro-aberto.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r10-escolhas-como.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r10-filtros-tela-cheia.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r10-nomes.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r10-para-revisar-troca.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r11-filtros-tela-cheia.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r11-para-revisar-fabrica.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r12-aplicar-em.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r12-confirmar-processar.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r12-cortar-fila.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r12-frase-cortada.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r12-girar-lugar.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r12-marcar-como.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r12-nomes-endireitar.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r12-propriedades-ferramentas.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r12-telas-fora.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r12-tema-lugar.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r7-lado-a-lado-botao.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r7-lado-a-lado-como.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r7-miniaturas-direita.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r7-miniaturas-pares.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r7-padrao-kaique.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r7-tema-fabrica.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r7-temas-quais.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r8-barra-opcoes.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r8-montagem.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r8-trilha.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r9-escolhas-visiveis.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r9-filtro.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r9-historico.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r9-painel-abre.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r9-para-revisar.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/decisoes/r9-propriedades.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r10-escolhas-como.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r10-filtros-tela-cheia.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r10-nomes.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r10-para-revisar-troca.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r11-filtros-tela-cheia.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r11-para-revisar-fabrica.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r7-lado-a-lado-botao.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r7-lado-a-lado-como.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r7-miniaturas-direita.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r7-miniaturas-pares.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r7-padrao-kaique.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r7-tema-fabrica.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r7-temas-quais.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r8-barra-opcoes.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r8-montagem.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r8-trilha.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r9-escolhas-visiveis.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r9-filtro.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r9-historico.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r9-painel-abre.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r9-para-revisar.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/respostas/r9-propriedades.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/telas/g0.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/telas/g1.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/telas/g10.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/telas/g11.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/telas/g12.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/telas/g13.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/telas/g14.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/telas/g15.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/telas/g16.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/telas/g17.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/telas/g2.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/telas/g3.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/telas/g4.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/telas/g5.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/telas/g6.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/telas/g7.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/telas/g8.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/telas/g9.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/telas/gtela.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/textos/botoes.json` | não existe | não existe |
| `layout/banco-antes-2026-10-12/textos/rascunho.json` | não existe | não existe |
| `layout/imagens/0-mapa-das-partes.png` | não existe | não existe |
| `layout/imagens/1-area-de-trabalho-opcao-1.png` | não existe | não existe |
| `layout/imagens/1-area-de-trabalho-opcao-2-completo-tema-claro.png` | não existe | não existe |
| `layout/imagens/1-area-de-trabalho-opcao-2-completo.png` | não existe | não existe |
| `layout/imagens/1-area-de-trabalho-opcao-2.png` | não existe | não existe |
| `layout/imagens/10-rodada4-desenho-08-08-tela-inicial.png` | não existe | não existe |
| `layout/imagens/10-rodada4-tela-inicial-opcao-1-painel.png` | não existe | não existe |
| `layout/imagens/10-rodada4-tela-inicial-opcao-1-vazia.png` | não existe | não existe |
| `layout/imagens/10-rodada4-tela-inicial-opcao-1.png` | não existe | não existe |
| `layout/imagens/10-rodada4-tela-inicial-opcao-2-painel.png` | não existe | não existe |
| `layout/imagens/10-rodada4-tela-inicial-opcao-2-vazia.png` | não existe | não existe |
| `layout/imagens/10-rodada4-tela-inicial-opcao-2.png` | não existe | não existe |
| `layout/imagens/10-rodada4-tela-inicial-opcao-3-painel.png` | não existe | não existe |
| `layout/imagens/10-rodada4-tela-inicial-opcao-3-vazia.png` | não existe | não existe |
| `layout/imagens/10-rodada4-tela-inicial-opcao-3.png` | não existe | não existe |
| `layout/imagens/11-rodada5-tela-10-painel.png` | não existe | não existe |
| `layout/imagens/11-rodada5-tela-10-vazia.png` | não existe | não existe |
| `layout/imagens/11-rodada5-tela-10.png` | não existe | não existe |
| `layout/imagens/11-rodada5-tela-11-painel.png` | não existe | não existe |
| `layout/imagens/11-rodada5-tela-11-vazia.png` | não existe | não existe |
| `layout/imagens/11-rodada5-tela-11.png` | não existe | não existe |
| `layout/imagens/11-rodada5-tela-12-painel.png` | não existe | não existe |
| `layout/imagens/11-rodada5-tela-12-vazia.png` | não existe | não existe |
| `layout/imagens/11-rodada5-tela-12.png` | não existe | não existe |
| `layout/imagens/11-rodada5-tela-13-escuro.png` | não existe | não existe |
| `layout/imagens/11-rodada5-tela-13-painel.png` | não existe | não existe |
| `layout/imagens/11-rodada5-tela-13-vazia.png` | não existe | não existe |
| `layout/imagens/11-rodada5-tela-13.png` | não existe | não existe |
| `layout/imagens/11-rodada5-tela-9-painel.png` | não existe | não existe |
| `layout/imagens/11-rodada5-tela-9-vazia.png` | não existe | não existe |
| `layout/imagens/11-rodada5-tela-9.png` | não existe | não existe |
| `layout/imagens/12-rodada6-proposta-1-livro-aberto.png` | não existe | não existe |
| `layout/imagens/12-rodada6-proposta-1-livros.png` | não existe | não existe |
| `layout/imagens/12-rodada6-proposta-2-livro-aberto.png` | não existe | não existe |
| `layout/imagens/12-rodada6-proposta-2-livros.png` | não existe | não existe |
| `layout/imagens/12-rodada6-proposta-3-livro-aberto.png` | não existe | não existe |
| `layout/imagens/12-rodada6-proposta-3-livros.png` | não existe | não existe |
| `layout/imagens/12-rodada6-vazia.png` | não existe | não existe |
| `layout/imagens/13-rodada7-lado-a-lado-botao-a-no-alto-ligado.png` | não existe | não existe |
| `layout/imagens/13-rodada7-lado-a-lado-botao-a-no-alto.png` | não existe | não existe |
| `layout/imagens/13-rodada7-lado-a-lado-botao-b-sobre-as-paginas-ligado.png` | não existe | não existe |
| `layout/imagens/13-rodada7-lado-a-lado-botao-b-sobre-as-paginas.png` | não existe | não existe |
| `layout/imagens/13-rodada7-lado-a-lado-botao-c-embaixo-ligado.png` | não existe | não existe |
| `layout/imagens/13-rodada7-lado-a-lado-botao-c-embaixo.png` | não existe | não existe |
| `layout/imagens/13-rodada7-lado-a-lado-ligado-a-pares-rolando.png` | não existe | não existe |
| `layout/imagens/13-rodada7-lado-a-lado-ligado-b-par-grande.png` | não existe | não existe |
| `layout/imagens/13-rodada7-miniaturas-direita-a-junto-da-pagina.png` | não existe | não existe |
| `layout/imagens/13-rodada7-miniaturas-direita-b-na-borda.png` | não existe | não existe |
| `layout/imagens/13-rodada7-miniaturas-embaixo.png` | não existe | não existe |
| `layout/imagens/13-rodada7-miniaturas-esquerda.png` | não existe | não existe |
| `layout/imagens/13-rodada7-miniaturas-pares-a-botao-coluna.png` | não existe | não existe |
| `layout/imagens/13-rodada7-miniaturas-pares-a-botao.png` | não existe | não existe |
| `layout/imagens/13-rodada7-miniaturas-pares-b-posicao.png` | não existe | não existe |
| `layout/imagens/13-rodada7-padrao-a-area1-automatico-aberto.png` | não existe | não existe |
| `layout/imagens/13-rodada7-padrao-b-area2-completo.png` | não existe | não existe |
| `layout/imagens/13-rodada7-padrao-c-abas.png` | não existe | não existe |
| `layout/imagens/13-rodada7-padrao-d-icones-fechado.png` | não existe | não existe |
| `layout/imagens/13-rodada7-padrao-e-flutuante.png` | não existe | não existe |
| `layout/imagens/13-rodada7-padrao-f-pergunta.png` | não existe | não existe |
| `layout/imagens/13-rodada7-tema-cinza-livro-aberto.png` | não existe | não existe |
| `layout/imagens/13-rodada7-tema-cinza.png` | não existe | não existe |
| `layout/imagens/13-rodada7-tema-claro-livro-aberto.png` | não existe | não existe |
| `layout/imagens/13-rodada7-tema-claro.png` | não existe | não existe |
| `layout/imagens/13-rodada7-tema-escuro-livro-aberto.png` | não existe | não existe |
| `layout/imagens/13-rodada7-tema-escuro.png` | não existe | não existe |
| `layout/imagens/14-rodada8-barra-a-faixa-no-alto-varinha.png` | não existe | não existe |
| `layout/imagens/14-rodada8-barra-a-faixa-no-alto.png` | não existe | não existe |
| `layout/imagens/14-rodada8-barra-b-na-linha-dos-menus-varinha.png` | não existe | não existe |
| `layout/imagens/14-rodada8-barra-b-na-linha-dos-menus.png` | não existe | não existe |
| `layout/imagens/14-rodada8-barra-c-flutuante-varinha.png` | não existe | não existe |
| `layout/imagens/14-rodada8-barra-c-flutuante.png` | não existe | não existe |
| `layout/imagens/14-rodada8-montagem-a-cabecalho-arrastando.png` | não existe | não existe |
| `layout/imagens/14-rodada8-montagem-a-cabecalho-direita.png` | não existe | não existe |
| `layout/imagens/14-rodada8-montagem-a-cabecalho-fechada.png` | não existe | não existe |
| `layout/imagens/14-rodada8-montagem-a-cabecalho-menu.png` | não existe | não existe |
| `layout/imagens/14-rodada8-montagem-a-cabecalho.png` | não existe | não existe |
| `layout/imagens/14-rodada8-montagem-b-bloco-na-ponta-arrastando.png` | não existe | não existe |
| `layout/imagens/14-rodada8-montagem-b-bloco-na-ponta-direita.png` | não existe | não existe |
| `layout/imagens/14-rodada8-montagem-b-bloco-na-ponta-fechada.png` | não existe | não existe |
| `layout/imagens/14-rodada8-montagem-b-bloco-na-ponta-menu.png` | não existe | não existe |
| `layout/imagens/14-rodada8-montagem-b-bloco-na-ponta.png` | não existe | não existe |
| `layout/imagens/14-rodada8-montagem-c-botao-no-rodape-arrastando.png` | não existe | não existe |
| `layout/imagens/14-rodada8-montagem-c-botao-no-rodape-direita.png` | não existe | não existe |
| `layout/imagens/14-rodada8-montagem-c-botao-no-rodape-fechada.png` | não existe | não existe |
| `layout/imagens/14-rodada8-montagem-c-botao-no-rodape-menu.png` | não existe | não existe |
| `layout/imagens/14-rodada8-montagem-c-botao-no-rodape.png` | não existe | não existe |
| `layout/imagens/14-rodada8-montagem-livro-aberto-ligado.png` | não existe | não existe |
| `layout/imagens/14-rodada8-montagem-livro-aberto.png` | não existe | não existe |
| `layout/imagens/14-rodada8-trilha-a-icones-e-letra-dica.png` | não existe | não existe |
| `layout/imagens/14-rodada8-trilha-a-icones-e-letra.png` | não existe | não existe |
| `layout/imagens/14-rodada8-trilha-b-icones-e-nome-dica.png` | não existe | não existe |
| `layout/imagens/14-rodada8-trilha-b-icones-e-nome.png` | não existe | não existe |
| `layout/imagens/14-rodada8-trilha-c-agrupadas-grupo.png` | não existe | não existe |
| `layout/imagens/14-rodada8-trilha-c-agrupadas.png` | não existe | não existe |
| `layout/imagens/15-rodada9-abre-a-empurra.png` | não existe | não existe |
| `layout/imagens/15-rodada9-abre-b-por-cima.png` | não existe | não existe |
| `layout/imagens/15-rodada9-abre-c-dois-paineis.png` | não existe | não existe |
| `layout/imagens/15-rodada9-base-dica.png` | não existe | não existe |
| `layout/imagens/15-rodada9-base.png` | não existe | não existe |
| `layout/imagens/15-rodada9-escolhas-a-bolinhas-pontinhos.png` | não existe | não existe |
| `layout/imagens/15-rodada9-escolhas-a-bolinhas.png` | não existe | não existe |
| `layout/imagens/15-rodada9-escolhas-b-botoes-pontinhos.png` | não existe | não existe |
| `layout/imagens/15-rodada9-escolhas-b-botoes.png` | não existe | não existe |
| `layout/imagens/15-rodada9-escolhas-c-cartoes-pontinhos.png` | não existe | não existe |
| `layout/imagens/15-rodada9-escolhas-c-cartoes.png` | não existe | não existe |
| `layout/imagens/15-rodada9-filtro-a-uma-coluna-rolado.png` | não existe | não existe |
| `layout/imagens/15-rodada9-filtro-a-uma-coluna.png` | não existe | não existe |
| `layout/imagens/15-rodada9-filtro-b-partes-pontinhos.png` | não existe | não existe |
| `layout/imagens/15-rodada9-filtro-b-partes.png` | não existe | não existe |
| `layout/imagens/15-rodada9-filtro-c-versoes-na-pagina-rolado.png` | não existe | não existe |
| `layout/imagens/15-rodada9-filtro-c-versoes-na-pagina.png` | não existe | não existe |
| `layout/imagens/15-rodada9-historico-a-painel-desfeito.png` | não existe | não existe |
| `layout/imagens/15-rodada9-historico-a-painel.png` | não existe | não existe |
| `layout/imagens/15-rodada9-historico-b-botoes-embaixo-lista.png` | não existe | não existe |
| `layout/imagens/15-rodada9-historico-b-botoes-embaixo.png` | não existe | não existe |
| `layout/imagens/15-rodada9-historico-c-os-dois-fechado.png` | não existe | não existe |
| `layout/imagens/15-rodada9-historico-c-os-dois.png` | não existe | não existe |
| `layout/imagens/15-rodada9-hoje-historico-desfeita.png` | não existe | não existe |
| `layout/imagens/15-rodada9-hoje-historico.png` | não existe | não existe |
| `layout/imagens/15-rodada9-hoje-para-revisar.png` | não existe | não existe |
| `layout/imagens/15-rodada9-propriedades-a-tudo-a-vista-rolado.png` | não existe | não existe |
| `layout/imagens/15-rodada9-propriedades-a-tudo-a-vista.png` | não existe | não existe |
| `layout/imagens/15-rodada9-propriedades-b-partes-pedaco.png` | não existe | não existe |
| `layout/imagens/15-rodada9-propriedades-b-partes.png` | não existe | não existe |
| `layout/imagens/15-rodada9-propriedades-c-conforme-a-ferramenta-cortar.png` | não existe | não existe |
| `layout/imagens/15-rodada9-propriedades-c-conforme-a-ferramenta.png` | não existe | não existe |
| `layout/imagens/15-rodada9-revisar-a-por-pagina.png` | não existe | não existe |
| `layout/imagens/15-rodada9-revisar-b-por-motivo.png` | não existe | não existe |
| `layout/imagens/15-rodada9-revisar-c-com-motivos-em-cima-motivo.png` | não existe | não existe |
| `layout/imagens/15-rodada9-revisar-c-com-motivos-em-cima.png` | não existe | não existe |
| `layout/imagens/16-rodada10-cheia-a-grade.png` | não existe | não existe |
| `layout/imagens/16-rodada10-cheia-b-um-grande-magico.png` | não existe | não existe |
| `layout/imagens/16-rodada10-cheia-b-um-grande.png` | não existe | não existe |
| `layout/imagens/16-rodada10-cheia-botao-no-titulo.png` | não existe | não existe |
| `layout/imagens/16-rodada10-cheia-botao.png` | não existe | não existe |
| `layout/imagens/16-rodada10-cheia-c-antes-depois-magico.png` | não existe | não existe |
| `layout/imagens/16-rodada10-cheia-c-antes-depois.png` | não existe | não existe |
| `layout/imagens/16-rodada10-como-a-regua-pontinhos.png` | não existe | não existe |
| `layout/imagens/16-rodada10-como-a-regua.png` | não existe | não existe |
| `layout/imagens/16-rodada10-como-b-menu-com-amostra-menu.png` | não existe | não existe |
| `layout/imagens/16-rodada10-como-b-menu-com-amostra-pontinhos.png` | não existe | não existe |
| `layout/imagens/16-rodada10-como-b-menu-com-amostra.png` | não existe | não existe |
| `layout/imagens/16-rodada10-como-c-perguntas-pontinhos.png` | não existe | não existe |
| `layout/imagens/16-rodada10-como-c-perguntas.png` | não existe | não existe |
| `layout/imagens/16-rodada10-nomes-1-palavras-de-casa-ampliado.png` | não existe | não existe |
| `layout/imagens/16-rodada10-nomes-1-palavras-de-casa-letras-ampliado.png` | não existe | não existe |
| `layout/imagens/16-rodada10-nomes-1-palavras-de-casa-letras.png` | não existe | não existe |
| `layout/imagens/16-rodada10-nomes-1-palavras-de-casa.png` | não existe | não existe |
| `layout/imagens/16-rodada10-nomes-2-tipos-de-limpeza-ampliado.png` | não existe | não existe |
| `layout/imagens/16-rodada10-nomes-2-tipos-de-limpeza-letras-ampliado.png` | não existe | não existe |
| `layout/imagens/16-rodada10-nomes-2-tipos-de-limpeza-letras.png` | não existe | não existe |
| `layout/imagens/16-rodada10-nomes-2-tipos-de-limpeza.png` | não existe | não existe |
| `layout/imagens/16-rodada10-nomes-3-onde-apaga-ampliado.png` | não existe | não existe |
| `layout/imagens/16-rodada10-nomes-3-onde-apaga-letras-ampliado.png` | não existe | não existe |
| `layout/imagens/16-rodada10-nomes-3-onde-apaga-letras.png` | não existe | não existe |
| `layout/imagens/16-rodada10-nomes-3-onde-apaga.png` | não existe | não existe |
| `layout/imagens/16-rodada10-revisar-a-abas-motivo.png` | não existe | não existe |
| `layout/imagens/16-rodada10-revisar-a-abas.png` | não existe | não existe |
| `layout/imagens/16-rodada10-revisar-b-chave-motivo.png` | não existe | não existe |
| `layout/imagens/16-rodada10-revisar-b-chave.png` | não existe | não existe |
| `layout/imagens/16-rodada10-revisar-c-menu-aberto.png` | não existe | não existe |
| `layout/imagens/16-rodada10-revisar-c-menu-motivo.png` | não existe | não existe |
| `layout/imagens/16-rodada10-revisar-c-menu.png` | não existe | não existe |
| `layout/imagens/17-rodada11-base-letras-menu.png` | não existe | não existe |
| `layout/imagens/17-rodada11-base-limpar-menu.png` | não existe | não existe |
| `layout/imagens/17-rodada11-base.png` | não existe | não existe |
| `layout/imagens/17-rodada11-cheia-a-chave-comparando.png` | não existe | não existe |
| `layout/imagens/17-rodada11-cheia-a-chave-magico.png` | não existe | não existe |
| `layout/imagens/17-rodada11-cheia-a-chave-menu.png` | não existe | não existe |
| `layout/imagens/17-rodada11-cheia-a-chave.png` | não existe | não existe |
| `layout/imagens/17-rodada11-cheia-b-sempre-magico.png` | não existe | não existe |
| `layout/imagens/17-rodada11-cheia-b-sempre-original.png` | não existe | não existe |
| `layout/imagens/17-rodada11-cheia-b-sempre.png` | não existe | não existe |
| `layout/imagens/17-rodada11-cheia-botao-no-titulo.png` | não existe | não existe |
| `layout/imagens/17-rodada11-cheia-c-dois-lados-opcoes-esquerda.png` | não existe | não existe |
| `layout/imagens/17-rodada11-cheia-c-dois-lados-original.png` | não existe | não existe |
| `layout/imagens/17-rodada11-cheia-c-dois-lados.png` | não existe | não existe |
| `layout/imagens/17-rodada11-revisar-a-pagina.png` | não existe | não existe |
| `layout/imagens/17-rodada11-revisar-b-motivo.png` | não existe | não existe |
| `layout/imagens/17-rodada11-revisar-c-lembra.png` | não existe | não existe |
| `layout/imagens/18-rodada12-ainda-nao-entendi.png` | não existe | não existe |
| `layout/imagens/18-rodada12-aplicar-a-rotulos.png` | não existe | não existe |
| `layout/imagens/18-rodada12-aplicar-b-itens.png` | não existe | não existe |
| `layout/imagens/18-rodada12-confirmar-b-barra-de-baixo.png` | não existe | não existe |
| `layout/imagens/18-rodada12-confirmar-c-no-alto.png` | não existe | não existe |
| `layout/imagens/18-rodada12-cortar-a-apertar.png` | não existe | não existe |
| `layout/imagens/18-rodada12-cortar-b-duas-linhas.png` | não existe | não existe |
| `layout/imagens/18-rodada12-cortar-c-por-baixo.png` | não existe | não existe |
| `layout/imagens/18-rodada12-cortar-d-letra-menor.png` | não existe | não existe |
| `layout/imagens/18-rodada12-frase-a-reticencias.png` | não existe | não existe |
| `layout/imagens/18-rodada12-frase-b-curtas.png` | não existe | não existe |
| `layout/imagens/18-rodada12-frase-c-so-o-nome.png` | não existe | não existe |
| `layout/imagens/18-rodada12-frase-hoje.png` | não existe | não existe |
| `layout/imagens/18-rodada12-girar-b-propriedades.png` | não existe | não existe |
| `layout/imagens/18-rodada12-girar-c-embaixo.png` | não existe | não existe |
| `layout/imagens/18-rodada12-girar-d-na-pagina.png` | não existe | não existe |
| `layout/imagens/18-rodada12-marcar-a-os-dois.png` | não existe | não existe |
| `layout/imagens/18-rodada12-marcar-b-so-moldura.png` | não existe | não existe |
| `layout/imagens/18-rodada12-nomes-b-como-veio.png` | não existe | não existe |
| `layout/imagens/18-rodada12-nomes-c-desfazer.png` | não existe | não existe |
| `layout/imagens/18-rodada12-propriedades-a-so-os-botoes.png` | não existe | não existe |
| `layout/imagens/18-rodada12-propriedades-b-livro-todo.png` | não existe | não existe |
| `layout/imagens/18-rodada12-real-configuracoes.png` | não existe | não existe |
| `layout/imagens/18-rodada12-real-cortar-1280x657-antes.png` | não existe | não existe |
| `layout/imagens/18-rodada12-real-cortar-1280x657-fila.png` | não existe | não existe |
| `layout/imagens/18-rodada12-real-cortar-1280x657.png` | não existe | não existe |
| `layout/imagens/18-rodada12-real-cortar-maximizada.png` | não existe | não existe |
| `layout/imagens/18-rodada12-real-cortar-nomes.png` | não existe | não existe |
| `layout/imagens/18-rodada12-real-endireitar-1280x657.png` | não existe | não existe |
| `layout/imagens/18-rodada12-real-endireitar-linhas.png` | não existe | não existe |
| `layout/imagens/18-rodada12-real-endireitar-nomes.png` | não existe | não existe |
| `layout/imagens/18-rodada12-real-ficou-pronto.png` | não existe | não existe |
| `layout/imagens/18-rodada12-real-frase-cortada.png` | não existe | não existe |
| `layout/imagens/18-rodada12-real-frase-inteira.png` | não existe | não existe |
| `layout/imagens/18-rodada12-real-girar-1280.png` | não existe | não existe |
| `layout/imagens/18-rodada12-real-girar-maximizada.png` | não existe | não existe |
| `layout/imagens/18-rodada12-real-marcar-como.png` | não existe | não existe |
| `layout/imagens/18-rodada12-real-menu-ver-tema.png` | não existe | não existe |
| `layout/imagens/18-rodada12-real-o-que-fazer.png` | não existe | não existe |
| `layout/imagens/18-rodada12-telas-b-automatico.png` | não existe | não existe |
| `layout/imagens/18-rodada12-telas-b-ficou-pronto.png` | não existe | não existe |
| `layout/imagens/18-rodada12-tema-b-configuracoes.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-aplicar-a-rotulos.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-aplicar-b-itens.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-aplicar-c-como-esta.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-automatico-janela.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-automatico-painel.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-barra-de-baixo-os-dois-painel.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-confirmar-a-ao-lado-das-miniaturas.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-confirmar-a-miniaturas-fechadas.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-confirmar-b-barra-de-baixo.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-confirmar-b-miniaturas-de-lado.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-confirmar-c-no-alto-varinha.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-confirmar-c-no-alto.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-cortar-b-duas-linhas-painel.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-cortar-b-duas-linhas.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-cortar-decidido-fechado.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-cortar-decidido.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-frase-a-reticencias-mouse.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-frase-a-reticencias.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-frase-b-curtas.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-frase-c-so-o-nome-dica.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-frase-c-so-o-nome.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-frase-hoje-cortada.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-frase-inteira-1280.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-girar-a-linha-dos-menus-varinha.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-girar-a-linha-dos-menus.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-girar-b-propriedades-cortar.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-girar-b-propriedades.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-girar-c-barra-de-baixo-painel.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-girar-c-barra-de-baixo.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-girar-d-canto-da-pagina.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-marcar-a-cinco.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-marcar-b-quatro.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-marcar-c-como-esta.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-nomes-b-cortar.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-nomes-b-endireitar.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-nomes-c-cortar.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-nomes-c-endireitar.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-nomes-d-cortar.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-nomes-d-endireitar.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-pronto-a-tela-inteira.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-pronto-b-janela.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-propriedades-a-automatico-janela-cortar.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-propriedades-a-automatico-janela.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-propriedades-a-automatico-painel.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-propriedades-b-cortar.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-propriedades-b-dividir.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-propriedades-b-endireitar.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-propriedades-dividir.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-propriedades-endireitar.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-tela-decidida-fechada.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-tela-decidida.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-tema-a-menu-ver.png` | não existe | não existe |
| `layout/imagens/19-rodada12b-tema-b-configuracoes.png` | não existe | não existe |
| `layout/imagens/2-tela-inicial-opcao-1.png` | não existe | não existe |
| `layout/imagens/2-tela-inicial-opcao-2.png` | não existe | não existe |
| `layout/imagens/2-tela-inicial-opcao-3.png` | não existe | não existe |
| `layout/imagens/20-rodada12c-aplicar-a-ampliado.png` | não existe | não existe |
| `layout/imagens/20-rodada12c-aplicar-b-ampliado.png` | não existe | não existe |
| `layout/imagens/20-rodada12c-aplicar-c-ampliado.png` | não existe | não existe |
| `layout/imagens/20-rodada12c-nomes-a-ampliado.png` | não existe | não existe |
| `layout/imagens/20-rodada12c-nomes-b-ampliado.png` | não existe | não existe |
| `layout/imagens/20-rodada12c-nomes-c-ampliado.png` | não existe | não existe |
| `layout/imagens/20-rodada12c-nomes-d-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-abre-a-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-abre-a-sozinho.png` | não existe | não existe |
| `layout/imagens/21-rodada13-abre-b-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-abre-b-icone-aceso.png` | não existe | não existe |
| `layout/imagens/21-rodada13-abre-c-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-abre-c-nao-muda.png` | não existe | não existe |
| `layout/imagens/21-rodada13-config-a-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-config-a-coluna.png` | não existe | não existe |
| `layout/imagens/21-rodada13-config-b-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-config-b-lista-ao-lado-livros.png` | não existe | não existe |
| `layout/imagens/21-rodada13-config-b-lista-ao-lado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-config-c-abas-atalhos.png` | não existe | não existe |
| `layout/imagens/21-rodada13-config-c-abas.png` | não existe | não existe |
| `layout/imagens/21-rodada13-config-c-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-confirmar-a-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-confirmar-a-de-lado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-confirmar-a-fechadas.png` | não existe | não existe |
| `layout/imagens/21-rodada13-confirmar-b-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-confirmar-b-de-lado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-confirmar-b-fechadas.png` | não existe | não existe |
| `layout/imagens/21-rodada13-confirmar-c-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-confirmar-c-de-lado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-confirmar-c-fechadas.png` | não existe | não existe |
| `layout/imagens/21-rodada13-conta-a-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-conta-a-programa.png` | não existe | não existe |
| `layout/imagens/21-rodada13-conta-b-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-conta-b-antiga.png` | não existe | não existe |
| `layout/imagens/21-rodada13-conta-c-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-conta-c-editor.png` | não existe | não existe |
| `layout/imagens/21-rodada13-convite-a-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-convite-a-nada.png` | não existe | não existe |
| `layout/imagens/21-rodada13-convite-b-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-convite-b-faixa.png` | não existe | não existe |
| `layout/imagens/21-rodada13-convite-c-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-convite-c-bolinha.png` | não existe | não existe |
| `layout/imagens/21-rodada13-giraplica-a-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-giraplica-a-nos-dois.png` | não existe | não existe |
| `layout/imagens/21-rodada13-giraplica-b-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-giraplica-b-so-no-painel.png` | não existe | não existe |
| `layout/imagens/21-rodada13-palavras-a-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-palavras-a-endireitar.png` | não existe | não existe |
| `layout/imagens/21-rodada13-palavras-a-filtro.png` | não existe | não existe |
| `layout/imagens/21-rodada13-palavras-a-girar.png` | não existe | não existe |
| `layout/imagens/21-rodada13-palavras-b-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-palavras-b-endireitar.png` | não existe | não existe |
| `layout/imagens/21-rodada13-palavras-b-filtro.png` | não existe | não existe |
| `layout/imagens/21-rodada13-palavras-b-girar.png` | não existe | não existe |
| `layout/imagens/21-rodada13-palavras-c-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-palavras-c-endireitar.png` | não existe | não existe |
| `layout/imagens/21-rodada13-palavras-c-filtro.png` | não existe | não existe |
| `layout/imagens/21-rodada13-palavras-c-girar.png` | não existe | não existe |
| `layout/imagens/21-rodada13-tela-decidida-cortar.png` | não existe | não existe |
| `layout/imagens/21-rodada13-tela-decidida-dividir.png` | não existe | não existe |
| `layout/imagens/21-rodada13-tela-decidida-endireitar.png` | não existe | não existe |
| `layout/imagens/21-rodada13-tela-decidida-fechada.png` | não existe | não existe |
| `layout/imagens/21-rodada13-tela-decidida.png` | não existe | não existe |
| `layout/imagens/21-rodada13-todas-a-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-todas-a-cabecalho.png` | não existe | não existe |
| `layout/imagens/21-rodada13-todas-b-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-todas-b-barra-de-baixo.png` | não existe | não existe |
| `layout/imagens/21-rodada13-todas-c-ampliado.png` | não existe | não existe |
| `layout/imagens/21-rodada13-todas-c-no-alto.png` | não existe | não existe |
| `layout/imagens/22-rodada14-aviso-a-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-aviso-a.png` | não existe | não existe |
| `layout/imagens/22-rodada14-aviso-b-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-aviso-b.png` | não existe | não existe |
| `layout/imagens/22-rodada14-aviso-c-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-aviso-c.png` | não existe | não existe |
| `layout/imagens/22-rodada14-aviso-hoje-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-aviso-hoje.png` | não existe | não existe |
| `layout/imagens/22-rodada14-dividir-a-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-dividir-a.png` | não existe | não existe |
| `layout/imagens/22-rodada14-dividir-b-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-dividir-b.png` | não existe | não existe |
| `layout/imagens/22-rodada14-dividir-endireitar-ja-diz-editor-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-dividir-hoje-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-dividir-hoje.png` | não existe | não existe |
| `layout/imagens/22-rodada14-hoje-tela-de-trabalho.png` | não existe | não existe |
| `layout/imagens/22-rodada14-lado-a-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-lado-a.png` | não existe | não existe |
| `layout/imagens/22-rodada14-lado-b-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-lado-b.png` | não existe | não existe |
| `layout/imagens/22-rodada14-mao-a.png` | não existe | não existe |
| `layout/imagens/22-rodada14-mao-antes-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-mao-antes.png` | não existe | não existe |
| `layout/imagens/22-rodada14-mao-b-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-mao-b.png` | não existe | não existe |
| `layout/imagens/22-rodada14-mao-c-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-mao-c.png` | não existe | não existe |
| `layout/imagens/22-rodada14-mao-hoje-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-novas-a-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-novas-a.png` | não existe | não existe |
| `layout/imagens/22-rodada14-novas-b-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-novas-b.png` | não existe | não existe |
| `layout/imagens/22-rodada14-paineis-a-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-paineis-a.png` | não existe | não existe |
| `layout/imagens/22-rodada14-paineis-b-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-paineis-b-ver-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-paineis-b.png` | não existe | não existe |
| `layout/imagens/22-rodada14-paineis-c-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-paineis-c.png` | não existe | não existe |
| `layout/imagens/22-rodada14-paineis-hoje-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-paineis-hoje.png` | não existe | não existe |
| `layout/imagens/22-rodada14-pedaco-a-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-pedaco-a.png` | não existe | não existe |
| `layout/imagens/22-rodada14-pedaco-b-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-pedaco-b.png` | não existe | não existe |
| `layout/imagens/22-rodada14-pedaco-c-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-pedaco-c.png` | não existe | não existe |
| `layout/imagens/22-rodada14-pedaco-hoje-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-pedaco-hoje.png` | não existe | não existe |
| `layout/imagens/22-rodada14-todas-a-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-todas-a.png` | não existe | não existe |
| `layout/imagens/22-rodada14-todas-b-ampliado.png` | não existe | não existe |
| `layout/imagens/22-rodada14-todas-b.png` | não existe | não existe |
| `layout/imagens/23-rodada14b-mao-a-ampliado.png` | não existe | não existe |
| `layout/imagens/23-rodada14b-mao-a.png` | não existe | não existe |
| `layout/imagens/23-rodada14b-mao-antes-ampliado.png` | não existe | não existe |
| `layout/imagens/23-rodada14b-mao-antes.png` | não existe | não existe |
| `layout/imagens/23-rodada14b-mao-b-ampliado.png` | não existe | não existe |
| `layout/imagens/23-rodada14b-mao-b.png` | não existe | não existe |
| `layout/imagens/23-rodada14b-mao-c-ampliado.png` | não existe | não existe |
| `layout/imagens/23-rodada14b-mao-c.png` | não existe | não existe |
| `layout/imagens/23-rodada14b-mao-hoje-ampliado.png` | não existe | não existe |
| `layout/imagens/23-rodada14b-mao-hoje.png` | não existe | não existe |
| `layout/imagens/23-rodada14b-pedaco-a-ampliado.png` | não existe | não existe |
| `layout/imagens/23-rodada14b-pedaco-a.png` | não existe | não existe |
| `layout/imagens/23-rodada14b-pedaco-b-ampliado.png` | não existe | não existe |
| `layout/imagens/23-rodada14b-pedaco-b.png` | não existe | não existe |
| `layout/imagens/23-rodada14b-pedaco-c-ampliado.png` | não existe | não existe |
| `layout/imagens/23-rodada14b-pedaco-c.png` | não existe | não existe |
| `layout/imagens/23-rodada14b-pedaco-hoje-ampliado.png` | não existe | não existe |
| `layout/imagens/23-rodada14b-pedaco-hoje.png` | não existe | não existe |
| `layout/imagens/3-miniaturas-opcao-1.png` | não existe | não existe |
| `layout/imagens/3-miniaturas-opcao-2.png` | não existe | não existe |
| `layout/imagens/3-miniaturas-opcao-3.png` | não existe | não existe |
| `layout/imagens/4-todas-as-paginas-opcao-1.png` | não existe | não existe |
| `layout/imagens/4-todas-as-paginas-opcao-2.png` | não existe | não existe |
| `layout/imagens/4-todas-as-paginas-opcao-3.png` | não existe | não existe |
| `layout/imagens/5-conferir-opcao-1.png` | não existe | não existe |
| `layout/imagens/5-conferir-opcao-2.png` | não existe | não existe |
| `layout/imagens/5-conferir-opcao-3.png` | não existe | não existe |
| `layout/imagens/6-automatico-completo-opcao-1.png` | não existe | não existe |
| `layout/imagens/6-automatico-completo-opcao-2.png` | não existe | não existe |
| `layout/imagens/7-paineis-da-direita-opcao-1.png` | não existe | não existe |
| `layout/imagens/7-paineis-da-direita-opcao-2.png` | não existe | não existe |
| `layout/imagens/7-paineis-da-direita-opcao-3.png` | não existe | não existe |
| `layout/imagens/8-novo-automatico.png` | não existe | não existe |
| `layout/imagens/8-novo-conferir.png` | não existe | não existe |
| `layout/imagens/8-novo-miniaturas.png` | não existe | não existe |
| `layout/imagens/8-novo-tela-inicial.png` | não existe | não existe |
| `layout/imagens/8-novo-todas-as-paginas.png` | não existe | não existe |
| `layout/imagens/9-padrao-A-simples.png` | não existe | não existe |
| `layout/imagens/9-padrao-B-completo.png` | não existe | não existe |
| `layout/imagens/9-padrao-C-pergunta.png` | não existe | não existe |
| `layout/imagens/tela-7-antiga-marque-o-que-voce-quer-fazer.png` | não existe | não existe |
| `layout/imagens/teste-1280x720/1-area-de-trabalho-opcao-1.png` | não existe | não existe |
| `layout/imagens/teste-1280x720/1-area-de-trabalho-opcao-2-completo.png` | não existe | não existe |
| `layout/imagens/teste-1280x720/2-tela-inicial-opcao-1.png` | não existe | não existe |
| `layout/imagens/teste-1280x720/3-miniaturas-opcao-2.png` | não existe | não existe |
| `layout/imagens/teste-1280x720/4-todas-as-paginas-opcao-3.png` | não existe | não existe |
| `layout/prototipo/0-mapa-das-partes.html` | não existe | não existe |
| `layout/prototipo/1-area-de-trabalho-opcao-1.html` | não existe | não existe |
| `layout/prototipo/1-area-de-trabalho-opcao-2.html` | não existe | não existe |
| `layout/prototipo/10-rodada4-tela-inicial-opcao-1.html` | não existe | não existe |
| `layout/prototipo/10-rodada4-tela-inicial-opcao-2.html` | não existe | não existe |
| `layout/prototipo/10-rodada4-tela-inicial-opcao-3.html` | não existe | não existe |
| `layout/prototipo/11-rodada5-tela-inicial-10-combinacao-b.html` | não existe | não existe |
| `layout/prototipo/11-rodada5-tela-inicial-11-combinacao-c.html` | não existe | não existe |
| `layout/prototipo/11-rodada5-tela-inicial-12-tela5-modificada.html` | não existe | não existe |
| `layout/prototipo/11-rodada5-tela-inicial-13-desenho-08-08-modificado.html` | não existe | não existe |
| `layout/prototipo/11-rodada5-tela-inicial-9-combinacao-a.html` | não existe | não existe |
| `layout/prototipo/12-rodada6-proposta-1.html` | não existe | não existe |
| `layout/prototipo/12-rodada6-proposta-2.html` | não existe | não existe |
| `layout/prototipo/12-rodada6-proposta-3.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-lado-a-lado-botao-a-no-alto.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-lado-a-lado-botao-b-sobre-as-paginas.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-lado-a-lado-botao-c-embaixo.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-lado-a-lado-ligado-a-pares-rolando.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-lado-a-lado-ligado-b-par-grande.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-miniaturas-direita-a-junto-da-pagina.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-miniaturas-direita-b-na-borda.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-miniaturas-embaixo.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-miniaturas-esquerda.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-miniaturas-pares-a-botao.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-miniaturas-pares-b-posicao.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-padrao-a-area1-automatico-aberto.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-padrao-b-area2-completo.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-padrao-c-abas.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-padrao-d-icones-fechado.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-padrao-e-flutuante.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-padrao-f-pergunta.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-tema-cinza-livro-aberto.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-tema-cinza.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-tema-claro-livro-aberto.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-tema-claro.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-tema-escuro-livro-aberto.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-tema-escuro.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-temas-a-os-tres.html` | não existe | não existe |
| `layout/prototipo/13-rodada7-temas-b-escuro-e-claro.html` | não existe | não existe |
| `layout/prototipo/14-rodada8-barra-a-faixa-no-alto.html` | não existe | não existe |
| `layout/prototipo/14-rodada8-barra-b-na-linha-dos-menus.html` | não existe | não existe |
| `layout/prototipo/14-rodada8-barra-c-flutuante.html` | não existe | não existe |
| `layout/prototipo/14-rodada8-montagem-a-cabecalho.html` | não existe | não existe |
| `layout/prototipo/14-rodada8-montagem-b-bloco-na-ponta.html` | não existe | não existe |
| `layout/prototipo/14-rodada8-montagem-c-botao-no-rodape.html` | não existe | não existe |
| `layout/prototipo/14-rodada8-montagem-livro-aberto.html` | não existe | não existe |
| `layout/prototipo/14-rodada8-trilha-a-icones-e-letra.html` | não existe | não existe |
| `layout/prototipo/14-rodada8-trilha-b-icones-e-nome.html` | não existe | não existe |
| `layout/prototipo/14-rodada8-trilha-c-agrupadas.html` | não existe | não existe |
| `layout/prototipo/15-rodada9-abre-a-empurra.html` | não existe | não existe |
| `layout/prototipo/15-rodada9-abre-b-por-cima.html` | não existe | não existe |
| `layout/prototipo/15-rodada9-abre-c-dois-paineis.html` | não existe | não existe |
| `layout/prototipo/15-rodada9-base.html` | não existe | não existe |
| `layout/prototipo/15-rodada9-escolhas-a-bolinhas.html` | não existe | não existe |
| `layout/prototipo/15-rodada9-escolhas-b-botoes.html` | não existe | não existe |
| `layout/prototipo/15-rodada9-escolhas-c-cartoes.html` | não existe | não existe |
| `layout/prototipo/15-rodada9-filtro-a-uma-coluna.html` | não existe | não existe |
| `layout/prototipo/15-rodada9-filtro-b-partes.html` | não existe | não existe |
| `layout/prototipo/15-rodada9-filtro-c-versoes-na-pagina.html` | não existe | não existe |
| `layout/prototipo/15-rodada9-historico-a-painel.html` | não existe | não existe |
| `layout/prototipo/15-rodada9-historico-b-botoes-embaixo.html` | não existe | não existe |
| `layout/prototipo/15-rodada9-historico-c-os-dois.html` | não existe | não existe |
| `layout/prototipo/15-rodada9-propriedades-a-tudo-a-vista.html` | não existe | não existe |
| `layout/prototipo/15-rodada9-propriedades-b-partes.html` | não existe | não existe |
| `layout/prototipo/15-rodada9-propriedades-c-conforme-a-ferramenta.html` | não existe | não existe |
| `layout/prototipo/15-rodada9-revisar-a-por-pagina.html` | não existe | não existe |
| `layout/prototipo/15-rodada9-revisar-b-por-motivo.html` | não existe | não existe |
| `layout/prototipo/15-rodada9-revisar-c-com-motivos-em-cima.html` | não existe | não existe |
| `layout/prototipo/16-rodada10-base.html` | não existe | não existe |
| `layout/prototipo/16-rodada10-cheia-a-grade.html` | não existe | não existe |
| `layout/prototipo/16-rodada10-cheia-b-um-grande.html` | não existe | não existe |
| `layout/prototipo/16-rodada10-cheia-c-antes-depois.html` | não existe | não existe |
| `layout/prototipo/16-rodada10-como-a-regua.html` | não existe | não existe |
| `layout/prototipo/16-rodada10-como-b-menu-com-amostra.html` | não existe | não existe |
| `layout/prototipo/16-rodada10-como-c-perguntas.html` | não existe | não existe |
| `layout/prototipo/16-rodada10-nomes-1-palavras-de-casa.html` | não existe | não existe |
| `layout/prototipo/16-rodada10-nomes-2-tipos-de-limpeza.html` | não existe | não existe |
| `layout/prototipo/16-rodada10-nomes-3-onde-apaga.html` | não existe | não existe |
| `layout/prototipo/16-rodada10-revisar-a-abas.html` | não existe | não existe |
| `layout/prototipo/16-rodada10-revisar-b-chave.html` | não existe | não existe |
| `layout/prototipo/16-rodada10-revisar-c-menu.html` | não existe | não existe |
| `layout/prototipo/17-rodada11-base.html` | não existe | não existe |
| `layout/prototipo/17-rodada11-cheia-a-chave.html` | não existe | não existe |
| `layout/prototipo/17-rodada11-cheia-b-sempre.html` | não existe | não existe |
| `layout/prototipo/17-rodada11-cheia-c-dois-lados.html` | não existe | não existe |
| `layout/prototipo/17-rodada11-revisar-a-pagina.html` | não existe | não existe |
| `layout/prototipo/17-rodada11-revisar-b-motivo.html` | não existe | não existe |
| `layout/prototipo/17-rodada11-revisar-c-lembra.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-aplicar-a-rotulos.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-aplicar-b-itens.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-aplicar-c-como-esta.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-barra-de-baixo-os-dois.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-base.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-confirmar-a-ao-lado-das-miniaturas.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-confirmar-b-barra-de-baixo.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-confirmar-c-no-alto.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-cortar-a-painel-propriedades.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-cortar-b-duas-linhas.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-frase-a-reticencias.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-frase-b-curtas.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-frase-c-so-o-nome.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-frase-hoje-cortada.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-girar-a-linha-dos-menus.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-girar-b-propriedades.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-girar-c-barra-de-baixo.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-girar-d-canto-da-pagina.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-marcar-a-cinco.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-marcar-b-quatro.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-marcar-c-como-esta.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-nomes-a-como-estao.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-nomes-b-como-veio.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-nomes-c-desfazer.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-nomes-d-achado-sozinho.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-pronto-a-tela-inteira.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-pronto-b-janela.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-propriedades-a-pagina-e-automatico.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-propriedades-b-duas-partes.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-tema-a-menu-ver.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-tema-b-configuracoes.html` | não existe | não existe |
| `layout/prototipo/19-rodada12b-tema-c-os-dois.html` | não existe | não existe |
| `layout/prototipo/2-tela-inicial-opcao-1.html` | não existe | não existe |
| `layout/prototipo/2-tela-inicial-opcao-2.html` | não existe | não existe |
| `layout/prototipo/2-tela-inicial-opcao-3.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-abre-a-sozinho.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-abre-b-icone-aceso.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-abre-c-nao-muda.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-base.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-config-a-coluna.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-config-b-lista-ao-lado.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-config-c-abas.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-confirmar-a-barra-de-baixo.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-confirmar-b-acompanha.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-confirmar-c-faixa-propria.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-conta-a-programa.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-conta-b-antiga.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-conta-c-editor.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-convite-a-nada.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-convite-b-faixa.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-convite-c-bolinha.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-giraplica-a-nos-dois.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-giraplica-b-so-no-painel.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-palavras-a-dois-nomes.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-palavras-b-daqui-em-diante.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-palavras-c-desta-em-diante.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-todas-a-cabecalho.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-todas-b-barra-de-baixo.html` | não existe | não existe |
| `layout/prototipo/21-rodada13-todas-c-no-alto.html` | não existe | não existe |
| `layout/prototipo/3-miniaturas-opcao-1.html` | não existe | não existe |
| `layout/prototipo/3-miniaturas-opcao-2.html` | não existe | não existe |
| `layout/prototipo/3-miniaturas-opcao-3.html` | não existe | não existe |
| `layout/prototipo/4-todas-as-paginas-opcao-1.html` | não existe | não existe |
| `layout/prototipo/4-todas-as-paginas-opcao-2.html` | não existe | não existe |
| `layout/prototipo/4-todas-as-paginas-opcao-3.html` | não existe | não existe |
| `layout/prototipo/5-conferir-opcao-1.html` | não existe | não existe |
| `layout/prototipo/5-conferir-opcao-2.html` | não existe | não existe |
| `layout/prototipo/5-conferir-opcao-3.html` | não existe | não existe |
| `layout/prototipo/6-automatico-completo-opcao-1.html` | não existe | não existe |
| `layout/prototipo/6-automatico-completo-opcao-2.html` | não existe | não existe |
| `layout/prototipo/7-paineis-da-direita-opcao-1.html` | não existe | não existe |
| `layout/prototipo/7-paineis-da-direita-opcao-2.html` | não existe | não existe |
| `layout/prototipo/7-paineis-da-direita-opcao-3.html` | não existe | não existe |
| `layout/prototipo/8-novo-automatico.html` | não existe | não existe |
| `layout/prototipo/8-novo-conferir.html` | não existe | não existe |
| `layout/prototipo/8-novo-miniaturas.html` | não existe | não existe |
| `layout/prototipo/8-novo-tela-inicial.html` | não existe | não existe |
| `layout/prototipo/8-novo-todas-as-paginas.html` | não existe | não existe |
| `layout/prototipo/9-padrao-A-simples.html` | não existe | não existe |
| `layout/prototipo/9-padrao-B-completo.html` | não existe | não existe |
| `layout/prototipo/9-padrao-C-pergunta.html` | não existe | não existe |
| `layout/prototipo/pagina.jpg` | não existe | não existe |
| `layout/prototipo/support.js` | não existe | não existe |
| `layout/respostas-rodada12-2026-10-12/r12-aplicar-em.json` | não existe | não existe |
| `layout/respostas-rodada12-2026-10-12/r12-confirmar-processar.json` | não existe | não existe |
| `layout/respostas-rodada12-2026-10-12/r12-cortar-fila.json` | não existe | não existe |
| `layout/respostas-rodada12-2026-10-12/r12-frase-cortada.json` | não existe | não existe |
| `layout/respostas-rodada12-2026-10-12/r12-girar-lugar.json` | não existe | não existe |
| `layout/respostas-rodada12-2026-10-12/r12-marcar-como.json` | não existe | não existe |
| `layout/respostas-rodada12-2026-10-12/r12-nomes-endireitar.json` | não existe | não existe |
| `layout/respostas-rodada12-2026-10-12/r12-propriedades-ferramentas.json` | não existe | não existe |
| `layout/respostas-rodada12-2026-10-12/r12-telas-fora.json` | não existe | não existe |
| `layout/respostas-rodada12-2026-10-12/r12-tema-lugar.json` | não existe | não existe |
| `layout/rodada10-escolhas.json` | não existe | não existe |
| `layout/rodada11-escolhas.json` | não existe | não existe |
| `layout/rodada12b-escolhas.json` | não existe | não existe |
| `layout/rodada13-escolhas.json` | não existe | não existe |
| `layout/rodada14-escolhas.json` | não existe | não existe |
| `layout/rodada14b-escolhas.json` | não existe | não existe |
| `layout/rodada7-escolhas.json` | não existe | não existe |
| `layout/rodada8-escolhas.json` | não existe | não existe |
| `layout/rodada9-escolhas.json` | não existe | não existe |
| `referencias-layout/Claude outputs/ABRA-AQUI (05-10 com paineis da direita).html` | não existe | não existe |
| `referencias-layout/Claude outputs/ABRA-AQUI (05-10 rodada 2).html` | não existe | não existe |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip` | não existe | não existe |
| `referencias-layout/updf-tela-de-leitura.jpg` | igual | igual |
| `referencias-layout/updf-todas-as-paginas.jpg` | igual | igual |

## Resultado da conferência (scripts/conferir.py)

- 1. PASSA: fase-1: 1212 linhas na tabela x 1212 no git; triagem: 10 x 10 (mesmos nomes)
- 2. PASSA: arquivos do diff sem classificação: 0
- 3. PASSA: soma das classificações [('dúvida para o Samuel', 1), ('juntar à mão', 3), ('não trazer', 8), ('trazer igual', 1200)] = 1212 (total do diff 1212)
- 4. PASSA: scripts de documentos: 47 no git, 47 na tabela 2 (mesmos nomes); rodar_suite_por_arquivo.py à parte
- 5. PASSA: arquivos do programa no diff do fase-1 além do rodar_suite: 0
- 6. PASSA: arquivos mudados na obra desde 48f1e09c fora da pasta Dentro: 0 []
