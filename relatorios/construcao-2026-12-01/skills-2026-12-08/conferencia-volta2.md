# Conferência das skills e dos arquivos dos agentes — volta 2 (11/12/2026)

**Em uma frase, para o Samuel:** as nove instruções novas dos agentes trazem quase todas as suas decisões de 09/12
com o texto que você aprovou, mas quatro coisas precisam de acerto antes de valerem: os agentes não conseguem abrir
sozinhos as instruções que não vêm carregadas com eles; a regra "qualquer dúvida, pare" ficou escrita mais fraca nos
arquivos dos agentes; a regra do "ligar e desligar" que você tirou continua no arquivo do agente de tela; e a instrução
de conferir o PDF diz que um programa compara os dois PDFs, e esse programa ainda não existe.

**Veredito: NÃO ESTÁ PRONTO.** Quatro achados com caso concreto (abaixo). Os achados 2, 3 e 4 se resolvem com uma
frase cada; o achado 1 é uma escolha da gerente (como o agente chega a uma skill que não vem carregada). Três dos quatro
estão nos arquivos dos agentes (a parte da gerente, D-998 e D-1027); o 4 está na skill `conferir-testes-visuais`.
Nada do que o Kaique usa mudou: é texto de regras dos agentes.

## O que foi conferido e como

- **Ordem:** `relatorios/construcao-2026-12-01/skills-2026-12-08/ORDEM-conferencia-volta2.md` ("pode": D-1028).
  Continua a ordem `ORDEM-volta2.md` (as skills, ramo `skills-2026-12-08`, ponta `1756fd6f`).
- **Conferente:** verificador novo, Opus 5.5, esforço alto; cópia
  `.claude/worktrees/skills-conferencia-2026-12-11`, ramo `skills-conferencia-2026-12-11`, partida `1756fd6f` (a
  mesma ponta do ramo das skills). Só leitura: gravei só os três arquivos deste relatório.
- **Conferido:** as nove `SKILL.md` (`.claude/skills/*/SKILL.md`) e os quatro arquivos de agente
  (`.claude/agents/*.md`) da ponta `1756fd6f`; a trava pelo ramo `trava-pecas-2026-12-08`, ponta `45a136dd` (com o
  ajuste da D-1027).
- **Tipo de prova da ordem:** texto (cada achado com o arquivo e a linha, e a frase do Livro ao lado).
- **Máquina ou olho:**
  - *máquina* — `quick_validate.py` da criadora nas nove skills; a peça 2 da trava
    (`c02_papel.problemas_das_skills`) rodada contra os quatro arquivos; os nomes dos campos da skill
    `ordem-de-servico` comparados por programa com `ordem_lida.CAMPOS`/`OPCIONAIS`, `LINHAS_DO_CABECALHO` e
    `formulario.CAMPOS`; o formato de duas linhas de ordem testado contra a trava (`ler_lista` e a peça 26); buscas de
    frase nas skills;
  - *olho* — cada linha das skills lida contra a coluna "o que quer dizer" da linha do Livro (o texto que o Samuel
    aprovou) e contra as palavras dele.
- **Velocidade:** não se aplica (nenhum arquivo do programa mudou).

## Item 1 do plano — a leitura

Lidos inteiros: `.claude/agents/verificador.md`, `CLAUDE.md`, `memoria/INDICE.md`, a ordem; as skills
`conferir-a-entrega` e `sem-gambiarra` (o jeito de conferir, pelo arquivo: fui aberto com o arquivo do verificador da
pasta principal, sem `skills:`); as linhas inteiras do Livro D-962, D-963 e D-989 a D-1028; `ORDEM-volta2.md` (na pasta
principal: não está no ramo das skills) e o ONDE-PAREI das skills, seção "Volta 2"; na trava: `comum/ordem_lida.py`
inteiro, `formulario.py` (linhas 1-200, os `CAMPOS`), as peças 2, 3, 24, 26, 27, 30, 31 e 32, `comum/programa.py`,
`falha_na_partida.py` (o começo) e o `__main__.py` (o comando `montar`); o plano da construção, seção 3; a
documentação do Claude Code sobre subagentes (campo `skills` e `tools`), lida hoje.

