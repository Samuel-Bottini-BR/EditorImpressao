# Conferência do passo 3, volta 4: as 33 marcas confirmadas e o erro novo

Verificador novo (Opus 5.5, esforço médio), 01/12/2026. Não fiz nenhuma volta deste passo nem as conferências
anteriores (D-815). Cópia `.claude/worktrees/passo3`, ramo `passo3-erros-2026-12-01`, ponta conferida **`d8dc4f99`**
(`git pull --ff-only`: "Already up to date"); partida da volta 4 `5688da58`; testes gravados antes `badf91d2`; código
testado no GitHub `af2ff285`. Ordem: `relatorios/construcao-2026-12-01/ORDEM-passo3-volta4.md`.

## Prova de leitura

1. `ORDEM-passo3-volta4.md` (pasta principal): li inteiro.
2. `ORDEM-conferencia-passo3.md` (pasta principal): li inteiro.
3. `.claude/agents/verificador.md`: li as regras (vieram inteiras no pedido) e reli as linhas 150 a 191 no arquivo.
4. `CLAUDE.md`: li inteiro (veio no pedido).
5. `memoria/INDICE.md`: li inteiro.
6. `passo3/ONDE-PAREI.md`: li as seções "Volta 4" e "Entrega da volta 4" inteiras (linhas 594 a 689); o resto não.
7. Os diffs `5688da58..d8dc4f99` de `regras_dos_agentes/erros.json`, `memoria/catalogo-de-erros.md`,
   `tests/test_erros.py` e da `proposta-das-etiquetas.md`: li inteiros.
8. D-920 e D-921 no Livro da pasta principal: li as duas linhas; a mais, a D-919 (de onde vem o "três testes").
9. A mais: o achado 2 e a prova 4 de `passo1/conferencia.md` no commit `26cc2b58`.

## Veredito

**PRONTO PARA CONFERIR.** As 33 marcas estão confirmadas, o erro novo entrou com os campos da ordem, os testes novos
falham com os dados antigos e passam com os novos, e a rodada do GitHub é deste ramo e ficou verde na segunda tentativa
(a falha da primeira é de um teste do publicar, que esta volta não toca). Não achei defeito; ficam três observações
pequenas, abaixo.

## As provas (máquina, salvo onde digo "leitura")

**Prova 1 — conferir e as marcas.** `python -m regras_dos_agentes.erros conferir` na ponta: "Tudo certo: 34 erros,
todos com etiqueta.", saída 0. Contei eu mesmo no `erros.json`: 34 erros, 34 códigos diferentes, 34 "confirmada", 0
"proposta". Diff do `erros.json` (`5688da58..d8dc4f99`): 52 linhas entram e 33 saem; as 33 que saem são todas
`"etiquetas": "proposta"`, trocadas por `"confirmada"` na mesma linha; as 19 a mais são o bloco do C1-ag-1 no fim. O
`"explicacao"` do topo não mudou. `erros.py` e `tabela_arquivos.py` não aparecem no diff.

