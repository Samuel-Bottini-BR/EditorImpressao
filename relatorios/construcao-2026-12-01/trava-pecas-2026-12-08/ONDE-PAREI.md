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