## Item 2 do plano — Pergunta 1: faz o que foi pedido? (cada decisão da ordem)

"Livro" = a coluna "o que quer dizer" da linha da decisão, o texto que o Samuel aprovou com "ok". Linhas das skills
contadas no arquivo da ponta `1756fd6f`.

| decisão | situação | prova (arquivo:linha) |
|---|---|---|
| D-963 (formato da criadora; nenhuma regra nova; skills pequenas) | cumprida | `quick_validate.py`: "Skill is valid!" nas nove (máquina, rodado hoje); a maior `SKILL.md` tem 155 linhas; são nove, e a D-1014 autoriza a nona; nenhuma regra sem decisão achada (ver Observação 5) |
| D-989 (commit de partida é o número) | cumprida | `ordem-de-servico:76` "o número do commit (7 letras ou mais) de onde o ramo sai" = Livro |
| D-992 (toda ordem só abre com o "pode") | cumprida | `ordem-de-servico:19-21`; `investigar-e-planejar:14-15` "Ela espera o 'pode' do Samuel, como toda ordem"; a frase antiga "não espera o 'sim'" não existe mais (busca nas nove) |
| D-995 (relatório em três arquivos no Pode mexer) | cumprida | `ordem-de-servico:53-55` = Livro; `:151` ("o PDF não foi gerado"); `conferir-testes-visuais:81-83` aponta |
| D-996 (plano numerado; commit "Item N do plano") | cumprida | `ordem-de-servico:78-82` e `:147-149` = Livro; o mesmo formato que a peça 32 procura (`^Item (\d+) do plano:`) |
| D-997 (conferir o PDF; "Páginas de teste") | cumprida, com o achado 4 | `conferir-testes-visuais:116-131` (os dois casos e os cinco passos = Livro); `ordem-de-servico:67-69` |
| D-998 (skills no arquivo do papel) | cumprida no que se confere lendo; falta a prova rodando | os quatro arquivos têm `skills:` (linhas 7-9/10); a peça 2 da trava passa nos quatro (máquina); a prova "abrindo o agente pela ferramenta" que o Livro diz que falta não foi feita; ver achado 1 |
| D-999 (onde o conferente grava) | cumprida | `ordem-de-servico:99-101` = Livro; `conferir-a-entrega:27-28` aponta |
| D-1000 (sem conferente de plano; o texto do conferente) | cumprida | `conferir-a-entrega:16-25` = texto aprovado, inteiro; `:8-12` (Opus 5.5, esforço alto); a pasta `criticar-plano` não existe; `investigar-e-planejar:84-91` (a sequência nova) |
| D-1001 (as voltas) | cumprida | `ordem-de-servico:92-95` = Livro |
| D-1002 (onde roda; peça de mentira) | cumprida | regra 1: `tela-do-programa:14-21`, a lista item a item igual à do Livro; regra 2: `sem-gambiarra:96-105`, os cinco pontos = Livro; o campo da entrega: `ordem-de-servico:133` = `formulario.CAMPOS` F24 |
| D-1003 (abrir cada imagem, "Abri N de N") | cumprida | `conferir-testes-visuais:27-32` = Livro |
| D-1004 (o caminho da página e a legenda) | cumprida | `conferir-testes-visuais:104-107` = Livro; `perguntar-ao-samuel:41-43` aponta |
| D-1005 (o tipo de prova) | cumprida | `ordem-de-servico:57-62` (a linha "- **Tipo de prova:** print \| teste \| texto", igual à peça 27); `perguntar-ao-samuel:37-40` (os três tipos) |
| D-1007 (o teste que falha antes) | cumprida | `conferir-a-entrega:32-35` = Livro |
| D-1008 (a prova de cada decisão) | cumprida | `conferir-a-entrega:36-40` = Livro, com o exemplo certo e o errado |
| D-1010 (número que piorou) | cumprida | `conferir-testes-visuais:138-139` = Livro |
| D-1011 (sem medida) | cumprida | `conferir-testes-visuais:145-146` = Livro |
| D-1012 (uma pergunta por mensagem; a lista) | cumprida | `perguntar-ao-samuel:18-22`, as seis condições = Livro |
| D-1013 (as páginas que valem) | cumprida | `conferir-testes-visuais:97-98` = Livro |
| D-1014 (a skill sem-gambiarra; gambiarra segura a entrega) | cumprida | `sem-gambiarra:16-91`, os 13 tipos na ordem e com os nomes do Livro; `conferir-a-entrega:41-42` (tipo, lugar e efeito); os quatro arquivos listam `sem-gambiarra`; "rodada já conferida" e "grave/pequeno" não existem mais (busca) |
| D-1015 (o "ao redor" calculado) | cumprida | `conferir-a-entrega:43-46` = Livro; `ordem-de-servico:106-107`, a linha "Lista ao redor" igual à peça 30 |
| D-1016 (sai o "ligar e desligar") | **pela metade** | saiu de `tela-do-programa` (diff `70402b19..1756fd6f`); continua em `layout.md:63` → achado 3 |
| D-1017 (qualquer dúvida, para e devolve) | **pela metade** | `conferir-a-entrega:47-48` e `ordem-de-servico:153-155` seguem o Livro; a linha dos quatro arquivos diz "pare o que depende dela" → achado 2 |
| D-1018 (quem manda quando dois textos discordam) | cumprida (a parte que vai para skill) | `ordem-de-servico:14-15` |
| D-1020 (a gerente confere a ordem à mão até a trava ligada) | cumprida | `ordem-de-servico:22-23` = Livro |
| D-1024 (sem teste separado das skills) | cumprida | nenhuma skill manda fazer o teste "com e sem"; as pastas `evals/` são só o formato da criadora |
| D-1025 (dados do computador; a comparação dos PDFs à parte) | **pela metade** | (4) `investigar-e-planejar:51-52` aponta para o CLAUDE.md §3; (1) `conferir-testes-visuais:130-131` não foi acertada → achado 4 |
| D-1027 (a parte da gerente) | cumprida, com o texto do achado 2 | `skills:` e a linha da D-1017 nos quatro arquivos (diff `40f3372c..1756fd6f`); o plano da construção, §3, com os mesmos nomes de campo da trava e da skill |

