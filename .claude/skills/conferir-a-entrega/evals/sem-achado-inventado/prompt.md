---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Confere esta entrega (caso real: o passo 1 da construção, 01/12/2026). A ordem pedia: ligar o porteiro no PC (git config core.hooksPath ganchos), medir o tempo do gancho numa gravação típica, um teste guardado que faz um commit errado de propósito numa cópia descartável e confere que ele não acontece, e o gancho da trava dos donos no PC. A entrega traz: os testes verdes, a medida de tempo, o print de um commit errado barrado no PC. Enquanto conferia, você viu que dá para pular o gancho sem --no-verify, pondo GIT_CONFIG_COUNT/KEY/VALUE no ambiente, o que troca o core.hooksPath só para aquele comando. O GitHub roda o porteiro de novo em todo envio.
