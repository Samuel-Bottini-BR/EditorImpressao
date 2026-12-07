# ORDEM DE SERVIÇO — Conferência da volta 4 da lista enxuta (passo 2)

Montada pela gerente em 07/12/2026. Cada conferência é um serviço próprio, com resumo ao Samuel e "pode" dele (D-926).
Só conferência: nada se conserta. Guardada na pasta do trabalho (D-936).

## Continua a ordem
`relatorios/construcao-2026-12-01/passo2-enxuto/ORDEM-volta4.md` (o mesmo trabalho: a lista enxuta). Entregue em `19154d13`,
no ramo `passo2-enxuto-volta4-2026-12-07`. A gerente conferiu a entrega antes desta ordem: desde a partida `b74f0799`, só
mudaram `lista-enxuta.md`, `lista-enxuta.html` e `ONDE-PAREI.md` (o `.pdf` fica fora do git), em 6 commits, sem nenhuma
junção. Não foi juntada, de propósito (D-935, D-945). Esta conferência divide com ela só a pasta do relatório; cópia e
ramo são próprios.

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`) — conferência da volta 4 da investigação, antes do "sim" à lista.

## O objetivo
Dizer se o relatório corrigido é verdadeiro e completo: "PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO", com os achados.

## Onde mora
`relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.md` e `ONDE-PAREI.md` (seção "Volta 4"), na ponta `19154d13`.
Código citado: `regras_dos_agentes/ordem.py` e `.claude/settings.json` em `18e37637`. Esta ordem e o Livro: na pasta
principal, só leitura.

## Todas as cópias conhecidas
Não se aplica: nenhum código muda.

## Pode mexer
- `relatorios/construcao-2026-12-01/passo2-enxuto/conferencia-volta4.md` (novo), na cópia do conferente.

## Não pode mexer
Todo o resto. Em especial:
- o relatório conferido (`lista-enxuta.*`), o `ONDE-PAREI.md` e as conferências das voltas anteriores;
- as ordens; o Livro; o ramo e a cópia do passo 2 (só `git show 18e37637:<arquivo>`); a Central; a tabela de erros;
- nenhum teste rodado; nenhum `git config`; nenhuma junção de ramos (D-930);
- nada apagado, nem o que o conferente criar fora do projeto; nenhuma janela na tela do Samuel; nenhum outro agente.

## Prova que falha antes e passa depois
**Você caça erros, não truques de propósito.** O que você procura são erros do relatório (conta errada, citação que não
bate, achado sem conserto, resposta do Samuel mal aplicada) e erros da tabela de erros que a lista deixe de pegar. Não
procure jeitos de enganar a trava de propósito: isso não é achado desta conferência (D-924, D-934). Se achar trapaça de
propósito na entrega desta volta, isso sim é achado (D-925).

Nenhum código muda. O conferente refaz, por conta dele:
1. **Cada linha da Tabela 35 (os 9 achados da conferência da volta 3):** o que ela diz que mudou está mesmo no relatório
   e resolve o achado, sem trocar um defeito por outro.
2. **A Tabela 36 (a D-945):** o relatório cumpre as palavras do Samuel, sem acrescentar nem tirar. Em especial: a herança
   de arquivos vale para código; a parada continuada com "Continua a ordem"; só um mexe por vez; nada juntado antes da
   conferência.
3. **Os três casos da Tabela 37, refeitos por leitura:** a volta de um conserto em `core/filtros.py`, o agente novo que
   continua uma parada (com as variantes a, b e c) e as duas filhas ao mesmo tempo. E que nenhuma célula da conferência
   14 nas quatro ordens reais (Tabelas 33 e 34) mudou.
4. **A marca "Entregue" com selo (M-v3-3):** o selo faz o que o relatório diz (só a função da entrega o calcula; a marca
   à mão é recusada); o que a trava vê e não vê do fim do agente está dito com todas as letras.
5. **O começo da trava sem o `-S` (P-v3-6):** a leitura do `.claude/settings.json` como JSON acha mesmo `c74b9294` no ramo
   parado, e o caso de `9462cd36` está certo.
6. **Os achados a mais do agente:** a conferência 9 recusando a ordem sem "Continua a ordem" cuja partida não está no ramo
   único; refazer a 17, a 18 e a 19 no ramo da parada. São consequência das palavras do Samuel, ou escolha que devia ser
   pergunta? Antes de dizer "devia ser pergunta", procurar no Livro (D-001 a D-947).
7. **Citar pelo número (P-v3-5) e a D-947 (07/12, depois da entrega):** o Samuel decidiu que a citação de cada seção e
   tabela fica num bloco que abre e fecha na aba da Central, fechado, cada número escrito um por um. O relatório ainda
   não sabe disso: diga o que nele precisa mudar para cumprir a D-947 (isso vai para a próxima volta; não é defeito da
   volta 4).
8. **O escrito:** o Resumo, as seções 1 a 8 e as Tabelas 1 a 37 numerados sem buraco, no `.md` e no `.html`; o que for
   dedução está dito como dedução; nenhuma frase afirma o que não foi conferido; nenhuma pergunta repetida.

## O que o Samuel vê
Nada no programa. Depois desta conferência, a gerente leva o resultado ao Samuel; se faltar só a D-947 e coisa pequena,
uma volta 5 curta, com "pode" próprio.

## Cabeçalho
- **Papel do agente:** `verificador` (novo; não fez nem conferiu nada do passo 2).
- **Tipo de serviço:** investigacao (o tipo do trabalho conferido, D-937).
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\passo2-enxuto-volta4-conferencia` (criada pela gerente
  em 07/12/2026, depois do "pode").