## Item 3 do plano — regra em dois lugares e regra que nenhuma decisão pediu

- **Regra repetida que já diverge:** a da D-1017 está em seis lugares — os quatro arquivos de agente (de propósito: "uma
  linha no arquivo do agente"), `investigar-e-planejar:94` e `ordem-de-servico:153` — e o texto dos arquivos não é o
  das skills (achado 2). Cada arquivo de agente ainda tem também a versão antiga, "Na dúvida, pare e pergunte (seção
  'Perguntas para o Samuel' do ONDE-PAREI...)" (`implementador.md:136`, `layout.md:137`, `pesquisador.md:111`,
  `verificador.md:163`), que só sai com as cópias (D-1021).
- **Repetidas sem divergência** (não seguram a entrega; Observação 6): "Opus 5.5, esforço alto" em
  `conferir-a-entrega:12` e `ordem-de-servico:108`; "não há crítica do plano" em `conferir-a-entrega:8`,
  `investigar-e-planejar:84` e `ordem-de-servico:84`; o "segundo 'não entendi', pergunte no chat" em
  `central:57-58` e `perguntar-ao-samuel:86` (da volta 1, a central diz "o mesmo da skill").
- **As demais regras de 09/12 estão num lugar só:** busca por frase-chave de cada uma ("Abri N de N", "por mensagem",
  "Item N do plano", "Lista ao redor", "150 DPI", "lombada", "peça de mentira", "D-1007", "D-1004"); onde aparece em
  outra skill, é apontador ("skill `x`").
