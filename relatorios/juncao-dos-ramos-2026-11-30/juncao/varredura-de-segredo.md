# Varredura de segredo — cópia do plano do Samuel (`plano-24-09-2026`), antes de trazer

Programa: `scripts/varrer_segredo.py` (só leitura da pasta do Samuel). Nunca se copia o valor: só os 4 primeiros caracteres do trecho e "…".

## Veredito (escrito pelo agente depois de ler cada achado de palavra inteira)

**Nenhum segredo de verdade.** A pasta pode ser trazida (passo 6 da ordem).

- **"Forma de segredo": 0.** Nenhum trecho com formato de chave (ghp_/gho_/github_pat_, sk- comprido, xox?-, AKIA+16,
  "Bearer" + valor, bloco PRIVATE KEY, palavra-chave seguida de = ou : e de valor comprido), nem no texto, nem nos
  230 trechos de texto escondidos em base64 dentro dos .html (decodificados e varridos), nem dentro do .zip.
- **Arquivos .env .pem .pfx .p12 .key: 0** (nem no disco, nem dentro do .zip).
- **Palavra inteira "senha" (74: 60 no `DECISOES.md`, 10 no `PLANO-DEFINITIVO.md`, 4 no `ESTADO-ATUAL.md`): falso
  alarme.** Todas são texto sobre a janela da senha dos testes à distância (ex.: "uma janela pequena pede 'a senha dos
  testes à distância'", "eu nunca criei nenhuma senha", "Senha" e "Repita a senha"); nenhuma vem seguida de um valor.
- **"password" e "secret" (2 e 4 por arquivo, no `layout/prototipo/support.js` e no mesmo código embutido em base64
  nos .html dos protótipos e no .zip): falso alarme.** É a biblioteca React 18.3.1 dos protótipos:
  `__SECRET_INTERNALS_DO_NOT_USE_OR_YOU_WILL_BE_FIRED` (nome interno da biblioteca) e `"password"` como tipo de caixa de
  texto do navegador. Nenhum valor.
- **"dentro de outra palavra" (as demais): falso alarme por construção** — quase todas são "senha" dentro de
  "desenha"/"desenhar"; e "xox" dentro de outras sequências de letras. A palavra-chave nem está sozinha.
- **Nomes com palavra suspeita (8): falso alarme.** São prints e protótipos da "chave" de ligar/desligar das rodadas 10
  e 11 do layout (ex.: `16-rodada10-revisar-b-chave.png`); "chave" ali é o botão de liga/desliga, não chave de acesso.

Ressalva: nas imagens (477, mais as do .zip) só o nome foi olhado, como a ordem manda; um segredo fotografado não seria
achado. Os 439 blocos `data:image` embutidos são imagens e não foram decodificados.

## Contagens do programa

- arquivos: 785
- texto: 307
- imagem: 477
- zip: 1
- outros: 0
- base64: 439
- texto em base64: 230
- achados "forma de segredo": 0
- achados "só a palavra": 2055 (palavra inteira: 386; dentro de outra palavra: 1669)
- nomes de arquivo perigosos (.env .pem .pfx .p12 .key): 0
- nomes de arquivo com palavra suspeita: 8
- arquivos de tipo não lido (nem texto, nem imagem, nem zip): 0 []

## Nomes de dentro do .zip

- `referencias-layout/Claude outputs/layout-editor-de-impressao.zip` (48 nomes):
  - `layout/`
  - `layout/ABRA-AQUI.html`
  - `layout/Plano de layout (rascunho).md`
  - `layout/imagens/`
  - `layout/imagens/0-mapa-das-partes.png`
  - `layout/imagens/1-area-de-trabalho-opcao-1.png`
  - `layout/imagens/1-area-de-trabalho-opcao-2-completo-tema-claro.png`
  - `layout/imagens/1-area-de-trabalho-opcao-2-completo.png`
  - `layout/imagens/1-area-de-trabalho-opcao-2.png`
  - `layout/imagens/2-tela-inicial-opcao-1.png`
  - `layout/imagens/2-tela-inicial-opcao-2.png`
  - `layout/imagens/2-tela-inicial-opcao-3.png`
  - `layout/imagens/3-miniaturas-opcao-1.png`
  - `layout/imagens/3-miniaturas-opcao-2.png`
  - `layout/imagens/3-miniaturas-opcao-3.png`
  - `layout/imagens/4-todas-as-paginas-opcao-1.png`
  - `layout/imagens/4-todas-as-paginas-opcao-2.png`
  - `layout/imagens/4-todas-as-paginas-opcao-3.png`
  - `layout/imagens/5-conferir-opcao-1.png`
  - `layout/imagens/5-conferir-opcao-2.png`
  - `layout/imagens/5-conferir-opcao-3.png`
  - `layout/imagens/6-automatico-completo-opcao-1.png`
  - `layout/imagens/6-automatico-completo-opcao-2.png`
  - `layout/imagens/tela-7-antiga-marque-o-que-voce-quer-fazer.png`
  - `layout/imagens/teste-1280x720/`
  - `layout/imagens/teste-1280x720/1-area-de-trabalho-opcao-1.png`
  - `layout/imagens/teste-1280x720/1-area-de-trabalho-opcao-2.png`
  - `layout/imagens/teste-1280x720/2-tela-inicial-opcao-1.png`
  - `layout/imagens/teste-1280x720/3-miniaturas-opcao-2.png`
  - `layout/imagens/teste-1280x720/4-todas-as-paginas-opcao-3.png`
  - `layout/prototipo/`
  - `layout/prototipo/0-mapa-das-partes.html`
  - `layout/prototipo/1-area-de-trabalho-opcao-1.html`
  - `layout/prototipo/1-area-de-trabalho-opcao-2.html`
  - `layout/prototipo/2-tela-inicial-opcao-1.html`
  - `layout/prototipo/2-tela-inicial-opcao-2.html`
  - `layout/prototipo/2-tela-inicial-opcao-3.html`
  - `layout/prototipo/3-miniaturas-opcao-1.html`
  - `layout/prototipo/3-miniaturas-opcao-2.html`
  - `layout/prototipo/3-miniaturas-opcao-3.html`
  - `layout/prototipo/4-todas-as-paginas-opcao-1.html`
  - `layout/prototipo/4-todas-as-paginas-opcao-2.html`
  - `layout/prototipo/4-todas-as-paginas-opcao-3.html`
  - `layout/prototipo/5-conferir-opcao-1.html`
  - `layout/prototipo/5-conferir-opcao-2.html`
  - `layout/prototipo/5-conferir-opcao-3.html`
  - `layout/prototipo/6-automatico-completo-opcao-1.html`
  - `layout/prototipo/6-automatico-completo-opcao-2.html`

## Nomes perigosos e suspeitos

- perigosos: nenhum
- suspeitos: `layout/imagens/16-rodada10-revisar-b-chave-motivo.png`, `layout/imagens/16-rodada10-revisar-b-chave.png`, `layout/imagens/17-rodada11-cheia-a-chave-comparando.png`, `layout/imagens/17-rodada11-cheia-a-chave-magico.png`, `layout/imagens/17-rodada11-cheia-a-chave-menu.png`, `layout/imagens/17-rodada11-cheia-a-chave.png`, `layout/prototipo/16-rodada10-revisar-b-chave.html`, `layout/prototipo/17-rodada11-cheia-a-chave.html`

## Achados "forma de segredo" (precisam de olho)

| Arquivo | Linha | O que bateu | Começo do trecho |
|---|---|---|---|

## Achados "só a palavra", palavra inteira (cada um lido pelo agente)

Começo do trecho = os 4 primeiros caracteres do que vem logo depois da palavra.

| Arquivo | Linha | Palavra | Começo do trecho |
|---|---|---|---|
| `DECISOES.md` | 995 | senha | `; li…` |
| `DECISOES.md` | 1001 | senha | `, e …` |
| `DECISOES.md` | 1001 | senha | `que …` |
| `DECISOES.md` | 1001 | senha | `/ nã…` |
| `DECISOES.md` | 1002 | senha | `é a …` |
| `DECISOES.md` | 1002 | senha | `que …` |
| `DECISOES.md` | 1003 | senha | `dent…` |
| `DECISOES.md` | 1006 | senha | `); q…` |
| `DECISOES.md` | 1007 | senha | `que …` |
| `DECISOES.md` | 1009 | senha | `dent…` |
| `DECISOES.md` | 1009 | senha | `dent…` |
| `DECISOES.md` | 1011 | senha | `dos …` |
| `DECISOES.md` | 1011 | senha | `, os…` |
| `DECISOES.md` | 1011 | senha | `depo…` |
| `DECISOES.md` | 1011 | senha | `dos …` |
| `DECISOES.md` | 1011 | senha | `, os…` |
| `DECISOES.md` | 1011 | senha | `depo…` |
| `DECISOES.md` | 1011 | senha | `apar…` |
| `DECISOES.md` | 1011 | senha | `, a …` |
| `DECISOES.md` | 1011 | senha | `, o …` |
| `DECISOES.md` | 1018 | senha | `dos …` |
| `DECISOES.md` | 1018 | senha | `" / …` |
| `DECISOES.md` | 1018 | senha | `dos …` |
| `DECISOES.md` | 1018 | senha | `aind…` |
| `DECISOES.md` | 1018 | senha | `; pr…` |
| `DECISOES.md` | 1023 | senha | `dos …` |
| `DECISOES.md` | 1025 | senha | `dos …` |
| `DECISOES.md` | 1025 | senha | `dos …` |
| `DECISOES.md` | 1025 | senha | `, se…` |
| `DECISOES.md` | 1025 | senha | `→ a …` |
| `DECISOES.md` | 1029 | senha | `dela…` |
| `DECISOES.md` | 1071 | senha | `dos …` |
| `DECISOES.md` | 1071 | senha | `enqu…` |
| `DECISOES.md` | 1071 | senha | `dos …` |
| `DECISOES.md` | 1071 | senha | `" e …` |
| `DECISOES.md` | 1071 | senha | `"; s…` |
| `DECISOES.md` | 1071 | senha | `s nã…` |
| `DECISOES.md` | 1071 | senha | `enqu…` |
| `DECISOES.md` | 1071 | senha | `dos …` |
| `DECISOES.md` | 1071 | senha | `cont…` |
| `DECISOES.md` | 1071 | senha | `('ui…` |
| `DECISOES.md` | 1071 | senha | `s di…` |
| `DECISOES.md` | 1071 | senha | `com …` |
| `DECISOES.md` | 1075 | senha | `; (6…` |
| `DECISOES.md` | 1114 | senha | `dos …` |
| `DECISOES.md` | 1114 | senha | `dos …` |
| `DECISOES.md` | 1115 | senha | `na p…` |
| `DECISOES.md` | 1115 | senha | `não …` |
| `DECISOES.md` | 1115 | senha | `, d7…` |
| `DECISOES.md` | 1115 | senha | `digi…` |
| `DECISOES.md` | 1115 | senha | `, se…` |
| `DECISOES.md` | 1115 | senha | `digi…` |
| `DECISOES.md` | 1124 | senha | `); 2…` |
| `DECISOES.md` | 1124 | senha | `dos …` |
| `DECISOES.md` | 1124 | senha | `cont…` |
| `DECISOES.md` | 1124 | senha | `só d…` |
| `DECISOES.md` | 1125 | senha | `); 2…` |
| `DECISOES.md` | 1126 | senha | `); 2…` |
| `DECISOES.md` | 1127 | senha | `); 2…` |
| `DECISOES.md` | 1128 | senha | `); 2…` |
| `ESTADO-ATUAL.md` | 34 | senha | `.…` |
| `ESTADO-ATUAL.md` | 82 | senha | `e at…` |
| `ESTADO-ATUAL.md` | 94 | senha | `dos …` |
| `ESTADO-ATUAL.md` | 94 | senha | `"); …` |
| `PLANO-DEFINITIVO.md` | 460 | senha | `".**…` |
| `PLANO-DEFINITIVO.md` | 503 | senha | `digi…` |
| `PLANO-DEFINITIVO.md` | 503 | senha | `não …` |
| `PLANO-DEFINITIVO.md` | 503 | senha | `_dos…` |
| `PLANO-DEFINITIVO.md` | 503 | senha | `_e_l…` |
| `PLANO-DEFINITIVO.md` | 879 | senha | `. Um…` |
| `PLANO-DEFINITIVO.md` | 880 | senha | `da p…` |
| `PLANO-DEFINITIVO.md` | 887 | senha | `na p…` |
| `PLANO-DEFINITIVO.md` | 887 | senha | `); 2…` |
| `PLANO-DEFINITIVO.md` | 888 | senha | `. El…` |
| `layout/ABRA-AQUI (antes da rodada 4).html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/ABRA-AQUI (antes da rodada 4).html (base64 embutido)` | 91 | password | `"===…` |
| `layout/ABRA-AQUI (antes da rodada 4).html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/ABRA-AQUI (antes da rodada 4).html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/ABRA-AQUI (antes da rodada 4).html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/ABRA-AQUI (antes da rodada 4).html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/ABRA-AQUI (antes da rodada 5).html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/ABRA-AQUI (antes da rodada 5).html (base64 embutido)` | 91 | password | `"===…` |
| `layout/ABRA-AQUI (antes da rodada 5).html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/ABRA-AQUI (antes da rodada 5).html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/ABRA-AQUI (antes da rodada 5).html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/ABRA-AQUI (antes da rodada 5).html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/ABRA-AQUI (antes da rodada 6).html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/ABRA-AQUI (antes da rodada 6).html (base64 embutido)` | 91 | password | `"===…` |
| `layout/ABRA-AQUI (antes da rodada 6).html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/ABRA-AQUI (antes da rodada 6).html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/ABRA-AQUI (antes da rodada 6).html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/ABRA-AQUI (antes da rodada 6).html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/ABRA-AQUI.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/ABRA-AQUI.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/ABRA-AQUI.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/ABRA-AQUI.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/ABRA-AQUI.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/ABRA-AQUI.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/0-mapa-das-partes.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/0-mapa-das-partes.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/0-mapa-das-partes.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/0-mapa-das-partes.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/0-mapa-das-partes.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/0-mapa-das-partes.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/1-area-de-trabalho-opcao-1.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/1-area-de-trabalho-opcao-1.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/1-area-de-trabalho-opcao-1.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/1-area-de-trabalho-opcao-1.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/1-area-de-trabalho-opcao-1.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/1-area-de-trabalho-opcao-1.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/1-area-de-trabalho-opcao-2.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/1-area-de-trabalho-opcao-2.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/1-area-de-trabalho-opcao-2.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/1-area-de-trabalho-opcao-2.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/1-area-de-trabalho-opcao-2.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/1-area-de-trabalho-opcao-2.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/2-tela-inicial-opcao-1.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/2-tela-inicial-opcao-1.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/2-tela-inicial-opcao-1.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/2-tela-inicial-opcao-1.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/2-tela-inicial-opcao-1.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/2-tela-inicial-opcao-1.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/2-tela-inicial-opcao-2.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/2-tela-inicial-opcao-2.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/2-tela-inicial-opcao-2.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/2-tela-inicial-opcao-2.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/2-tela-inicial-opcao-2.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/2-tela-inicial-opcao-2.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/2-tela-inicial-opcao-3.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/2-tela-inicial-opcao-3.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/2-tela-inicial-opcao-3.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/2-tela-inicial-opcao-3.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/2-tela-inicial-opcao-3.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/2-tela-inicial-opcao-3.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/3-miniaturas-opcao-1.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/3-miniaturas-opcao-1.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/3-miniaturas-opcao-1.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/3-miniaturas-opcao-1.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/3-miniaturas-opcao-1.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/3-miniaturas-opcao-1.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/3-miniaturas-opcao-2.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/3-miniaturas-opcao-2.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/3-miniaturas-opcao-2.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/3-miniaturas-opcao-2.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/3-miniaturas-opcao-2.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/3-miniaturas-opcao-2.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/3-miniaturas-opcao-3.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/3-miniaturas-opcao-3.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/3-miniaturas-opcao-3.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/3-miniaturas-opcao-3.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/3-miniaturas-opcao-3.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/3-miniaturas-opcao-3.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/4-todas-as-paginas-opcao-1.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/4-todas-as-paginas-opcao-1.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/4-todas-as-paginas-opcao-1.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/4-todas-as-paginas-opcao-1.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/4-todas-as-paginas-opcao-1.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/4-todas-as-paginas-opcao-1.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/4-todas-as-paginas-opcao-2.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/4-todas-as-paginas-opcao-2.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/4-todas-as-paginas-opcao-2.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/4-todas-as-paginas-opcao-2.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/4-todas-as-paginas-opcao-2.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/4-todas-as-paginas-opcao-2.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/4-todas-as-paginas-opcao-3.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/4-todas-as-paginas-opcao-3.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/4-todas-as-paginas-opcao-3.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/4-todas-as-paginas-opcao-3.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/4-todas-as-paginas-opcao-3.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/4-todas-as-paginas-opcao-3.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/5-conferir-opcao-1.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/5-conferir-opcao-1.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/5-conferir-opcao-1.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/5-conferir-opcao-1.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/5-conferir-opcao-1.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/5-conferir-opcao-1.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/5-conferir-opcao-2.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/5-conferir-opcao-2.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/5-conferir-opcao-2.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/5-conferir-opcao-2.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/5-conferir-opcao-2.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/5-conferir-opcao-2.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/5-conferir-opcao-3.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/5-conferir-opcao-3.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/5-conferir-opcao-3.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/5-conferir-opcao-3.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/5-conferir-opcao-3.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/5-conferir-opcao-3.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/6-automatico-completo-opcao-1.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/6-automatico-completo-opcao-1.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/6-automatico-completo-opcao-1.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/6-automatico-completo-opcao-1.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/6-automatico-completo-opcao-1.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/6-automatico-completo-opcao-1.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/6-automatico-completo-opcao-2.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/6-automatico-completo-opcao-2.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/6-automatico-completo-opcao-2.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/6-automatico-completo-opcao-2.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/6-automatico-completo-opcao-2.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/6-automatico-completo-opcao-2.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/7-paineis-da-direita-opcao-1.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/7-paineis-da-direita-opcao-1.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/7-paineis-da-direita-opcao-1.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/7-paineis-da-direita-opcao-1.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/7-paineis-da-direita-opcao-1.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/7-paineis-da-direita-opcao-1.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/7-paineis-da-direita-opcao-2.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/7-paineis-da-direita-opcao-2.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/7-paineis-da-direita-opcao-2.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/7-paineis-da-direita-opcao-2.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/7-paineis-da-direita-opcao-2.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/7-paineis-da-direita-opcao-2.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/7-paineis-da-direita-opcao-3.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/7-paineis-da-direita-opcao-3.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/7-paineis-da-direita-opcao-3.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/7-paineis-da-direita-opcao-3.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/7-paineis-da-direita-opcao-3.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/7-paineis-da-direita-opcao-3.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/8-novo-automatico.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/8-novo-automatico.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/8-novo-automatico.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/8-novo-automatico.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/8-novo-automatico.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/8-novo-automatico.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/8-novo-conferir.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/8-novo-conferir.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/8-novo-conferir.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/8-novo-conferir.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/8-novo-conferir.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/8-novo-conferir.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/8-novo-miniaturas.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/8-novo-miniaturas.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/8-novo-miniaturas.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/8-novo-miniaturas.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/8-novo-miniaturas.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/8-novo-miniaturas.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/8-novo-tela-inicial.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/8-novo-tela-inicial.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/8-novo-tela-inicial.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/8-novo-tela-inicial.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/8-novo-tela-inicial.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/8-novo-tela-inicial.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/8-novo-todas-as-paginas.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/8-novo-todas-as-paginas.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/8-novo-todas-as-paginas.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/8-novo-todas-as-paginas.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/8-novo-todas-as-paginas.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/8-novo-todas-as-paginas.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/9-padrao-A-simples.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/9-padrao-A-simples.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/9-padrao-A-simples.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/9-padrao-A-simples.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/9-padrao-A-simples.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/9-padrao-A-simples.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/9-padrao-B-completo.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/9-padrao-B-completo.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/9-padrao-B-completo.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/9-padrao-B-completo.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/9-padrao-B-completo.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/9-padrao-B-completo.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/9-padrao-C-pergunta.html (base64 embutido)` | 25 | secret | `_INT…` |
| `layout/prototipo/9-padrao-C-pergunta.html (base64 embutido)` | 91 | password | `"===…` |
| `layout/prototipo/9-padrao-C-pergunta.html (base64 embutido)` | 251 | secret | `_INT…` |
| `layout/prototipo/9-padrao-C-pergunta.html (base64 embutido)` | 256 | secret | `_INT…` |
| `layout/prototipo/9-padrao-C-pergunta.html (base64 embutido)` | 264 | password | `:!0,…` |
| `layout/prototipo/9-padrao-C-pergunta.html (base64 embutido)` | 296 | secret | `_INT…` |
| `layout/prototipo/support.js` | 25 | secret | `_INT…` |
| `layout/prototipo/support.js` | 91 | password | `"===…` |
| `layout/prototipo/support.js` | 251 | secret | `_INT…` |
| `layout/prototipo/support.js` | 256 | secret | `_INT…` |
| `layout/prototipo/support.js` | 264 | password | `:!0,…` |
| `layout/prototipo/support.js` | 296 | secret | `_INT…` |
| `referencias-layout/Claude outputs/ABRA-AQUI (05-10 com paineis da direita).html (base64 embutido)` | 25 | secret | `_INT…` |
| `referencias-layout/Claude outputs/ABRA-AQUI (05-10 com paineis da direita).html (base64 embutido)` | 91 | password | `"===…` |
| `referencias-layout/Claude outputs/ABRA-AQUI (05-10 com paineis da direita).html (base64 embutido)` | 251 | secret | `_INT…` |
| `referencias-layout/Claude outputs/ABRA-AQUI (05-10 com paineis da direita).html (base64 embutido)` | 256 | secret | `_INT…` |
| `referencias-layout/Claude outputs/ABRA-AQUI (05-10 com paineis da direita).html (base64 embutido)` | 264 | password | `:!0,…` |
| `referencias-layout/Claude outputs/ABRA-AQUI (05-10 com paineis da direita).html (base64 embutido)` | 296 | secret | `_INT…` |
| `referencias-layout/Claude outputs/ABRA-AQUI (05-10 rodada 2).html (base64 embutido)` | 25 | secret | `_INT…` |
| `referencias-layout/Claude outputs/ABRA-AQUI (05-10 rodada 2).html (base64 embutido)` | 91 | password | `"===…` |
| `referencias-layout/Claude outputs/ABRA-AQUI (05-10 rodada 2).html (base64 embutido)` | 251 | secret | `_INT…` |
| `referencias-layout/Claude outputs/ABRA-AQUI (05-10 rodada 2).html (base64 embutido)` | 256 | secret | `_INT…` |
| `referencias-layout/Claude outputs/ABRA-AQUI (05-10 rodada 2).html (base64 embutido)` | 264 | password | `:!0,…` |
| `referencias-layout/Claude outputs/ABRA-AQUI (05-10 rodada 2).html (base64 embutido)` | 296 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/0-mapa-das-partes.html (base64 embutido)` | 25 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/0-mapa-das-partes.html (base64 embutido)` | 91 | password | `"===…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/0-mapa-das-partes.html (base64 embutido)` | 251 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/0-mapa-das-partes.html (base64 embutido)` | 256 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/0-mapa-das-partes.html (base64 embutido)` | 264 | password | `:!0,…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/0-mapa-das-partes.html (base64 embutido)` | 296 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/1-area-de-trabalho-opcao-1.html (base64 embutido)` | 25 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/1-area-de-trabalho-opcao-1.html (base64 embutido)` | 91 | password | `"===…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/1-area-de-trabalho-opcao-1.html (base64 embutido)` | 251 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/1-area-de-trabalho-opcao-1.html (base64 embutido)` | 256 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/1-area-de-trabalho-opcao-1.html (base64 embutido)` | 264 | password | `:!0,…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/1-area-de-trabalho-opcao-1.html (base64 embutido)` | 296 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/1-area-de-trabalho-opcao-2.html (base64 embutido)` | 25 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/1-area-de-trabalho-opcao-2.html (base64 embutido)` | 91 | password | `"===…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/1-area-de-trabalho-opcao-2.html (base64 embutido)` | 251 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/1-area-de-trabalho-opcao-2.html (base64 embutido)` | 256 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/1-area-de-trabalho-opcao-2.html (base64 embutido)` | 264 | password | `:!0,…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/1-area-de-trabalho-opcao-2.html (base64 embutido)` | 296 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/2-tela-inicial-opcao-1.html (base64 embutido)` | 25 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/2-tela-inicial-opcao-1.html (base64 embutido)` | 91 | password | `"===…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/2-tela-inicial-opcao-1.html (base64 embutido)` | 251 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/2-tela-inicial-opcao-1.html (base64 embutido)` | 256 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/2-tela-inicial-opcao-1.html (base64 embutido)` | 264 | password | `:!0,…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/2-tela-inicial-opcao-1.html (base64 embutido)` | 296 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/2-tela-inicial-opcao-2.html (base64 embutido)` | 25 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/2-tela-inicial-opcao-2.html (base64 embutido)` | 91 | password | `"===…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/2-tela-inicial-opcao-2.html (base64 embutido)` | 251 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/2-tela-inicial-opcao-2.html (base64 embutido)` | 256 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/2-tela-inicial-opcao-2.html (base64 embutido)` | 264 | password | `:!0,…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/2-tela-inicial-opcao-2.html (base64 embutido)` | 296 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/2-tela-inicial-opcao-3.html (base64 embutido)` | 25 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/2-tela-inicial-opcao-3.html (base64 embutido)` | 91 | password | `"===…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/2-tela-inicial-opcao-3.html (base64 embutido)` | 251 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/2-tela-inicial-opcao-3.html (base64 embutido)` | 256 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/2-tela-inicial-opcao-3.html (base64 embutido)` | 264 | password | `:!0,…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/2-tela-inicial-opcao-3.html (base64 embutido)` | 296 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/3-miniaturas-opcao-1.html (base64 embutido)` | 25 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/3-miniaturas-opcao-1.html (base64 embutido)` | 91 | password | `"===…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/3-miniaturas-opcao-1.html (base64 embutido)` | 251 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/3-miniaturas-opcao-1.html (base64 embutido)` | 256 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/3-miniaturas-opcao-1.html (base64 embutido)` | 264 | password | `:!0,…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/3-miniaturas-opcao-1.html (base64 embutido)` | 296 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/3-miniaturas-opcao-2.html (base64 embutido)` | 25 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/3-miniaturas-opcao-2.html (base64 embutido)` | 91 | password | `"===…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/3-miniaturas-opcao-2.html (base64 embutido)` | 251 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/3-miniaturas-opcao-2.html (base64 embutido)` | 256 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/3-miniaturas-opcao-2.html (base64 embutido)` | 264 | password | `:!0,…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/3-miniaturas-opcao-2.html (base64 embutido)` | 296 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/3-miniaturas-opcao-3.html (base64 embutido)` | 25 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/3-miniaturas-opcao-3.html (base64 embutido)` | 91 | password | `"===…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/3-miniaturas-opcao-3.html (base64 embutido)` | 251 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/3-miniaturas-opcao-3.html (base64 embutido)` | 256 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/3-miniaturas-opcao-3.html (base64 embutido)` | 264 | password | `:!0,…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/3-miniaturas-opcao-3.html (base64 embutido)` | 296 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/4-todas-as-paginas-opcao-1.html (base64 embutido)` | 25 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/4-todas-as-paginas-opcao-1.html (base64 embutido)` | 91 | password | `"===…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/4-todas-as-paginas-opcao-1.html (base64 embutido)` | 251 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/4-todas-as-paginas-opcao-1.html (base64 embutido)` | 256 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/4-todas-as-paginas-opcao-1.html (base64 embutido)` | 264 | password | `:!0,…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/4-todas-as-paginas-opcao-1.html (base64 embutido)` | 296 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/4-todas-as-paginas-opcao-2.html (base64 embutido)` | 25 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/4-todas-as-paginas-opcao-2.html (base64 embutido)` | 91 | password | `"===…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/4-todas-as-paginas-opcao-2.html (base64 embutido)` | 251 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/4-todas-as-paginas-opcao-2.html (base64 embutido)` | 256 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/4-todas-as-paginas-opcao-2.html (base64 embutido)` | 264 | password | `:!0,…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/4-todas-as-paginas-opcao-2.html (base64 embutido)` | 296 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/4-todas-as-paginas-opcao-3.html (base64 embutido)` | 25 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/4-todas-as-paginas-opcao-3.html (base64 embutido)` | 91 | password | `"===…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/4-todas-as-paginas-opcao-3.html (base64 embutido)` | 251 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/4-todas-as-paginas-opcao-3.html (base64 embutido)` | 256 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/4-todas-as-paginas-opcao-3.html (base64 embutido)` | 264 | password | `:!0,…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/4-todas-as-paginas-opcao-3.html (base64 embutido)` | 296 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/5-conferir-opcao-1.html (base64 embutido)` | 25 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/5-conferir-opcao-1.html (base64 embutido)` | 91 | password | `"===…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/5-conferir-opcao-1.html (base64 embutido)` | 251 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/5-conferir-opcao-1.html (base64 embutido)` | 256 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/5-conferir-opcao-1.html (base64 embutido)` | 264 | password | `:!0,…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/5-conferir-opcao-1.html (base64 embutido)` | 296 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/5-conferir-opcao-2.html (base64 embutido)` | 25 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/5-conferir-opcao-2.html (base64 embutido)` | 91 | password | `"===…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/5-conferir-opcao-2.html (base64 embutido)` | 251 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/5-conferir-opcao-2.html (base64 embutido)` | 256 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/5-conferir-opcao-2.html (base64 embutido)` | 264 | password | `:!0,…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/5-conferir-opcao-2.html (base64 embutido)` | 296 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/5-conferir-opcao-3.html (base64 embutido)` | 25 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/5-conferir-opcao-3.html (base64 embutido)` | 91 | password | `"===…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/5-conferir-opcao-3.html (base64 embutido)` | 251 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/5-conferir-opcao-3.html (base64 embutido)` | 256 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/5-conferir-opcao-3.html (base64 embutido)` | 264 | password | `:!0,…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/5-conferir-opcao-3.html (base64 embutido)` | 296 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/6-automatico-completo-opcao-1.html (base64 embutido)` | 25 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/6-automatico-completo-opcao-1.html (base64 embutido)` | 91 | password | `"===…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/6-automatico-completo-opcao-1.html (base64 embutido)` | 251 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/6-automatico-completo-opcao-1.html (base64 embutido)` | 256 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/6-automatico-completo-opcao-1.html (base64 embutido)` | 264 | password | `:!0,…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/6-automatico-completo-opcao-1.html (base64 embutido)` | 296 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/6-automatico-completo-opcao-2.html (base64 embutido)` | 25 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/6-automatico-completo-opcao-2.html (base64 embutido)` | 91 | password | `"===…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/6-automatico-completo-opcao-2.html (base64 embutido)` | 251 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/6-automatico-completo-opcao-2.html (base64 embutido)` | 256 | secret | `_INT…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/6-automatico-completo-opcao-2.html (base64 embutido)` | 264 | password | `:!0,…` |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/6-automatico-completo-opcao-2.html (base64 embutido)` | 296 | secret | `_INT…` |

## Achados "só a palavra", dentro de outra palavra (contagem por arquivo e palavra)

Ex.: "senha" dentro de "desenha"/"desenhar". A palavra-chave nem está sozinha.

| Arquivo | Palavra | Vezes |
|---|---|---|
| `DECISOES.antes-2026-11-10.md` | senha | 15 |
| `DECISOES.md` | senha | 18 |
| `HANDOFF-EDITOR-DE-IMPRESSAO-25-09-2026.md` | senha | 1 |
| `PLANO-DEFINITIVO.antes-2026-10-09.md` | senha | 12 |
| `PLANO-DEFINITIVO.antes-2026-10-12-respostas.md` | senha | 14 |
| `PLANO-DEFINITIVO.antes-2026-10-12.md` | senha | 13 |
| `PLANO-DEFINITIVO.md` | senha | 20 |
| `layout/10 - Plano do novo layout (A+B+C, 04-11-2026).md` | senha | 1 |
| `layout/ABRA-AQUI (antes da rodada 4).html` | xox | 1 |
| `layout/ABRA-AQUI (antes da rodada 5).html` | senha | 2 |
| `layout/ABRA-AQUI (antes da rodada 5).html` | xox | 1 |
| `layout/ABRA-AQUI (antes da rodada 5).html (base64 embutido)` | senha | 33 |
| `layout/ABRA-AQUI (antes da rodada 6).html` | senha | 3 |
| `layout/ABRA-AQUI (antes da rodada 6).html` | xox | 8 |
| `layout/ABRA-AQUI (antes da rodada 6).html (base64 embutido)` | senha | 115 |
| `layout/ABRA-AQUI.html` | senha | 3 |
| `layout/ABRA-AQUI.html` | xox | 9 |
| `layout/ABRA-AQUI.html (base64 embutido)` | senha | 157 |
| `layout/Botoes e funcoes para o layout.md` | senha | 4 |
| `layout/HANDOFF para o Claude Code - layout (05-10-2026).md` | senha | 2 |
| `layout/Plano de layout (rascunho).antes-2026-10-12.md` | senha | 11 |
| `layout/Plano de layout (rascunho).antes-2026-10-20.md` | senha | 16 |
| `layout/Plano de layout (rascunho).md` | senha | 16 |
| `layout/banco-antes-2026-10-12/decisoes/r10-filtros-tela-cheia.json` | senha | 1 |
| `layout/banco-antes-2026-10-12/decisoes/r11-filtros-tela-cheia.json` | senha | 1 |
| `layout/banco-antes-2026-10-12/decisoes/r8-barra-opcoes.json` | senha | 1 |
| `layout/banco-antes-2026-10-12/textos/botoes.json` | senha | 1 |
| `layout/banco-antes-2026-10-12/textos/rascunho.json` | senha | 11 |
| `layout/prototipo/0-mapa-das-partes.html` | xox | 1 |
| `layout/prototipo/1-area-de-trabalho-opcao-1.html` | xox | 1 |
| `layout/prototipo/1-area-de-trabalho-opcao-2.html` | xox | 1 |
| `layout/prototipo/10-rodada4-tela-inicial-opcao-1.html` | senha | 8 |
| `layout/prototipo/10-rodada4-tela-inicial-opcao-2.html` | senha | 9 |
| `layout/prototipo/10-rodada4-tela-inicial-opcao-3.html` | senha | 16 |
| `layout/prototipo/11-rodada5-tela-inicial-10-combinacao-b.html` | senha | 18 |
| `layout/prototipo/11-rodada5-tela-inicial-11-combinacao-c.html` | senha | 18 |
| `layout/prototipo/11-rodada5-tela-inicial-12-tela5-modificada.html` | senha | 10 |
| `layout/prototipo/11-rodada5-tela-inicial-13-desenho-08-08-modificado.html` | senha | 18 |
| `layout/prototipo/11-rodada5-tela-inicial-9-combinacao-a.html` | senha | 18 |
| `layout/prototipo/12-rodada6-proposta-1.html` | senha | 14 |
| `layout/prototipo/12-rodada6-proposta-2.html` | senha | 14 |
| `layout/prototipo/12-rodada6-proposta-3.html` | senha | 14 |
| `layout/prototipo/13-rodada7-lado-a-lado-botao-a-no-alto.html` | senha | 19 |
| `layout/prototipo/13-rodada7-lado-a-lado-botao-b-sobre-as-paginas.html` | senha | 19 |
| `layout/prototipo/13-rodada7-lado-a-lado-botao-c-embaixo.html` | senha | 19 |
| `layout/prototipo/13-rodada7-lado-a-lado-ligado-a-pares-rolando.html` | senha | 19 |
| `layout/prototipo/13-rodada7-lado-a-lado-ligado-b-par-grande.html` | senha | 19 |
| `layout/prototipo/13-rodada7-tema-cinza-livro-aberto.html` | senha | 19 |
| `layout/prototipo/13-rodada7-tema-claro-livro-aberto.html` | senha | 19 |
| `layout/prototipo/13-rodada7-tema-escuro-livro-aberto.html` | senha | 19 |
| `layout/prototipo/14-rodada8-barra-a-faixa-no-alto.html` | senha | 6 |
| `layout/prototipo/14-rodada8-barra-b-na-linha-dos-menus.html` | senha | 6 |
| `layout/prototipo/14-rodada8-barra-c-flutuante.html` | senha | 6 |
| `layout/prototipo/14-rodada8-montagem-a-cabecalho.html` | senha | 6 |
| `layout/prototipo/14-rodada8-montagem-b-bloco-na-ponta.html` | senha | 6 |
| `layout/prototipo/14-rodada8-montagem-c-botao-no-rodape.html` | senha | 6 |
| `layout/prototipo/14-rodada8-montagem-livro-aberto.html` | senha | 19 |
| `layout/prototipo/14-rodada8-trilha-a-icones-e-letra.html` | senha | 6 |
| `layout/prototipo/14-rodada8-trilha-b-icones-e-nome.html` | senha | 6 |
| `layout/prototipo/14-rodada8-trilha-c-agrupadas.html` | senha | 6 |
| `layout/prototipo/15-rodada9-abre-a-empurra.html` | senha | 5 |
| `layout/prototipo/15-rodada9-abre-b-por-cima.html` | senha | 5 |
| `layout/prototipo/15-rodada9-abre-c-dois-paineis.html` | senha | 5 |
| `layout/prototipo/15-rodada9-base.html` | senha | 5 |
| `layout/prototipo/15-rodada9-escolhas-a-bolinhas.html` | senha | 5 |
| `layout/prototipo/15-rodada9-escolhas-b-botoes.html` | senha | 5 |
| `layout/prototipo/15-rodada9-escolhas-c-cartoes.html` | senha | 5 |
| `layout/prototipo/15-rodada9-filtro-a-uma-coluna.html` | senha | 5 |
| `layout/prototipo/15-rodada9-filtro-b-partes.html` | senha | 5 |
| `layout/prototipo/15-rodada9-filtro-c-versoes-na-pagina.html` | senha | 5 |
| `layout/prototipo/15-rodada9-historico-a-painel.html` | senha | 5 |
| `layout/prototipo/15-rodada9-historico-b-botoes-embaixo.html` | senha | 5 |
| `layout/prototipo/15-rodada9-historico-c-os-dois.html` | senha | 5 |
| `layout/prototipo/15-rodada9-propriedades-a-tudo-a-vista.html` | senha | 5 |
| `layout/prototipo/15-rodada9-propriedades-b-partes.html` | senha | 5 |
| `layout/prototipo/15-rodada9-propriedades-c-conforme-a-ferramenta.html` | senha | 5 |
| `layout/prototipo/15-rodada9-revisar-a-por-pagina.html` | senha | 5 |
| `layout/prototipo/15-rodada9-revisar-b-por-motivo.html` | senha | 5 |
| `layout/prototipo/15-rodada9-revisar-c-com-motivos-em-cima.html` | senha | 5 |
| `layout/prototipo/16-rodada10-base.html` | senha | 7 |
| `layout/prototipo/16-rodada10-cheia-a-grade.html` | senha | 7 |
| `layout/prototipo/16-rodada10-cheia-b-um-grande.html` | senha | 7 |
| `layout/prototipo/16-rodada10-cheia-c-antes-depois.html` | senha | 7 |
| `layout/prototipo/16-rodada10-como-a-regua.html` | senha | 7 |
| `layout/prototipo/16-rodada10-como-b-menu-com-amostra.html` | senha | 7 |
| `layout/prototipo/16-rodada10-como-c-perguntas.html` | senha | 7 |
| `layout/prototipo/16-rodada10-nomes-1-palavras-de-casa.html` | senha | 7 |
| `layout/prototipo/16-rodada10-nomes-2-tipos-de-limpeza.html` | senha | 7 |
| `layout/prototipo/16-rodada10-nomes-3-onde-apaga.html` | senha | 7 |
| `layout/prototipo/16-rodada10-revisar-a-abas.html` | senha | 7 |
| `layout/prototipo/16-rodada10-revisar-b-chave.html` | senha | 7 |
| `layout/prototipo/16-rodada10-revisar-c-menu.html` | senha | 7 |
| `layout/prototipo/17-rodada11-base.html` | senha | 7 |
| `layout/prototipo/17-rodada11-cheia-a-chave.html` | senha | 7 |
| `layout/prototipo/17-rodada11-cheia-b-sempre.html` | senha | 7 |
| `layout/prototipo/17-rodada11-cheia-c-dois-lados.html` | senha | 7 |
| `layout/prototipo/17-rodada11-revisar-a-pagina.html` | senha | 7 |
| `layout/prototipo/17-rodada11-revisar-b-motivo.html` | senha | 7 |
| `layout/prototipo/17-rodada11-revisar-c-lembra.html` | senha | 7 |
| `layout/prototipo/19-rodada12b-aplicar-a-rotulos.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-aplicar-b-itens.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-aplicar-c-como-esta.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-barra-de-baixo-os-dois.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-base.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-confirmar-a-ao-lado-das-miniaturas.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-confirmar-b-barra-de-baixo.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-confirmar-c-no-alto.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-cortar-a-painel-propriedades.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-cortar-b-duas-linhas.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-frase-a-reticencias.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-frase-b-curtas.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-frase-c-so-o-nome.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-frase-hoje-cortada.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-girar-a-linha-dos-menus.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-girar-b-propriedades.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-girar-c-barra-de-baixo.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-girar-d-canto-da-pagina.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-marcar-a-cinco.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-marcar-b-quatro.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-marcar-c-como-esta.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-nomes-a-como-estao.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-nomes-b-como-veio.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-nomes-c-desfazer.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-nomes-d-achado-sozinho.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-pronto-a-tela-inteira.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-pronto-b-janela.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-propriedades-a-pagina-e-automatico.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-propriedades-b-duas-partes.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-tema-a-menu-ver.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-tema-b-configuracoes.html` | senha | 9 |
| `layout/prototipo/19-rodada12b-tema-c-os-dois.html` | senha | 9 |
| `layout/prototipo/2-tela-inicial-opcao-1.html` | xox | 1 |
| `layout/prototipo/2-tela-inicial-opcao-2.html` | xox | 1 |
| `layout/prototipo/2-tela-inicial-opcao-3.html` | xox | 1 |
| `layout/prototipo/21-rodada13-abre-a-sozinho.html` | senha | 9 |
| `layout/prototipo/21-rodada13-abre-b-icone-aceso.html` | senha | 9 |
| `layout/prototipo/21-rodada13-abre-c-nao-muda.html` | senha | 9 |
| `layout/prototipo/21-rodada13-base.html` | senha | 9 |
| `layout/prototipo/21-rodada13-config-a-coluna.html` | senha | 9 |
| `layout/prototipo/21-rodada13-config-b-lista-ao-lado.html` | senha | 9 |
| `layout/prototipo/21-rodada13-config-c-abas.html` | senha | 9 |
| `layout/prototipo/21-rodada13-confirmar-a-barra-de-baixo.html` | senha | 9 |
| `layout/prototipo/21-rodada13-confirmar-b-acompanha.html` | senha | 9 |
| `layout/prototipo/21-rodada13-confirmar-c-faixa-propria.html` | senha | 9 |
| `layout/prototipo/21-rodada13-conta-a-programa.html` | senha | 9 |
| `layout/prototipo/21-rodada13-conta-b-antiga.html` | senha | 9 |
| `layout/prototipo/21-rodada13-conta-c-editor.html` | senha | 9 |
| `layout/prototipo/21-rodada13-convite-a-nada.html` | senha | 9 |
| `layout/prototipo/21-rodada13-convite-b-faixa.html` | senha | 9 |
| `layout/prototipo/21-rodada13-convite-c-bolinha.html` | senha | 9 |
| `layout/prototipo/21-rodada13-giraplica-a-nos-dois.html` | senha | 9 |
| `layout/prototipo/21-rodada13-giraplica-b-so-no-painel.html` | senha | 9 |
| `layout/prototipo/21-rodada13-palavras-a-dois-nomes.html` | senha | 9 |
| `layout/prototipo/21-rodada13-palavras-b-daqui-em-diante.html` | senha | 9 |
| `layout/prototipo/21-rodada13-palavras-c-desta-em-diante.html` | senha | 9 |
| `layout/prototipo/21-rodada13-todas-a-cabecalho.html` | senha | 9 |
| `layout/prototipo/21-rodada13-todas-b-barra-de-baixo.html` | senha | 9 |
| `layout/prototipo/21-rodada13-todas-c-no-alto.html` | senha | 9 |
| `layout/prototipo/3-miniaturas-opcao-1.html` | xox | 1 |
| `layout/prototipo/3-miniaturas-opcao-2.html` | xox | 1 |
| `layout/prototipo/3-miniaturas-opcao-3.html` | xox | 1 |
| `layout/prototipo/4-todas-as-paginas-opcao-1.html` | xox | 1 |
| `layout/prototipo/4-todas-as-paginas-opcao-2.html` | xox | 1 |
| `layout/prototipo/4-todas-as-paginas-opcao-3.html` | xox | 1 |
| `layout/prototipo/5-conferir-opcao-1.html` | xox | 1 |
| `layout/prototipo/5-conferir-opcao-2.html` | xox | 1 |
| `layout/prototipo/5-conferir-opcao-3.html` | xox | 1 |
| `layout/prototipo/6-automatico-completo-opcao-1.html` | xox | 1 |
| `layout/prototipo/6-automatico-completo-opcao-2.html` | xox | 1 |
| `layout/prototipo/7-paineis-da-direita-opcao-1.html` | xox | 1 |
| `layout/prototipo/7-paineis-da-direita-opcao-2.html` | xox | 1 |
| `layout/prototipo/7-paineis-da-direita-opcao-3.html` | xox | 1 |
| `layout/prototipo/8-novo-automatico.html` | xox | 1 |
| `layout/prototipo/8-novo-conferir.html` | xox | 1 |
| `layout/prototipo/8-novo-miniaturas.html` | xox | 1 |
| `layout/prototipo/8-novo-tela-inicial.html` | xox | 1 |
| `layout/prototipo/8-novo-todas-as-paginas.html` | xox | 1 |
| `layout/prototipo/9-padrao-A-simples.html` | xox | 1 |
| `layout/prototipo/9-padrao-B-completo.html` | xox | 1 |
| `layout/prototipo/9-padrao-C-pergunta.html` | xox | 1 |
| `layout/rodada10-escolhas.json` | senha | 1 |
| `layout/rodada11-escolhas.json` | senha | 1 |
| `layout/rodada12b-escolhas.json` | senha | 2 |
| `layout/rodada8-escolhas.json` | senha | 1 |
| `referencias-layout/Claude outputs/ABRA-AQUI (05-10 com paineis da direita).html` | xox | 1 |
| `referencias-layout/Claude outputs/ABRA-AQUI (05-10 rodada 2).html` | xox | 1 |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/Plano de layout (rascunho).md` | senha | 6 |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/0-mapa-das-partes.html` | xox | 1 |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/1-area-de-trabalho-opcao-1.html` | xox | 1 |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/1-area-de-trabalho-opcao-2.html` | xox | 1 |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/2-tela-inicial-opcao-1.html` | xox | 1 |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/2-tela-inicial-opcao-2.html` | xox | 1 |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/2-tela-inicial-opcao-3.html` | xox | 1 |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/3-miniaturas-opcao-1.html` | xox | 1 |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/3-miniaturas-opcao-2.html` | xox | 1 |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/3-miniaturas-opcao-3.html` | xox | 1 |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/4-todas-as-paginas-opcao-1.html` | xox | 1 |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/4-todas-as-paginas-opcao-2.html` | xox | 1 |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/4-todas-as-paginas-opcao-3.html` | xox | 1 |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/5-conferir-opcao-1.html` | xox | 1 |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/5-conferir-opcao-2.html` | xox | 1 |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/5-conferir-opcao-3.html` | xox | 1 |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/6-automatico-completo-opcao-1.html` | xox | 1 |
| `referencias-layout/Claude outputs/layout-editor-de-impressao.zip -> layout/prototipo/6-automatico-completo-opcao-2.html` | xox | 1 |
