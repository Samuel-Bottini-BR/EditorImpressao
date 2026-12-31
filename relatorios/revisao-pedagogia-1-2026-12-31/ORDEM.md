# ORDEM DE SERVIÇO — Revisar, página por página, o livro "Dicionário de pedagogia e puericultura", volume I, de Mário Ferreira dos Santos

Montada pela gerente em 31/12/2026 (D-1162).

**De onde vem.** Este livro foi editado por dois agentes e gravado em 31/12 em
`D:\Livros para imprimir\Mário Ferreira dos Santos\Dicionário de pedagogia e puericultura\Volume I\Dicionário de pedagogia e puericultura - Volume I.pdf`
(256 páginas; origem MFS-018, 130 folhas de duas páginas; 1ª edição, janeiro de 1965; volume I, verbetes de A a G, o único da planilha). **Não é
xerox em preto e branco como os outros:** é uma foto do livro em tons de cinza, de 200 pontos por polegada, com 8 páginas de fotografia.
Quem editou diz: tirou a capa de pano (as duas metades da folha 1), a metade em branco da folha 2 e a da 130; as páginas em branco são a 2, 26, 90 e
102, de outro tamanho; vai da página impressa 9 à 252, mais as 8 de fotografia, sem número (61, 62, 79, 80, 129, 130, 147 e 148 do PDF), em tons de
cinza; cortou à mão 30 páginas, entre elas a 101 e a 252, em que o corte automático tinha comido o número impresso; na 195 (impressa 191) um dono
refez à caneta as palavras de um rasgo; há fita colada e rabisco na folha de rosto; o Endireitar tinha entortado 3 graus a 130 (uma das
fotografias), acertada com "deixar como veio"; todas as páginas têm 15,0 x 20,6 cm, fora as em branco.

**As 30 páginas em cinza.** Perto da lombada a foto está escura e fora de foco, e ali o Preto e branco entupia a letra. O Samuel, em 31/12: "o texto
nunca pode sair menos legivel do que era antes de passar pela edição" (D-1199); e, entre só estas 30 em cinza ou o livro inteiro: "A", só as 30
(D-1200). São a 5, 6, 13, 15, 17, 29, 31, 33, 45, 87, 146, 158, 160, 162, 172, 174, 176, 178, 192, 196, 198, 204, 206, 208, 210, 212, 224, 226, 238
e 242. **A regra D-1199 vale para o livro inteiro:** compare a letra de cada página com a foto, de perto, e procure páginas em Preto e branco em
que a letra saiu pior que na foto e que ninguém viu. O papel levemente cinza dessas 30 e o pedaço que já é borrado na foto são esperados: não
são erro.
Confira tudo por
conta própria, e veja se o corte, à mão ou automático, tirou algo do texto. Os caminhos de origem estão em
`D:\Livros para imprimir\registro_edicao.csv` (só essa coluna no começo; o resto do registro, no fim, para comparar). O Samuel, em
24/12, a abrir um revisor para cada livro que ficar pronto, um de cada vez, sem perguntar de novo: "1 - sim" (D-1162). Procure aqui também os erros que os revisores
anteriores acharam: folhas fotografadas duas vezes, cabeçalho mais baixo nas páginas curtas, texto mais alto nas aberturas e nas páginas
com o número do caderno no pé, o número do caderno que some, as duas páginas de frente em alturas diferentes, as duas juntas fora da
altura do resto do livro, a sujeirinha solta que tira o texto do lugar, páginas em branco de outro tamanho, o risco da lombada, o número
da página cortado ou sumido, o título de abertura que some, e a folha dividida fora da dobra (o texto sai do lugar para o lado; o
`linha_da_divisao.py` do revisor de Sociologia e Ética acha essas folhas).

**Outros agentes trabalham no computador ao mesmo tempo**, e a memória é pouca: faça as imagens aos poucos, não o livro inteiro de uma vez.
O registro pode ganhar linhas de outros livros enquanto você lê.