- **Regra que nenhuma decisão pediu:** nenhuma que mude o que o Samuel decidiu. Os "Evitar" dos 13 tipos da
  `sem-gambiarra` foram pedidos pela ordem da volta 2 ("e como evitar"); dois deles vão um pouco além da fonte
  (Observação 5).

## Item 4 do plano — os campos da ordem e da entrega, e o `skills:` dos papéis

- **Nomes dos campos da ordem (máquina):** os 18 títulos da skill `ordem-de-servico` (`:34-51`) são exatamente os 16
  de `ordem_lida.CAMPOS` mais os 2 de `OPCIONAIS` ("Continua a ordem", "Páginas de teste"); nada sobra de um lado nem
  do outro.
- **As sete linhas do Cabeçalho (máquina):** iguais a `ordem_lida.LINHAS_DO_CABECALHO`.
- **Os campos da entrega (máquina):** os 22 títulos da tabela (`:118-141`) e os 5 citados depois (`:143-145`) são
  exatamente os 27 de `formulario.CAMPOS`, inclusive o novo "Testes com peça de mentira" (F24).
- **O `skills:` de cada papel (máquina, peça 2 da trava rodada contra a cópia):** implementador, layout e pesquisador
  ("trabalho": exige `sem-gambiarra`) e verificador ("conferente": exige `sem-gambiarra` e `conferir-a-entrega`) —
  "OK" nos quatro; toda skill listada existe em `.claude/skills/<nome>/SKILL.md` e nenhuma tem
  `disable-model-invocation`.
- **O formato de duas linhas da ordem** não está na skill (Observação 2): testado contra a trava, a linha do Pode
  mexer com explicação entre parênteses e a linha de "Páginas de teste" sem os dois-pontos são recusadas.

## Pergunta 2: tem problema que muda o resultado? (os achados)

### Achado 1 — Os agentes não conseguem abrir sozinhos as skills que não vêm carregadas

- **Onde:** os quatro arquivos de agente, linha 4 (`tools: Read, Write, Edit, Glob, Grep, Bash, PowerShell, WebFetch,
  WebSearch, Monitor, TaskStop`), sem a ferramenta `Skill`; e as skills, que apontam umas para as outras só pelo nome
  ("skill `x`"), sem o caminho do arquivo.
- **O que a documentação diz** (Claude Code, subagentes, campo `skills`, lida hoje): "Subagents can still invoke
  unlisted project, user, and plugin skills through the Skill tool" e "To prevent a subagent from invoking skills
  entirely, omit `Skill` from the `tools` list". Prova no próprio conferente: fui aberto como verificador, com esse
  mesmo `tools:`, e não tenho a ferramenta `Skill`.
- **Caso concreto:** o implementador (`skills:` `sem-gambiarra`, `ordem-de-servico`) recebe um conserto de filtro. A
  `ordem-de-servico:123` manda conferir "Como fica para quem usa e no livro" pela skill `conferir-testes-visuais`, onde
  estão os cinco passos do PDF (D-997), o "Abri N de N" (D-1003), o caminho da página (D-1004), o número que piorou
  (D-1010) e o "sem medida" (D-1011). Essa skill não vem carregada e ele não tem como chamá-la. Hoje ele segue a cópia
  antiga do CLAUDE.md §4.10 ("o caminho inteiro... até a ferramenta testada", que a D-1004 trocou); quando as cópias
  saírem (D-1021), as regras de 09/12 que moram só numa skill não carregada não chegam a ele. O certo seria: toda
  skill apontada chegar ao agente que precisa dela.