**Prova 2 — o erro novo (leitura + máquina).** O bloco do C1-ag-1 tem: nome "Mudar o programa para um teste antigo
passar, em vez de perguntar"; exemplo com a exceção "sem a trava, deixa passar", "três testes antigos", "abria um jeito
de desligar a proteção", "(conferência do passo 1, 01/12)"; arquivos `TELA, IMG, WIN, TESTE`; serviços "conserto de
ferramenta", "funcao nova", "windows", "regras dos agentes"; etiquetas "confirmada"; fonte "chat 01/12 (D-921);
relatorios/construcao-2026-12-01/passo1/conferencia.md, achado 2". Bate com a ordem, campo por campo. O caso de verdade
confere com `26cc2b58` (achado 2, médio). O "três" vem da pergunta da gerente na D-919 ("Três testes antigos foram
escritos para conferir justamente o jeito de hoje"); a conferência do passo 1 fala dos "12 testes antigos" da cópia
pequena, de que esses três fazem parte. Então a dúvida do escritor (ressalva 2 dele) tem resposta: os dois números
estão certos, cada um no seu sentido.
Catálogo: 25 linhas acrescentadas, nenhuma tirada; seção nova "Construção, passo 1" com a entrada C1-ag-1 nos mesmos
campos das C0.

**Prova 3 — onde o erro novo entra (chamei eu a lista, com serviços diferentes dos do teste).**

| Serviço | Arquivos | Erros na lista | C1-ag-1? |
|---|---|---|---|
| conserto de ferramenta | `core/filtros.py` | 23 | entra |
| conserto de ferramenta | `ui/tela_conferir.py` | 24 | entra |
| windows | `atualizador/aplicar.py` (inventado) | 22 | entra |
| regras dos agentes | `regras_dos_agentes/porteiro.py` (o lugar do caso real) | 22 | entra |
| documentos | `docs/plano/DECISOES.md` | 13 | não entra |
| pergunta ao samuel | `docs/plano/central/fonte.json` | 14 | não entra |
| investigacao | `core/pipeline.py` | 12 | não entra |

Teste de reversão: montei numa pasta temporária a ponta inteira (sem `historico/` e com só as pastas de `relatorios/`
que os testes leem), troquei só `erros.json` e o catálogo pelos de `5688da58` e fiz um índice do git ali (os testes de
pasta pedem `git ls-files`). Com os dados antigos: **7 falham, 71 passam** — os 4 da volta 4 que dizem "entra"/"está
lá"/"todas confirmadas" e as 3 contagens que mudaram (listas a e b, contagem 33). Os dois "não entra" passam nos dois,
como é de esperar de uma negação. Na mesma pasta, com os dados da ponta: **78 passam**. Isso confirma o que o escritor
contou (4 falham antes nos testes da volta 4).

**Prova 4 — os testes e a rodada.**
- PC, um arquivo por vez, na ponta: `test_erros.py` **78 passaram**; `test_conferencias_pacote.py` **26**;
  `test_conferir_memoria.py` **11**; `memoria/conferir_memoria.py`: "Tudo certo.".
- Diff de `tests/test_erros.py`: das linhas de teste antigas, só mudam `LISTA_A` (24 → 25, acrescenta "C1-ag-1" no
  fim), `LISTA_B` (19 → 20, idem) e a contagem `33 → 34` no `test_prova3_…`; `LISTA_C` igual (12); o resto é
  comentário e os três testes novos no fim. Nenhuma outra linha de teste antigo mudou.
- A proposta gerada agora a partir dos dados é igual, letra por letra, à `proposta-das-etiquetas.md` do commit.
- Rodada **46733164832**: "Testes no Windows (passo3-erros-2026-12-01)", disparada no ramo das ferramentas
  (`claude/list-server-files-gkos8v`) com o ramo deste passo. Tentativa 1: todas as partes testaram `af2ff285`
  (`TESTADO_SHA` nos registros); só a parte 5 falhou, por **1** teste de 125 em `test_publicar_versao.py`
  (`test_volta3_achado7_o_gh_que_baixa_e_fechado_pela_vigia`, "a vigia não fechou o gh"); `test_erros.py` 78 e
  `test_conferencias_pacote.py` 26 passaram na parte 2. Tentativa 2: conclusão "success"; a parte 5 testou `ad9a3148`
  e o `test_publicar_versao.py` passou inteiro (125). `af2ff285..ad9a3148` e `ad9a3148..d8dc4f99` só mudam o
  `ONDE-PAREI.md`. Esta volta não toca o publicar.

## O que não consegui conferir

- Não reli o resto do `ONDE-PAREI.md` (voltas 1 a 3) nem a tabela da triagem: a ordem pede só as 4 provas.
- A falha da tentativa 1 parece de folga da máquina do GitHub, mas não a reproduzi; só vi que o mesmo teste passou na
  repetição.
- Não abri o `.pdf` nem o `.html` da proposta (só conferi o `.md` contra o que o programa gera).
- Gravo esta conferência só em `.md`, como a ordem manda (é arquivo de controle do passo, como as conferências
  anteriores); não é relatório para o Samuel abrir.

## Achados (nenhum consertado)

1. **Pequeno — a proposta continua com texto de pergunta com tudo confirmado:** "0 estão como proposta, esperando
   você" e o "O que você escolhe". O escritor já anotou; o texto vem do `erros.py`, fora desta ordem. Precisa de dono
   se ela for à Central de novo.
2. **Pequeno — o `"explicacao"` no topo do `erros.json`** ainda diz que a etiqueta é "proposta" até o Samuel
   confirmar; continua verdadeiro como regra, mas com tudo confirmado lê como pendência. Já anotado pelo escritor.
3. **Pequeno (observação para a gerente, não defeito da entrega)** — a D-921 diz "vale para todo trabalho que mexe em
   código"; pela ordem, o erro não entra em "investigacao" nem em "juntar ramos". Juntar ramos às vezes resolve
   conflito em código. A entrega segue a ordem; se a gerente quiser os dois, é outra ordem.
4. **Bug já anotado pelo escritor (pequeno, fora deste passo):** `test_publicar_versao.py::test_volta3_achado7_o_gh_que_baixa_e_fechado_pela_vigia`
   falhou uma vez por tempo na rodada 46733164832, tentativa 1, e passou na repetição. A gerente já o pôs na Lista de
   bugs (`44b684d1`).