**A cópia de trabalho desta ordem é leve** (o Samuel, 26/12: "usando uma copia do programa para cada agente, isso não precisa",
D-1169): ela não traz as pastas antigas `relatorios/` e `historico/`, só a sua pasta de relatório. O que o Guia de leitura cita e não
está nela, leia com a ferramenta de ler na pasta principal, `D:\programas\EditorImpressao\` (os caminhos que começam por
`.claude/worktrees/` também são de lá). Não troque o que a cópia traz (nenhum `git sparse-checkout`).

**Você não fez esse trabalho e procura erros nele, olhando de verdade cada página.** Não acredite no diário nem no registro do
agente da edição. **Você só lê:** não conserta, não regrava e não apaga nenhum livro.

## Passo do plano
Teste de uso da versão de teste nos livros da planilha (D-1097, D-1098), terceira rodada: revisão de um livro editado.

## O objetivo
Cada página do PDF editado olhada a olho, ao lado da mesma página do original, cada erro anotado com print, livro e página, e as
notas de como revisou, para a skill dos revisores.

## Onde mora
- O PDF editado e o original, nos caminhos acima e no `registro_edicao.csv` (só se leem).
- O que o agente da edição disse do livro (para comparar no fim, não para acreditar): `.claude/worktrees/edicao-livros-3-continuacao4/relatorios/edicao-livros-2026-12-23/diario.md`
  (da linha 893 em diante) e `.claude/worktrees/pedagogia-1-paginas-borradas/relatorios/pedagogia-1-paginas-borradas-2026-12-31/diario.md` (as 30 páginas).
- Os programas de conferir que o agente da edição fez (pode usar, copiando para a sua pasta):
  `.claude/worktrees/edicao-livros-3/relatorios/edicao-livros-2026-12-23/programas/` (`perdas.py`, `numeracao.py`, `riscas.py`,
  `folha_de_contato.py`, `legibilidade.py`). Eles ajudam; não substituem olhar cada página.

## Todas as cópias conhecidas
Não é conserto. O que já se sabe que acontece nestes livros (anote se confirmar, mas procure os outros): número da página e
cabeçalho que somem com o corte; fio ou sombra da lombada que fica; página em branco ou deitada de outro tamanho; página amarela;
página repetida ou faltando; folha dobrável repetida; sombra que já cobria o fim das linhas no scan (ver a skill `editar-livros`,
seções 6 e 7).

## Pode mexer
- `novo:relatorios/revisao-pedagogia-1-2026-12-31/erros.md`
- `novo:relatorios/revisao-pedagogia-1-2026-12-31/erros.html`
- `novo:relatorios/revisao-pedagogia-1-2026-12-31/erros.pdf`
- `novo:relatorios/revisao-pedagogia-1-2026-12-31/ONDE-PAREI.md`
- `novo:relatorios/revisao-pedagogia-1-2026-12-31/notas-para-a-skill-do-revisor.md`
- `novo:relatorios/revisao-pedagogia-1-2026-12-31/notas-para-a-skill-do-revisor.html`
- `novo:relatorios/revisao-pedagogia-1-2026-12-31/notas-para-a-skill-do-revisor.pdf`
- `novo:relatorios/revisao-pedagogia-1-2026-12-31/prints/` — o print de cada erro, com o original ao lado
- `novo:relatorios/revisao-pedagogia-1-2026-12-31/programas/` — os seus programas de montar as imagens das páginas

## Não pode mexer
1. **O programa.** Nenhuma linha de nenhum arquivo do programa.
2. **Os livros.** Os PDFs editados em `D:\Livros para imprimir\`, o registro e os originais do acervo só se leem; nada é regravado
   nem apagado.
3. **O trabalho do agente da edição.** Nem a cópia `.claude/worktrees/edicao-livros-3-continuacao5`, nem o ramo dele (ele está trabalhando ali agora, noutro livro).
4. **O computador do Samuel.** Nenhuma janela, caixa ou aviso na tela dele; nenhum programa dele fechado. Não apague nada fora da
   pasta do projeto: imagens de trabalho ficam numa pasta sua, e você diz onde.
5. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`, `regras_dos_agentes/`, `ganchos/`. Nenhum
   `git config`, nenhuma junção de ramos, nenhum outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** texto | print
- Na partida, ninguém além do agente da edição olhou este livro. Na entrega, a lista das páginas olhadas (todas, de 1 ao fim, cada
  uma "certa" ou o erro) e cada erro com o seu print, a página editada ao lado da original. Cada imagem é aberta e olhada antes de
  entrar no relatório (D-1003).

## O que o Samuel vê
Nada muda no programa nem no livro. Ele recebe o relatório `erros`, curto: no alto, quantos erros; depois, cada erro com o print, a
página e o que se vê, e se é defeito do programa, efeito de uma escolha de quem editou, ou do próprio scan. E as notas para a skill
dos revisores: como revisou, quanto tempo levou, o que achou neste tipo de livro e o que o próximo revisor precisa saber.