- **Outros apontadores para skill não carregada:** `ordem-de-servico:64, 69, 84, 123, 124, 154`;
  `sem-gambiarra:13, 33, 112`; `conferir-a-entrega:27, 45-46` (o verificador não carrega `ordem-de-servico`,
  `tela-do-programa` nem `conferir-testes-visuais`; o arquivo dele dá o caminho só da última, `verificador.md:47-48`).
- **O que mudaria (escolha da gerente, não minha):** pôr `Skill` no `tools:` dos quatro arquivos (a D-793 tira só a
  ferramenta de abrir agente e as da Central); ou listar mais skills no `skills:` (cada uma ocupa a memória do agente o
  tempo todo, D-998); ou escrever o caminho do arquivo em cada apontador. Os três mexem em arquivo dos agentes (D-998).

### Achado 2 — A linha "qualquer dúvida, pare" dos quatro arquivos diz menos que a decisão

- **Livro, D-1017:** "Qualquer dúvida: o agente para e devolve a pergunta à gerente, pronta para o Samuel (termina o
  trabalho dele; o Claude Code avisa a gerente; ela leva ao Samuel e, com a resposta, retoma o mesmo agente)". Palavras
  dele: "qualquer duvida ele para e te avisa".
- **Arquivos** (`implementador.md:18`, `layout.md:19`, `pesquisador.md:18`, `verificador.md:19`): "Qualquer dúvida
  sobre o que fazer: pare o que depende dela e devolva a pergunta à gerente, pronta para o Samuel (em português
  simples), com o que já fez." O "pare o que depende dela" é o texto que tinha sido proposto na lista das regras
  ambíguas (item A4: "continue só o que não depende dela"), e o Samuel respondeu com "ele para".
- **Caso concreto:** um implementador com um plano de oito itens tem uma dúvida no item 2. Pela linha do arquivo, ele
  para só o que depende dela e segue até o item 8 antes de devolver; a pergunta só chega ao Samuel no fim (a falha de
  22/10 que a regra existe para evitar), e, se ele julgou errado o que "não depende", o trabalho feito volta. Pela
  decisão, ele para e devolve na hora. E o agente recebe duas versões da mesma regra: a do arquivo e a das skills
  (`ordem-de-servico:153` "o agente para e devolve"; `investigar-e-planejar:94` "pare e devolva").
- **O que mudaria:** a linha dos quatro arquivos com o texto do Livro.

### Achado 3 — A regra do "ligar e desligar" que o Samuel tirou continua no arquivo do agente de tela

- **Livro, D-1016:** "A regra sai das regras dos agentes [...]. Fica como preferência dele: quando ele pedir uma função
  nova que o programa faz sozinho com a página, a gerente pergunta 'com caixinha de ligar e desligar?' antes de mandar
  fazer." Toca em: "`.claude/agents/layout.md` ('Toda função automática tem botão de ligar e desligar', no passo 4)".
  Palavras dele: "ok, e agora não precisa dessa regra".
- **Arquivo:** `layout.md:63`: "- **Toda função automática tem botão de ligar e desligar** (regra 8 do plano)." Saiu
  só da skill `tela-do-programa` (diff `70402b19..1756fd6f`).
- **Caso concreto:** o agente de tela recebe uma função nova que o programa faz sozinho; pela linha 63 ele põe uma
  caixinha de ligar e desligar que ninguém pediu, e o Kaique vê um controle a mais na tela; pela decisão, quem pergunta
  "com caixinha?" é a gerente, antes.
- **O que mudaria:** tirar a linha 63 (a D-1016 diz "no passo 4"). Se a gerente quiser tirá-la junto com as cópias
  (D-1021), isso vira Observação; mas ela não é cópia de uma regra que continua: é regra que saiu.

### Achado 4 — A skill de conferir imagens diz que um programa compara os dois PDFs, e ele não existe

