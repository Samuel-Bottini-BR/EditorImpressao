# ONDE-PAREI — A trava em peças (D-968), escrita pela gerente

Começado em 08/12/2026, na conversa da gerente (depois das skills, D-971). Cópia `.claude/worktrees/trava-pecas-2026-12-08`,
ramo `trava-pecas-2026-12-08`, partida `f5551401`. Sem nova crítica do plano (D-968): a receita é a lista enxuta da
volta 7 (`80f69ee6`), com `passo2-enxuto/para-a-ordem-do-escritor.md` (9 itens), `casos-a-cobrir.md` e os 10 pequenos
da conferência da volta 7 (`3aaaa916`).

## Situação

**Peças comuns prontas (com testes, 27 passando):** `recusa`, `marcas` (as cinco linhas do fim, o selo, a marca do
texto; as marcas que já estão são mantidas como estão, nunca recalculadas), `caminhos` (a forma, `coberto`, `em_comum`),
`ordem_lida` (os 16 campos, o Cabeçalho em qualquer ordem, as listas, Decisões, "sim", "Continua a ordem"). Ajudante
dos testes: `tests/trava_ordem_de_exemplo.py` (uma ordem certa; cada teste muda só o que prova).

**As 11 peças comuns estão prontas** (08/12, tarde): também `entrada_do_gancho` (os momentos; abrir agente, editar,
Central nos nomes antigo e novo da ferramenta), `livro.numero` (caso 3), os pedidos ao git da Tabela 6 e a pasta
principal na `conversa_com_o_git.py`, `ordens_que_contam` (a ligação lida como JSON pelas regras do `matcher`),
`ramo_da_ordem` (os três furos numa função), `fila` (os casos 1 a 4, testados em git de verdade) e `agentes` (o arquivo
`trava-agentes.json` no `.git` comum). Todos os testes `tests/test_trava_*.py` passam (104). Os testes antigos que usam
`conversa_com_o_git` e `livro` passam (279), menos `test_a_pasta_principal_tem_o_porteiro_ligado`, que falha porque o
porteiro está desligado de propósito na pasta principal (D-922), igual antes desta mudança.

**Diferença da receita, dita:** a ordem "antiga" é comparada pelo objeto do arquivo no commit da ligação contra o objeto
no ramo único (e não contra o arquivo do disco, como a Tabela 6 dizia): a ordem que conta é a guardada (Tabela 44,
a 21), e assim as duas leituras vêm do mesmo lugar.

## Situação em 08/12/2026, fim da tarde: escrita inteira, falta conferir e testar

