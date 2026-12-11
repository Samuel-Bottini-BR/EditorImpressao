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


## Volta 3 (09/12/2026; "pode" do Samuel D-1022): ordem `ORDEM-volta3.md`

Implementador novo (Opus 5.5, esforço alto), cópia `.claude/worktrees/trava-pecas-2026-12-08`, ramo
`trava-pecas-2026-12-08`, partida `6d69b1a3`. Lidos inteiros: o meu papel, o `CLAUDE.md`, `memoria/INDICE.md`, a ordem;
no Livro (ramo único), as linhas das decisões da ordem e D-989 a D-1022; `CONSTRUCAO-2026-11-30.md` §3 e Adendos 4 a 7;
`2c279f4e:.../conferencia-volta2.md` (as provas dele ficam no rascunho do conferente, fora do projeto: não as copiei,
refiz cada uma como teste); este ONDE-PAREI. O Python é o da pasta principal (`D:\programas\EditorImpressao\.venv`): a
cópia não tem `.venv`.

**A tabela de erros do ramo único, trazida por cópia** (sem junção): `regras_dos_agentes/erros.json`,
`regras_dos_agentes/erros.py` e `tests/test_erros.py` copiados de `obra-2026-10-26` (eram os três únicos arquivos do
Pode mexer que o ramo único mudou depois de `f5551401`, a partida da trava). Ficou de fora `memoria/catalogo-de-erros.md`
(também veio no `02870c41`), porque não está no Pode mexer; a trava não o lê. `tests/test_erros.py`: 99 passam;
`tests/test_trava_c11_erros_possiveis.py`: 2 passam.

### Decisões que esta tarefa precisa cumprir (copiadas da ordem, que as copiou do Livro)

- D-926: "Voltas de conserto não têm "sim" emprestado. Cada volta é um serviço: resumo para mim, "pode" meu, depois abre."
- D-929: "A ordem diz qual ela continua. [...] a trava confere no git que a ordem continuada existe, é do mesmo trabalho e está entregue."
- D-930: "Agente nunca junta. Quem junta é a gerente, antes de abrir o agente. Sem exceção na trava, nem para o serviço "juntar ramos"."
- D-938: "A trava só conta as ordens feitas depois de ela ligar. [...] Ordem parada não reserva arquivo."
- D-945: "quem continua uma ordem herda os arquivos dela e parte do ramo dela, quando ela estiver: entregue [...]; parada [...]. Nos dois casos, só um mexe por vez" · "ok"
- D-957: "a trava nova é uma peça por conferência — cada conferência num arquivo pequeno e separado, com o seu teste tem que barrar / não pode barrar do lado, mais um chamador que chama todas"
- D-961: "a explicação no começo de cada arquivo tem no máximo 3 linhas: o que confere, qual erro pega, onde está o teste"
- D-965: "sim a todos" (o alarme na hora só pelas ferramentas de editar; o resto pego na entrega)
- D-968: "vamos escrever a trava já"
- D-977: "ela vai resolver o problema sem criar novos?"
- D-989: "ok" (o commit de partida é um número)
- D-991: "ok, mas essa trava nova não pode ficar ambigua"
- D-993: "ok" (o comando dos testes afetados; a prova é a rodada do GitHub)
- D-994: "ok" (teste antigo mudado: a decisão citada fala dele pelo nome)
- D-995: "ok" (relatório em três formatos no Pode mexer)
- D-996: "ok" (um commit "Item N do plano" por item)
- D-997: "ok" (o campo "Páginas de teste"; a comparação dos PDFs)
- D-998: "ok, mas esse teste vai ser feito por uma trava?" e "consulta na documentação"
- D-999: "ok" (o conferente grava só o relatório dele, no ramo dele)
- D-1000: "não vai ter mais conferente de plano" · "esforço pode ser alto"
- D-1001: "sua sugestão" (a volta 1 pelo mesmo agente, retomado)
- D-1002: "ok" (a lista das peças de mentira na entrega)
- D-1003: "ok" (abrir cada imagem)
- D-1005: "ok" (o tipo de prova na ordem)
- D-1007: "ok" (o teste falha na partida por uma conferência)
- D-1008: "ok" (cada decisão com o seu teste)
- D-1014: "A" (a skill "sem gambiarra")
- D-1015: "a opção 2, mas eu ainda vou querer usar o graphify no futuro"
- D-1017: "qualquer duvida ele para e te avisa [...]" · "ok"
- D-1020: "ok" (a gerente confere cada ordem à mão até a trava estar ligada)
- D-1021: "vamos fazer do seu jeito, assim que estiver tudo ligado"

### O que já está escolhido e testado aqui

- A receita aprovada (D-954, D-957; `80f69ee6:.../lista-enxuta.md`), que não se critica de novo (D-968).
- As 23 peças, as 11 comuns, o chamador e os 186 testes da volta 2 (`tests/test_trava_*.py`), que continuam passando,
  salvo o que esta ordem manda mudar (a exigência da crítica do plano, D-1000).
- O formulário da entrega e o porteiro das mudanças (`tests/test_conferencias_*.py`), que continuam passando.
- A trava continua desligada: `.claude/settings.json` sem o gancho (o teste `test_tem_que_barrar_nao_esta_ligada_ainda`).

### Como fica para quem usa e no livro

Nada muda para o Kaique nem no PDF: nenhum arquivo do programa dele muda (`core/`, `ui/`, `.py` da raiz,
`requirements.txt`). Muda só o que a gerente e os agentes veem quando a trava for ligada: mais recusas, cada uma dizendo
a conferência e o que fazer.

### Item 2 do plano: os achados da volta 2 (A1 a A4)

- **A1 (M3):** a 23 tira a lista dos ganchos da configuração única (`comando_do_gancho.configuracao()`): cada evento e
  cada ferramenta do `matcher` tem de estar no `.claude/settings.json`, senão "TRAVA DESLIGADA" dizendo quais faltam.
  O `matcher` agora é feito das listas de `entrada_do_gancho` (`FERRAMENTAS_CONFERIDAS`, o lugar único). Cada família
  (abrir agente, editar, Central) é provada com o comando de verdade (conferências 1, 22 e 20); um teste confere que
  toda ferramenta do `matcher` tem a sua prova (E11).
- **A2 (N1):** teste novo `test_tem_que_barrar_n1_a_marca_aberta_so_no_disco_vale_antes_de_guardar` (a decisão e a
  segunda ordem guardadas antes; a "Aberta" só no disco). Falha em `1354458c` (o código de antes do G1), passa agora. O
  teste antigo do G1 ficou como estava (não mudo teste antigo).
- **A3:** N2: teste do P2 (`test_tem_que_barrar_p2_a_ordem_recusada_nao_empresta_o_pode_mexer`, falha em `1354458c`).
  N3: o motivo do "nenhum" na 20 usa a regra única `formulario.motivo_vazio` (a mesma do "não se aplica"). N4: o caminho
  da gravação na Central é lido por uma função só (`entrada_do_gancho.caminho_lido`); o que falta ou não se lê é
  recusado. N5: pasta de `relatorios/` que não se abre vira "não deu para conferir" (OSError, recusa da peça 4). N6:
  `bash_do_git` nunca devolve o `bash` do PATH. N7: a lista abaixo.
- **A4 (N8): parado, virou pergunta** (ver "Perguntas para o Samuel"): o teste antigo
  `test_nao_pode_barrar_parar_ordem_aberta_com_a_decisao_e_abrir_ordem_aberta` cobra o contrário (abrir a ordem já
  aberta passa na 16). Desfiz a mudança.

**N7 — a lista das falhas da abertura do agente (o M2), e o que a trava faz em cada uma:**
- a tranca da ligação não vem em 10 s (outra abertura ao mesmo tempo): `TimeoutError`, saída 2, nada escrito;
- tranca velha, de quem caiu no meio: vale por 30 s, depois é tirada;
- o arquivo `trava-agentes.json` quebrado ou fora da forma: `ValueError`, saída 2;
- outro agente do mesmo papel ainda não nasceu (menos de 10 minutos): a 22 recusa; a gerente espera ele nascer;
- a anotação foi feita e a marca "Aberta" não se grava: a anotação é desfeita, saída 2, nada fica pela metade;
- **o agente não nasce** (o Claude Code não o abriu, ou caiu antes do `SubagentStart`; ou o PC desligou no meio): a
  anotação vence em 10 minutos, mas a marca "Aberta" fica escrita e a pasta fica ocupada (a 14 e a 15 contam a ordem
  como trabalhando). Hoje a saída é abrir a mesma ordem de novo depois dos 10 minutos; se o N8 entrar, a saída passa a
  ser a "Parada" do Samuel (D-938) e uma ordem nova que a continua.

### Item 3 do plano: B22 (o número de 4 algarismos) e B14 (a crítica do plano sai)

- **B22:** todo lugar que procura número de decisão usa `livro.NUMERO` (`\bD-\d{3,}\b`): `formulario.PALAVRAS_DE_DENTRO`
  (era `\d{3}\b`: o D-1000 passava), `ordem_lida` (Decisões e "sim"), `marcas` (o "Pode" e a "Parada"), peças 3 e 10,
  e o próprio `livro.numero` e a leitura das linhas. Teste `tests/test_trava_numero_de_decisao.py`: o D-1000 é pego na
  pergunta, e nenhum `.py` do pacote tem padrão próprio. **Cópia que ficou:** `porteiro.PADRAO_DO_NUMERO_DE_DECISAO`
  (igual, `\bD-\d{3,}\b`), que é PROTEGIDA (`protecao.py` a compara com o ramo único): só a gerente muda.
- **B14:** a peça 6 não exige mais a crítica do plano (D-1000). A peça 3 recusa a ordem de conferência (papel em
  `porteiro_mudancas.QUEM_CONFERE`, a lista única de quem confere) com esforço diferente de alto. Teste antigo mudado,
  como a ordem manda (D-1000): `test_tem_que_barrar_conserto_sem_copias_sem_critica_e_os_dois_titulos` perdeu só a
  cobrança da crítica (o nome ficou). Ressalva: pela regra nova da K11 (D-994, item 4), a D-1000 não cita esse teste
  pelo nome; o formulário vai acusar a mudança (ver Perguntas).
- O "modelo da ordem" (seção 3 do plano da construção) não está no meu Pode mexer: a frase da crítica sai de lá pela
  gerente.

### Recado da gerente (09/12, no meio do item 3)