## Cabeçalho
- **Papel do agente:** pesquisador
- **Tipo de serviço:** investigacao
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\revisao-pedagogia-1`
- **Ramo:** `revisao-pedagogia-1-2026-12-31`
- **Commit de partida:** `2d8110f1`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1162: Chat 24/12, à pergunta "Abro um revisor para cada livro que ficar pronto, um de cada vez, sem perguntar de novo?" (depois de "e os pedidos para os conferentes? ele vai refazer toda vez? pode ser que trave nisso tambem"): "1 - sim"
- D-1199: Chat 31/12, vendo a foto das 30 páginas borradas do Dicionário de pedagogia, volume I: "a letra está muito mais letivel no antes" · "você testou mais de um tipo de preto e branco?" · "pode colocar isso como aprendizado da skil, o texto nunca pode sair menos legivel do que era antes de passar pela edição."
- D-1200: Chat 31/12, depois de "que jeito novo?", "quantas paginas o dicionario tem?" e "porque não faz o livro inteiro assim? me mostra uma pagina que não está borrada para eu decidir antes", vendo a página 100 dos três jeitos, à escolha entre A (só as 30 páginas borradas em cinza), B (o livro inteiro em cinza) e imprimir as duas para comparar: "A"
- D-1169: Chat 26/12, item 18 da mesma lista (continuar a edição dos livros): "18 - eu quero mudar o modo como é feito a edição, usando uma copia do programa para cada agente, isso não precisa."
- D-1151: Chat 24/12, à pergunta 1 da terceira rodada da edição (livros de 150 pontos do Mário, duas páginas por folha: sobra um fio da sombra da lombada em ~30 páginas de cada livro; A, acertar à mão; B, deixar o fio): "pode deixar o risco, mas faz em um tirar a mão para eu ver como fica e anota tudo qual o metodo que ele usou no aplicativo e se achou algum problema no app, todo aquele esquema."
- D-1150: Chat 24/12, depois de saber que os três livros da terceira rodada só foram revistos pelo agente que editou: "pode botar um agente para revisar- agente poderia pensar em uma skill de revisor né, é bom esses revisores começarem anotar as coisas como fizeram para proximos revisores e sobre tipos de livros, como fizemos na skill de editar livros, o mesmo esquema."
- D-1135: Chat 23/12: "3-  quando esse conferente for conferir eu quero que ele anote quantos tokens gastou para analisar cada livro"
- D-1097: Chat 21/12 · "Pronto. Entrada do Editor - Lulio e Mario Ferreira.xlsx — está no chat e também em D:\programas\Biblioteca Digital\Listas para impressao\. Gravei um .csv igual na mesma pasta, caso o Claude Code prefira. Eu acabei de fazer uma lista de livros que eu quero editar com editor de impressão, quero que você pegue um de cada autor e faça uma edição para eu ver como fica, durante a edição verifique problemas no programa. queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-1106: Chat 22/12, com três prints (a última página do "Filosofia concreta, vol. 3", do Mário; a folha de rosto do "Obres de Ramon Lull, Volum III" e a do "Libre de Contemplació, Tom II", do mesmo PDF): "eu vou querer continuar a criação da skill, eu só tenho uma duvida  que tem que ser esclarecida na skill, quando o livro tem varios tomos ou quando ele não está terminado ela tem que avisar, ou quando tem partes faltando. print 1 - o livro acaba ali mesmo? print 2 e 3 -  Num diz volume 3 e outro diz tom 2 porque? tem mais de um tomo? quando for fazer um livro e tiver mais de um tomo tem que pensar nisso, pois eu preciso saber. quando for editar esse livro que tem mais de um tomo tem que deixar ele organizado. segundo os livros editados vão ser colocados em uma pasta lá na biblioteca digital - e dentro um subpasta com nome do autor e uma pasta para cada livro quando ele tiver mais de um tomo, se tiver mais de um volume também coloque uma pasta para cada volume, entendeu? Meu plano é editar todos os livros do Mario e do Luliu para enviar para o kaique hoje."
- D-1111: Chat 22/12: "ele não tem colocado a margem né? tem que colocar a margem e já montar o caderno também" · depois de saber que a margem já foi posta ("Margens iguais", 10 mm dos lados e 5 mm em cima e embaixo) e que o caderno não foi montado, e da proposta (A4 deitada com duas páginas de cada lado, cadernos de 20 páginas, margem de 1 cm de onde a impressora imprime; guardar o livro editado e o arquivo de imprimir), à pergunta "Fica assim?": "vamos deixar sem montar caderno então por enquanto"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- O objetivo da edição: "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade" (D-1097).
- Margens sim, cadernos não (D-1111); os avisos de tomo, volume e partes faltando (D-1106).
- Um revisor por livro, e a gerente anota os tokens de cada um (D-1135, D-1162).

## Erros possíveis deste serviço
- E10: Dá como feito o que não conferiu (a tela mostra o que o programa anotou)
- E14: A conferência acredita no que o próprio conferido escreve
- E16: Falso alarme da conferência
- E20: Comando que mexe no que é seu (pastas, cópias, git)
- E21: Janela ou caixa na sua tela, ou programa seu fechado
- E22: Agente abrindo agente, ou agentes demais no computador
- E23: Trabalho perdido: sem guardar, o agente parou no meio
- E24: Relatório ou pergunta que você não entendeu
- E25: Pergunta sem prova, ou print que não prova o que o texto diz
- E26: Exemplo ou teste com a página errada (lombada, folha sem dividir, caminho pela metade)
- E27: Pergunta repetida, ou "como você escolheu" sobre o que você não escolheu
- E28: Palavra de dentro (código, número de decisão, nome de etapa) na tela ou na pergunta
- E29: O escrito não bate com o que o programa faz
- E30: A gerente aceitou sem conferir
- C0-ag-1: O agente não leu inteira a leitura obrigatória da ordem
- C0-ger-1: A ordem pediu a coisa errada, ou o resumo para você deixou parte de fora
- C2-conf-1: Quem confere caça truque de propósito em vez de erro
- C2-conf-2: Quem confere dá como conferido sem prova
- C2-ger-1: Volta de conserto aberta com o "sim" de outra ordem, sem o "pode" próprio

## Guia de leitura
- `.claude/agents/pesquisador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- A ordem da edição (`relatorios/edicao-livros-2026-12-23/ORDEM.md`).
- `relatorios/conferencia-tres-livros-2026-12-22/ORDEM.md` (como foi a primeira revisão, de 22/12) e o relatório dela,
  `.claude/worktrees/conferencia-tres-livros/relatorios/conferencia-tres-livros-2026-12-22/erros.md`.
