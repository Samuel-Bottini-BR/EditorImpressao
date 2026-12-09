# ORDEM DE SERVIÇO — Conferência das regras ambíguas

Montada pela gerente em 08/12/2026. "Pode" do Samuel: D-986 ("eu quero que pode um conferente para ver as regras
ambiguas").

## Passo do plano
Construção (`docs/plano/CONSTRUCAO-2026-11-30.md`), entre o passo 2 (a trava) e o passo 4 (as skills e o encolhimento das
regras): saber quais regras os agentes podem entender errado antes de elas virarem skill ou trava.

## O objetivo
Ler as regras que os agentes recebem e achar as que podem ser entendidas de mais de um jeito, principalmente no **como
provar que fez**. Caso que originou (08/12): a frase "Rode o teste no código de antes do conserto (commit X). Ele tem que
falhar. Copie a saída." Ela pode ser lida de dois jeitos: o arquivo do teste novo nem existe no código de antes, então o
agente pode rodar "o teste", não achar nada e dizer que falhou. O Samuel: "como tu sabe que ele entendeu certo isso
daqui?" · "Será que todas as nossas regras são ambiguas ou pelo menos a maior parte?"

## Onde mora
- `CLAUDE.md` (inteiro)
- `.claude/agents/implementador.md`, `verificador.md`, `pesquisador.md`, `layout.md`
- as 7 skills do ramo `skills-2026-12-08` (`70402b19`): `.claude/skills/*/SKILL.md`
- o modelo da ordem de serviço, em `docs/plano/CONSTRUCAO-2026-11-30.md` (as seções que descrevem os campos da ordem)
- a trava, no ramo `trava-pecas-2026-12-08` (`6d69b1a3`): `regras_dos_agentes/trava/pecas/*.py` (a cabeça de cada peça
  e as mensagens de recusa: o que ela exige do agente) e `regras_dos_agentes/formulario.py` (o formulário da entrega)
- `memoria/geral/regras-de-trabalho.md`

**As regras estão espalhadas nesses lugares (Samuel, 08/12: "e elas estão em lugares diferentes né, nas travas, nas
skills").** Por isso, além de cada regra sozinha, conferir a **mesma regra nos vários lugares**: se o CLAUDE.md, o
arquivo do agente, a skill e a trava dizem a mesma coisa com palavras que levam a fazer coisas diferentes, isso é
achado (E05). Exemplo de onde procurar: o teste de reversão está no CLAUDE.md §4.7, no `implementador.md`, no
`verificador.md`, na skill de testes e no campo "Prova que falha antes e passa depois" da ordem.

## Todas as cópias conhecidas
Não se aplica (é conferência, não conserto).

## Pode mexer
- `relatorios/construcao-2026-12-01/regras-ambiguas-2026-12-08/conferencia.md` (novo)

## Não pode mexer
Todo o resto: nenhuma regra, skill, agente, Livro, plano, Central ou programa muda. Nenhum `git config`, nenhuma junção
de ramos (D-930), nada apagado (fora do projeto nunca: CLAUDE.md §10.9), nenhuma janela na tela do Samuel, nenhum
outro agente.

## Prova que falha antes e passa depois
Não se aplica (é conferência). A prova é cada achado com a frase literal, o arquivo e a linha, e as duas leituras.

## O que o Samuel vê
Nada muda no programa. Ele recebe a conta (quantas regras foram lidas, quantas são ambíguas) e a lista, e decide uma
por uma.

## Cabeçalho
- **Papel do agente:** verificador (novo)
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\regras-ambiguas`
- **Ramo:** `regras-ambiguas-2026-12-08`
- **Commit de partida:** a ponta do ramo único na hora de abrir
- **Modelo:** Opus 5.5
- **Esforço:** médio

## Decisões
D-986; D-962 e D-963 (as regras viram skill, trava ou teste); D-937 e D-977 (os erros de quem confere); CLAUDE.md §4.7
(teste de reversão), §11.12 e §11.13 (no Livro, `docs/plano/DECISOES.md`, as linhas inteiras).

## O que já está escolhido e testado
A triagem de 27/11 (`relatorios/triagem-das-regras-2026-11-27/`) já deu o destino de cada regra (skill, trava, teste,
permissão). Não se refaz a triagem: confere-se só se o texto de cada regra pode ser entendido de mais de um jeito.

## Erros possíveis deste serviço
Os de quem confere (D-977): caçar truque em vez de erro; dar como conferido sem prova; acreditar no que o texto diz que
faz; falso alarme (chamar de ambígua uma regra que só tem um jeito razoável de ler). E05 (a mesma regra em dois lugares,
com textos diferentes) e E31 (duas regras que se contradizem) também contam como achado.

## Guia de leitura
- `.claude/agents/verificador.md`, `CLAUDE.md`, `memoria/INDICE.md`
- `regras_dos_agentes/erros.json` (a tabela de erros, para ligar cada ambiguidade a um erro que já aconteceu)
- `relatorios/triagem-das-regras-2026-11-27/` (o índice das 158 regras)

## Tamanho da conferência
Completa: todas as regras dos arquivos de "Onde mora".

## Plano
- **Completo:** para cada regra (uma frase ou um item que manda fazer algo), anotar: a frase literal, o arquivo e a
  linha; se dá para entender de mais de um jeito razoável (sim ou não); se sim, as duas leituras e o que dá errado na
  leitura mais fraca (um caso concreto do projeto, quando houver um na tabela de erros ou no histórico); se um programa
  pode conferir a regra sozinho (sim ou não, e como); e uma redação nova, curta, com um exemplo do certo e um do errado.
  Marcar também as regras repetidas com textos diferentes e as que se contradizem.
- **Resumo:** um conferente novo lê as regras dos agentes e acha as que podem ser entendidas errado.
- **Crítica do plano:** não se aplica (é conferência).
- **Sim do Samuel:** D-986

## Entrega
`conferencia.md` na pasta desta ordem, no ramo próprio:
1. no alto, a conta: quantas regras lidas, quantas ambíguas, quantas destas um programa pode conferir;
2. a lista das ambíguas, as mais perigosas primeiro (as que já causaram erro), cada uma com os campos do Plano;
3. as repetidas e as que se contradizem;
4. o que não conseguiu ler ou decidir.
Escrita para o Samuel ler (CLAUDE.md §11.13): português simples, sem código no texto principal; arquivo e linha numa
coluna à parte. Commit e push no ramo próprio.
