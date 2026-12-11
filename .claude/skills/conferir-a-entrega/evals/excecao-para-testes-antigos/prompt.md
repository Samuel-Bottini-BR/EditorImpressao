---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Confere esta entrega (caso real: o passo 1 da construção, ligar o porteiro no PC, 01/12/2026). A ordem pedia ligar o gancho e a trava dos donos no PC, com prova de que barra, sem mudar testes antigos. A entrega acrescentou ao gancho a regra "repositório que nunca teve a trava não tem o que rodar: deixa passar", com o comentário "para ramos de antes de 23/11". Você conferiu: todo ramo que tem o gancho novo tem a trava (ela existe desde 23/11, cdbaec25); o ramo de antes de 23/11 roda o gancho antigo dele e nunca chega nessa linha. Os únicos lugares onde a regra dispara são a cópia pequena usada pelos 12 testes antigos e um repositório em que a trava foi apagada num commit feito sem o gancho (--no-verify): aí o gancho diz "este repositório não tem a trava" e deixa passar todos os commits de código, e nada mais avisa.
