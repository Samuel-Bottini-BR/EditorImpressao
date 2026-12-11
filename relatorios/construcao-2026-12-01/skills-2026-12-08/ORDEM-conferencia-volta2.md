# ORDEM DE SERVIÇO — Conferência das skills (volta 2)

Montada pela gerente em 11/12/2026. "Pode" do Samuel: D-1028 ("bota 1 e 2"). A trava ainda não está ligada: esta ordem
foi conferida à mão pela gerente contra o modelo (D-1020).
Continua a ordem `ORDEM-volta2.md` (as skills, ramo `skills-2026-12-08`, ponta `1756fd6f`, com os arquivos dos agentes
acertados pela gerente).

## Passo do plano
Passo 4 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`), as skills, com os Adendos 5, 6 e 7.

## O objetivo
Conferir, só lendo, se as nove skills e os quatro arquivos de agente do ramo `skills-2026-12-08` fazem o que foi pedido:
cada decisão do Samuel de 09 e 11/12 que vai para uma skill está nela, com o texto que ele aprovou, num lugar só, sem
regra nova e sem contradizer a trava. Não é teste de uso: as skills se testam no uso real (D-1024).

## Onde mora
`.claude/skills/*/SKILL.md` e `.claude/agents/*.md` no ramo `skills-2026-12-08`.

## Todas as cópias conhecidas
Não se aplica: é conferência, não conserto.

## Pode mexer
- `relatorios/construcao-2026-12-01/skills-2026-12-08/conferencia-volta2.md`
- `relatorios/construcao-2026-12-01/skills-2026-12-08/conferencia-volta2.html`
- `relatorios/construcao-2026-12-01/skills-2026-12-08/conferencia-volta2.pdf`

## Não pode mexer
Todo o resto: as skills, os arquivos dos agentes, o CLAUDE.md, o Livro, os planos, a Central, `regras_dos_agentes/`,
`tests/`, `.github/`, `core/`, `ui/`; nenhum `git config`; nenhuma junção de ramos (D-930); nenhum commit fora do seu
ramo; nada apagado que você não criou (fora do projeto, nada); nenhuma janela na tela do Samuel; nenhum outro agente.

## Prova que falha antes e passa depois
- **Tipo de prova:** texto
- Não se aplica teste (é conferência). A prova é o relatório: cada achado com o arquivo e a linha, e a frase do Livro ao
  lado.

## O que o Samuel vê
Nada muda no programa do Kaique. O resultado vai a ele em resumo.

## Cabeçalho
- **Papel do agente:** verificador
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\skills-conferencia-2026-12-11`
- **Ramo:** `skills-conferencia-2026-12-11`
- **Commit de partida:** `1756fd6f`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-963: Chat 08/12 (texto colado pelo Samuel): "Para o passo 4 da construção (skills + encolher CLAUDE.md e agentes). Guardar junto com o plano; usar quando o passo 4 abrir. Decisão minha de 08/12. · 1. Ferramenta: a criadora de skills oficial da Anthropic ("skill-creator"). Só a versão cujo dono é "anthropics" (loja oficial claude-plugins-official ou o repositório anthropics/skills). Existem muitas cópias com o mesmo nome de outras pessoas: nenhuma delas. Antes de instalar, me mostrar de onde vem e esperar o meu "pode". Depois de instalar, ler a skill inteira e me dizer em uma frase o que ela faz e o que ela grava no PC. · 2. O que ela faz e o que não faz: ela cuida do FORMATO das skills (nome, descrição de quando usar, instruções, testes). O CONTEÚDO vem das 158 regras da triagem de 27/11 e das minhas decisões no Livro. Nenhuma regra nova nasce no passo 4. · 3. Papéis: só dois agentes, "trabalho" e "conferente" (Adendo 4). Tudo o que hoje é agente com nome (layout, central, investigador, crítico, e os demais) vira skill. O agente de trabalho carrega as skills do serviço dele; o conferente carrega a skill de conferir e a de criticar plano. · 4. As skills (6 a 8, não 46): como perguntar a mim · pilotar a janela do programa · a Central (com os dois pedidos novos do plano, 2.14) · testes de imagem e gabarito · investigação · ordem de serviço e entrega · publicar · criticar plano. Cada skill pequena; o que não cabe numa frase de "quando usar" não é skill. · 5. Limites duros não viram skill: ficam na trava (passo 2) e no porteiro. Skill diz como fazer; trava diz o que não pode. · 6. Prova de cada skill, usando o jeito de testar da própria criadora: uma ordem real de serviço, um agente novo lendo só a ordem e a skill, sem o CLAUDE.md antigo, cumpre o serviço. Skill que precisa do CLAUDE.md antigo para funcionar não está pronta. · 7. Lista do que saiu e para onde foi: toda frase do CLAUDE.md com data e palavras minhas tem destino escrito (skill, trava, porteiro, fica, ou apagada). Vem para mim na Central antes de apagar qualquer coisa. · 8. Anotar como candidato para o passo 6, não antes: o Graphify (mapa do projeto para o agente não reler tudo). Mexe no CLAUDE.md e nos ganchos, teve dois furos de segurança já corrigidos, e a economia anunciada não foi medida. Se entrar, só em código (--code-only) e com versão travada, depois da casa arrumada."
- D-989: Chat 09/12, regra 1 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A2 ("Commit de partida"), depois de "como isso vai ir para o subagente e com o que isso é usado?" e "eu não entendi": "ok"
- D-992: Chat 09/12, regra 4 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A10 (a investigação espera o "sim"?): "ok"
- D-995: Chat 09/12, regra 6 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A14 (relatório em três formatos × o "Pode mexer"), depois de "a regra nova tem que ser mais especifica": "ok"
- D-996: Chat 09/12, regra 7 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A21 ("commit e push a cada passo"), depois de "isso não tornaria as coisas mais lentas? quanto tempo dura para fazer um comit?", "como ele vai saber que é o arquivo especifico que ele acabou de trabalhar?" e "cada item do plano que ele recebeu né?": "ok"
- D-997: Chat 09/12, regra 8 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A23 ("confira clicando e olhando o PDF"), depois de "não entendi, do que estamos falando", "mas eu não entendi como funciona esse de olhar o pdf, isso é bem ambiguo, como vai ser olhado o pdf", "no caso ele não precisa mostrar que o pdf ficou identico porque ele nem mexeu", "tem paginas que não precisam do passo dividir ou cortar, mas na lista você diz para passar por todos os passos.", "confira se a regra 8 o texto que vai para o agente não ficou ambiguo e ficou bem exacto" e "isso é uma trava né? não é melhor existir uma skill de como testar as paginas ?": "ok"
- D-998: Chat 09/12, durante a regra 8, depois de "porque só não faz a trava chamar a skil que ensina o caminho e como fazer os testes?", "pode conferir na documentação" e a leitura da documentação do Claude Code (sub-agents: "The full skill content is injected, not only the description"; "If a listed skill is missing or disabled [...] Claude Code skips it and logs a warning to the debug log"): "ok, mas esse teste vai ser feito por uma trava?" e "consulta na documentação"
- D-999: Chat 09/12, regra 9 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A26 (onde quem confere grava o relatório), depois de "nos mudamos a ambiguidade do texto que vai para o agente?" e "então quando fizermos a skill de criação de ordem de serviço, ele vai olhar a ordem de serviço e vai saber onde ele confere o trabalho?": "ok"
- D-1000: Chat 09/12, regra 10 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A27 (o mesmo conferente para o plano e a entrega?): "essa maneira de ficar criticando o plano, eu já vi que não funciona, ficamos em looping quase eterno, não vai ter mais conferente de plano" · "esforço pode ser alto, e ele tem que procurar problemas que alteram o resultado do que foi pedido, hoje parece que ele fica inventando coisas para o projeto não sair, ele tem que alem de procurar problemas que estão no codigo ver se ele realmente entrega o que foi pedido" · ao texto proposto e à skill: "ok"
- D-1001: Chat 09/12, regra 11 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A29 (a volta de conserto: o mesmo agente ou um novo?), depois de "veja isso nas documentações do claude o que ele sugere" (sub-agents: "Resumed subagents retain their full conversation history"; best-practices: revisor que não viu o código ser escrito; recomeçar limpo depois de tentativas que falharam, este último de resumo da página): "sua sugestão"
- D-1002: Chat 09/12, regra 12 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A6 (à vista ou escondido), depois de "no caso são duas coisas diferentes, rodar o programa escondido é uma coisas, e não rodar as coisas de mentira é outra né", "procure na documentação do claude sobre isso", "pera ai o que vai mudar nas duas regras, hoje a gente pede prova e não palavra do agente?", "mas esse tipo de teste já não foi provado que não da certo?" e "o que a documentação fala sobre testes de mentira ou pesquisa no reddit também,": "ok"
- D-1003: Chat 09/12, regra 13 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A7 (abrir todas as imagens): "ok"
- D-1004: Chat 09/12, regra 14 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A8 ("o caminho inteiro, com os ajustes de fábrica, até a ferramenta testada"), depois de "não entendi": "ok"
- D-1005: Chat 09/12, regra 15 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A11 ("todo 'está feito' tem prova em imagem"), depois de "tudo que está feito deveria vir com uma prova né, não seria isso?", "mas onde vai especificar qual a prova que precisa?", "o agente pode fazer um teste falhar propositalmente para que passe depois algo que já funcionava? estamos protegidos disso?" e "fala de maneira mais simples": "ok" · depois: "está anotado para isso ser adicionado a ordem de trabalho, porque não tinha isso lá né"
- D-1007: Chat 09/12, regra 16 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A1 (provar que o teste "falha no código de antes"), depois de "o agente pode fazer um teste falhar propositalmente para que passe depois algo que já funcionava? estamos protegidos disso?": "ok"
- D-1008: Chat 09/12, regra 17 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A12 (a prova de cada decisão tocada), depois de "não entendi": "ok"
- D-1010: Chat 09/12, regra 19 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A15 ("se qualquer número piorar, volta atrás — ou não volta sozinho"): "ok"
- D-1011: Chat 09/12, regra 20 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A16 ("sem medida possível, escreva a ressalva"): "ok"
- D-1012: Chat 09/12, regra 21 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A17 (uma pergunta por mensagem ou lista?), depois de "mas qual a regra para ser uma excessão?": "ok"
- D-1013: Chat 09/12, regra 22 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A18 ("nunca lombada, capa ou contracapa de couro/papelão"): "ok"
- D-1014: Chat 09/12, regra 23 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), itens A19 (grave ou pequeno: "regra em dois lugares") e A20 ("rodada já conferida não volta a ser criticada"), depois de "quais outras coisas podem entrar como gambiarra, o que poderia ser notado como gambiarra por um programador senior", "o conferente [...] vai me dizer o subagente usou gambiarra usou esse tipo, vamos consertar, é tipo isso?" e "no caso ele não vai receber lista né, vai receber a skill?": "A"
- D-1015: Chat 09/12, regra 24 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A22 ("confira também o que já funcionava ao redor"), depois de "como um programador senior resolveria isso, que criterio ele usaria para dizer o que está ao redor?", "quem vai dar essa lista para o conferente...?", "mas quem vai verificar esse caminho para por na lista do conferente?" e "vamos ter que criar um programa que olha cada peça que está em volta de uma função?": "a opção 2, mas eu ainda vou querer usar o graphify no futuro"
- D-1016: Chat 09/12, regra 25 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A28 ("toda função automática tem ligar e desligar"), depois de "não entendi", "esse negocio de o que muda a pagina ainda é muito ambiguo", "ainda não entendi, e ainda parece ambiguo pra mim", "olha, não sei se precisa de uma regra para isso, será que é necessario?" e "No caso, isso só vai precisar se eu criar uma função nova né?": "ok, e agora não precisa dessa regra"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"
- D-1018: Chat 09/12, regra 28 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A24 (quem manda quando dois textos discordam), depois de "não entendi": "ok"
- D-1020: Chat 09/12, regra 29 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A30 ("enquanto a trava automática não existe, a gerente confere a ordem à mão"): "ok"
- D-1024: Chat 09/12, depois do teste da skill "sem gambiarra" (com e sem a skill, fora do projeto) e de "gastamos quantos tokens para fazer o teste?", "mas 1 milhão de tokens para todos os testes?", "e se a gente começar a usar as skils sem testar?", "no caso vamos testar em uso real?" e "mas se a gente já testou usando de verdade para que fazer o teste de novo sem o claude.md?": "é só a gente usar sem o claude.md e ver se vai funcionar" · à proposta da gerente (sem teste separado; depois de apagar as cópias, o primeiro trabalho de cada skill é o teste, conferido de perto; se falhar, a regra antiga volta do git na hora e a skill é consertada): "ok"
- D-1025: Chat 09/12, às perguntas do agente da volta 3 da trava e à que ficou aberta da lista das repetidas (D63), uma por vez ("me da uma coisa só para eu decidir agora"): (1) comparar os PDFs de antes e depois na entrega, trabalho à parte depois da trava ligada e antes dos consertos do programa: "ok"; (2) a peça que barra os comandos do agente na pasta principal barra também a leitura, depois de "não entendi" e "isso é pratica boa? os programadores seniors fazem isso?": "ok"; (3) instalar a Jedi no PC: "pode"; (4) os dados do computador só no CLAUDE.md, a skill de investigar apontando para lá, depois de "como assim? copiar o que?", "para que serve dizer em que computador roda?", o print do PC do Kaique ("na verdade essas são as configurações do pc do kaique"), "tem uma placa grafica que funciona integrada com a ram" e "porque ter uma skill se só tem apontamento, e para que essa skil serve?": "ok"
- D-1027: Chat 11/12, depois da conferência da gerente de tudo o que foi decidido em 09 e 11/12 contra o que foi feito ("pode conferir que tudo que decidimos nessa conversa a cerca das mudanças das travas e skills e regras vai ser feito"), à pergunta "Posso seguir com o ajuste da trava e a minha parte?": "ok"

## O que já está escolhido e testado
As nove skills passam no `quick_validate` da criadora (conferido pela gerente em 09/12). A lista "de onde veio cada
regra" do ONDE-PAREI das skills (seção "Volta 2"). A trava (ramo `trava-pecas-2026-12-08`), que confere os nomes dos
campos da ordem e o `skills:` dos papéis.

## Erros possíveis deste serviço
- E02: O agente acrescentou o que não foi pedido, ou mudou o que você decidiu
- E05: A mesma conta ou lista escrita em mais de um lugar, que fica diferente
- E08: Peça que só existe para proteger outra peça
- E10: Dá como feito o que não conferiu (a tela mostra o que o programa anotou)
- E11: Proteção que nenhum teste acusa quando é desligada
- E12: Teste que confere o texto e não o que acontece, ou que usa peça de mentira
- E13: Teste que supõe o computador, a língua ou o estado de hoje
- E14: A conferência acredita no que o próprio conferido escreve
- E15: A recusa olha o jeito mais comum, e o vizinho passa
- E16: Falso alarme da conferência
- E20: Comando que mexe no que é seu (pastas, cópias, git)
- E21: Janela ou caixa na sua tela, ou programa seu fechado
- E22: Agente abrindo agente, ou agentes demais no computador
- E23: Trabalho perdido: sem guardar, o agente parou no meio
- E25: Pergunta sem prova, ou print que não prova o que o texto diz
- E27: Pergunta repetida, ou "como você escolheu" sobre o que você não escolheu
- E29: O escrito não bate com o que o programa faz
- E30: A gerente aceitou sem conferir
- E31: Duas regras que se contradizem
- C0-ag-1: O agente não leu inteira a leitura obrigatória da ordem
- C0-ger-1: A ordem pediu a coisa errada, ou o resumo para você deixou parte de fora
- C1-ag-1: Mudar o programa para um teste antigo passar, em vez de perguntar
- C2-conf-1: Quem confere caça truque de propósito em vez de erro
- C2-conf-2: Quem confere dá como conferido sem prova
- C2-ger-1: Volta de conserto aberta com o "sim" de outra ordem, sem o "pode" próprio

## Guia de leitura
- `.claude/agents/verificador.md`, `CLAUDE.md` e `memoria/INDICE.md`, inteiros.
- A skill `conferir-a-entrega` do ramo `skills-2026-12-08` (`.claude/skills/conferir-a-entrega/SKILL.md`): use-a como
  o seu jeito de conferir. E a `sem-gambiarra`.
- No Livro (`docs/plano/DECISOES.md`, ramo único): as linhas inteiras das decisões acima.
- `relatorios/construcao-2026-12-01/skills-2026-12-08/ORDEM-volta2.md` e o ONDE-PAREI das skills (seção "Volta 2").
- Os nomes dos campos que a trava confere: `regras_dos_agentes/trava/comum/ordem_lida.py` (`CAMPOS`) e
  `regras_dos_agentes/formulario.py` (`CAMPOS`), no ramo `trava-pecas-2026-12-08`; e a tabela "papel → skills" da peça 2.

## Tamanho da conferência
Completa: as nove skills e os quatro arquivos de agente.

## Plano
- **Completo:**
  1. Ler o guia.
  2. Para cada decisão da lista com destino em skill: achar a frase na skill e dizer cumprida / pela metade / não
     cumprida, com o arquivo e a linha e a frase do Livro ao lado.
  3. Procurar regra em dois lugares (mesma regra em duas skills, ou numa skill e copiada noutra) e regra que nenhuma
     decisão pediu.
  4. Conferir que os nomes dos campos da ordem e da entrega na skill `ordem-de-servico` são exatamente os que a trava
     confere, e que o `skills:` de cada arquivo de agente lista skills que existem e cobre a tabela da peça 2.
  5. Escrever o relatório com `relatorio.gravar` nos três arquivos do Pode mexer; guardar e enviar.
- **Resumo:** um conferente novo confere se as skills seguem as decisões do Samuel, sem regra repetida nem
  contradição com a trava.
- **Sim do Samuel:** D-1028

## Entrega
O relatório nos três arquivos do Pode mexer, no seu ramo: o veredito ("PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO"), a
tabela das decisões (cumprida / pela metade / não cumprida, com a prova) e os achados, cada um com o caso concreto
(D-1000). Commit "Item N do plano: ..." a cada item e push.