- As skills revisar-livros (versão 3, 26/12), editar-livros, conferir-testes-visuais e perguntar-ao-samuel.
- As notas e os erros dos revisores anteriores (`notas-para-a-skill-do-revisor.md`, `erros.md`, `programas/`):
  `.claude/worktrees/revisao-historia-cultura-3/relatorios/revisao-historia-cultura-3-2026-12-31/` (o mais novo, com todos os programas),
  `.claude/worktrees/revisao-historia-cultura-2/relatorios/revisao-historia-cultura-2-2026-12-31/` (xerox em preto e branco),
  `.claude/worktrees/revisao-historia-cultura-1/relatorios/revisao-historia-cultura-1-2026-12-31/` (xerox em preto e branco),
  `.claude/worktrees/revisao-convite/relatorios/revisao-convite-2026-12-31/` (xerox em preto e branco),
  `.claude/worktrees/revisao-cosmovisao/relatorios/revisao-cosmovisao-2026-12-31/` (xerox em preto e branco),
  `.claude/worktrees/revisao-metodos-logicos-3/relatorios/revisao-metodos-logicos-3-2026-12-31/` (xerox em preto e branco),
  `.claude/worktrees/revisao-metodos-logicos-2/relatorios/revisao-metodos-logicos-2-2026-12-31/` (xerox em preto e branco),
  `.claude/worktrees/revisao-metodos-logicos-1/relatorios/revisao-metodos-logicos-1-2026-12-31/` (xerox em preto e branco),
  `.claude/worktrees/revisao-paginas-varias/relatorios/revisao-paginas-varias-2026-12-31/` (xerox em preto e branco),
  `.claude/worktrees/revisao-simbolica/relatorios/revisao-simbolica-2026-12-31/` (xerox em preto e branco),
  `.claude/worktrees/revisao-economia-2/relatorios/revisao-economia-2-2026-12-31/` (xerox em preto e branco),
  `.claude/worktrees/revisao-economia-1/relatorios/revisao-economia-1-2026-12-31/` (xerox em preto e branco),
  `.claude/worktrees/revisao-teoria-conhecimento/relatorios/revisao-teoria-conhecimento-2026-12-31/` (xerox em preto e branco),
  `.claude/worktrees/revisao-sociologia-etica/relatorios/revisao-sociologia-etica-2026-12-31/` (xerox em preto e branco),
  `.claude/worktrees/revisao-praticas-oratoria/relatorios/revisao-praticas-oratoria-2026-12-31/` (xerox em preto e branco),
  `.claude/worktrees/revisao-psicologia/relatorios/revisao-psicologia-2026-12-31/` (xerox em preto e branco),
  `.claude/worktrees/revisao-homem-infinito/relatorios/revisao-homem-infinito-2026-12-26/` (xerox em preto e branco: use o
  `cabecalho.py`, que compara cada página com o livro todo, e o `quais_a_mao.py`),
  `.claude/worktrees/revisao-problema-social/relatorios/revisao-problema-social-2026-12-26/`,
  `.claude/worktrees/revisao-noologia-geral/relatorios/revisao-noologia-geral-2026-12-26/`,
  `.claude/worktrees/revisao-filosofia-crise/relatorios/revisao-filosofia-crise-2026-12-26/`,
  `.claude/worktrees/revisao-oratoria/relatorios/revisao-oratoria-2026-12-26/`,
  `.claude/worktrees/revisao-temas-sociais/relatorios/revisao-temas-sociais-2026-12-26/` e
  `.claude/worktrees/revisao-sabedoria-ser-nada/relatorios/revisao-sabedoria-ser-nada-2026-12-24/` (os mais recentes, ainda fora da
  skill), `.claude/worktrees/revisao-aristoteles-mutacoes/relatorios/revisao-aristoteles-mutacoes-2026-12-24/` e
  `.claude/worktrees/revisao-filosofia-concreta-2/relatorios/revisao-filosofia-concreta-2-2026-12-24/`.