- **Ramo:** `passo2-enxuto-volta4-conferencia-2026-12-07`, saindo da ponta da volta 4.
- **Commit de partida:** `19154d13`.
- **Modelo e esforço:** Opus 5.5, esforço médio (conferir, D-897).

## Decisões
- **D-945** (Samuel, 07/12): quem continua uma ordem entregue ou parada herda os arquivos dela, código também, e parte do
  ramo dela; "e os que não terminaram ainda mas precisam continuar com outro agente?" · "ok" (a linha inteira no Livro).
- **D-947** (Samuel, 07/12): "Essa lista pode ser uma informação oculta com dropdows que eu abro e leio se quiser
  conferir, mas não fica explicito na resposta, mas fica em um dropdowns dentro daquela leitura."
- **D-935 a D-939** (07/12), **D-929 a D-932** (03/12): as linhas inteiras no Livro.
- **D-897** (30/11), **D-918**, **D-925**, **D-926**, **D-928**, **D-934**: como na ordem da conferência da volta 3.

## O que já está escolhido e testado
A tabela dos 34 erros (D-920, D-921); as respostas de 03/12 e de 07/12 (D-929 a D-932, D-935 a D-939, D-945, D-947).

## Erros possíveis deste serviço
Pelo programa da tabela (tipo investigacao, a pasta do relatório): E10, E20, E21, E22, E23, E24, E25, E26, E27, E28, E29,
E30, C0-ag-1, C0-ger-1. Mais os quatro erros de quem confere (D-937), ainda fora da tabela: caçar truque em vez de erro;
acreditar no conferido; falso alarme; dar como conferido sem prova.

## Guia de leitura
1. Esta ordem e a ordem continuada (`passo2-enxuto/ORDEM-volta4.md`), inteiras, na pasta principal.
2. `.claude/agents/verificador.md` inteiro; `CLAUDE.md` inteiro; `memoria/INDICE.md`.
3. Na ponta `19154d13`: `lista-enxuta.md` e `ONDE-PAREI.md`, inteiros; `conferencia-volta3.md`, inteiro.
4. `regras_dos_agentes/ordem.py` e `.claude/settings.json` em `18e37637`: os trechos que cada prova pede.
5. No Livro (`docs/plano/DECISOES.md`, pasta principal): D-815, D-891, D-897, D-907, D-917 a D-947, as linhas inteiras.
**Prova de leitura:** no começo do `conferencia-volta4.md`, arquivo por arquivo, com quantas linhas leu.

## Tamanho da conferência
Curta, do tamanho da mudança: as provas 1 a 8 acima.

## Plano
**Completo:** ler → provas 1 a 8 → `conferencia-volta4.md` → commit e push no ramo próprio → entrega.
**Resumo (para o Samuel):** um conferente novo confere se os 9 problemas e a sua resposta sobre continuar ordens entraram
de verdade no relatório, refaz os três casos novos e diz o que falta para cumprir o bloco que abre e fecha na Central.
**Crítica do plano:** não se aplica: é conferência.
**"Sim" do Samuel:** D-948 (07/12, à pergunta "Posso abrir o conferente?"): "ok".

## Entrega
`conferencia-volta4.md` e a resposta à gerente: o veredito em uma frase; prova por prova; os achados (grave, médio ou
pequeno), sem consertar; o que muda para a D-947; o que não conseguiu conferir; o hash do último commit; as pastas
deixadas fora do projeto.
