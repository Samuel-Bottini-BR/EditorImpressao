# ORDEM DE SERVIÇO — Passo 2, volta 2 (os achados da conferência da trava)

Montada pela gerente em 01/12/2026. A conferência do passo 2 (`passo2/conferencia.md`, `5a4dca80`) deu "NÃO ESTÁ PRONTO"
com 2 graves, 8 médios e 4 pequenos. O escritor da volta 1 não está mais disponível (a conversa anterior acabou quando o
PC desligou): **escritor novo**. **Esforço alto**: a primeira tentativa falhou, e o Samuel escolheu "médio, subindo para
alto se a primeira tentativa falhar" (D-917). Vale tudo o que a `ORDEM-passo2-trava.md` diz, com as diferenças abaixo.
"Sim" do Samuel: "ok" à ordem-mãe (D-917), D-918; D-842 (nenhum achado fica aberto).

## Passo do plano
Passo 2 — a ordem de serviço e a trava, volta 2.

## O objetivo
Consertar cada achado da conferência pela causa e num lugar só (CLAUDE.md §11.12), sem estragar o que já passava.

## Onde mora
Ramo `passo2-trava-2026-12-01` (ponta `5a4dca80`), cópia `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo2`.

## Todas as cópias conhecidas
A regra de "vazio": `formulario.vazio` (usada pela entrega) e a do `ordem.py` (achado P3: duas regras). O jeito de achar o
Python: no `ganchos/pre-commit` e no gancho do `settings.json` (pendência para depois das junções, já dita).

## Dentro
O "Dentro" da ordem-mãe, e mais:
- `regras_dos_agentes/formulario.py`, **só a função de "vazio"** (achados M4 e P3: uma regra só para os dois). Antes de
  mudar, conferir que nenhum ONDE-PAREI de entrega de hoje passa a ser recusado à toa (rodar a conferência da entrega
  nas entregas que existem e dizer o resultado antes e depois); `tests/test_conferencias_formulario.py` não muda (D-605):
  se algum teste antigo quebrar, PARE e avise a gerente.

## Fora
Como na ordem-mãe. Não copia o `.claude/settings.json` para a pasta principal nem para a do usuário; nenhum `git config`;
nenhuma janela; não abre agentes; não grava na Central.

## Prova que falha antes e passa depois
Antes do código, no ONDE-PAREI, achado por achado: a causa, as opções (a mais simples primeiro, D-819) e a escolha.
**Pare depois disso** só se algum conserto pedir arquivo fora do "Dentro" ou mudar teste antigo; senão, siga.
Cada achado ganha um teste que falha no código de `5a4dca80` e passa no novo:
- **G1** (graves): duas ordens com o mesmo arquivo nunca passam juntas, inclusive o caso "ramo da primeira ainda sem
  commit e o ramo único anda um commit". Achar a causa de "ordem aberta" e trocar pela regra certa (o remendo do caso
  "ramo na mesma ponta do ramo único", apontado pelo conferente, sai).
- **G2**: a trava confere os arquivos citados pela ordem **onde eles vão existir**: na cópia de trabalho e no ramo que a
  própria ordem diz (cabeçalho), não na pasta principal. Prova: as ordens de conferência de hoje, no formato novo, passam;
  uma que cita arquivo que não existe nem na cópia nem no ramo continua recusada.
- **M1**: pasta no "Dentro" sem a barra final e com maiúscula trocada conta como arquivo em comum.
- **M2**: as palavras do Samuel conferidas também em parágrafo, não só em item de lista.
- **M3**: o "sim" vale para aquela ordem: a linha do Livro tem de citar o arquivo da ordem (não basta a pasta).
- **M4 / P3**: uma regra de "vazio" só (ver "Dentro"); "Ver acima.", "A fazer.", "Idem.", "pendente", "(vazio)" contam
  como vazio.
- **M5**: na entrega, mudar a ORDEM de outro serviço ou o ONDE-PAREI de outro passo é recusado.
- **M6**: um `update` que mexe só nas perguntas de uma aba da Central não é recusado como resumo incompleto.
- **M7**: a pergunta ao Samuel sobre o ajudante de ler página **sai**: o conferente mostrou que esse ajudante só existe a
  partir do Claude Code 2.1.287 e o PC tem a 2.1.282. Fica uma linha nas ressalvas: "quando o Claude Code for atualizado,
  conferir se o ajudante de ler página é barrado pela trava".
- **M8**: o roteiro da prova final diz como desfazer o passo 5 (a gravação de teste na Central: qual documento, e que a
  gerente o apaga logo depois, com o `delete` do mesmo id); o documento de teste tem id próprio, que não existe hoje.
- **P1**: só contam como citadas as seções escritas no que o Samuel lê na aba (resumo e explicações), não em `origem`.
- **P2**: a entrega vê também arquivo mudado e não guardado em commit (recusa: "guarde tudo antes de entregar").
- **P4**: só anotar no relatório que a cópia da página no git é antiga (não é deste passo atualizar).
Depois: os testes no PC (um arquivo por vez: `test_ordem.py`, `test_ordem_resumo.py`, `test_conferencias_pacote.py`,
`test_conferencias_formulario.py`) e a rodada do GitHub no ramo.

## O que o Samuel vê
Nada no programa do Kaique.

## Cabeçalho
- **Papel do agente:** `implementador` (novo; não fez a volta 1).
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo2`.
- **Ramo:** `passo2-trava-2026-12-01`. **Commit de partida:** `5a4dca80`.
- **Modelo e esforço:** Opus 5.5, **esforço alto** (D-917: a primeira tentativa falhou).

## Decisões
As da ordem-mãe; D-918; D-917; D-815; D-842; D-605; CLAUDE.md §11.12.

## O que já está escolhido e testado
Os 124 testes de `test_ordem.py` e `test_ordem_resumo.py` que passam hoje; o pacote e o formulário
(`test_conferencias_pacote.py`, `test_conferencias_formulario.py`).

## Erros possíveis deste serviço
E07 (o remendo do G1), E05 (duas regras de vazio), E14, E15 (os vizinhos que passavam), E16 (M6), E17, E10, E12, E20,
E21, E22, E23.

## Guia de leitura
1. Esta ordem. 2. `ORDEM-passo2-trava.md`. 3. `.claude/agents/implementador.md`. 4. `CLAUDE.md` inteiro.
5. `memoria/INDICE.md`. 6. `passo2/conferencia.md` inteiro. 7. `passo2/ONDE-PAREI.md` do escritor da volta 1, inteiro.
8. `regras_dos_agentes/ordem.py`, `tests/test_ordem.py`, `tests/test_ordem_resumo.py`, `regras_dos_agentes/formulario.py`
(a função de vazio e quem a chama).
**Prova de leitura:** no começo da seção "Volta 2" do ONDE-PAREI.

## Tamanho da conferência
Completa outra vez (os graves mexem no coração da trava): verificador novo.

## Plano
**Completo:** ler → causas e escolhas no ONDE-PAREI → testes que falham antes → consertos → testes no PC → GitHub →
Entrega achado por achado.
**Resumo (para o Samuel):** um agente novo, com mais esforço, conserta os furos que o conferente achou na trava (o mais
sério: dois agentes podiam pegar o mesmo arquivo).
**Crítica:** não se aplica. **"Sim" do Samuel:** "ok" à ordem-mãe; esforço alto pela regra que ele escolheu (D-917).

## Entrega
Na seção "Volta 2" do ONDE-PAREI e na resposta à gerente: achado por achado, a causa, o conserto e a prova (falhou
antes / passa agora); a rodada do GitHub; o que não conseguiu.