"Páginas de teste" é uma seção própria da ordem (`## Páginas de teste`); na ordem do conferente, a lista "ao redor"
vai numa linha do Guia de leitura: `- **Lista ao redor:** <caminho>`, e a trava confere que a linha existe (papel
verificador) e que o arquivo existe. Nenhum dos dois estava feito ainda: serão feitos assim.

### Item 4 do plano: B8, B9, B13, B16, B21 (formulário e porteiro)

- **B9 (D-995):** a regra "qual `.md` é relatório para o Samuel" num lugar só
  (`porteiro_mudancas.e_relatorio_para_o_samuel`: `.md` de `relatorios/`, menos `ORDEM*.md` e `ONDE-PAREI.md`). Usam:
  a K09 na entrega (agora `.html` obrigatório, e `.pdf` ou, no ONDE-PAREI, uma linha que cita o relatório com "o PDF
  não foi gerado: <o erro>"; e a ordem deixou de ser cobrada) e a **peça nova 24** ao abrir (o `X.md` no Pode mexer
  sem o `X.html` e o `X.pdf`).
- **B13 (D-999):** saiu do `formulario.py` a frase do relatório de quem quebra no ramo de quem construiu. E a ordem de
  quem confere (papel em `QUEM_CONFERE`) não herda mais o Pode mexer da ordem que confere
  (`ordens_que_contam.pode_mexer_com_herdados`, a regra única da 14, 17 e 22): a D-999, mais nova, diz que ele grava só
  os arquivos do Pode mexer dele. Teste na 17.
- **B16 (D-1002):** campo F24 "Testes com peça de mentira" (todo trabalho): "nenhum: motivo", ou uma lista com o teste
  citado e "prova de verdade: ..." em cada item. O "formulário certo" dos testes antigos (`secoes_certas`, ajudante, não
  é função de teste) ganhou o campo.
- **B21 (D-1017):** pergunta aberta (um "###" em "Perguntas para o Samuel") faz a entrega voltar.
- **B8 (D-994): parado, virou pergunta.** O teste antigo `test_k11_aceita_a_mudanca_autorizada_e_o_teste_novo` cobra o
  jeito de antes (um commit citando a D-774, cuja linha não fala do teste, autoriza). Com a D-994 ele falha. Não mudei.

**Ressalva do B13:** o F19 (etapa "prova") ainda procura o relatório de quem quebrou na cópia de quem construiu
(`relatorios/<trabalho>/quem-quebrou/`), e o porteiro (K10) ainda aceita o rótulo de pronto lá. Com a D-999, esse
relatório fica no ramo do conferente; a ordem mandou tirar só a frase. Fica para a gerente decidir se o F19 muda.

### Item 5 do plano: B10, B11, B18, B20 (campos da ordem) — feito pela metade

- **B10 ao abrir (D-996):** peça nova 25: o Plano tem itens numerados ("1.", com ou sem recuo), sem repetir.
  `Ordem.itens_do_plano()` é a leitura única (a entrega vai usar a mesma).
- **B11, o campo (D-997):** peça nova 26: a ordem que muda arquivo do programa tem a seção `## Páginas de teste` (o nome
  do recado da gerente), uma página do `gabarito/lista.json` por linha, dizendo se muda
  (`- palatino_p005: não deve mudar`). "Arquivo do programa" é uma lista só: `trava/comum/programa.py`.
- **B18 (D-1005):** peça nova 27: a linha `- **Tipo de prova:** print | teste | texto` (um ou mais).
- **B11, a comparação dos PDFs: não construída** (a ordem manda parar). Procurei: não existe comando que processe uma
  página pelo caminho dela. O `gabarito/lista.json` não tem o campo "caminho" em nenhuma página, e o `conferencia.py`
  processa as páginas do gabarito com um filtro só (`--filtro`), não pelo caminho de cada página. Virou pergunta.
- **B10 na entrega (um commit "Item N do plano" por número) e B20 (D-1008, a prova de cada decisão): parados**, porque
  o teste antigo `test_nao_pode_barrar_o_caminho_inteiro_de_uma_ordem_certa` grava o trabalho do agente num commit
  "o trabalho do agente" e não tem `tests/test_decisoes*.py`: com as duas peças, ele falha. Virou pergunta.
- O ajudante (`fixture`) desse teste, que monta a "ordem certa", ganhou os três campos novos (Plano numerado, tipo de
  prova, páginas de teste, e o `gabarito/lista.json` do projeto de prova). A função de teste não mudou.
- **Aviso:** a própria `ORDEM-volta3.md` seria recusada pela peça 26 (muda `regras_dos_agentes/` e `tests/` e não tem
  `## Páginas de teste`). As peças 24, 25 e 27 a deixam passar.

### Item 6 do plano: B12 (as skills do papel) e B15 (o agente retomado)

**O que li da documentação do Claude Code (09/12/2026, `code.claude.com/docs/en/sub-agents.md`, `hooks.md`,
`tools-reference.md`):**
- `skills:` na frente do arquivo do agente é uma lista YAML (exemplo `skills:\n  - api-conventions`); "If a listed
  skill is missing or disabled [...] Claude Code skips it and logs a warning to the debug log"; "You can't preload
  skills that set `disable-model-invocation: true`".
- Retomar: "Claude uses the `SendMessage` tool with the agent's ID or name as the `to` field to resume it"; "Resuming
  starts a new run of the agent under the same ID". O nome do campo da mensagem não está na documentação (só `to` e
  `summary`): a trava lê o texto de todo o `tool_input`.
- `SubagentStart` "Runs when Claude spawns a subagent with the Agent tool, when Claude resumes a subagent [...]", com
  `agent_id` e `agent_type`. Então, ao retomar, o mesmo `agent_id` passa de novo pelo `SubagentStart`.
- PreToolUse: `agent_id` vem quando o gancho dispara dentro de um subagente; `Read` traz `tool_input.file_path`
  absoluto (no Windows com barra invertida); `Bash` e `PowerShell` trazem `tool_input.command`; "Match `Bash|PowerShell`
  in hooks that inspect shell commands".

**B12 (D-998):** a peça 2 confere também que o arquivo do papel lista no `skills:` as skills obrigatórias e que cada
uma existe em `.claude/skills/<nome>/SKILL.md` (e não tem `disable-model-invocation: true`). A tabela fica na peça 2
(`SKILLS_OBRIGATORIAS`): trabalho = `sem-gambiarra`; conferente = `sem-gambiarra` e `conferir-a-entrega`. **Quem é
"conferente":** os papéis de `porteiro_mudancas.QUEM_CONFERE` (verificador, quebrador), a lista única que a peça 3 já
usa; todo outro papel é de trabalho. A gerente confere essa leitura. Hoje, ligada, a trava recusaria o
`implementador` e o `verificador` da pasta principal até a gerente escrever o `skills:` neles e a skill
`sem-gambiarra` existir (é da outra ordem). Os ajudantes dos testes da 2 e do caminho inteiro ganharam o `skills:`.

**B15 (D-1001), o agente retomado:**
- O `SendMessage` entra no gancho (família nova `FERRAMENTAS_DE_RETOMAR`). Com uma linha "Ordem de serviço:", é abrir
  aquele agente (o `to`) na ordem nova: passa por todas as peças de abrir, como um `Agent`; sem ela, é recado e passa.
- O papel do agente retomado é o `agent_type` com que ele nasceu (guardado no `SubagentStart`); o modelo e o esforço são
  os da ordem a que ele está ligado (a peça 3 compara com os da ordem nova: retomado, o agente não muda de modelo).
- **Peça nova 28:** o agente tem de estar ligado a uma ordem; a ordem nova continua uma conferência que continua a ordem
  dele (a volta 1); com mais de uma conferência na fila para trás (volta 2 em diante), recusa.
- Ao passar, a ligação do agente passa para a ordem nova (`agentes.religar`), e a marca "Aberta" é escrita; se a marca
  falha, a ligação volta à de antes.
- **Problema achado e consertado junto:** o `SubagentStart` roda também ao retomar (documentação); antes, o agente
  retomado podia tomar a espera de outro agente do mesmo papel. Agora o agente já ligado fica com a ligação dele.
- Prova: `tests/test_trava_c28_agente_retomado.py`, o caminho inteiro pela linha de comando (a ordem, a conferência
  entregue, a volta 1 pelo `SendMessage` do mesmo agente, que fica ligado à volta 1) e as recusas (volta 2 com o mesmo
  agente; agente sem ligação; ordem que não é volta 1).
- **Ressalvas:** (1) o nome do campo da mensagem do `SendMessage` não está na documentação: a trava lê o texto de todo o
  `tool_input`; (2) a gerente pode retomar um agente com um recado sem "Ordem de serviço:" e mandar trabalho novo: a
  trava não distingue recado de trabalho; (3) retomar pelo nome do agente (e não pelo número) é recusado, porque a
  ligação guarda o número; (4) nada disso rodou dentro do Claude Code.

### Item 7 do plano: B5 (D-991), a peça contra o push ao ramo único e a gravação na pasta principal

