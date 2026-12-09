# As regras repetidas e as regras ambíguas: as duas listas

Para o Samuel aprovar uma por uma. Feito em 08/12/2026 por um conferente novo, só lendo. **Nada foi apagado nem mudado**:
as cópias só saem quando as skills entrarem no projeto e a trava e o porteiro estiverem ligados, seguindo o que você
aprovar aqui.

## A conta

- **Cerca de 505 regras diferentes** para os agentes (as cerca de 500 da conferência anterior, mais umas 5 que só estão
  nos lugares novos: o plano da construção com os Adendos 4 a 6 e o alto do "estado atual"). A tabela de erros tem mais
  41 itens (37 erros e 4 trapaças): não contei como regra, porque cada erro é o avesso de uma regra (veja o fim da lista 1).
- **72 regras estão escritas em mais de um lugar.**
- **Cerca de 272 cópias saem** se você aprovar tudo. Em cada regra fica um lugar só.
- **Em 26 das 72, as cópias dizem coisas diferentes.** Em cada uma há o texto único proposto, ou o número do item da lista 2 que o traz.
- **31 regras ambíguas**: as 28 da conferência anterior e 3 novas, dos lugares novos.
- **Para onde vai o lugar que fica:**

| destino | regras repetidas (lista 1) | regras ambíguas (lista 2) |
|---|---|---|
| trava (inclui o porteiro, o formulário da entrega e as permissões) | 34 | 11 |
| skill | 21 | 12 |
| CLAUDE.md | 10 | 5 |
| teste no GitHub | 4 | 3 |
| sai de todo lugar (vencida ou repetida dentro de outra) | 2 | — |
| espera você decidir | 1 | — |
| **total** | **72** | **31** |

A conta das cópias é à mão, arquivo por arquivo; a margem é de uns 5%. Cada linha diz o arquivo e a linha de cada cópia.

## Como ler

