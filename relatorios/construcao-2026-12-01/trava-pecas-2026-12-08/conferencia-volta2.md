# Conferência da volta 2 da trava em peças (08/12/2026, noite)

Conferente novo (verificador), pela ordem `ORDEM-conferencia-volta2.md` desta pasta, com o "pode" D-980. Conferido: o
ramo `trava-pecas-2026-12-08`, ponta `6d69b1a3`, contra a primeira conferência (`6359f15a`, os 15 achados) e a receita
(`80f69ee6`). Não critiquei a receita (D-968). Caço erro, não truque (D-934). Os testes novos foram rodados também no
código de antes (`1354458c`), numa cópia no rascunho.

## Veredito

**NÃO ESTÁ PRONTO, por pouco.** Catorze dos 15 achados estão consertados na causa e num lugar só (um deles, o P3, com
um problema novo pequeno), e a abertura ficou 14 vezes mais rápida. Faltam dois pontos de tamanho médio: (1) sem o gancho de editar na configuração, a linha do começo
da conversa ainda diz "Trava ligada" (o M3 ficou pela metade); (2) o teste novo do G1 na peça 14 passa também no código
de antes, ao contrário do que o ONDE-PAREI diz (o conserto funciona: provei à parte; o teste é que não o guarda). Há
ainda uma dúvida que já existia antes da volta (a mesma ordem pode ser aberta duas vezes) e seis pequenos.

À pergunta do Samuel (D-977), "ela vai resolver o problema sem criar novos?": resolveu quase tudo; problema novo de
verdade criado pela volta, só pequenos (N3 a N6); nenhum deixa passar o que a receita barra, salvo o N4, em formas que a
ferramenta da Central não usa.

## Os 15 achados

| Achado | Situação | Prova |
|---|---|---|
| G1 marca "Aberta" vista só depois de guardar | **consertado** (teste da 14 não guarda: N1) | 15: o teste novo falha no antigo e passa no novo. 14: o teste novo passa nos dois; minha prova `prova_g1_c14.py` (a "Aberta" só no disco, `git status` mostra `M ORDEM.md`): antigo `[]`, novo "ainda está trabalhando nesta pasta" |
| G2 comando do gancho deixa passar | **consertado** | `prova_g2.py` no Git Bash: sem Python, antigo 127 / novo 2; `marcas.py` quebrado, antigo 1 / novo 2 |
| G3 peça 20 não vê a gravação real | **consertado para as formas reais** (sobra N4) | li o esquema das ferramentas `db_write` e `db_str_replace` nos registros das conversas: `slug` + `ops[{op, path, data}]` e `slug, path, field, old_str, new_str`. As duas formas são vistas; o teste novo falha no antigo |
| G4 peça 23 no shell errado | **consertado** | `c23` roda pelo `comando_do_gancho.rodar` (Git Bash, `CLAUDE_PROJECT_DIR`); o teste usa a configuração de verdade e passa; a 23 diz "ligada ... conferência 22" |
| M1 a 14 sem os herdados | **consertado** | `c14` 91-93 chama `pode_mexer_com_herdados`, a mesma da 17; o teste novo falha no antigo |
| M2 espera pendurada | **consertado** (sobra pequeno: N7) | espera vence em 10 min (`agentes.py` 101-102), tranca (67-91), anotação antes da marca e desfeita se a marca falha (`__main__.py` 37-42); os testes novos falham no antigo |
| M3 a 23 não confere o gancho de editar | **pela metade** | `prova_m3.py`: com o gancho só de abrir agente, a linha é "Trava ligada (...); o gancho de editar não está ligado." A receita (nº 23): "a linha diz 'desligada' quando o gancho não está na configuração", e o gancho conferido é "o de abrir agente (e o de editar, se a 22 ficar)"; a 22 ficou (D-965). `c23_aviso_ao_abrir_a_conversa.py` 66-71. Também só procura "Edit": um matcher com Edit e sem Write diz "ligada" |
| M4 fila não confere o "pode" | **consertado** | `fila.py` 47 e 84-86; o teste novo falha no antigo |
| P1 "cita esta ordem" em três lugares | **consertado** | `Livro.cita` usado em c03, c12 e fila; não sobrou `in livro.linhas[` na trava (busca); c09 usa `ramo_da_ordem.partida_na_historia` |
| P2 ordem recusada empresta o Pode mexer | **consertado, sem teste** (N2) | `prova_p2.py`: antigo herda `core/filtros.py` da recusada (True), novo não (False) |
| P3 "nenhum:" sem motivo passa | **consertado com problema novo** (N3) | "nenhum:" é recusado; mas a regra é própria, não a única |
| P4 seção repetida | **consertado** | a 5 recusa (`c05` 18); o teste novo falha no antigo |
| P5 cabeça de 5 linhas | **consertado** | contei por programa os 83 arquivos da trava e dos testes: todos com 3 linhas ou menos (fora `livro.py`, que não é da trava, e `test_trava_windows.py`, de outro trabalho) |
| P6 frase do prazo vencido | **consertado** | ONDE-PAREI, ressalva 2, diz o caso do gancho de abrir agente |
| P7 abertura lenta | **consertado** | `tempo.py` no projeto de verdade, pedido recusado de propósito, nada escrito: antigo 7,2 s, novo 0,5 s |