- O gancho pega também `Bash` e `PowerShell` (documentação: "Match `Bash|PowerShell` in hooks that inspect shell
  commands"; `tool_input.command`). Momento novo "rodar comando". Só o comando de um agente (com `agent_id`) é conferido.
- **Peça nova 29.** A lista do que barra está escrita na própria peça (`BARRA`) e nos testes, um caso por linha:
  1. `git push` (também dentro de `sh -c`/`bash -c`/`powershell -Command`, com `git -C`/`git -c` antes, ou `git.exe`)
     com `--all`, `--mirror`, ou destino = ramo único (`obra-2026-10-26`, `HEAD:obra-...`, `x:obra-...`, `:obra-...`,
     `refs/heads/obra-...`, com ou sem `+`);
  2. um caminho da pasta principal no comando (`D:\...`, `D:/...`, `/d/...`, `/mnt/d/...`, qualquer caixa) fora da
     cópia da ordem do agente; só o `.venv/` da pasta principal passa (o Python que os agentes usam).
- Não barra: o push do próprio ramo (`git push origin <ramo>`, `HEAD:<ramo>`, `git push` sozinho), comandos na cópia,
  o Python da pasta principal, a pasta `EditorImpressao-arquivos` (o nome começa igual), e qualquer comando da gerente.
- A 23 prova esta família também (o pedido de prova é um push ao ramo único de um agente sem ligação).
- **Escolha que pode ser falso alarme (está nas Perguntas):** o item 2 barra também o comando que só **lê** a pasta
  principal (separar ler de gravar num comando qualquer não tem jeito exato; o agente lê com as ferramentas de ler).
- **O que a peça não vê:** um programa que grava na pasta principal sem o caminho estar escrito no comando (ex.: um
  script que monta o caminho, ou um comando relativo rodado com a pasta atual na principal). Esse continua só para a
  gerente ver no `git status` da pasta principal; a 17 olha o ramo do agente, não a pasta principal.
- Custo: todo comando de agente passa a rodar o gancho (um Python de ~0,5 s, medida da conferência da volta 2).

### Item 8 do plano: B6 e B7 (o comando dos testes afetados e do "ao redor"; a prova é a rodada do GitHub)

**O que li da Jedi** (https://jedi.readthedocs.io/en/latest/docs/api.html, 09/12/2026): `jedi.Project(path)`;
`Script(path=..., project=...)` ("Provide a Project to make sure finding references works well");
`Script.get_references(line, column, scope='project')` (linha a partir de 1, coluna a partir de 0);
`Name.parent()` dá a função em volta. **Roda no Python 3.14.3** (jedi 0.20.2, parso 0.8.8, instalados num ambiente
separado no rascunho). **Achado na prova:** no Windows, `jedi.Project(Path)` quebra com `KeyError` no cache do parso
ao procurar referências; com o caminho em texto funciona (provado com quatro jeitos de passar o caminho). O código
passa sempre texto, e a cabeça do arquivo diz isso. A referência pelo `import ... as` aparece na linha do import, e a
chamada pelo nome novo não: o comando segue o nome ligado no import.

- **Comando:** `python -m regras_dos_agentes testes-afetados --partida <commit> --pasta <pasta da ordem>`
  (`regras_dos_agentes/testes_afetados.py`). Lê `git diff --name-only <partida>...HEAD` (função nova
  `conversa_com_o_git.mudados_desde`, a peça única do git) e grava `<pasta>/ao-redor-<8 letras>.txt`, com "Versão:
  <commit>". `.txt` e não `.md`: não é relatório para o Samuel (a K09/peça 24 o cobrariam em três formatos).
  (a) os testes: `tests/test_*.py` que importam, direta ou indiretamente, um `.py` mudado (pelas linhas de import,
  `leitura_do_codigo.importacoes`), que citam o nome de um arquivo de dados mudado, ou que mudaram;
  (b) quem chama (Jedi, de verdade, com o `as` seguido e passando por outra) e quem lê os dados (as funções que citam o
  mesmo nome de arquivo de dados que a função mudada cita).
- **Teste:** `tests/test_trava_testes_afetados.py`: num código de exemplo (git de verdade), acha `chama_direto` (pelo
  `as`), `chama_de_novo` (passando por outra), `pelo_modulo` (`a.mudada`), o teste `test_b`, e quem lê `lista.json`; não
  acha a `mudada` de mesmo nome em `pac/c.py`, nem `nao_chama`, nem o teste de `c`.
- **Peça nova 30 (o recado da gerente):** a ordem de quem confere (papel de `QUEM_CONFERE`) tem no Guia de leitura
  `- **Lista ao redor:** <caminho>`, e o arquivo existe (na pasta principal ou na cópia).
- **B7 (D-993):** a K21 do formulário já recusa a entrega sem rodada verde do último commit; os testes antigos
  `test_k21_*` de `tests/test_conferencias_formulario.py` continuam passando. Nada mudou nela.
- `requirements-dev.txt` novo (jedi e parso travados). O projeto não tinha outro lugar de dependências de
  desenvolvimento (só `requirements.txt` e, no ramo do workflow, `.github/requisitos-windows.txt`).

**Não feito, e por quê (precisa da gerente):**
1. **Instalar a Jedi no `.venv` do PC foi negado** pela permissão do Claude Code (o `.venv` é da pasta principal). Os
   testes rodaram com a Jedi de um ambiente do rascunho posto no `PYTHONPATH`. Sem a Jedi, o comando diz "Não deu para
   conferir" (saída 3) e `tests/test_trava_testes_afetados.py` falha (de propósito: não pula). A gerente instala:
   `.venv\Scripts\python.exe -m pip install -r requirements-dev.txt`.
2. **No GitHub** o workflow instala só `.github/requisitos-windows.txt` (do ramo do workflow, fora do meu Pode mexer):
   o teste falha lá até a gerente acrescentar a instalação do `requirements-dev.txt` (ver o arquivo
   `.github/workflows/PARA-A-GERENTE-testes-windows.md` que deixo no item 9).
3. **"A trava roda o comando na entrega" (D-1015) não está ligado ao `entregar`:** sem a Jedi no `.venv`, toda entrega
   seria "não deu para conferir", e o teste antigo do caminho inteiro quebraria. Quando a Jedi estiver instalada, é
   chamar `testes_afetados.gravar` no `entregar` (a pasta da ordem, a partida e a cópia da ordem).

### Item 9 do plano: B19 (D-1007, o teste novo falha na partida) e B17 (D-1003, as imagens abertas)

**B19.** Comando `python -m regras_dos_agentes falha-na-partida --partida <commit>` (`regras_dos_agentes/falha_na_partida.py`):
- quais testes: as funções `test_tem_que_barrar*` (o "tem que barrar" do par, D-957) de `tests/test_*.py` que estão no
  código testado e não estavam na partida (mesmo arquivo, mesmo nome);
- como: o código da partida (`git archive`, peça nova `conversa_com_o_git.exportar_commit`) numa pasta à parte, com a
  pasta `tests/` atual por cima; um pytest por arquivo de teste (um arquivo que não carrega derrubaria os outros); um
  ajudante do pytest anota o tipo do erro de cada teste, lido pelo próprio pytest;
- vale só `AssertionError` na hora de rodar; não vale passar, ser pulado, outro erro (ImportError, NameError...),
  quebrar na preparação, nem não rodar. Marca na última linha: `FALHA NA PARTIDA: PASSOU | BARROU | NAO CONFERIDO
  (motivo)`; sem teste novo, "NAO CONFERIDO" (nunca "passou" sem rodar);
- a K21 do formulário, com `--ordem <ORDEM.md>` de conserto ("## A regra do programa", lido pela `ordem_lida`), cobra a
  marca "PASSOU" lida só no trabalho "Falha na partida" da rodada (sem o trabalho: pendente; BARROU: volta). A leitura
  das marcas virou uma função só (`conversa_com_o_github.ultima_marca`), usada pelo juiz e pela falha na partida;
- o trabalho do GitHub: o texto a copiar está em `.github/workflows/PARA-A-GERENTE-volta3-da-trava.md` (o workflow mora
  no ramo `claude/list-server-files-gkos8v`, fora do meu Pode mexer). Ali também vai a instalação da Jedi;
- a pasta `gabarito/` e `modelos/` só são copiadas para a partida se não têm junção nem atalho (no PC elas apontam para
  os originais do Samuel; regra de 29/09).

**B19, rodado de verdade nesta entrega** (o comando no meu ramo, partida `6d69b1a3`): na primeira vez achou três
problemas meus, consertados: (1) os testes com parâmetros (`parametrize`) apareciam como "não rodou" (o pytest os anota
como `teste[caso]`): agora cada caso tem de falhar por uma conferência; (2) o teste da K21 falhava na partida por
`TypeError` (o parâmetro novo): agora ele confere antes, com um assert, que o formulário recebe a ordem; (3) os testes do
N1 e do P2 passam na partida, porque são de consertos da volta 2 (já estavam em `6d69b1a3`): viraram
`test_reversao_*` (o nome que o projeto já usa para teste de reversão), provados no código de antes do conserto
(`1354458c`), e não entram na falha na partida.

**B17 (D-1003).** O gancho de depois do `Read` (PostToolUse, `matcher` "Read"; na configuração única) anota cada
**imagem** (.png, .jpg, .jpeg) que um agente abre, com o número dele (`agentes.anotar_leitura`, no mesmo arquivo da
ligação dos agentes, com a mesma tranca). **Peça nova 31**, na entrega: toda imagem que o ramo da ordem gravou (e não
apagou) na pasta da ordem foi aberta por um agente ligado a ela; falta uma, recusa. A 23 passa a cobrar também o gancho
do `PostToolUse` na configuração. A imagem aberta por outro agente não conta.

### Item 10 do plano: a rodada do GitHub e a entrega (o formulário abaixo)

Situação em 09/12/2026, fim da tarde: itens 1 a 9 feitos, menos as partes paradas em pergunta (N8, B8, B10 na entrega,
B20, a comparação dos PDFs do B11) e as que dependem da gerente (a Jedi no `.venv` e no GitHub; o trabalho "Falha na
partida" no workflow; o comando "ao redor" ligado à entrega).

## Arquivos que vou mexer

Os do Pode mexer da ordem: `regras_dos_agentes/`, `tests/test_trava_*.py`, `tests/test_conferencias_*.py`,
`tests/test_erros.py`, `.github/workflows/`, `requirements-dev.txt` (novo), e esta pasta.

## Decisões que esta tarefa precisa cumprir

As da seção "Volta 3", acima (D-926, D-929, D-930, D-938, D-945, D-957, D-961, D-965, D-968, D-977, D-989, D-991, D-993,
D-994, D-995, D-996, D-997, D-998, D-999, D-1000, D-1001, D-1002, D-1003, D-1005, D-1007, D-1008, D-1014, D-1015, D-1017,
D-1020, D-1021), com as palavras do Samuel.

## O que já está escolhido e testado aqui

A receita aprovada (D-954, D-957, `80f69ee6`), as 23 peças e os testes da volta 2 (`tests/test_trava_*.py`), o
formulário e o porteiro (`tests/test_conferencias_*.py`), a trava desligada (`tests/test_trava_ganchos_para_ligar.py`).
Nenhum teste antigo mudou, salvo o da crítica do plano (D-1000, a ordem manda). Mudaram ajudantes (não são funções de
teste): o `secoes_certas` do formulário (o campo F24) e os ajudantes dos testes da 2 e do caminho inteiro (o `skills:` e
os campos novos da ordem).

## Como fica para quem usa e no livro

Nada muda para o Kaique nem no PDF: nenhum arquivo do programa dele mudou (`core/`, `ui/`, os `.py` da raiz, o
`requirements.txt`). A trava continua desligada.

## A causa, a regra e todos os caminhos

Não se aplica como conserto do programa: são conferências novas da trava. Cada regra mora num lugar só: o número de
decisão (`livro.NUMERO`), o "vazio" e o motivo (`formulario.vazio`, `formulario.motivo_vazio`), o que é arquivo do
programa (`trava/comum/programa.py`), o que é relatório para o Samuel (`porteiro_mudancas.e_relatorio_para_o_samuel`,
usado pela K09 e pela peça 24), a tabela papel → skills (peça 2), quem confere (`porteiro_mudancas.QUEM_CONFERE`, usado
pelas peças 2, 3, 28, 30 e pelo Pode mexer herdado), as marcas da rodada (`conversa_com_o_github.ultima_marca`), o
caminho da gravação na Central (`entrada_do_gancho.caminho_lido`), as ferramentas do gancho
(`entrada_do_gancho.FERRAMENTAS_CONFERIDAS`, de onde saem o `matcher` e as provas da 23).

## O que li da peça de fora e onde

- Claude Code, ganchos: https://code.claude.com/docs/en/hooks.md (PreToolUse: `tool_input` do Bash, PowerShell, Read;
  "Match `Bash|PowerShell`"; SubagentStart roda também ao retomar; `agent_id` no gancho dentro do subagente).
- Claude Code, agentes: https://code.claude.com/docs/en/sub-agents.md (`skills:` em lista YAML; skill que falta é
  pulada calada; retomar com `SendMessage` e o `to`; a mesma identidade ao retomar).
- Claude Code, ferramentas: https://code.claude.com/docs/en/tools-reference.md (`SendMessage`).
- Jedi: https://jedi.readthedocs.io/en/latest/docs/api.html (`Project`, `Script`, `get_references`), e a prova no
  rascunho de que `jedi.Project(Path)` quebra no Windows.
- O workflow: `.github/workflows/testes-windows.yml` e `.github/scripts/trocar_codigo.sh` do ramo
  `claude/list-server-files-gkos8v` (lidos pelo git; o `trocar_codigo.sh` põe o código do ramo na pasta e deixa o HEAD
  do workflow, por isso a falha na partida lê os testes do disco).

## De onde vem cada dado que a conferência usa

- A ordem: o arquivo na pasta principal (as marcas valem na hora, D-964); a continuada e o Livro, do ramo único.
- O papel e as skills: `.claude/agents/<papel>.md` e `.claude/skills/<nome>/SKILL.md` da pasta principal.
- O agente retomado, o papel com que nasceu e as imagens que abriu: o arquivo `trava-agentes.json` do `.git` comum,
  escrito só pelos ganchos (nascimento, abertura, leitura).
- O comando do agente: o `tool_input.command` do gancho; a cópia dele, da ordem a que está ligado.
- As imagens gravadas: o git (`partida..ponta` do ramo da ordem).
- A falha na partida: o próprio pytest (o tipo do erro), num código tirado do git da partida; a marca é lida no registro
  do trabalho "Falha na partida" do GitHub, e só nele.

## O que foi feito

**Volta 4 (11/12/2026, D-1035):** os 5 achados da conferência da volta 3 (seção "Volta 4", itens 2 a 6).

Item por item, nas seções "Item N do plano" acima: 1 (a tabela de erros, por cópia), 2 (M3, N1, N2 a N7; N8 parado), 3
(B22, B14), 4 (B9, B13, B16, B21; B8 parado), 5 (B10 ao abrir, B11 o campo, B18; o resto parado), 6 (B12, B15), 7 (B5),
8 (B6, B7), 9 (B19, B17). Peças novas: 24 a 31.

## Arquivos criados ou alterados

**Volta 4 (11/12/2026, D-1035):** a lista está na seção "Volta 4 — o formulário da entrega".

- `regras_dos_agentes/erros.json`, `regras_dos_agentes/erros.py`, `tests/test_erros.py` (cópia do ramo único)
- `regras_dos_agentes/formulario.py`, `regras_dos_agentes/livro.py`, `regras_dos_agentes/porteiro_mudancas.py`
- `regras_dos_agentes/conversa_com_o_git.py`, `regras_dos_agentes/conversa_com_o_github.py`
- `regras_dos_agentes/__main__.py`, `regras_dos_agentes/tabela_arquivos.py`
- `regras_dos_agentes/testes_afetados.py`, `regras_dos_agentes/falha_na_partida.py` (novos)
- `regras_dos_agentes/trava/` (chamador, `__main__`, `ganchos-para-ligar.json`, comuns `agentes`, `comando_do_gancho`,
  `entrada_do_gancho`, `marcas`, `ordem_lida`, `ordens_que_contam`, `programa` novo; peças 2, 3, 6, 10, 16 não mudou,
  20, 23; peças novas 24 a 31)
- `tests/test_trava_*.py` (mudados: c02, c03, c06, c14, c17, c20, c23, comum_comando_do_gancho,
  comum_ordens_que_contam, linha_de_comando; novos: c24 a c31, numero_de_decisao, testes_afetados, falha_na_partida)
- `tests/test_conferencias_formulario.py`
- `.github/workflows/PARA-A-GERENTE-volta3-da-trava.md`, `requirements-dev.txt` (novos)

## Como cumpri cada uma

**Volta 4 (11/12/2026, D-1035):** D-991, D-1025 (2), D-1007, D-1003, D-1030, D-1015, D-993, D-1001 e D-1035, cada uma com o teste, na seção "Volta 4 — o formulário da entrega".

- D-926, D-1022: trabalhei só com o "pode" desta volta (D-1022).
- D-929, D-945, D-999: a ordem de quem confere não herda o Pode mexer da conferida
  (`tests/test_trava_c17_entrega_so_pode_mexer.py::test_tem_que_barrar_d999_conferente_que_grava_no_arquivo_de_quem_construiu`).
- D-930, D-991: peça 29 (`tests/test_trava_c29_comando_do_agente.py`).
- D-938, D-1001: peça 28 e a ligação do agente retomado (`tests/test_trava_c28_agente_retomado.py`); o N8 na peça 16 (`tests/test_trava_c16_estado_da_ordem.py`).
- D-957, D-961: cada peça nova num arquivo, com o par de testes e a cabeça de 3 linhas
  (`tests/test_trava_chamador.py`, conferido por programa).
- D-965: a 22 continua só nas ferramentas de editar; o comando é a 29 (D-991, mais nova).
- D-968, D-977: os achados da volta 2, item 2.
- D-989: sem mudança (a peça 9 já cobra).
- D-993: o comando `testes-afetados` (`tests/test_trava_testes_afetados.py`); a K21 já recusa sem rodada verde.
- D-994: K11 (`tests/test_conferencias_mudancas.py`), depois da D-1023.
- D-995: peça 24 e K09 (`tests/test_trava_c24_relatorio_em_tres_formatos.py`).
- D-996: peça 25 ao abrir e peça 32 na entrega (`tests/test_trava_c25_plano_numerado.py`, `tests/test_trava_c32_commit_por_item.py`).
- D-997: peça 26, o campo (`tests/test_trava_c26_paginas_de_teste.py`); a comparação dos PDFs saiu desta ordem (D-1025).
- D-998: peça 2 (`tests/test_trava_c02_papel.py`).
- D-1000: peças 6 e 3 (`tests/test_trava_c06_conserto_completo.py`, `tests/test_trava_c03_modelo_e_esforco.py`).
- D-1002: campo F24 (`tests/test_conferencias_formulario.py`).
- D-1003: peça 31 (`tests/test_trava_c31_imagens_abertas.py`).
- D-1005: peça 27 (`tests/test_trava_c27_tipo_de_prova.py`).
- D-1007: o comando `falha-na-partida` e a K21 (`tests/test_trava_falha_na_partida.py`); rodado de verdade nesta entrega
  (ver "Testes").
- D-1008: peça 33 (`tests/test_trava_c33_prova_de_cada_decisao.py`).
- D-1014: nenhuma regra em dois lugares (ver "A causa, a regra e todos os caminhos"); a única cópia que ficou é a
  PROTEGIDA do porteiro, igual.
- D-1015: o comando, a Jedi, a peça 30 (`tests/test_trava_c30_lista_ao_redor.py`) e a entrega que grava a lista (`tests/test_trava_testes_afetados.py`).
- D-1017: a pergunta aberta faz a entrega voltar (`tests/test_conferencias_formulario.py`); e eu parei nas perguntas.
- D-1020, D-1021: nada a fazer pelo implementador (a trava continua desligada; nenhuma cópia apagada).

## Caminho e função

**Volta 4 (11/12/2026, D-1035):** a tabela dos caminhos mudados está na seção "Volta 4 — o formulário da entrega".

| caminho | função que ele usa |
|---|---|
| abrir agente (`Agent`, `Task`, `Workflow`) e retomar (`SendMessage` com "Ordem de serviço:") | `entrada_do_gancho.ler` → `chamador.contexto_do_gancho` → todas as peças de "abrir agente" (a 28 só no retomado) → `agentes.anotar_abertura` ou `agentes.religar` |
| editar (`Edit`, `Write`, ...) | `chamador.contexto_do_gancho` (a ordem do agente) → peça 22 |
| comando (`Bash`, `PowerShell`) | `chamador.contexto_do_gancho` (a ordem do agente) → peça 29 |
| ler (`Read`, depois de lido) | `__main__.gancho` → `agentes.anotar_leitura` |
| Central | peça 20 → `entrada_do_gancho.gravacoes_na_central` → `caminho_lido` |
| começo e nascimento | `agentes.ligar_nascimento` (o retomado fica com a ligação) e a peça 23 (`ganchos_que_faltam` e `PROVAS`, da configuração única) |
| o "pode", a entrega, fechar, parar | `chamador.contexto_do_comando` → as peças do momento (a entrega: 1, 14, 17, 18, 19, 21, 31) |
| formulário da entrega | `formulario.conferir` (F24, a pergunta aberta, a K21 com `--ordem`) e `porteiro_mudancas` (a K09) |
| os testes afetados / ao redor | `testes_afetados.calcular` (a Jedi em `quem_chama`) |
| a falha na partida | `falha_na_partida.rodar` → `julgar_todos`; a marca lida por `conversa_com_o_github.ultima_marca` |

A prova que cobra o mesmo resultado em todos os caminhos de cada peça: o teste da peça pelo gancho ou pelo chamador de
verdade (`tests/test_trava_c28_agente_retomado.py` e `tests/test_trava_linha_de_comando.py` pela linha de comando;
`tests/test_trava_c29_comando_do_agente.py` no Bash e no PowerShell; `tests/test_trava_chamador.py` confere que o
chamador roda todas as peças da pasta em cada momento).

## Máquina ou olho

Máquina: só testes (o tipo de prova da ordem é "teste"). Nada de imagem nem de tela.

## Ressalvas

**Volta 4 (11/12/2026, D-1035):** as 9 ressalvas da volta 4 estão na seção "Volta 4 — o formulário da entrega" (a principal: nada rodou dentro do Claude Code com a trava ligada; a entrada sem `cwd` confere só o texto).

1. **Nada rodou dentro do Claude Code.** Os ganchos novos (o `SendMessage`, o `Bash`/`PowerShell`, o `Read` depois de
   lido) foram rodados como o Claude Code os roda (o JSON da documentação na entrada), mas só a ligação mostra se ele
   os chama em cada caso. Em especial: o nome do campo da mensagem do `SendMessage` não está na documentação.
2. **(Resolvido em 09/12, D-1025: a gerente instalou.) A Jedi não estava no `.venv` do PC nem no GitHub** (instalar foi negado pela permissão do PC). O
   `tests/test_trava_testes_afetados.py` falha sem ela (de propósito, não pula). Rodei com a Jedi de um ambiente do
   rascunho no `PYTHONPATH`.
3. **(Resolvido em 09/12, `f04ca143`.) O trabalho "Falha na partida" não estava no workflow** (o workflow mora noutro ramo): o texto a copiar está em
   `.github/workflows/PARA-A-GERENTE-volta3-da-trava.md`. Até lá, a K21 de uma ordem de conserto fica "não conferido".
4. **A peça 29 barra também o comando que só lê a pasta principal** (pergunta 3). E não vê o programa que grava na
   pasta principal sem o caminho escrito no comando.
5. **Com a trava ligada hoje**, ela recusaria: o `implementador` e o `verificador` da pasta principal (sem o `skills:` e
   sem a skill `sem-gambiarra`, D-998); esta própria ordem (sem `## Páginas de teste`, D-997; e o papel "implementador
   (novo)" não é o nome do papel, peça 2, que já era assim antes desta volta).
6. **O F19 e a K10** ainda esperam o relatório de quem quebra no ramo de quem construiu (D-999 mudou isso); a ordem
   mandou tirar só a frase.
7. A peça 31 conta só imagens gravadas na pasta da ordem e abertas com a ferramenta de ler; imagem aberta por comando
   (ex.: um programa) não conta como aberta.
8. Cada comando de agente passa a rodar o gancho (um Python, ~0,5 s).

## Ideias e bugs

- Ideia para a Lista de espera: quando a Jedi estiver no `.venv`, ligar o `testes-afetados` ao `entregar` da trava
  (D-1015 diz que a trava roda o comando na entrega).
- Bug para a Lista de bugs (09/12/2026, peça 2): o Cabeçalho desta ordem diz "Papel do agente: implementador (novo)", e
  a peça 2 compara o texto inteiro com o nome do papel: recusaria a abertura. Já era assim antes desta volta.

## Perguntas para o Samuel

Nenhuma. As três de 09/12 foram respondidas pelo Samuel no mesmo dia (D-1023 e D-1025; ver "Volta 3, continuação").

## Decisões procuradas antes de cada pergunta

Não se aplica: não há pergunta aberta nesta entrega.

## Testes com peça de mentira

**Volta 4 (11/12/2026, D-1035):** `tests/test_trava_falha_na_partida.py::test_tem_que_barrar_volta4_a_k21_acha_sozinha_a_ordem_de_conserto_do_ramo` e `::test_nao_pode_barrar_volta4_a_k21_sem_conserto_ou_com_a_falha_na_partida_certa` (a resposta do GitHub fixa). Prova de verdade: a leitura da marca no registro e a rodada 48854080643 ("FALHA NA PARTIDA: PASSOU").

- `tests/test_trava_comum_comando_do_gancho.py::test_tem_que_barrar_n6_sem_o_git_no_path_nunca_o_bash_do_path`: um
  `bash.exe` vazio no PATH finge o bash do WSL. Prova de verdade: o Git Bash de verdade, achado e usado nos testes da
  peça 23 e do comando do gancho, aqui e no GitHub.
- `tests/test_trava_falha_na_partida.py::test_tem_que_barrar_d1007_a_k21_da_ordem_de_conserto_cobra_a_falha_na_partida`:
  a resposta do GitHub é fixa (`ler_rodada`). Prova de verdade: o trabalho "Falha na partida" da rodada 48426258453
  (marca "FALHA NA PARTIDA: PASSOU" no registro dele) e a leitura da marca só no trabalho dela
  (`test_nao_pode_barrar_d1007_a_marca_lida_so_no_trabalho_dela`).

## Testes

**Volta 4 (11/12/2026, D-1035):** GitHub, rodada 48854080643 (commit `b2241e7d`, `-f partida=b9c3b643`): **verde em todos os trabalhos** depois de rodar de novo só a parte 3 da bateria (na primeira vez falhou o teste intermitente da gravura, `tests/test_decisoes_gravura_a_mao.py`, de fora desta entrega; passou no PC e na segunda vez). A "Falha na partida" deu `FALHA NA PARTIDA: PASSOU`, com os 10 testes novos "tem que barrar" falhando no `b9c3b643` por uma conferência; o porteiro, CONFERIDO. No PC, um arquivo por vez: os 63 arquivos da trava, das conferências e dos erros passam (668 testes, 3 pulados). Detalhe na seção "Volta 4", item 7.

- **GitHub, rodada 48426258453** (commit `97058b62`, `-f partida=6d69b1a3`): **verde em tudo**, inclusive o trabalho
  "Falha na partida": os 31 testes novos "tem que barrar" falham no código de `6d69b1a3` por uma conferência, e a marca
  é `FALHA NA PARTIDA: PASSOU`. O juiz do porteiro: conferido.
- No PC, um arquivo por vez: todos os `tests/test_trava_*.py`, `tests/test_erros.py` e `tests/test_conferencias_*.py`
  passam, com a Jedi instalada pela gerente no `.venv`.
- Os de reversão N1 e P2 falham no `1354458c` (código de antes daqueles consertos), provado no rascunho.
- Rodadas antes desta: 48396508442 e 48400667881 (vermelhas só pela Jedi que faltava no GitHub e pelo teste
  intermitente da gravura, de fora desta entrega; ver "Ideias e bugs").

## Commit

**Volta 4 (11/12/2026, D-1035):** último commit com código: `b2241e7d` (testado pela rodada 48854080643). Depois dele, só este ONDE-PAREI.

Último commit com código: `97058b62` (testado pela rodada 48426258453). Depois dele, só este ONDE-PAREI.

## Volta 3, continuação (09/12/2026, noite): as respostas do Samuel (D-1023, D-1025)

- **D-1023 ("ok"):** mudei os três testes antigos, cada commit citando a D-1023 e o nome do teste:
  `test_nao_pode_barrar_parar_ordem_aberta_com_a_decisao_e_abrir_ordem_aberta` (N8: a peça 16 recusa abrir de novo a
  ordem já aberta; teste novo `test_tem_que_barrar_n8_*`); `test_k11_aceita_a_mudanca_autorizada_e_o_teste_novo` (B8: a
  K11 só aceita a autorização se a decisão citada fala do teste pelo nome, palavra inteira; teste novo
  `test_tem_que_barrar_d994_*`); `test_nao_pode_barrar_o_caminho_inteiro_de_uma_ordem_certa` (o trabalho do agente no
  commit "Item 1 do plano", com a prova das decisões, e a entrega que grava a lista ao redor).
- **Item 5 terminado:** peça 32 (na entrega, um commit "Item N do plano: ..." por número do Plano, lido do ramo da
  ordem da partida à ponta; `conversa_com_o_git.mensagens_dos_commits` ganhou o "até") e peça 33 (na entrega da ordem
  que muda o programa, cada decisão das Decisões citada, pelo número inteiro, num `tests/test_decisoes*.py` da ponta do
  ramo; ordem que não muda o programa: não se aplica).
- **D-1025 (1):** a comparação dos PDFs saiu desta ordem; não construí. A peça 26 fica.
- **D-1025 (2):** a peça 29 continua barrando também a leitura da pasta principal por comando.
- **D-1025 (3):** a gerente instalou a Jedi no `.venv` e pôs no workflow a instalação do `requirements-dev.txt` e o
  trabalho "Falha na partida" (`f04ca143`). Apaguei o `.github/workflows/PARA-A-GERENTE-volta3-da-trava.md` (criado por
  mim nesta ordem).
- **D-1015, ligado à entrega:** o `entregar` da trava roda o `testes-afetados` na cópia da ordem, desde a partida, e
  grava `ao-redor-<commit>.txt` na pasta da ordem, na pasta principal (a gerente guarda, como as marcas). Se falhar
  (sem a cópia, sem a Jedi, o git), nada é marcado (saída 2).
- Peça 2 (o nome do papel) e F19/K10 (D-999): não mexi, como mandado.

**Ressalvas desta continuação:**
- A K11 (regra nova) acusa o teste antigo da crítica do plano (`test_tem_que_barrar_conserto_sem_copias_sem_critica_e_os_dois_titulos`),
  mudado pela D-1000, que não cita esse teste pelo nome; e dois testes de `tests/test_erros.py`, que vieram assim do
  ramo único. Fica para a gerente (uma linha no Livro que os cite, ou a aceitação na conferência).
- A peça 33 se aplica também às ordens da trava (o `regras_dos_agentes/` e o `tests/` são arquivo do programa, D-997): a
  ordem desta volta, entregue pela trava ligada, seria recusada (não há `tests/test_decisoes*.py` citando as decisões
  dela, e esses arquivos não estão no meu Pode mexer).
- A lista ao redor é calculada na cópia da ordem: se a cópia tiver mudança sem commit, ela conta também (o `git diff
  <partida>...HEAD` olha os commits; os arquivos soltos não entram, mas a Jedi lê o arquivo do disco).

## Volta 3, ajuste (11/12/2026; "pode" D-1027)

- **Item 11 (D-1027):** a peça 33 passou a aceitar, quando o trabalho da ordem é nas regras dos agentes (algum caminho do
  Pode mexer começa por `regras_dos_agentes/` ou `ganchos/`), a prova da decisão também em `tests/test_trava_*.py`,
  `tests/test_conferencias_*.py` ou `tests/test_erros.py`, citando o número inteiro da decisão. Nos outros trabalhos,
  continua só `tests/test_decisoes*.py`. A regra fica num lugar só (`onde_vale_a_prova`, na própria peça). Par novo:
  `test_tem_que_barrar_d1027_prova_nos_testes_da_trava_so_vale_no_trabalho_das_regras` (falha no `6d69b1a3`) e
  `test_nao_pode_barrar_d1027_nas_regras_a_prova_vale_nos_testes_delas`.
- **Item 12 (D-1026):** um commit (`45a136dd`) que toca os três testes e cuja mensagem cita os três nomes e a D-1026. A
  docstring de cada um ganhou só "Licença pelo nome: D-1026"; nada do que eles conferem mudou. A K11, rodada desde
  `6d69b1a3` com o Livro do ramo único, não acusa mais nenhum teste. A K12 acusa só
  `test_d955_o_engano_da_pagina_vazia_e_exemplo_do_dar_como_conferido_sem_prova`, de `tests/test_erros.py`, que veio
  sem docstring do ramo único e não foi mexido aqui.
- **GitHub, rodada 48818529366** (commit `45a136dd`, `-f partida=6d69b1a3`): **verde em todos os trabalhos**. A
  "Falha na partida" deu `FALHA NA PARTIDA: PASSOU`, com 32 testes novos "tem que barrar" falhando no `6d69b1a3` por
  uma conferência.

Último commit com código: `45a136dd` (testado pela rodada 48818529366). Depois dele, só este ONDE-PAREI.


## Volta 4 (11/12/2026; "pode" do Samuel D-1035): ordem `ORDEM-volta4.md`

Implementador novo (Opus 5.5, esforço alto; D-1001: a conferência da volta 3 deu NÃO ESTÁ PRONTO de novo), cópia
`.claude/worktrees/trava-pecas-volta4`, ramo `trava-pecas-volta4-2026-12-11`, partida `b9c3b643`. Lidos inteiros: o meu
papel, o `CLAUDE.md`, `memoria/INDICE.md`, a ordem, a conferência da volta 3 (`ec953582`), as skills `sem-gambiarra` e
`ordem-de-servico` (`skills-2026-12-08`), este ONDE-PAREI (Volta 3, continuação e ajuste), as linhas inteiras das
decisões da ordem no Livro (ramo único), as provas do conferente (`prova_c29.py`, `prova_d1007.py`, `dados_citados.py`,
no rascunho), e a documentação dos ganchos, dos agentes e das cópias de trabalho (worktrees) do Claude Code.

### Plano (copiado da ordem, com os mesmos números)

1. Ler o guia; anotar no ONDE-PAREI (seção "Volta 4") as decisões e o que já está escolhido e testado.
2. Achado 1 (o grave): ler a documentação do `cwd`; a peça 29 com a pasta onde o comando roda; o par de testes com os
   comandos da prova do conferente.
3. Achado 5 (o pequeno), na mesma peça.
4. Achado 3 (o formulário acha a ordem sozinho).
5. Achado 4 (a peça 31 e as imagens do antes e depois).
6. Achado 2 (a lista do "ao redor").
7. Rodar, um arquivo por vez, os testes mexidos; rodada inteira do GitHub com `-f partida=b9c3b643`.
8. ONDE-PAREI com o formulário da entrega, "Como cumpri cada uma" e a lista "caminho → função".

### Decisões que esta tarefa precisa cumprir (copiadas da ordem, que as copiou do Livro)

- D-991: "ok, mas essa trava nova não pode ficar ambigua" (o agente guarda só no ramo da ordem; barra o agente que
  mande trabalho para a versão principal por comando ou grave na pasta principal rodando um programa)
- D-993: "ok" (o comando dos testes afetados: "cita o nome de um arquivo de dados mudado"; a prova é a rodada do GitHub)
- D-1001: "sua sugestão" (da volta 2 em diante, um agente novo, que parte do ONDE-PAREI)
- D-1003: "ok" (peça da trava que conta as imagens contra as que o agente abriu de verdade)
- D-1007: "ok" (o teste de conserto só vale se falhar na partida por uma conferência; o GitHub confere)
- D-1015: "a opção 2, mas eu ainda vou querer usar o graphify no futuro" ("ao redor" calculado: quem chama, quem lê os
  dados que elas gravam, os testes que dependem disso)
- D-1025: (2) "ok" (a peça 29 barra todo comando do agente que cite a pasta principal fora da cópia dele, inclusive só
  para ler)
- D-1030: "não vai existir, como nós faziamos isso antes e para que isso vai servir?" (o antes e depois é o
  `conferencia.py`, como sempre)
- D-1035: "ok" (a volta 4: a peça 29 passa a olhar a pasta onde o comando roda; os outros quatro achados)

### O que já está escolhido e testado aqui

- As 33 peças e os 633 testes da volta 3 (`b9c3b643`), a rodada 48818529366 verde; os 8 achados da volta 2 e os 4 das
  skills, confirmados consertados pela conferência da volta 3: não mexo neles além do que os 5 achados exigem.
- Peça 29: `tests/test_trava_c29_comando_do_agente.py` (12 casos: push ao ramo único em 9 formas, gravação com o caminho
  escrito em 5 formas, o push do próprio ramo, a cópia, o `.venv/`, a pasta `-arquivos`, a gerente).
- K21 e falha na partida: `tests/test_trava_falha_na_partida.py`, `tests/test_conferencias_formulario.py` (`test_k21_*`).
- Peça 31: `tests/test_trava_c31_imagens_abertas.py`. Ao redor: `tests/test_trava_testes_afetados.py`.
- A trava continua desligada (`tests/test_trava_ganchos_para_ligar.py`); nenhum teste antigo muda (D-605).

### Como fica para quem usa e no livro

Nada muda para o Kaique nem no PDF: nenhum arquivo do programa dele muda. Muda só o que a gerente e os agentes veem
quando a trava for ligada: o comando de agente rodando fora da cópia dele passa a ser barrado; a entrega de conserto
passa a cobrar a falha na partida sem precisar de opção; as imagens do antes e depois passam a contar; a lista "ao redor"
fica menor e certa.

### Item 2 do plano: achado 1 (o grave), a peça 29 olha a pasta onde o comando roda

**O que li da documentação (11/12/2026):**
- Ganchos (https://code.claude.com/docs/en/hooks), campos comuns da entrada: "`cwd` | Current working directory when
  the hook is invoked"; e "`cwd` follows Claude: the `cwd` field in the hook's input JSON is the worktree root after
  Claude enters a worktree, and the new directory after Claude runs `cd`." O exemplo de entrada do PreToolUse do Bash
  traz `"cwd"` ao lado de `tool_input.command`. A página não diz, com todas as letras, qual `cwd` vem no gancho de um
  agente; diz que os ganchos de ferramenta de um agente rodam "the same configured hooks as in the main conversation",
  com o `agent_id` e o `agent_type`. PowerShell: "The fields match the Bash tool, with the command string in `command`".
- Agentes (https://code.claude.com/docs/en/sub-agents): "A subagent starts in the main conversation's current working
  directory. Within a subagent, `cd` commands don't persist between Bash or PowerShell tool calls". Então, no gancho
  de um agente, o `cwd` é a pasta da conversa principal (no PC, a pasta principal), e só o `cd` do próprio comando muda
  onde ele roda.
- Cópias de trabalho (https://code.claude.com/docs/en/worktrees, "How Claude Code enforces isolation"): o próprio Claude
  Code, num agente isolado, barra "a Bash, PowerShell, or Monitor command whose working directory resolves to the main
  checkout, or whose working directory it can't verify stays outside it", e o `git -C`/`cd` para a pasta principal; e
  diz o que escapa: "Without git: the command writes files there, such as with `cp`", e "inside a script, or when the
  command works out the path as it runs". Segui a mesma regra (a pasta que não se sabe barra).

**A causa:** a peça 29 só olhava o texto do comando (`e.texto`); a entrada do gancho não lia o `cwd`. A ordem de antes
mandou barrar o comando que cita a pasta principal, sem pensar que o agente começa dentro dela (D-1035).

**A regra, num lugar só:** `trava/comum/pasta_do_comando.py`, `pastas_onde_roda(comando, cwd)`: a pasta onde roda cada
parte do comando que faz alguma coisa, começando no `cwd` e mudada por cada `cd`, `chdir`, `pushd`/`popd`,
`Set-Location`/`sl`/`Push-Location`/`Pop-Location`, `cd -`, o fim de um subshell `( ... )`, o shell de dentro
(`bash -c`, `sh -c`, `powershell -Command`, `cmd /c`) e o `git -C <pasta>`. O texto de um heredoc (`<<FIM`) e de um
texto do PowerShell (`@'`...`'@`) não conta como comando. `cd` para variável ou conta (`$X`, `$(...)`, `%X%`) = pasta que
não se sabe. A regra "caminho dentro de pasta" (`dentro`) e a forma do caminho (`forma`) mudaram para lá; a peça 29
usa as duas (o `_forma` dela saiu: era a mesma conta).

**A peça 29** (item 3 de `BARRA`): barra o comando de agente com alguma parte rodando na pasta principal e fora da
cópia da ordem dele (a outra cópia em `.claude/worktrees/` também), e o que não dá para saber onde roda. Não separa
"grava" de "lê": um comando rodando na pasta principal é barrado mesmo que só leia, como a D-1025 (2) já decidiu para o
comando que cita a pasta (separar ler de gravar num comando qualquer não tem jeito exato; o Claude Code também não
separa). A mensagem diz o que fazer: "comece o comando com `cd "<a cópia>" &&`".

**Escolha minha, para a gerente conferir:** se a entrada vem **sem** `cwd`, a pasta de antes do primeiro `cd` não se sabe
e não conta (a peça confere o texto e as pastas depois de um `cd` com caminho escrito). Por quê: a documentação diz que
o Claude Code sempre manda o `cwd` (é campo comum de toda entrada), e os testes antigos da peça (D-605) mandam o
comando sem `cwd` e esperam que o push do próprio ramo passe. Barrar a entrada sem `cwd` seria o lado seguro, mas
mudaria esses testes antigos; não mudei. Fica como ressalva.

**Testes (em `tests/test_trava_c29_comando_do_agente.py`, pelo gancho de verdade, com o `cwd` na entrada):**
- tem que barrar: os 5 comandos da prova do conferente rodando na pasta principal (`git add -A && git commit -m x`,
  `git push`, `echo x > core/filtros.py`, `Set-Content -Path core\filtros.py -Value x` no PowerShell,
  `python -m pip install --upgrade numpy`); os vizinhos que entram na cópia e voltam (`pushd`/`popd`, o subshell,
  `cd -`, `bash -c`, `Push-Location`/`Pop-Location`); a saída da cópia por caminho relativo (`cd ../<principal>`,
  `git -C ../<principal>`); o `cd` para pasta que não se sabe;
- não pode barrar: os mesmos 5 comandos na cópia (com `cd "<cópia>" &&`, com `Set-Location "<cópia>";`, ou com o `cwd`
  já na cópia); o heredoc com `cd` no texto; uma pasta fora da pasta principal; a pasta de nome parecido.

### Item 3 do plano: achado 5 (o pequeno), o push com o caminho do `git.exe` entre aspas

**A causa:** o padrão `GIT_PUSH` da peça 29 pedia espaço logo depois de `git`/`git.exe`; com o caminho entre aspas
(`"C:\Program Files\Git\cmd\git.exe" push ...`, o jeito do PowerShell com `&`), vinha a aspa. **O conserto:** a aspa
(simples ou dupla) que fecha o nome do programa conta como fim dele, no mesmo padrão (um lugar só). Testes: tem que
barrar o push ao ramo único com o caminho entre aspas duplas no Bash, com `&` e aspas duplas e simples no PowerShell
(inclusive `--all`); não pode barrar o push do próprio ramo com o caminho entre aspas, na cópia.

### Item 4 do plano: achado 3, o formulário acha a ordem sozinho

**A causa:** a K21 só sabia que a entrega era de conserto se a gerente passasse `--ordem` (`_e_conserto(None)` é falso),
e nenhum texto ensina isso; e a rodada sem `-f partida=` não tem o trabalho "Falha na partida".

**A regra, num lugar só:** a ligação ramo → ordem é a linha "Ramo:" do Cabeçalho (cada ordem tem ramo próprio, peça 9),
lida do arquivo da ordem na pasta principal, como a trava lê (`ordens_que_contam.ordens_da_pasta`). Função nova
`ordens_que_contam.ordens_do_ramo(raiz, pasta, ramo)` (aceita qualquer cópia: acha a pasta principal pelo git). O
formulário (`formulario.conserto_da_entrega`) usa a ordem dada (`--ordem`, continua valendo) ou, sem ela, a ordem da pasta
do ONDE-PAREI ligada ao ramo do pedido (o do pacote da gerente):
- uma ordem do ramo: conserto se tem "## A regra do programa" (a leitura única, `ordem_lida`); a K21 cobra a marca;
- ordens na pasta e nenhuma (ou mais de uma) com esse ramo, ou o git/disco falha: **pendente** (não conferido), nunca
  passa;
- pasta sem ordem nenhuma (trabalho de antes das ordens, como os testes antigos do formulário): não é conserto, com um
  **aviso** que diz que a K21 não cobra a falha na partida. Escolha minha, para não mudar os testes antigos (D-605); a
  gerente confere.
- A rodada sem o trabalho "Falha na partida" já ficava pendente; a frase dizia "a mudança do workflow ainda não foi
  aplicada" (velha desde `f04ca143`) e agora diz o comando: "dispare a rodada com `-f partida=<a partida do pedido>`".

**Testes** (`tests/test_trava_falha_na_partida.py`, o formulário de verdade, sem `ordem=`; a resposta do GitHub é fixa):
tem que barrar: o conserto do ramo com a rodada sem a falha na partida (pendente); a volta 2 de conserto ao lado de outra
ordem, com BARROU (problema); o conserto entregue numa cópia de trabalho, com a ordem só na pasta principal (pendente);
ordens na pasta e nenhuma do ramo (pendente). Não pode barrar: a ordem de construção do ramo; o conserto com PASSOU; a
pasta sem ordem (só o aviso).

**Ressalva:** esta própria ordem (`ORDEM-volta4.md`) tem "## O objetivo", e não "## A regra do programa": pela regra de
hoje ela não é "de conserto", e a K21 não cobraria dela a falha na partida (a rodada desta volta é disparada com
`-f partida=b9c3b643` assim mesmo, como a ordem pede).

### Item 5 do plano: achado 4, a peça 31 vê as imagens do antes e depois

**A causa:** a peça 31 só contava as imagens guardadas no git dentro da pasta da ordem; a ferramenta de antes e depois
(`conferencia.py`, D-1030) grava em `relatorios/conferir/<item>-<data>/` da pasta onde roda (a cópia), e o `.gitignore`
deixa as imagens dali fora do git.

**O conserto (sem mexer no `conferencia.py`):** a peça 31 conta também as imagens (`.png`, `.jpg`, `.jpeg`, a lista
única de `agentes.e_imagem`) de `relatorios/conferir/` da cópia da ordem criadas no disco depois do commit de partida
(`imagens_do_antes_e_depois`; a hora do commit por `conversa_com_o_git.hora_do_commit`, a peça única do git; a do disco,
`st_birthtime` do Windows). Olhei a hora de cada imagem, e não só a da pasta: numa cópia nova todas as pastas antigas de
`relatorios/conferir/` nascem na hora do checkout (só com os `.md`), e a pasta `_referencias` pode ganhar imagem nova
numa rodada; a imagem é o que a D-1003 conta. A pasta fica num lugar só na peça (`PASTA_DO_ANTES_E_DEPOIS`), com o
comentário de que vem do `conferencia.PASTA_CONFERIR` (não importo o `conferencia.py`: ele carrega o OpenCV e o numpy, e
o gancho roda a cada leitura). Sem a cópia da ordem no disco, a peça recusa ("não deu para contar"), em vez de passar.

**Testes** (`tests/test_trava_c31_imagens_abertas.py`, gancho de verdade): tem que barrar a imagem do antes e depois que
o agente não abriu; tem que barrar a cópia que não existe; não pode barrar todas abertas, nem as imagens de antes da
partida (partida com a hora no futuro, para não depender do relógio).

### Item 6 do plano: achado 2, a lista do "ao redor" sem ruído e sem esquecer quem lê

**A causa:** "quem lê os dados" era toda função de qualquer arquivo que tivesse, em qualquer lugar (comentário
inclusive), o mesmo nome de arquivo que uma função mudada tinha, mesmo que a mudada só lesse o dado; `.md` contava como
dado; o nome guardado numa constante (`ARQUIVO = "trava-agentes.json"`) não era visto pela função que a usa por outra
(`religar` → `_gravar` → `_arquivo` → `ARQUIVO`).

**A regra, num lugar só (`testes_afetados.py`):**
- `dados_citados(módulo, função)`: o arquivo de dados citado **no código** da função: num texto entre aspas (sem
  comentário e sem docstring, pela leitura única `leitura_do_codigo.textos_do_codigo`), numa constante do módulo, numa
  constante importada de outro módulo (`from m import X as Y`, `m.X`, pela leitura única dos imports
  `leitura_do_codigo.nomes_importados`, que divide com `importacoes` a conta do import relativo), ou numa função do
  mesmo módulo que ela chama. A mesma regra vale para os testes afetados (a) ("cita um arquivo de dados mudado").
- `DADOS` sem `.md` (o `CLAUDE.md` e os `ONDE-PAREI.md` são texto para gente).
- `grava(módulo, função)`: a função grava algum arquivo (`open` com w/a/x/+, `.write_text`, `.write_bytes`,
  `os.replace`, `os.rename`, `shutil.copy`/`copy2`/`copyfile`/`move`), ela ou uma do mesmo módulo que ela chama. Só a
  função mudada que grava, e de fora de `tests/`, diz quais dados "foram gravados" (D-1015: "quem lê os dados que
  elas gravam"); a que só lê (ex.: a peça 26 lendo o `gabarito/lista.json`) não puxa quem também lê.

**Prova no projeto de verdade** (o comando rodado nesta cópia, partida `6d69b1a3`, a mesma da conferência da volta 3;
212 s, quase tudo da Jedi): "quem lê" caiu de 145 linhas para 63; saíram o CLAUDE.md, o `lista.json` (os 30 scripts
velhos e o `conferencia.py`); entraram as leitoras do `trava-agentes.json` (`agentes._ler`, `ordem_do_agente`,
`esperando_nascer`...); nos testes afetados, saíram os 12 do programa que só citavam algum `ONDE-PAREI.md` (ficaram 3
do programa, que importam um módulo mudado das regras).

**Testes** (`tests/test_trava_testes_afetados.py`, git e Jedi de verdade num código de exemplo): tem que achar quem lê o
dado gravado por uma constante (no mesmo módulo, pela constante importada com `as`, pelo `modulo.CONSTANTE`, e a função
de ajuda que a usa); tem que não listar o comentário/docstring, o `.md`, o nome de um código de exemplo dentro de um
teste, a função que só lê um dado, e o teste que cita um `ONDE-PAREI.md`; não pode barrar: o teste mudado continua nos
afetados, quem lê outro dado e a própria mudada não entram.

### Item 7 do plano: os testes

- **Os testes novos "tem que barrar" falham no `b9c3b643` por uma conferência** (rodado no PC com
  `python -m regras_dos_agentes falha-na-partida --partida b9c3b643`, ponta `b2241e7d`): os 10 testes novos, todos
  "certo: falha por uma conferência na partida", marca `FALHA NA PARTIDA: PASSOU`:
  - `test_trava_c29_comando_do_agente.py`: `..._comando_sem_cd_rodando_na_pasta_principal` (5 casos),
    `..._os_vizinhos_do_cd_que_voltam_para_a_pasta_principal` (5), `..._saindo_da_copia_por_caminho_relativo_ou_para_pasta_que_nao_se_sabe`,
    `..._a_pasta_do_comando_que_nao_se_le`, `..._push_com_o_caminho_do_git_entre_aspas` (3);
  - `test_trava_falha_na_partida.py`: `..._a_k21_acha_sozinha_a_ordem_de_conserto_do_ramo` (4);
  - `test_trava_c31_imagens_abertas.py`: `..._imagem_do_antes_e_depois_que_o_agente_nao_abriu`,
    `..._a_copia_da_ordem_que_nao_existe`;
  - `test_trava_testes_afetados.py`: `..._quem_le_o_dado_gravado_por_uma_constante`,
    `..._o_ao_redor_sem_comentario_sem_md_e_sem_exemplo_de_teste`.
- **No PC, um arquivo por vez**, os 63 arquivos `tests/test_trava_*.py`, `tests/test_conferencias_*.py` e
  `tests/test_erros.py` na ponta `b2241e7d`: **os 63 passam**, 668 testes passaram e 3 pulados (os 3 de
  `test_trava_windows.py`, como antes). Também `tests/test_decisoes_gravura_a_mao.py` (ver a rodada): 15 passam.
- **GitHub, rodada 48854080643** (`-f ramo=trava-pecas-volta4-2026-12-11 -f partida=b9c3b643`, commit `b2241e7d`):
  a "Falha na partida" verde, com os 10 testes novos "certo" e `FALHA NA PARTIDA: PASSOU`; o porteiro "CONFERIDO";
  botões e prints, partes 1, 2, 4 e 5 da bateria verdes. **A parte 3 falhou na primeira vez** num teste do programa,
  `tests/test_decisoes_gravura_a_mao.py::test_d659_g_outros_filtros_a_mao_nada_e_procurado_e_sai_igual_ao_de_antes[original]`
  ("procurou: [0]"), que não importa nada do que mudei (só `core/` e `ui/`; nenhum arquivo do programa mudou nesta
  volta), passa no PC, e é o mesmo teste intermitente da gravura que já tinha falhado nas rodadas da volta 3. Mandei
  rodar de novo só o trabalho que falhou (`gh run rerun --failed`); o resultado está no "Testes" do formulário abaixo.

## Volta 4 — o formulário da entrega

### Item 8 do plano: o formulário

**O que foi feito.** Os 5 achados da conferência da volta 3, cada um na causa e num lugar só: (1) a peça 29 olha a
pasta onde o comando roda (o `cwd` do gancho e cada `cd` do comando); (5) o push com o `git.exe` entre aspas é barrado;
(3) o formulário acha sozinho a ordem do ramo e cobra a falha na partida no conserto; (4) a peça 31 conta as imagens do
antes e depois; (2) o "ao redor" segue o dado gravado, sem comentário, sem `.md`, achando a constante.

**Arquivos criados ou alterados (volta 4):**
- `regras_dos_agentes/trava/comum/pasta_do_comando.py` (novo)
- `regras_dos_agentes/trava/comum/entrada_do_gancho.py` (o `cwd`), `regras_dos_agentes/trava/pecas/c29_comando_do_agente.py`
- `regras_dos_agentes/trava/comum/ordens_que_contam.py` (`ordens_do_ramo`), `regras_dos_agentes/formulario.py`
  (`conserto_da_entrega`, a frase da rodada sem a falha na partida), `regras_dos_agentes/__main__.py` (a ajuda do `--ordem`)
- `regras_dos_agentes/trava/pecas/c31_imagens_abertas.py`, `regras_dos_agentes/conversa_com_o_git.py` (`hora_do_commit`)
- `regras_dos_agentes/testes_afetados.py`, `regras_dos_agentes/leitura_do_codigo.py` (`textos_do_codigo`,
  `nomes_importados`, `_modulo_do_from`)
- `tests/test_trava_c29_comando_do_agente.py`, `tests/test_trava_falha_na_partida.py`,
  `tests/test_trava_c31_imagens_abertas.py`, `tests/test_trava_testes_afetados.py` (só testes novos; nenhum antigo mudou)
- este ONDE-PAREI

**Como cumpri cada uma:**
- D-991 ("essa trava nova não pode ficar ambigua"): a peça 29 barra o comando de agente que roda na pasta principal fora
  da cópia, em qualquer jeito de chegar lá, e o push ao ramo único com o `git.exe` entre aspas
  (`tests/test_trava_c29_comando_do_agente.py::test_tem_que_barrar_volta4_*`; os mesmos comandos na cópia passam,
  `test_nao_pode_barrar_volta4_*`). A lista do que barra está escrita na peça (`BARRA`, item 3).
- D-1025 (2) (barrar também a leitura): o comando rodando na pasta principal é barrado mesmo que só leia, como o que
  cita a pasta (o mesmo item 3 de `BARRA`).
- D-1007 (o teste falha na partida): o formulário acha a ordem sozinho e cobra a marca
  (`tests/test_trava_falha_na_partida.py::test_tem_que_barrar_volta4_a_k21_acha_sozinha_a_ordem_de_conserto_do_ramo`);
  a rodada sem o trabalho "Falha na partida" fica pendente e diz o `-f partida=`.
- D-1003 (abrir cada imagem): a peça 31 conta as imagens do antes e depois
  (`tests/test_trava_c31_imagens_abertas.py::test_tem_que_barrar_volta4_*`).
- D-1030 (o antes e depois é o `conferencia.py`, como sempre): a peça 31 olha onde ele grava; o `conferencia.py` não mudou.
- D-1015 e D-993 ("ao redor" calculado; "cita o nome de um arquivo de dados mudado"):
  `tests/test_trava_testes_afetados.py::test_tem_que_barrar_volta4_*` e a lista do projeto de verdade (item 6).
- D-1001 (agente novo na volta 2 em diante): sou um agente novo, que partiu deste ONDE-PAREI e do `b9c3b643`.
- D-1035 ("ok"): os 5 achados, só eles; a trava continua desligada (`tests/test_trava_ganchos_para_ligar.py` passa).

**Caminho e função (volta 4):**

| caminho | função que ele usa |
|---|---|
| comando de agente (`Bash`, `PowerShell`) | `entrada_do_gancho.ler` (o `cwd`) → `chamador.contexto_do_gancho` → peça 29 → `pasta_do_comando.pastas_onde_roda` e `dentro`/`forma` (os mesmos para o caminho escrito, `caminhos_fora_da_copia`) |
| a prova da peça 23 (aviso ao abrir) | a mesma peça 29, pelo push ao ramo único (sem mudança) |
| formulário da entrega (`python -m regras_dos_agentes entrega`) | `formulario.conferir` → `conserto_da_entrega` → `ordens_que_contam.ordens_do_ramo` → `ordens_da_pasta` (a leitura da trava) e `ordem_lida.ler(...).conserto` → `_conferir_github` |
| a entrega da trava (`entregar`) | peça 31 → `imagens_gravadas` (git) e `imagens_do_antes_e_depois` (disco da cópia), `agentes.imagens_lidas` |
| testes afetados e "ao redor" (o comando e o `entregar`) | `testes_afetados.calcular` → `testes_afetados` (a), `quem_le_os_dados` → `grava` e `dados_citados` (a regra única de "citar um dado") |

**Testes com peça de mentira (volta 4):**
- `tests/test_trava_falha_na_partida.py::test_tem_que_barrar_volta4_a_k21_acha_sozinha_a_ordem_de_conserto_do_ramo` e
  `::test_nao_pode_barrar_volta4_a_k21_sem_conserto_ou_com_a_falha_na_partida_certa`: a resposta do GitHub
  (`ler_rodada`) é fixa. Prova de verdade: a leitura da marca no registro da rodada (`test_nao_pode_barrar_d1007_a_marca_lida_so_no_trabalho_dela`)
  e a rodada 48854080643, cujo trabalho "Falha na partida" deu `FALHA NA PARTIDA: PASSOU`.
- Os testes da peça 29 mandam ao gancho de verdade a entrada que a documentação descreve (com o `cwd`); o que o Claude
  Code manda de fato só se vê com a trava ligada (ressalva 1).

**Ressalvas (volta 4):**
1. **Nada rodou dentro do Claude Code com a trava ligada.** Em especial: a documentação não diz com todas as letras
   qual `cwd` vem no gancho de um agente; pela página dos agentes é a pasta da conversa principal. Se viesse a pasta do
   próprio agente depois de um `cd` antigo, a peça continua certa (ela olha a pasta que vier e os `cd` do comando).
2. **Entrada sem `cwd`** (a documentação diz que sempre vem): a pasta de antes do primeiro `cd` não conta; a peça
   confere o texto e as pastas depois de um `cd` com caminho escrito. Escolhi assim para não mudar os testes antigos da
   peça (D-605), que mandam o comando sem `cwd`. Barrar a entrada sem `cwd` seria o lado mais seguro: a gerente decide.
3. **A peça 29 não vê** (como o próprio Claude Code diz do isolamento dele): um programa ou script que monta o caminho
   da pasta principal enquanto roda; `GIT_DIR`/`--git-dir`/`--work-tree` relativos; a ferramenta `Monitor`, que também
   roda comando e não está no gancho (ver "Ideias"); caminho com junção ou nome curto do Windows.
4. **Barrar o comando que só lê na pasta principal** (ex.: `git log` sem `cd`): o agente tem de começar todo comando
   com `cd <cópia> &&`, que é o que as ordens já mandam.
5. **A pasta sem ordem nenhuma** (achado 3) passa sem cobrar a falha na partida, com um aviso (trabalho de antes das
   ordens, como os testes antigos do formulário). Escolha minha, para a gerente conferir.
6. **Esta ordem (`ORDEM-volta4.md`) tem "## O objetivo"**: pela regra de hoje não é "de conserto", e a K21 não cobraria
   dela a falha na partida (a rodada foi disparada com `-f partida=b9c3b643` assim mesmo).
7. **A hora do disco** (achado 4): a imagem conta se nasceu depois da hora do commit de partida. Uma cópia reaproveitada,
   com imagens de antes, fica de fora por isso; o relógio do PC errado mudaria a conta.
8. **"Grava" é uma lista de jeitos** (`GRAVA_PELO_METODO`, `GRAVA_PELO_MODULO`, `open` com w/a/x/+): a função mudada que
   grava por outro jeito (ex.: por uma função de outro módulo, como `relatorio.gravar`) não puxa quem lê. E o mesmo nome
   de arquivo em pastas diferentes (ex.: `resultado.json`) ainda junta leitoras de arquivos diferentes.
9. **O F19 e a K10** (D-999) e as observações 1, 3, 8, 10 e 11 da conferência da volta 3 ficaram como estavam (fora dos
   5 achados).

**Ideias e bugs (volta 4):**
- Ideia para a Lista de espera: pôr a ferramenta `Monitor` no gancho dos comandos (ela também roda comando; o Claude
  Code a confere junto com o Bash no isolamento das cópias).
- Ideia: a K21 tratar como conserto também a volta de conserto escrita com "## O objetivo" (como esta).

**Perguntas para o Samuel:** nenhuma.

**Rodada do GitHub, resultado final:** 48854080643 verde em todos os trabalhos depois de `gh run rerun --failed` (só a
parte 3, que tinha falhado no teste intermitente da gravura). "Falha na partida": `FALHA NA PARTIDA: PASSOU`.

**Situação da volta 4 (11/12/2026, noite):** itens 1 a 8 feitos; entregue à gerente. Último commit com código: `b2241e7d`
(rodada 48854080643 verde). "Perguntas para o Samuel": nenhuma; duas escolhas minhas para a gerente conferir (ressalvas 2 e 5).