**O que "fica" quer dizer.** Segui o destino que a triagem de 27/11 deu a cada regra. Quando o destino é a trava ou um
teste, o que fica é a conferência por programa, e todas as cópias escritas saem (você decidiu, no Adendo 5: "Skill diz
como fazer; trava diz o que não pode"). Quando o destino é skill, fica a frase da skill. Quando é o CLAUDE.md, fica uma
frase lá.

**O que não conto como cópia que sai:**
- **O plano da construção, o Livro de decisões e o "estado atual"**: são o registro das suas decisões, e só você muda o
  plano. Aparecem nas linhas como "registro".
- **O código da trava, do porteiro e do formulário**: é o lugar que fica, quando o destino é a trava.
- **A pergunta do conferente na skill de criticar plano** ("o teste falha mesmo antes?"): é a mesma regra vista por quem
  confere, não uma cópia dela.

**A ordem de apagar (sua decisão de 08/12):** primeiro as skills entram no projeto; o CLAUDE.md e os arquivos dos agentes
só encolhem depois da trava e do porteiro ligados. Quando o lugar que fica ainda não existe (marcado "a fazer"), a cópia
escrita continua até ele existir.

**Os nomes dos lugares** (coluna "onde"):

| abreviação | arquivo |
|---|---|
| CL | `CLAUDE.md` (ramo único, 864 linhas) |
| imp, ver, lay, pes | `.claude/agents/implementador.md`, `verificador.md`, `layout.md`, `pesquisador.md` |
| RT | `memoria/geral/regras-de-trabalho.md` (o resumo das regras na memória) |
| PC | `docs/plano/CONSTRUCAO-2026-11-30.md` (o plano da construção) — registro |
| EA | `docs/plano/ESTADO-ATUAL.md` — registro |
| sk perguntar, sk central, sk tela, sk conferir, sk investigar, sk criticar, sk publicar | as 7 skills (`.claude/skills/<nome>/SKILL.md`, ramo `skills-2026-12-08`, `70402b19`) |
| c01 a c23 | as peças da trava (`regras_dos_agentes/trava/pecas/`, ramo `trava-pecas-2026-12-08`, `6d69b1a3`) |
| form | `regras_dos_agentes/formulario.py` (ramo da trava) — o formulário da entrega |
| port | `regras_dos_agentes/porteiro.py` (ramo único) — as conferências K01 a K25 |
| erros | `regras_dos_agentes/erros.json` (ramo único) |

---

## Lista 1 — As regras repetidas: qual cópia fica e quais saem

As mais arriscadas primeiro (palavras diferentes, ou já deu errado). "Saem" é o número de cópias escritas que saem.

### As cinco mais arriscadas

| # | A regra | Onde está (todas as cópias) | Fica | Saem | As cópias dizem coisas diferentes? Texto único |
|---|---|---|---|---|---|
| D1 | Todo conserto ganha um teste que falha no código de antes e passa no novo | CL:247-251 · imp:104-107 · lay:104-107 · ver:131-133 · RT:68-70 · RT:139 · sk investigar:76-77 · (sk criticar:25, pergunta do conferente) · (PC:89, registro) | **teste no GitHub** que roda o teste novo no commit de partida (a fazer) + a frase de sk investigar:76-77 | 6 | Sim: CL diz "mostra que ele acusa o defeito"; os agentes só dizem "falhou lá". Já houve "falhou" porque o botão nem existia. Texto único: o do item A1 da lista 2. |
| D2 | Nunca "APROVADO"; só você aprova; quem escreve "PRONTO PARA CONFERIR" | CL:181-183 · CL:435-437 · CL:501-503 · imp:36-37 · ver:20-21 · ver:80 · RT:16-17 · RT:23-24 · sk criticar:62 · port:70-71 (K10) | **trava**: K10 (port:70-71) | 9 | Sim: CL:181 diz "o Claude Code pode escrever PRONTO"; imp:36-37 diz "quem escreve isso é o verificador" (sua decisão de 19/11). Texto único: "Só o Samuel aprova. 'PRONTO PARA CONFERIR' só quem confere escreve, no ramo dele." |
| D3 | Onde rodam os testes: o conjunto inteiro só no GitHub; no PC, um arquivo de teste por vez | CL:209-243 · CL:426 · imp:27-29 · imp:89-95 · lay:58 · lay:89-95 · ver:27-28 · ver:116-122 · pes:75-81 · RT:62-63 · RT:76-77 · RT:137 · port:91 (K21) | **trava**: K21 (port:91) + permissão "o conjunto inteiro não roda no PC" (a fazer). O jeito de disparar a rodada vai para a skill da ordem de serviço e entrega (a fazer) | 12 | Sim: imp:27-29, ver:27-28 e lay:58 ainda mandam rodar o conjunto inteiro no PC; os blocos de 19/10 do mesmo arquivo dizem o contrário. Texto único: "No PC, um arquivo de teste por vez. O conjunto inteiro roda no GitHub; a entrega traz o número da rodada." |
| D4 | Velocidade: o filtro do GitHub; a medida que vale é da gerente, no fim da fase | CL:217 · CL:221 · CL:229-238 · CL:427-429 · imp:30-32 · imp:96-98 · lay:96-98 · ver:29-31 · ver:123-125 · pes:82-84 · RT:64-67 · RT:138 · form:88 (campo "Velocidade") | **teste no GitHub** (a rodada de velocidade antes e depois) + o campo do formulário | 10 | Sim: imp:30-32 e ver:29-31 mandam rodar o teste de velocidade; os blocos de 19/10 dizem "não rode completo no PC". Texto único: o do item A25 da lista 2. |
| D5 | Em que ramo se trabalha, e quem junta | CL:514-517 · imp:43-44 · lay:39-41 · RT:10-11 · RT:82-84 · c09:31 · c18:22 · (PC:71 e PC:214, registro) | **trava**: peças 9 e 18 | 5 | Sim: "master" (CL, imp, lay), "fase-1" (RT) e "ramo único" (plano e trava). Texto único: o do item A9 da lista 2. |

### Testes, conferência e entrega

| # | A regra | Onde está | Fica | Saem | Diferem? Texto único |
|---|---|---|---|---|---|
| D6 | À vista ou escondido | CL:777 · RT:93-94 · RT:171 · sk tela:12-23 · sk publicar:17-19 e 59-62 | **skill** tela-do-programa (sk tela:12-23) | 3 | Sim: CL:777 "nada em área escondida"; a skill tem a lista do que pode ficar escondido. Texto único: o do item A6. |
| D7 | Ideia nova vai para a Lista de espera; bug que não impede vai para a Lista de bugs; bug que impede é consertado | CL:510-513 · imp:49-56 · lay:67-68 · ver:95 · RT:36 · RT:41-42 · form:89 ("Ideias e bugs") · (PC:14, registro) | **trava**: o campo "Ideias e bugs" + as peças 17 e 22 (nada fora do "Pode mexer") | 6 | Sim: "bug que impede, conserte" (CL, imp, RT) contra "nada fora do Pode mexer" (plano e trava). Texto único: o do item A3. |
| D8 | Quais páginas no antes e depois | CL:169 · CL:430-431 · ver:32-34 · RT:71-72 · sk conferir:101-105 · c13:28 · (PC:36, registro) | **skill** conferir-testes-visuais (sk conferir:101-105) + peça 13 | 4 | Sim: CL:169 "todos os PDFs"; os outros "só as páginas-gabarito". Fica o da skill (sua decisão de 30/11). |
| D9 | Abrir todas as imagens | CL:170 · CL:431 · CL:501-503 · ver:35-40 · RT:15-17 · RT:71-72 · sk conferir:25-32 e 64-71 | **skill** conferir-testes-visuais | 6 | Sim: a skill (linhas 31-32) deixa abrir "alguma imagem de cada caso". Texto único: o do item A7. |
| D10 | O caminho inteiro do programa até a ferramenta testada | CL:283-288 · imp:110-112 · lay:110-112 · ver:137-139 · RT:151-153 · sk conferir:113-119 · (sk perguntar:37-39, o mesmo para o print da pergunta) | **skill** conferir-testes-visuais (sk conferir:113-119) | 5 | Não (as cópias são iguais; a frase é que é ambígua: item A8). |
| D11 | Cada foto diz por onde a página passou e com quais opções | CL:289-290 · imp:113 · lay:113 · ver:140 · RT:154 · sk conferir:121-124 | **skill** conferir-testes-visuais | 5 | Não. |
| D12 | Só páginas que vão ser impressas | CL:291-293 · imp:114 · lay:114 · ver:141 · RT:155 · sk conferir:107-111 | **skill** conferir-testes-visuais | 5 | Sim: os agentes e a memória não dizem "folha de rosto e guardas impressas valem". Texto único: o do item A18. |
| D13 | Relatório em três formatos | CL:79-94 · CL:433-434 · ver:49-51 · RT:73-74 · sk conferir:91-94 · port:68 (K09) | **trava**: K09 + o "como" em sk conferir:91-94 | 4 | Não, mas a ordem de serviço pode mandar o contrário (item A14). |
| D14 | Dizer se foi conferido por máquina ou por olho | CL:185 · ver:23 · ver:90 · RT:24 · form:86 | **trava**: o campo "Máquina ou olho" | 4 | Não. |
| D15 | Ressalva escrita, nunca escondida | CL:174-177 · imp:66-67 · ver:49 · ver:83 · ver:93 · lay:66-68 · form:87 | **trava**: o campo "Ressalvas" | 6 | Não. |
| D16 | Entregar sempre à gerente; nunca passar trabalho a outro agente | CL:260-261 · imp:99 · lay:99 · ver:126 · pes:85 · RT:28 · RT:140 · port:93 (K23) | **trava**: os agentes não têm a ferramenta de abrir agente; K23 confere | 7 | Não. |
| D17 | Agente não abre agente | CL:715 · RT:173 · port:93 (K23) · o comentário no alto dos 4 agentes (linha 5) | **trava**: K23 (o comentário fica: explica a trava) | 2 | Não. |
| D18 | Ler a memória antes de começar | CL:272-274 · imp:100-101 · lay:100-101 · ver:127-128 · pes:86-87 · RT:116 | **trava**: um gancho que entrega o índice e as fichas ao abrir o agente (a fazer) | 6 | Sim: os agentes dizem "se a pasta já existir no fase-1" (vencido). Texto único: "Antes de começar, leia o índice da memória e as fichas do seu assunto." |
| D19 | Guardar (commit) e enviar (push) a cada passo, e manter o ONDE-PAREI | imp:102-103 · lay:102-103 · ver:129-130 · pes:88-89 · RT:85-86 · RT:144 · port:86 (K18) | **trava**: K18 | 6 | Sim: CL:438-441 manda "commit na hora, se aprovado", o que pode ser lido como "só depois de aprovado". Texto único: o do item A21. |
| D20 | Ler o Livro; escrever "Decisões que esta tarefa precisa cumprir" e, na entrega, "Como cumpri cada uma" | CL:680-682 · imp:118-124 · lay:118-124 · ver:145-151 · pes:93-99 · form:71 e 83 · c10 | **trava**: os campos do formulário + a peça 10 (as decisões vão na ordem) | 5 | Não. |
| D21 | Cada decisão tem a sua prova de comportamento; aparência não é prova | CL:683-685 · imp:125-126 · lay:125-126 · ver:152-153 · pes:100-101 | **teste no GitHub** (as provas das decisões) | 5 | Sim: "o arquivo de provas" (um só) contra "os arquivos que começam com esse nome"; CL:684 ainda diz "fase-1". Texto único: o do item A12. |
| D22 | Na dúvida, pare e pergunte | CL:689-692 · imp:127-128 · lay:127-128 · ver:154-155 · pes:102-103 · (PC:40, registro) | **CLAUDE.md** (CL:689-692) | 4 | Sim, no "parar o quê": item A4. |
| D23 | O novo não estraga o que já está escolhido e testado | CL:700-703 · imp:130-135 · lay:130-135 · ver:160-165 · pes:105-110 · sk investigar:81-82 · form:72 · port:73 (K11) · (sk criticar:30-32, pergunta do conferente) | **trava**: K11 e o campo "O que já está escolhido e testado aqui" + sk investigar:81-82 (no plano) | 5 | Não. |
| D24 | Quem confere olha também o que já funcionava ao redor | CL:704 · imp:136 · lay:136 · ver:166 · pes:111 · sk tela:57-58 | **skill** tela-do-programa | 5 | Sim: só a skill diz o que é "ao redor". Texto único: o do item A22. |
| D25 | Como fica para quem usa e no livro | CL:706-708 · imp:138 · lay:138 · ver:168 · pes:113 · sk investigar:79-80 · form:73 | **trava**: o campo do formulário + sk investigar:79-80 (no plano) | 5 | Não (a frase é ambígua em trabalho que não muda o programa: item A23). |
| D26 | Sem gambiarra: a causa, a regra, todos os caminhos, um lugar só | CL:710-713 · CL:732-760 · imp:140-143 · lay:140-143 · ver:170-173 · pes:115-118 · RT:161 · sk investigar:31-42 e 64-66 · form:74 e 85 · (sk tela:63-65 e sk criticar:28-29 ficam: são a aplicação na tela e a pergunta do conferente) | **trava**: os campos "A causa, a regra e todos os caminhos" e "Caminho e função" + **skill** investigar-e-planejar (o como) | 7 | Não (cada agente resume pelo seu papel, de propósito). A história de 10/11 e 18/11 (CL:719-730 e 766-771) pode ficar no CLAUDE.md como contexto. |
| D27 | "Sem gambiarra vale para tudo" e os seis pontos de 18/11 | CL:764-779 · imp:145 · lay:145 · ver:175 · pes:120 · RT:169 | **sai** o "vale para tudo" (a regra D26 já diz "em tudo"); cada ponto fica no seu lugar: (1) K01 a K03, port:53-58; (2) teste que desliga a proteção (a fazer, passo 6); (3) o campo "O que pode falhar", form:75, + sk investigar:73-75; (4) teste no Windows de verdade + sk tela:23; (5) K19 e K21; (6) o campo "O que li da peça de fora", form:80, + sk investigar:54-56 | 6 | Não. |
| D28 | As dez regras de como perguntar e responder | CL:781-858 · imp:147-161 · lay:147-161 · ver:177-191 · pes:122-136 · RT:162 · RT:174 · sk perguntar:26-97 · form:599-625 (confere print e "O que você escolhe") | **skill** perguntar-ao-samuel | 7 | Sim: RT:174 "uma pergunta por vez" contra sk perguntar:19-21 "lista numerada curta". Texto único: o do item A17. |
| D29 | O jeito de falar com você: primeiro a frase, depois o número; conciso; claro e direto; honesto; não inventar | CL:65-68 · CL:69 · CL:70-74 · CL:75-77 · imp:60-61 · ver:87 · pes:49 · sk perguntar:13-24 · port:89 (K20) | **skill** perguntar-ao-samuel (frase, conciso, claro). "Honesto" fica no CLAUDE.md (CL:75-76); "não inventar" fica na K20, que só cobre as suas palavras citadas | 8 | Não. |
| D30 | O modelo de print do girar | CL:588-603 · sk perguntar:63-74 · (CL:789-794 conta em D28) | **skill** perguntar-ao-samuel | 1 | Não. |

### A Central

| # | A regra | Onde está | Fica | Saem | Diferem? Texto único |
|---|---|---|---|---|---|
| D31 | Os procedimentos da Central: a aba Respostas, responder de novo guardando a antiga, celular, atualizar sempre, ler as ordens primeiro, aviso no celular, aba Conferência, abrir no navegador, comentário fixado | CL:562-568 · CL:569-574 · CL:575-587 · CL:604-611 · CL:612-613 · CL:614-620 · CL:621 · CL:634-640 · CL:642-649 · CL:651-662 · RT:101-103 · RT:104-107 · RT:108-109 · sk central (todo) | **skill** central | 14 | Sim: CL:563-566 e CL:609-613 mandam gravar "pelo arquivo-fonte e o script"; sk central:31-32 diz que esse caminho está parado desde 26/10. E o próprio CLAUDE.md repete trechos (562-566 com 567-568; 563-566 com 609-611). Fica o da skill. |
| D32 | Pergunta de agente vai à Central na hora | CL:622-628 · sk central:74-76 · (os 4 agentes: conta em D22) | **trava**: um gancho que avisa a gerente quando a seção de perguntas muda (a fazer) + sk central:74-76 | 1 | Não. |
| D33 | Agente não grava na Central | CL:630 · RT:163 · sk central:10 · port:93 (K23) | **trava**: K23 | 3 | Não. |
| D34 | No segundo "não entendi", perguntar no chat qual parte não ficou clara | CL:847 · sk perguntar:82 · sk central:57-58 | **skill** perguntar-ao-samuel (sk perguntar:82) | 1 | Não (a skill da Central diz "o mesmo da skill perguntar-ao-samuel": é cópia declarada). |
| D35 | Ler a versão atual logo antes de gravar e usar o horário de verdade | CL:632 · CL:846 · sk central:92-93 | **skill** central | 1 | Não. |
| D36 | Antes de perguntar, procurar no Livro se você já respondeu | CL:691-692 · CL:836-839 · sk perguntar:58-61 · form:94 | **trava**: o campo "Decisões procuradas antes de cada pergunta" + sk perguntar:58-61 | 1 | Não. |
| D37 | Toda decisão sua entra na hora no Livro | CL:676-677 · sk central:38-39 · (PC:191, registro) | **CLAUDE.md** (CL:676-677) | 1 | Não. |

### A tela do programa

| # | A regra | Onde está | Fica | Saem | Diferem? Texto único |
|---|---|---|---|---|---|
| D38 | Pilotar a janela sem atrapalhar você; fechar só o que se abriu | CL:431-432 · imp:47 · ver:41-42 · ver:53-76 · lay:59-62 · RT:72 · sk tela:25-52 · port:95 (K24) | **skill** tela-do-programa + K24 + permissão de não fechar programa alheio (a fazer) | 6 | Sim: ver:58-61 "nunca feche à força a janela que ele está usando"; sk tela:32-35 "só feche o que você mesmo abriu, pelo seu próprio processo" (a regra nova, de 25/11). Fica o da skill. |
| D39 | Teste nunca grava na pasta de dados de verdade | RT:93-94 · sk tela:28-31 | **skill** tela-do-programa | 1 | Sim: RT diz também "nem abrem janela na tela dele", o que contradiz a lista do que vai à vista (item A6). |
| D45 | PySide6, nunca tkinter | CL:100 · lay:45 · sk tela:71 · RT:124 · port:65 (K07) | **trava**: K07 (CL:100 fica como contexto) | 3 | Não. |
| D46 | Nenhum emoji em texto de tela | CL:108-109 · lay:50 · sk tela:70-71 · RT:125 · port:63 (K05) | **trava**: K05 | 3 | Não. |
| D47 | Texto com acento, caminho de disco sem acento | CL:110 · sk tela:70 · RT:125 · port:66 (K08) | **trava**: K08 (só cobre o caminho; o texto sem acento não tem conferência) | 2 | Não. |
| D48 | A janela nunca congela | CL:104-105 · lay:46-47 · sk tela:69 · RT:124 | **teste no GitHub** | 3 | Não. |
| D49 | Português do Brasil, sem jargão | CL:34-36 · lay:48-49 · sk tela:70 | **CLAUDE.md** (quem é o Kaique) | 2 | Não. |
| D50 | Toda área de clicar ou arrastar tem pista visual | lay:51-52 · sk tela:66-67 | **skill** tela-do-programa | 1 | Não. |
| D51 | Toda função automática tem ligar e desligar | imp:20-22 · lay:53 · RT:43 · sk tela:68 | **skill** tela-do-programa | 3 | Não (a frase é ambígua: item A28). |

### Código, imagem e pesquisa

| # | A regra | Onde está | Fica | Saem | Diferem? Texto único |
|---|---|---|---|---|---|
| D40 | O acervo e os originais são só para ler | CL:404-406 · imp:38-40 · ver:82 | **trava**: permissão de não gravar nessas pastas (a fazer); CL:404-406 fica (diz onde o acervo está) | 2 | Não. |
| D41 | Apagar: fora do projeto nada; dentro só o que você criou; junções | CL:542-550 · imp:70-83 · lay:70-83 · ver:97-110 · pes:56-69 · RT:89-90 · RT:91-92 · RT:147 · port:99 (K25, em parte) | **trava**: permissão (a fazer) + K25 | 8 | Não. |
| D42 | Comentário explicando todo arquivo e função tocados | CL:523-526 · imp:25-26 · lay:54 · port:75 (K12) | **trava**: K12 | 3 | Não. |
| D43 | Nenhum modelo que desenha | CL:112-114 · imp:41 · pes:42-44 · sk investigar:57 · RT:126 · port:82 (K16) | **trava**: K16 (CL:112-114 fica: o porquê) | 4 | Sim, pouco: CL e imp falam só de "pixel"; pes e a skill acrescentam "ou invente texto". Texto único: "Nenhum modelo que desenhe pixel ou invente texto; rede neural aqui só aponta onde está a coisa." |
| D44 | O processamento não usa nada da tela | CL:347 · imp:42 · RT:127 · port:64 (K06) | **trava**: K06 (CL:347 fica como contexto) | 2 | Não. |
| D59 | O que precisa perguntar antes (criar filtro, mudar tela, trocar biblioteca...) | CL:318-320 · imp:45-46 · RT:132-133 · sk investigar:85-86 · port:80 (K15) | **trava**: K15 (só cobre a lista de bibliotecas) + a lista inteira em sk investigar:85-86 | 3 | Não. |
| D60 | O que se decide sozinho na imagem; algoritmo consagrado | CL:111 · CL:314-316 · RT:126 · RT:131-132 | **CLAUDE.md** por enquanto. A triagem deu "regra por pasta", que não tem lugar no plano do passo 4: **pergunta** — vai para a skill de testes de imagem? | 2 | Não. |
| D61 | Mudar a imagem: medir, mudar uma coisa, medir de novo | CL:297-308 · sk conferir:126-136 · (CL:427-429 conta em D4) | **skill** conferir-testes-visuais | 1 | Não. |
| D62 | Número que não pega o pior defeito não dá veredito | CL:164-165 · sk conferir:58-62 e 136 | **skill** conferir-testes-visuais | 1 | Não. |
| D63 | A máquina: Python 3.14, a placa de vídeo, o notebook do Kaique | CL:115-118 · imp:45 · pes:30-32 · RT:126-127 · sk investigar:51-52 | **CLAUDE.md** (CL:115-118) | 3 | Não. **Pergunta:** a skill de investigar precisa desses números para dizer "roda aqui?"; fica nela também, ou ela aponta para o CLAUDE.md? |
| D64 | Licença: código GPL pode entrar desde 17/09 | CL:123-133 · pes:26-29 · sk investigar:49-50 | **CLAUDE.md** (CL:123-133); "diga a licença de cada coisa" fica na skill | 2 | Não. |
| D65 | Pesquisa: não repetir caminho fechado, resumir com as próprias palavras, separar o lido do deduzido | pes:15-18, 24-25, 33, 45 · sk investigar:44-57 | **skill** investigar-e-planejar | 1 | Não. |
| D58 | Planejar antes de escrever código | CL:61 · sk investigar:59-62 · (PC:48, registro) | **skill** investigar-e-planejar | 1 | Não. |

### Quem manda, papéis e ordens

| # | A regra | Onde está | Fica | Saem | Diferem? Texto único |
|---|---|---|---|---|---|
| D52 | Qual documento manda quando dois discordam | CL:9-23 · CL:860-864 · imp:11-15 · lay:20-27 · ver:12-16 · pes:11-18 · RT:3-5 · (EA:3-7, EA:12, PC:20, registro) | **CLAUDE.md** (uma linha) | 5 | Sim: item A24. |
| D53 | O PEDIDOS.md e o resumo antigo viraram histórico | CL:22-23 · CL:412-415 · (EA:9, registro) | **CLAUDE.md** (CL:22-23) | 1 | Não. |
| D54 | Quem confere nunca é quem construiu, e confere do zero | CL:686-688 · ver:156-158 · sk tela:59 · port:70-71 (K10) · (PC:16 e PC:228, registro) | **trava**: K10 + agente novo a cada conferência (gancho, a fazer); "do zero" em sk tela:59 | 2 | Não. |
| D55 | Cada ordem, e cada volta, com o seu próprio "pode" | RT:189 · RT:197-198 · c12:19-25 · c21:24-35 · (PC:13 e PC:48, registro) | **trava**: peças 12 e 21 | 2 | Sim: contradiz sk investigar:14-15 (item A10) e o Adendo 4 (item A29). |
| D56 | Quantos agentes ao mesmo tempo | CL:715 · RT:87 · RT:156 · c14:37 · (PC:12, 38, 197, 203, 230, registro) | **trava**: peça 14 (só sem arquivo em comum) | 3 | Sim: "no máximo dois" (CL), "3 a 4" (RT:87), "dois implementadores e o verificador" (RT:156), "sem número fixo" (plano, sua decisão de 29/11). Texto único: "Sem número fixo: dois serviços só andam juntos se não mexem no mesmo arquivo (a trava confere)." |
| D57 | O esforço do conferente | sk criticar:9-10 · c03 · (PC:50-63, registro) | **trava**: peça 3 | 1 | Sim: item A27. |
| D66 | Os papéis dos agentes e o que cada um pode mexer | CL:495-509 · RT:12-21 · lay:36-38 · sk tela:64-65 · port:77 (K13) | **trava**: os dois papéis do Adendo 4 + K13 | 2 | Sim: lay:36-38 "não escreva em core/"; sk tela:64-65 "só os arquivos de core/ nomeados na ordem" (sua decisão de 19/11). Fica o da skill. |
| D67 | O agente de tela só começa com o plano de layout | lay:11-18 · CL:507-509 | **sai de todo lugar** (vencida; a triagem deu "apagar") | 2 | Não. |
| D68 | As duas cópias do plano nunca ficam diferentes | CL:518-522 · RT:46-49 | **trava**: uma conferência que compara as duas (a fazer); até lá, CL:518-522 | 1 | Não. |
| D69 | Plano novo não apaga pendência; item resolvido guarda o seu pedido | CL:527-536 · RT:44-45 | **CLAUDE.md** | 1 | Não. |
| D70 | Recados de outras janelas do Claude Code | CL:262-268 · RT:29-32 | **CLAUDE.md** | 1 | Não. |
| D71 | Uma mudança por vez; uma fase por vez | CL:57-60 · CL:421-425 · CL:510 · imp:23-24 · RT:36 · RT:60-61 · (PC:12, registro) | **espera você**: a triagem deixou como dúvida (a obra de 26/10 suspendeu; o plano diz "um passo por vez") | 0 | Sim: item A5. |
| D72 | Quem confere não conserta código; só grava o relatório dele | ver:27-28 · ver:81 · sk criticar:10 · port:77 (K13) · c22 · (PC:228, registro) | **trava**: K13 e peça 22 (pelo "Pode mexer") | 3 | Não. |

### O que a tabela de erros repete (não sai nada)

Cada erro de `regras_dos_agentes/erros.json` é o avesso de uma regra acima, dito como "o que deu errado" (ex.: o erro E05,
"A mesma conta ou lista escrita em mais de um lugar", é a regra D26; o C2-ger-1, "Volta de conserto aberta com o 'sim'
de outra ordem", é a D55; o E23, "trabalho perdido", é a D19; o E26, "página errada", são a D10 e a D12). Não chamei
isso de cópia: o erro tem outro serviço (vai na ordem como "o que pode dar errado aqui", D-898) e o texto é outro. Nada
dali sai.

**Uma coisa estranha:** o ramo da trava tem uma tabela de erros mais velha (34 erros, sem os 3 do conferente e as 4
trapaças) que a do ramo único (37 erros e 4 trapaças). O formulário também difere numa linha (o "Não se aplica (motivo)"
só existe no ramo da trava). Se a trava for juntada sem cuidado, um dos dois volta atrás. Não é regra duplicada; é para
a gerente olhar na hora de juntar.

---

## Lista 2 — As regras ambíguas, para a lista de transformar

As 28 da conferência anterior (A1 a A28, na mesma ordem e com o mesmo número de lá) e 3 novas (A29 a A31). O detalhe
de cada uma das 28 (o caso do projeto, se um programa pode conferir) está na conferência anterior, ramo
`regras-ambiguas-2026-12-08`, `conferencia.md`; aqui vai o que serve para decidir: os dois jeitos de ler, o texto único,
um exemplo do certo e um do errado, e o destino. O texto único é sugestão: nada muda sem você escolher.

| # | A regra (onde) | Jeito 1 | Jeito 2 | Texto único proposto | Certo · Errado | Destino |
|---|---|---|---|---|---|---|
| A1 | Provar que o teste "falha no código de antes" (D1) | Volto ao commit antigo e rodo; "arquivo não encontrado" conta como "falhou" | Numa cópia do código antigo ponho só o teste novo; vale só se ele falhar numa conferência que fala do defeito | "Numa cópia do commit de partida, ponha só o teste novo e rode só ele. Vale se falhar numa conferência que descreve o defeito. Não vale: arquivo não encontrado, nenhum teste rodou, erro ao carregar, função que não existe. Cole a linha da falha." | Certo: "1 falhou — 'a página 19 deitou junto com a 18; esperado: só a 19'". Errado: "falhou (arquivo não encontrado)" | teste |
| A2 | "Commit de partida" no modelo da ordem (PC:89 e 91; c09:41) | Uma descrição ("a ponta do ramo na hora de abrir") | O número do commit | "Commit de partida: o número do commit (7 letras ou mais) de onde o ramo sai." | Certo: "bd9f6e88". Errado: "a ponta do ramo na hora de abrir" | trava (peça 9) |
| A3 | Bug que impede a tarefa (D7) | Conserto, mesmo fora do "Pode mexer", e conto na entrega | Paro e peço uma ordem nova | "Bug que impede a tarefa: pare, escreva o bug com o print, guarde e avise a gerente. Nada fora do 'Pode mexer', nem para destravar." | Certo: "Parei: o arquivo Y, fora da minha lista, impede o teste X". Errado: "Consertei de passagem o arquivo Y" | trava (peças 17 e 22) |
| A4 | "Na dúvida, pare e pergunte" (D22) | Escrevo a pergunta e continuo até a entrega | Paro e aviso a gerente já | "Se a dúvida muda o que você vai fazer: escreva a pergunta pronta, guarde e avise a gerente agora; continue só o que não depende dela. Dúvida que não muda nada, decida e anote." | Certo: "Avisei a gerente às 14h; segui só os testes". Errado: "A pergunta está no ONDE-PAREI" (e nada até a entrega) | CLAUDE.md |
| A5 | Durante a obra, "não valem" as regras de 19/10 (CL:860-863) | Saem só "conferir item a item" e "uma fase por vez" | Saem também os testes no GitHub e o teste de reversão | "Durante a obra sai só: conferir cada item antes do próximo; uma fase por vez. Todo o resto continua, inclusive o teste de reversão e a rodada do GitHub." (depende da sua resposta sobre se a obra ainda vale) | Certo: "É obra, mas a rodada do GitHub está aqui". Errado: "É obra, dispensei o teste de reversão" | CLAUDE.md |
| A6 | À vista ou escondido (D6) | "Nada escondido" vale para tudo | Escondido é o normal; à vista só o que mexe no Windows | Pôr no lugar da frase do CLAUDE.md a lista da skill: escondidos os testes, os prints e as imagens; à vista instalar, atualizar, a pergunta do Windows, publicar e as janelas do Windows. "O que está na lista à vista nunca vai escondido." | Certo: "Prova do atualizador à vista, com o Samuel avisado às 10h". Errado: "Prova do atualizador escondida, para não atrapalhar" | skill (tela-do-programa) |
| A7 | Abrir todas as imagens (D9) | Folha de contato e uma de cada caso | Cada imagem | "Abra cada imagem, uma por uma. Folha de contato serve para comparar, nunca no lugar. Escreva 'Abri N de N'." | Certo: "Abri as 12 de 12; erradas: 3 e 7". Errado: "Abri a folha de contato e duas de cada livro" | skill (conferir-testes-visuais) |
| A8 | "O caminho inteiro, com os ajustes de fábrica, até a ferramenta testada" (D10) | Paro logo depois da ferramenta; "de fábrica" é nada marcado | Vou até o fim, como sai no PDF, com o que o programa liga sozinho | "Leve a página pelo caminho do livro novo, com o que o programa liga sozinho ao abrir, até o fim (como sai no PDF). Se precisa preparar o livro (dividir à mão), faça na tela, como o Kaique faria, e diga na legenda." | Certo: "Gradus p. 19 — dividida à mão, endireitada, cortada, Preto e branco". Errado: a foto do cortar sem o filtro, sem dizer | skill (conferir-testes-visuais) |
| A9 | "Nunca no master"; "só a gerente junta" (D5) | A proibição é do ramo com o nome "master" | É do ramo comum, seja qual for o nome | "Você trabalha só no ramo da sua ordem. O ramo comum só a gerente mexe. O fase-1 é histórico: ninguém mexe." | Certo: "Guardei no regras-duplicadas-2026-12-08". Errado: "Guardei direto no obra-2026-10-26, que não é o master" | trava (peças 9 e 18) |
| A10 | A investigação espera o "sim"? (sk investigar:14-15; PC:42 × PC:197; c12) | Abro a investigação sem pedir | Toda ordem precisa do "pode" | Se você escolher o que a trava já faz: "Toda ordem, inclusive de investigação, abre com o seu 'pode' para aquela ordem." | Certo: ordem de investigação com a linha do Livro que a cita. Errado: "Investigação não espera o sim; abri" | trava (peça 12) |
| A11 | "Todo 'está feito' tem prova em imagem" (D28) | Print só quando o assunto aparece na tela ou no livro | Print sempre, até de texto | "Assunto que se vê na tela ou no livro: print, no modelo do girar. Assunto só de texto: a frase literal e o lugar dela valem como prova." | Certo: "O texto diz 'falha' (implementador, linha 105)". Errado: um print do editor mostrando a mesma frase | skill (perguntar-ao-samuel) |
| A12 | "Cada decisão tocada tem a sua prova de comportamento" (D21) | Só as decisões que a ordem lista; um arquivo só | Toda decisão cujo assunto passa pelos arquivos mexidos; vários arquivos | "Cada decisão listada na sua ordem tem um teste nas provas de decisão que cita o número dela e confere o que acontece, não o texto da tela. Trabalho que não muda o programa: não se aplica." | Certo: "a prova da decisão do girar abre a página e confere que só a 19 deitou". Errado: "a prova confere que o botão se chama Girar" | teste |
| A13 | "Rode os testes dos arquivos que tocou" (CL:703 e os 4 agentes) | O arquivo de teste com o mesmo nome | Todo teste que usa o arquivo mexido | "Rode a lista de testes que o comando dá para os seus arquivos (todos os que usam o que você mexeu), um arquivo de teste por vez." | Certo: "Mexi no corte; rodei os 4 testes que o comando listou". Errado: "Mexi no corte; rodei só o teste do corte" | trava (o comando que dá a lista, a fazer) |
| A14 | Relatório em três formatos × o "Pode mexer" da ordem (D13) | Gravo os três (e a trava barra os dois a mais) | Gravo só o que a ordem lista | "Ordem que pede relatório lista no 'Pode mexer' os três arquivos (texto, página e PDF)." | Certo: o "Pode mexer" com `listas.md`, `listas.html`, `listas.pdf`. Errado: o "Pode mexer" só com `listas.md` | trava (modelo da ordem) |
| A15 | "Se qualquer número piorar, volta atrás — ou não volta sozinho" (CL:299-303; sk conferir:131-132) | Volto sempre | Eu decido que vale a pena e mostro os dois | "Se algum número piorou, nunca entregue calado: mostre os dois resultados e diga qual piorou. Quem decide se fica é o Samuel." | Certo: "O ruído piorou de 5 para 7; os dois resultados estão lado a lado". Errado: "Um número piorou, mas valia a pena; ficou" | skill (conferir-testes-visuais) |
| A16 | "Sem medida possível, escreva a ressalva" (CL:252-254; imp e lay:106-107) | Tentei e não achei; escrevo a ressalva | Só quando a medida é impossível de verdade, e digo por quê | "Sem medida, a ressalva diz as medidas que você tentou e por que nenhuma pega o defeito; a conferência passa a ser de olho, com a página do gabarito." | Certo: "Tentei mm de preto e área cinza; nenhuma pega a letra apagada; conferir de olho na p. 19". Errado: "Não há medida; ressalva" | skill (conferir-testes-visuais) |
| A17 | Uma pergunta por mensagem, ou lista? (D28) | Uma pergunta, e espero | Várias, numeradas | "Uma pergunta por mensagem. Exceção: várias decisões pequenas, já com a sugestão, numa lista curta, uma por linha, para ele responder 'sim a todos' ou por número." | Certo: "1. ... (sugiro sim) 2. ... (sugiro não)". Errado: três perguntas grandes misturadas num parágrafo | skill (perguntar-ao-samuel) |
| A18 | "Nunca lombada, capa ou contracapa de couro/papelão" (D12) | Nenhuma capa | Só a de couro, pano ou papelão; capa de papel impressa vale | "Vale toda página que sai no livro novo, inclusive capa de papel impressa. Não vale o que é de couro, pano ou papelão. Na dúvida, a marca do gabarito decide." | Certo: a capa de papel azul do livro de teste. Errado: a lombada de couro | skill (conferir-testes-visuais) |
| A19 | Grave ou pequeno: "regra em dois lugares" (sk criticar:48-52) | Só aparece lendo o código: pequeno | Regra em dois lugares: grave | "Pequeno é o que o Kaique nunca veria **e** não é nenhum dos graves acima." | Certo: "regra em dois lugares: grave". Errado: "regra em dois lugares, mas o Kaique não vê: pequeno" | skill (criticar-plano) |
| A20 | "Rodada já conferida não volta a ser criticada" (sk criticar:41-42) | Nem a versão mudada depois | Só o mesmo texto | "O mesmo texto que teve o 'sim' dele não volta. O que mudou depois do 'sim' é criticado, só na parte que mudou." | Certo: "critiquei só o passo 3, que mudou". Errado: "a lista teve sim em 07/12; não critiquei a versão nova" | skill (criticar-plano) |
| A21 | "Commit e push a cada passo" (D19) | A cada passo do plano (horas) | A cada arquivo pronto | "Guarde e envie sempre que um arquivo ficar pronto, e nunca mais de 30 minutos sem." | Certo: três envios em uma hora. Errado: um envio no fim de três horas | trava (K18) |
| A22 | "Confira também o que já funcionava ao redor" (D24) | Não diz o quê | Os outros botões da tela, o desfazer, a prévia | Copiar a lista da skill: "os outros botões da mesma tela, o desfazer e a prévia". | Certo: "Cliquei em Girar, Desfazer e vi a prévia". Errado: "Testei o botão novo" | skill (tela-do-programa) |
| A23 | "Confira clicando e olhando o PDF", em trabalho que não muda o programa (D25) | Abro o programa mesmo assim | "Não se aplica" | "Trabalho que não muda nenhum arquivo do programa escreve 'nada muda para quem usa nem no PDF: nenhum arquivo do programa mudou' — e um programa confere que nenhum mudou." | Certo: esta entrega. Errado: abrir o programa para conferir uma lista de regras | trava (formulário) |
| A24 | Quem manda quando dois textos discordam (D52). **Novo lugar:** o "estado atual" diz em EA:3-7 "este documento, depois o plano definitivo, depois o CLAUDE.md", e em EA:12 "o plano que manda é o da construção" | Vale o plano definitivo (CL:15-18, EA:6) | Vale o plano da construção (PC:20, EA:12); e o resumo da memória perde para o CLAUDE.md (RT:5) | Uma linha, num lugar só: "Em conflito, vale nesta ordem: a ordem de serviço; a sua decisão mais nova no Livro; o plano da construção; o plano definitivo; o CLAUDE.md." | Certo: "O CLAUDE.md diz master; o plano da construção diz ramo único; vale o ramo único". Errado: "Vale o CLAUDE.md, que a memória manda seguir" | CLAUDE.md |
| A25 | "Não rode o teste de velocidade completo no PC" (D4) | Um pedaço dele no PC pode | Nada de velocidade no PC | "Velocidade só no GitHub, pelo filtro. No PC, nenhuma medida de velocidade; quem mede é a gerente, no fim da fase." | Certo: "Velocidade: rodada do GitHub tal, antes e depois". Errado: "Rodei metade do teste de velocidade no PC" | teste |
| A26 | Onde o conferente grava o relatório (form:28-31 × PC:213, PC:228, c09:47-55) | No ramo de quem construiu | No ramo dele, na mesma pasta | "Quem confere grava só o relatório dele, na pasta do trabalho, no ramo próprio." | Certo: esta entrega (ramo próprio). Errado: gravar no ramo do agente que construiu | trava (peça 9 e formulário) |
| A27 | O esforço do conferente: médio ou alto? E é o mesmo conferente para o plano e para a entrega? (sk criticar:9-10; PC:56 e 58; PC:228 "O conferente é sempre agente novo. Ele confere o plano [...] e depois a entrega") | Um conferente só, que confere o plano e depois a entrega | Cada conferência é um agente novo, com o seu esforço | "Conferir plano e conferir entrega são duas ordens, cada uma com um agente novo e o seu esforço (plano: alto; entrega: médio)." | Certo: duas ordens, dois agentes. Errado: o conferente que aprovou o plano julga a entrega feita por esse plano | trava (peça 3) |
| A28 | "Toda função automática tem ligar e desligar" (D51) | Cada etapa do Automático | Tudo o que o programa faz sozinho, até o que só calcula para mostrar | "Toda etapa que muda a página sem o Kaique clicar nela tem caixinha de ligar e desligar." | Certo: o "Endireitar" do Automático com caixinha. Errado: caixinha para "achar o ângulo" que só mostra um número | skill (tela-do-programa) |
| **A29 (nova)** | **A volta de conserto: o mesmo agente, ou uma ordem nova?** O Adendo 4 diz "Não se abre agente novo a cada volta de conserto" (PC:226). O resumo da memória diz "cada volta precisa do 'pode' dele" (RT:189 e 197-198), e a trava liga cada agente a uma ordem só (trava/comum/agentes.py:1-2; c22:30) e não deixa a ordem mudar depois do "pode" (c21:24) | A volta continua no mesmo agente e na mesma ordem, sem "pode" novo | A volta é uma ordem nova, com o seu "pode", e por isso um agente novo (a trava não liga um agente já aberto a outra ordem) | "Volta de conserto é uma ordem nova, que diz 'Continua a ordem X', com o seu 'pode'. Se o agente da volta anterior ainda está vivo, ele continua só se a trava o ligar à ordem nova; senão, entra um agente novo pelo ONDE-PAREI." (a segunda parte depende de você: o Adendo 4 quer o mesmo agente) | Certo: "Volta 2: ordem nova com o 'pode' de hoje; continua a ordem da volta 1". Errado: "Volta 2 no mesmo agente, com o 'ok' da ordem-mãe" (o erro de 01/12, cinco voltas num dia) | trava (peças 12, 21 e 22) |
| **A30 (nova)** | **"Enquanto a trava automática não existe, a gerente confere a ordem à mão"** (PC:13). Hoje a trava está escrita, mas não ligada (EA:13) | "Existe" = escrita: a gerente já pode parar de conferir à mão | "Existe" = ligada e barrando: a gerente confere à mão até lá | "Até a trava estar ligada no PC e barrar um pedido errado de prova, a gerente confere cada ordem à mão contra o modelo e anota no ONDE-PAREI que conferiu." | Certo: "Conferi esta ordem à mão contra o modelo (a trava ainda não está ligada)". Errado: "A trava já está escrita; não conferi a ordem" | CLAUDE.md |
| **A31 (nova)** | **Quando as cópias antigas das regras saem.** D-988: "as cópias só são apagadas quando as skills entrarem no projeto". Adendo 6 e D-969: o CLAUDE.md e os agentes não encolhem "até a trava e o porteiro estarem ligados" (PC:264). O "estado atual" e a memória dizem só "depois da trava ligada" (EA:14, RT:204) | Apaga quando as skills forem juntadas | Apaga só quando a trava **e** o porteiro estiverem ligados | "As cópias saem quando as três coisas valem: as skills juntadas, a trava ligada e o porteiro ligado; e só as que você aprovou nesta lista." | Certo: "skills juntadas em tal dia, trava e porteiro ligados em tal dia; apaguei as linhas aprovadas". Errado: "as skills entraram; apaguei as cópias" (com a trava ainda desligada) | CLAUDE.md |

### Achados que pareciam ambíguos e não são (para não dar falso alarme)

- **"Peça que só vigia outra peça"** está na skill de planejar (sk investigar:67-69) e na de criticar (sk criticar:16-18):
  um diz como escrever o plano, o outro o que o conferente procura. Não é cópia a apagar, e as duas frases dizem o mesmo.
- **"Nunca dê como conferido o que não abriu"** (sk criticar:44) e **"Nada dá como feito o que não conferiu"**
  (CL:775) parecem a mesma regra, mas não são: a primeira é de quem confere; a segunda é do programa (conferir o
  resultado no Windows). Não as juntei.
- **"Fable só com a sua autorização e sozinho"** está no plano (PC:18, 61, 203) e na trava (c03:41, c15:40): o plano é
  registro e a trava é o lugar que fica. Nada a apagar.
- **Os resumos de "sem gambiarra" em cada agente** são diferentes de propósito (quem escreve, quem confere, quem
  pesquisa): não contei como "palavras diferentes".
- **A tabela de erros** repete as regras pelo avesso (fim da lista 1): não é cópia.

## O que não consegui ler ou decidir

- **Não rodei nada**: é só leitura. Onde digo "a trava faz", li o código ou a frase de recusa da peça.
- **Da trava, li as frases de recusa das 23 peças, a cabeça das 11 peças comuns e o formulário.** Não li o corpo de
  todas as peças comuns: uma exigência escrita só no meio delas pode ter ficado de fora.
- **A skill "ordem de serviço e entrega" ainda não existe** (fica para depois da trava). Várias linhas mandam o "como"
  para ela (D3, D4): até ela existir, essas cópias continuam.
- **Do "estado atual" li só o alto (linhas 1-70)**, como a ordem pede. Do plano definitivo e do Livro não li nada: a
  ordem não os pôs na lista (o Livro é onde as decisões ficam, não uma cópia a apagar).
- **A conta das 505 regras diferentes é a da conferência anterior mais as novas**, não uma recontagem inteira; a das
  72 repetidas e das 272 cópias fiz à mão, linha por linha, com margem de uns 5%. Uma frase com duas regras (ex.:
  CL:430-432) conta como cópia de cada uma.
- **Três linhas dependem de você antes de valer**: D60 (o "regra por pasta" não tem lugar no plano do passo 4), D63
  (a skill fica com os números da máquina ou aponta para o CLAUDE.md?) e D71 (uma mudança por vez: a obra ainda vale?).
- **Só o arquivo de texto**: a ordem deixa gravar só ele e o ONDE-PAREI (é o próprio caso A14); você não o abre no
  Acrobat até alguém gerar a página e o PDF.