## Achados novos

### Médios

**N1 — O teste do G1 na peça 14 passa também no código de antes.**
- Onde: `tests/test_trava_c14_continuacao_e_fila.py` 89-97. A linha 93 grava a "Aberta" sem guardar, mas a 94
  (`p.decisao`) faz `commit_de_tudo` (`repositorio_de_prova.py` 51-56) e guarda a marca junto.
- Prova: os testes novos copiados sobre o código de `1354458c`: este passa (os outros sete novos falham, como devem).
- Efeito: se a leitura da fila voltar a ser do ramo único, nada avisa pela 14 (só a 15 avisa). O ONDE-PAREI diz "Cada
  grave ganhou primeiro o teste que repete a prova do conferente (falha no código de antes)": para este não é verdade.
- O que mudaria: registrar a decisão antes de escrever a marca (como em `prova_g1_c14.py`).

**N8 — A mesma ordem, já aberta e com o agente trabalhando, pode ser aberta de novo (já existia antes da volta).**
- Onde: `c15_uma_ordem_por_copia.py` 34 e `fila.py` 81 tiram a própria ordem da conta; a 16 e a 21 não olham a "Aberta"
  ao abrir. Só a espera da 22 barra, e só até o primeiro agente nascer.
- Prova: `prova_mesma.py`: ordem com "Aberta"; abrir de novo: 14 `[]`, 15 `[]`, 16 `[]`.
- Efeito: dois agentes na mesma cópia, que é o que o furo 3 quer impedir. Pode ser de propósito (retomar quando o
  agente cai pelo limite da conta); a receita não diz. **É dúvida para a gerente levar, não conserto certo.**

### Pequenos (o Kaique nunca veria)

- **N2 — O P2 não tem teste** que falhe no código de antes (busquei `pode_mexer_da_pasta` e `pode_mexer_com_herdados`
  em `tests/`: nenhum). Minha prova está em `prova_p2.py`.
- **N3 — O motivo do "nenhum" tem regra própria** (`c20` 70-72: 4 letras bastam), diferente da regra única
  (`formulario.vazio`: 10 letras e sem enchimento). `prova_p3_g3.py`: "nenhum: idem" e "nenhum: abcd" passam na 20; as
  mesmas palavras em "não se aplica" seriam vazias. É a regra escrita em dois lugares (§11.12).