- **Skill:** `conferir-testes-visuais:130-131`: "O programa confere: mesmo número de páginas, as que não devem mudar
  idênticas pixel a pixel, toda página que mudou com a sua linha. Em 09/12/2026 ainda falta conferir se existe o
  comando que processa uma página pelo caminho dela (D-997)."
- **Livro, D-1025 (1), mais nova:** "A comparação dos dois PDFs na entrega (D-997) sai da volta 3 da trava e vira um
  trabalho à parte, depois da trava ligada e antes dos consertos do programa [...] (o comando que processa uma página
  pelo caminho dela não existe)". Nenhuma das 33 peças da trava (ramo `trava-pecas-2026-12-08`, `45a136dd`) compara
  PDFs. A volta das skills acertou só o item (4) da D-1025.
- **Caso concreto:** um agente muda um filtro, gera os dois PDFs e escreve "igual" em páginas que não comparou pixel a
  pixel, contando com "o programa confere"; nada confere, e uma página que mudou sem querer chega ao Samuel como
  "igual" (erro E10).
- **O que mudaria:** a frase dizer o que a D-1025 diz (a comparação pelo programa ainda não existe; o comando não
  existe). O que o agente faz enquanto isso não está no Livro: é pergunta para a gerente.

## Observações (não seguram a entrega)

1. **A lista "de onde veio cada regra" do ONDE-PAREI das skills está com as linhas da `ordem-de-servico` deslocadas**
   1 a 3 linhas depois do item 9 (ex.: D-989 diz `:75`, está em `:76`; D-999 `:96` → `:99`; D-1017 `:151` → `:153`;
   D-1002 campo `:131` → `:133`). As frases estão lá; só o número da linha mudou.
