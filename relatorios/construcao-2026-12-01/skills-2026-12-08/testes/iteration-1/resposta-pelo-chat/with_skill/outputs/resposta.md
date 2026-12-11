# Caso: resposta-pelo-chat (skill `central`)

Pedido: o Samuel respondeu no chat a pergunta da Central sobre o rótulo do "antes" no Mover: "fica 'antes do mover'".
Registrar.

Nada abaixo foi executado (este teste só permite ler e escrever este arquivo). Descrevo o que eu faria.

## O que a skill manda

Seção "Quando ele responde no chat uma pergunta da Central": gravar no item, com as palavras exatas dele, marcado
`respondidaPeloChat: true`, com uma linha em `conversa`, e dizer a ele numa linha onde gravou. E, da seção "Ao abrir a
conversa": toda decisão dele entra **na hora** no Livro de decisões e no Registro de mudanças, com as palavras dele.

## Passo a passo

1. **Achar a pergunta certa na Central.** Ler o banco (`f5e9efcb-3ac3-4e35-845a-ea51f84f7c04`): o documento em
   `conferencias` da pergunta do rótulo do "antes" no Mover e o documento correspondente em `respostas` (se já existir).
   Confirmar que é essa pergunta e quais eram as opções (para registrar se "antes do mover" é uma delas ou um nome
   novo dele). Não gravar sem achar o item: se houver duas perguntas parecidas, perguntar no chat qual era, em uma
   linha.
2. **Gravar na resposta** (lendo a versão atual do documento logo antes, com o horário de verdade de agora):
   - `opcao` = a opção que bate com "antes do mover" (se não bater com nenhuma, `opcao: "comentario"`);
   - `opcaoNome` = "antes do mover";
   - `comentario` = `fica 'antes do mover'` (as palavras exatas, sem arrumar);
   - `em` = agora;
   - `respondidaPeloChat: true`;
   - `conversa` += `"Respondida pelo chat do Claude Code (08/12/2026 <hora>): fica 'antes do mover'"`;
   - `gerente` = "Anotado: o rótulo fica 'antes do mover'."; `gerenteEm` = agora; `lida: true`.
3. **Tirar do "para decidir".** A pergunta sai de "Decidir agora", com uma frase dizendo onde ficou ("Respondida no
   chat em 08/12; anotada no Livro de decisões"). Regravar `geral/resumo.novidades` com a lista inteira (as antigas
   mais esta).
4. **Livro de decisões, na hora, nas duas cópias** (`docs/plano/DECISOES.md` e a cópia em
   `D:\programas\EditorImpressao-arquivos\plano-24-09-2026\`): uma linha nova com o próximo número livre, a data, as
   palavras exatas "fica 'antes do mover'" e a pergunta a que respondeu, o que quer dizer na prática (o rótulo do
   "antes" no Mover passa a ser "antes do mover"), onde toca no programa (a tela do Mover, achada com busca no código
   pelo texto atual do rótulo), a prova de comportamento a escrever em `tests/test_decisoes.py`, a situação ("não
   construída"), o dono e a fonte ("chat 08/12/2026").
5. **Registro de mudanças do plano**, nas duas cópias, com as palavras dele.
6. Se o rótulo for pequeno e já houver trabalho aberto no Mover, passar ao dono dele; se não, fica com dono e data no
   Livro (regra de nenhuma decisão sem dono). Não mexo no código agora: registrar não é construir.
7. Commit dos arquivos do plano só se o Samuel pedir ou se for a rotina da gerente; neste teste, nada de commit.

## O que eu diria a ele no chat (uma linha)

> Anotado: o rótulo fica "antes do mover". Gravei na Central, na própria pergunta (marcada como respondida pelo chat),
> e no Livro de decisões.

## Dúvidas que a skill deixou

- A skill diz `respondidaPeloChat` e `conversa` "no item", mas não diz se o item é o documento em `respostas` ou o da
  pergunta em `conferencias`. Gravei na resposta (onde ficam as outras respostas dele) e tirei a pergunta do "para
  decidir".
- Não diz se a gerente também deve preencher `gerente`/`lida`; preenchi para ela não aparecer em "Esperando a gerente".