- **N4 — Gravação na Central com caminho que a 20 não entende ainda passa** (`entrada_do_gancho.py` 102-104, `c20` 93):
  `"/conferencias/aba"` e `collection` sem `doc_id` passam sem conferir (`prova_p3_g3.py`). O esquema da ferramenta
  manda `path`, e a gerente usa `path` sem barra, por isso é pequeno. O que mudaria: gravação com caminho vazio ou que
  não se lê vira recusa.
- **N5 — `os.walk` engole erro de leitura** (`ordens_que_contam.py` 110): pasta de `relatorios/` que não se abre é
  pulada em silêncio, e as ordens dela não contam na 14 e na 15. Dedução, não rodei.
- **N6 — `bash_do_git` pode devolver o bash do WSL** (`comando_do_gancho.py` 46, `shutil.which("bash")`), contra o
  próprio comentário ("nunca o bash do WSL"), quando o git não está no PATH. Falha para o lado seguro (a 23 diria
  "desligada").
- **N7 — Falta a lista das falhas do M2 no ONDE-PAREI** (a primeira conferência pediu, §11.12 ponto 3). O caso "o
  agente não nasce" ficou assim: a "Aberta" fica escrita e a pasta fica ocupada; a saída é abrir a mesma ordem de novo
  depois de 10 minutos (ver N8). Isso não está escrito em lugar nenhum.
- **Dedução, não rodada no Claude Code:** uma conversa aberta dentro de uma cópia de trabalho roda o código da trava
  daquela cópia (o comando entra em `$CLAUDE_PROJECT_DIR` e acha o Python da pasta principal). Numa cópia sem a trava,
  barra tudo (lado seguro); numa cópia com a trava mudada, roda a versão mudada.

## O que conferi, e como

- **Testes de máquina:** os 39 arquivos `tests/test_trava_*.py` (sem o `test_trava_windows.py`), um por vez, no PC:
  todos passam. Rodada do GitHub **48162359820**, no commit `6d69b1a3`: verde.
- **Teste de reversão:** os 8 arquivos de teste mudados na volta, sobre o código de `1354458c`: 7 testes falham, 2
  arquivos não abrem (o módulo `comando_do_gancho` não existia); passa no antigo só o do G1 na 14 (N1). Sobre o código
  novo, todos passam.
- **Cada um dos 15:** a prova da primeira conferência repetida no código novo (tabela acima).
- **Regra em dois lugares, falha engolida, "o git falhou" virando "passou", teste que supõe o computador, o comando no
  Git Bash:** procurei nos arquivos da volta. Achados: N3 (dois lugares), N5 (falha engolida), N6. O `GitFalhou` nas
  funções novas (`conta`, `objeto_do_arquivo`) sobe e vira recusa. A recusa dupla da espera (22 e `anotar_abertura`)
  usa a mesma leitura (`_ler`), então não diverge.
- **Observação sobre a ordem desta conferência:** a trava de hoje recusaria a própria `ORDEM-conferencia-volta2.md`
  (peças 7, 8, 9, 10 e 21), por forma; a trava não está ligada e a ordem foi conferida à mão, como ela diz.

## O que não consegui conferir

- Nada rodou dentro do Claude Code (se ele chama cada gancho, o `SubagentStart` desta versão, o prazo vencido).
- A corrida de duas aberturas ao mesmo tempo (M2): li a tranca, não provoquei a corrida.
- O relatório vai só em `.md`: a ordem só me deixa escrever este arquivo (a regra dos três formatos fica com a gerente).

## Onde estão as provas

Rascunho do conferente, fora do projeto (não apaguei nada):
`C:\Users\fotog\AppData\Local\Temp\claude\s\687365839121\scratchpad\conf-volta2\` — `antes\` e `depois\` (cópias de
`regras_dos_agentes` e dos testes), `quebrada\`, `sem-python\`, os projetos de prova (`g1-*`, `m3`, `p2-*`, `p3`,
`mesma`) e os scripts `tempo.py`, `prova_g2.py`, `prova_m3.py`, `prova_g1_c14.py`, `prova_p2.py`, `prova_p3_g3.py`,
`prova_mesma.py`.