## Tamanho da conferência
Curta: a gerente abre uma amostra dos prints e leva ao Samuel.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um; dentro do item 1, um commit a cada 50 páginas olhadas, com o ONDE-PAREI
  dizendo até onde chegou. Em todo item vale: dúvida, ou coisa que esta ordem não responde, pare e devolva a pergunta à gerente
  (D-1017). Se a sua conversa estiver ficando cheia, pare num commit com o ONDE-PAREI em dia e avise a gerente.
  1. **Olhar as 256 páginas.** Faça uma imagem para cada página do PDF editado, com a mesma página do original ao lado, num tamanho
     em que a letra se lê; abra cada imagem, uma por uma, e olhe. Ache no original a página correspondente de cada uma (o editado
     pode ter tirado páginas). Anote cada erro com o print. Olhe também se alguma página do original que é do livro ficou de fora.
     Está pronto quando: as 256 páginas estão olhadas, cada uma com a sua linha nas notas ("certa" ou o erro).
  2. **As notas para a skill dos revisores.** Em `notas-para-a-skill-do-revisor`, nos três formatos, com `relatorio.gravar`: como você revisou (passo a passo, os programas
     que usou e onde eles erraram), quanto tempo levou, o que achou neste tipo de livro, o que o programa e quem edita costumam
     errar nele, e o que o próximo revisor precisa saber. Cada nota com o livro e a página de onde veio.
     Está pronto quando: o arquivo existe, com essas partes.
  3. **O relatório.** `erros` nos três formatos, com `relatorio.gravar`, no jeito da skill `perguntar-ao-samuel`: curto, sem
     palavra de dentro, com os prints dos erros; compare no fim com o que o agente da edição disse (o que ele achou e o que deixou
     passar); e o ONDE-PAREI com o formulário da entrega.
     Está pronto quando: os três arquivos existem e o PDF abre.
- **Resumo:** um revisor que não editou o livro olha, uma por uma, as 256 páginas, cada uma ao lado da página do original, anota
  cada erro com print, e escreve como revisou, para a skill dos revisores. Não conserta nem apaga nada.
- **Sim do Samuel:** D-1162

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega; o relatório `erros` nos três formatos; as notas para a skill dos revisores;
"Perguntas para o Samuel" vazia (ou o trabalho parado nela). Commit "Item N do plano: ..." a cada item e push no ramo
`revisao-pedagogia-1-2026-12-31`.

**Pode:** 31/12/2026 — D-1162 — texto 94c20ec407cf — selo 3357244abf7b
**Aberta:** 31/12/2026 14:59 — selo 5fa07f996add
**Entregue:** 31/12/2026 — commit de2adff336f78757cff392a86284a18027cdfc01 — selo fbcd525382dd