**Feito:** as 11 peças comuns, as 23 peças (cada uma com o seu `tests/test_trava_<nome>.py`, com "tem que barrar" e "não
pode barrar"), o chamador e o teste dele, a linha de comando (`python -m regras_dos_agentes.trava gancho | pode |
montar | entregar | fechar | parar`), e a configuração do gancho guardada à parte, **sem ligar**
(`regras_dos_agentes/trava/ganchos-para-ligar.json`; um teste confere que o `.claude/settings.json` não a tem).
Testes da trava no PC: todos passam (mais de 170), inclusive o caminho inteiro pela linha de comando de verdade
(`tests/test_trava_linha_de_comando.py`). A cabeça de cada arquivo tem no máximo 3 linhas (D-961), conferido por
programa. Rodada do GitHub: 48148086331 (disparada antes do `montar`).

**Diferenças da receita, ditas:**
- A ordem "antiga" é comparada pelo objeto no commit da ligação contra o do ramo único (não o arquivo do disco).
- Os nomes dos campos da Central que a 20 lê: `arquivo_do_relatorio` e `resumo.blocos` (`[{titulo, linhas}]`). A
  gerente confere na página quando a trava for ligada (D-947 diz que o nome é da página).
- A ligação agente → ordem fica em `trava-agentes.json` no `.git` comum (fora do que vai em commit).
- O `montar` ficou num arquivo só (`montar.py`), chamando as mesmas funções que as peças 10 e 11 conferem.

**Ressalvas (o que não está provado):**
1. **Nada rodou dentro do Claude Code de verdade.** O gancho foi rodado como o Claude Code o roda (o comando, com o JSON
   da documentação na entrada), mas só a ligação mostra se o Claude Code o chama em cada caso. Isso é o teste do Samuel.
2. **Versão do Claude Code (item 4 da receita):** este PC tem a 2.1.282. Pela documentação, gancho que passa do prazo
   deixa passar, e o `"onFailure": "block"` só existe da 2.1.295 em diante. A linha de comando transforma toda falha em
   saída 2, mas o prazo vencido (120 s) continua passando. No gancho de editar, a 17 pega na entrega; no gancho de
   abrir agente, o agente abre sem as conferências 1 a 16 e sem a marca Aberta, e a entrega não refaz o papel, o
   modelo, o Cabeçalho nem o "uma por vez" (P-v7c-5; conferência da trava, P6). Só a atualização do Claude Code com o
   `onFailure` fecha isso; é decisão do Samuel.
3. **O caminho da ordem tem vários "guarde no ramo único"** (depois do `montar`, do `pode`, da marca Aberta, da entrega):
   é o desenho da D-964 (a trava escreve, a gerente guarda), e custa passos à gerente.
4. O teste antigo `test_a_pasta_principal_tem_o_porteiro_ligado` continua falhando no PC, como antes: o porteiro está
   desligado de propósito (D-922).

**Falta:** a rodada do GitHub verde; um conferente novo (ordem e "pode" próprios, D-962, D-967); o teste do Samuel; só
então ligar a trava e o porteiro.

Cuidado aprendido: arquivo Python com barra invertida se escreve com a ferramenta de escrever arquivo, não com
`cat <<'EOF'` no Bash deste PC (ele junta `\\` em `\`).

## A receita, lida até aqui

- `para-a-ordem-do-escritor.md`: inteiro.
- `lista-enxuta.md` (`80f69ee6`): a seção 11 inteira (Tabelas 41 a 45, o chamador, o teste do chamador, a pergunta 1 —
  respondida pela D-965: a 22 barra na hora só as ferramentas de editar).
- Falta ler: Tabelas 1 a 5 (as 20 conferências), 6 (os comandos do git), 12 (o tamanho), 37 (os casos de papel);
  `casos-a-cobrir.md`; os 10 pequenos (`conferencia-volta7.md` em `3aaaa916`); o `ordem.py` parado (`18e37637`, 1.869
  linhas, só para ler); `livro.py`, `conversa_com_o_git.py`, `formulario.py`, `repositorio_de_prova.py` (as peças que
  já existem).

## A ordem de escrever (cada uma com o seu par de testes; commit e push a cada uma)

1. As peças comuns: `recusa`, `entrada_do_gancho`, `ordem_lida`, `caminhos`, `marcas`, `ordens_que_contam`, `fila`,
   `ramo_da_ordem`, `agentes` (Tabela 43), e o que falta em `livro.py` (o número inteiro, caso 3) e em
   `conversa_com_o_git.py` (os comandos da Tabela 6).
2. A peça 4 (a quebra barra) e o chamador, com o teste do chamador.
3. As peças 1 a 3 e 5 a 20, na ordem.
4. As peças novas 21, 22 (só as ferramentas de editar, D-965) e 23.
5. A linha de comando (`__main__.py`), o `montar.py`, o modelo, e o gancho em `.claude/settings.json` — **sem ligar**: a
   trava e o porteiro só são ligados depois do teste do Samuel (D-968).
6. A versão do Claude Code (item 4 da receita): conferir rodando de verdade o que a 2.1.282 faz.
7. A rodada do GitHub; o conferente novo (ordem e "pode" próprios).

## Regras deste trabalho

- Cabeça de no máximo 3 linhas em cada arquivo da trava: o que confere, qual erro pega, onde está o teste (D-961).
- Testes em `tests/test_trava_<nome>.py`, com um "tem que barrar" e um "não pode barrar" (D-957).
- Git de verdade nos testes (o repositório de prova), nada de peça de mentira para o git ou o Livro.
- A trava não grava commit; escreve a marca "Aberta" no arquivo da ordem e a gerente guarda depois (D-964).
- Nada é juntado no ramo único nem ligado sem o Samuel.


## Volta 2 (08/12/2026, noite; "sim" do Samuel, D-977): os achados da conferência `6359f15a`

Cada grave ganhou primeiro o teste que repete a prova do conferente (falha no código de antes; o do M1 foi rodado no
código de antes e falhou lá). Consertos na causa, num lugar só:

- **G1:** as ordens da pasta são lidas do arquivo na pasta principal (`ordens_que_contam.ordens_da_pasta`): a marca
  "Aberta" vale na hora (D-964). A ordem continuada continua tendo de estar guardada no ramo único (a 14, D-929). A
  ordem "antiga" volta a ser comparada com o arquivo do disco, como a Tabela 6 dizia.
- **G2:** o comando do gancho (`comum/comando_do_gancho.py`, o lugar único; o `ganchos-para-ligar.json` é gerado dele e
  um teste confere) entra na pasta do projeto, acha o Python da pasta principal e transforma toda saída diferente de 0
  em 2. Provado: sem Python, e com o módulo que não abre, a saída é 2.
- **G3:** a 20 confere todos os jeitos de gravar a Central (`entrada_do_gancho.gravacoes_na_central`): o lote `ops` das
  ferramentas de hoje, `collection`+`doc_id`, e o `batch` antigo com `file_path`.
- **G4 e M3:** a 23 roda o comando no Git Bash, com `CLAUDE_PROJECT_DIR`, como o Claude Code roda; e faz também a edição
  de prova, recusada pela 22. Provado com a configuração de verdade num projeto de prova com Python próprio.
- **M1:** a 14 confere o ramo da continuada com os arquivos herdados (`pode_mexer_com_herdados`, a mesma regra da 17).
- **M2:** a espera do agente que não nasceu vence em 10 minutos; uma tranca impede duas aberturas ao mesmo tempo; a
  anotação vem antes da marca, e é desfeita se a marca falhar.
- **M4:** a fila confere a marca do "pode" de todas as ordens que lê.
- **P1:** "a linha do Livro cita esta ordem" num lugar só (`Livro.cita`); a partida na história pela `ramo_da_ordem`.
- **P2:** a ordem recusada (sem "Aberta") não empresta o Pode mexer. **P3:** "nenhum" sem motivo é recusado. **P4:** a
  seção repetida é recusada (a 5). **P5:** a cabeça do teste da fila com 3 linhas. **P6:** a ressalva 2 acima. **P7:**
  as ordens lidas uma vez por pedido (`Contexto.todas_as_ordens`).

**Aviso para o dia de ligar:** o teste `test_tem_que_barrar_nao_esta_ligada_ainda` falha de propósito quando o
`.claude/settings.json` ganhar o gancho (ele existe para isso); nesse dia ele muda, com o "sim" do Samuel (D-605).

Testes da trava no PC: todos passam. Falta: a rodada do GitHub e um conferente novo.
