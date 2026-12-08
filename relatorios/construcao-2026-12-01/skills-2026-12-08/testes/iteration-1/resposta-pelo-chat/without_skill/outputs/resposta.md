# Caso: resposta do Samuel dada no chat ("fica 'antes do mover'")

(Resposta do agente "sem skill". Nada foi executado nem gravado; abaixo, o que eu faria, com os textos exatos.)

## O que eu entendi

O Samuel respondeu **no chat** uma pergunta que está **na Central**: o rótulo do lado "antes" na ferramenta Mover. Palavras dele: "fica 'antes do mover'". Registrar quer dizer pôr a decisão em todos os lugares onde ela tem de estar, com as palavras dele, e tirar a pergunta da lista "para decidir" da Central.

## Passos

1. **Achar a pergunta certa na Central antes de gravar.** Ler a página (https://claude.ai/artifact/XNFrsdVR7q4K8cBcxNftZy, coleção `conferencias`, e `respostas`), achar a pergunta do rótulo do "antes" no Mover e ver as opções. Conferir se "antes do mover" é uma das opções ou um nome novo dele. Procurar também no Livro de decisões se já existe decisão sobre esse rótulo (não achei nenhuma com "antes do mover" no `docs/plano/DECISOES.md`).
2. **Livro de decisões, na hora (CLAUDE.md §11.1), nas duas cópias** (`docs/plano/DECISOES.md` e `D:\programas\EditorImpressao-arquivos\plano-24-09-2026\DECISOES.md`). Número: o próximo livre depois do último do Livro (conferir na hora; o último que li é a D-971, e a ordem de hoje é a D-972). Linha:

   `| D-9xx | 08/12/2026 | Chat 08/12, à pergunta da Central "<texto exato da pergunta>": "fica 'antes do mover'" | **No "antes / depois" da ferramenta Mover, o lado "antes" passa a ter o rótulo "antes do mover".** Responde a pergunta <id da pergunta> da Central. | <lugar do rótulo: ui/widgets/filtros_tela_cheia.py ou ui/tela_conferir.py, a conferir no código> | Mover com "antes / depois" → o rótulo do lado de antes diz "antes do mover" | decidida, não construída | <dono: passo 7 da construção / Lista de espera, com data> | chat 08/12/2026 |`

   As palavras dele vão exatas, entre aspas, sem resumo. A data e a hora são as de verdade.
3. **Registro de mudanças do `PLANO-DEFINITIVO.md`, nas duas cópias**, com as mesmas palavras dele.
4. **Central:**
   - na coleção `respostas`, gravar a resposta dele nessa pergunta: `opcao`/`opcaoNome` (a opção que bate, ou "Só comentário" se o nome for novo), `comentario: "fica 'antes do mover'"`, `em: <horário de verdade da mensagem dele>`, `relatorio: <id da aba>`, `lida: true`, e `gerente: "Anotado. Você respondeu no chat em 08/12: \"fica 'antes do mover'\". Vai para os consertos do passo 7."`, `gerenteEm: <agora>`;
   - assim a pergunta sai de "Decidir agora" e do número da aba. Antes de gravar, ler a versão atual do documento (CLAUDE.md §10, regra do §11.13).
   - atualizar `docs/plano/central/fonte.json` se a pergunta estiver lá, rodar `.venv\Scripts\python.exe docs\plano\para_a_central.py D:\programas\EditorImpressao-arquivos\central-banco` e gravar com ArtifactData `batch`.
5. **Memória:** anotar na ficha do assunto (Mover / layout) e em `memoria/conferencias.md`.
6. **Commit** só dos arquivos de controle (DECISOES, plano), revisando o diff antes; mensagem: "Livro de decisões: rótulo do 'antes' no Mover fica 'antes do mover' (Samuel, chat 08/12)". (Sem `git push` se a regra da fase pedir a gerente.)
7. **Não mexer no programa agora.** Mudar o texto de uma tela é trabalho de tela e, pela construção, consertos só no passo 7; vai com dono e data.

## O que eu diria ao Samuel no chat

"Anotado: o lado de antes do Mover vai se chamar 'antes do mover'. Tirei a pergunta da Central. Entra junto com os consertos do passo 7."

## Ressalvas

- Se "antes do mover" não for uma das opções da pergunta, registro como nome novo dele (é dele a escolha do nome) e digo isso na linha do Livro.
- Se a pergunta valer também para outras ferramentas (o "antes" do Cortar, do Endireitar...), não estendo sozinho: pergunto (regra 10 do §11, "mudou a ferramenta, muda em todos os lugares", mas o nome dado foi só do Mover).