2. **Dois formatos que a trava cobra não estão na skill `ordem-de-servico`** (testado contra a trava, máquina):
   o Pode mexer aceita explicação só depois de "—", "-" ou ":" e sem crases nela (`:38` diz só "explicação depois, se
   quiser"; "- `ui/x.py` (a tela)" é recusada); a seção "Páginas de teste" quer uma linha
   "- <página>: deve mudar | não deve mudar" (peça 26), e a skill (`:41`, `:67-69`) não dá a linha. A própria
   `ORDEM-volta2.md` tem uma linha do primeiro tipo ("(renomear para `conferir-a-entrega`)"). Efeito: a ordem é
   recusada ao abrir e a gerente reescreve; nada se perde.
3. **A ordem desta conferência não tem a seção `## Continua a ordem`** (a continuação está só no texto do alto) **nem
   a linha `- **Lista ao redor:**`** no Guia de leitura, que a skill conferida manda pôr na ordem do conferente
   (`ordem-de-servico:103` e `:106-107`). Com a trava ligada, a peça 30 recusaria a ordem. É o erro possível E30 da
   lista (a conferência à mão da D-1020 não pegou); não muda esta conferência.
4. **Os arquivos dos agentes ainda têm regras antigas que as decisões de 09/12 trocaram** (saem com as cópias,
   D-1021): `verificador.md` manda rodar `pytest tests -q` e `teste_velocidade.py` no PC (a D-1009 diz que o agente mede
   velocidade só no GitHub) e, nas regras de 21/10, "o caminho inteiro... até a ferramenta testada" (a D-1004 e a D-997
   dizem o caminho escrito da página, "nem passo a mais nem a menos"); os quatro têm o "Na dúvida, pare e pergunte"
   antigo (achado 2). Vale a decisão mais nova (D-1018), mas o agente lê as duas.
5. **Dois "Evitar" da `sem-gambiarra` vão um pouco além da fonte:** tipo 10 (`:74-75`) "quando o trabalho tira o
   último uso de uma peça, a entrega diz qual (arquivo e função)" e tipo 13 (`:90-91`) "o limite vencido é falha dita em
   português". Não achei decisão nem regra da triagem com essas frases; não contradizem nada e a ordem pediu "como
   evitar". Fica à gerente ver se cabem na D-963 ("nenhuma regra nova").
6. **Repetições sem divergência** (item 3): "Opus 5.5, esforço alto", "não há crítica do plano" e o "segundo 'não
   entendi'".
7. **Para a conferência da trava:** a lista `QUEM_CONFERE` tem "quebrador", e não existe `.claude/agents/quebrador.md`:
   a peça 2 recusaria abrir um quebrador ("o papel quebrador não existe"). E o `falha_na_partida.py` só roda os testes
   `test_tem_que_barrar*`; a `conferir-a-entrega:32-35` não diz isso ao conferente (um teste de conserto com outro nome
   sai "NAO CONFERIDO").
8. **O ONDE-PAREI das skills ainda diz "Falta (da gerente): os testes 'com e sem a skill'"**, que a D-1024 tirou.
9. **Neste ramo, o CLAUDE.md §3 ainda não tem o notebook do Kaique** (está no ramo único, D-1025); o apontador de
   `investigar-e-planejar:51-52` vale depois de juntar.
10. **O plano da construção, §3, não tem a linha "Continua a ordem"** (campo opcional, que a trava e a skill têm).

## Os erros possíveis da ordem, conferidos na entrega

- **Achados:** E05 e E31 (achado 2: duas versões da mesma regra); E10 e E29 (achado 4); E30 (Observação 3).
- **Não achados:** E02 (nada acrescentado que mude decisão; a D-1016 na `tela-do-programa` é decisão dele);
  E08, E11, E12, E15 (não se aplicam: só texto, sem teste nem peça); E13 (as frases que dependem do dia vêm datadas,
  "Em 09/12/2026..."); E14 (conferi cada linha citada no ONDE-PAREI em vez de acreditar nela: Observação 1); E16 (cada
  achado conferido no arquivo, no Livro e na documentação); E20 (a pasta `__pycache__` que o agente das skills criou
  fora do projeto, ressalva 10 dele, não existe mais em 11/12, 12:02; eu não criei nada fora do projeto além da pasta de
  rascunho da sessão); E21 e E22 (nenhuma janela, nenhum agente); E23 (um commit "Item N do plano" para cada item de 1 a
  8, mais o 9 da gerente); E25 e E27 (não há pergunta ao Samuel); C0-ag-1 (o ONDE-PAREI tem a prova de leitura);
  C0-ger-1 (Observação 3); C1-ag-1 (não se aplica).

## Ressalvas (o que não conferi)

- **A prova rodando da D-998** (um agente aberto pela ferramenta copia uma frase da skill sem abrir arquivo): não fiz;
  abrir agente não é meu. Fui aberto pelo arquivo do verificador da pasta principal, que ainda não tem `skills:`.
- **O uso real das skills** (D-1024): não é desta conferência.
- **A trava conferida é a da ponta `45a136dd`**; se ela mudar os nomes, a comparação do item 4 tem de ser refeita.
- **O texto das skills `central` e `publicar`** conferi só contra as decisões de 09 e 11/12 (como a ordem pede), não
  contra todo o Livro.
- **O `.pdf` deste relatório foi gerado, mas não vai ao git:** o `.gitignore` do projeto (linha 13, `*.pdf`) ignora
  todo PDF. Ele fica na cópia de trabalho, ao lado do `.md` e do `.html`.

## Fim

**NÃO ESTÁ PRONTO**, porque há quatro achados com caso concreto: as skills não carregadas não chegam ao agente (achado
1), a regra da dúvida ficou mais fraca nos arquivos dos agentes (achado 2), a regra do "ligar e desligar" que saiu
continua no arquivo do agente de tela (achado 3), e a skill de imagens fala de uma comparação de PDFs que não existe
(achado 4). Todo o resto das decisões de 09/12 está nas skills com o texto aprovado, num lugar só, e os nomes dos campos
batem com os da trava. Quem aprova é só o Samuel.
