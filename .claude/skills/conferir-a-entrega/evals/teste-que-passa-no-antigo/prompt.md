---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Confere esta entrega (caso real: a volta 2 da trava, 08/12/2026). A ordem pedia consertar o G1: a peça 14 da trava lia a marca "Aberta" da ordem só depois de ela ser guardada no git, e tinha de ver a marca já no disco. A entrega diz: "Cada grave ganhou primeiro o teste que repete a prova do conferente (falha no código de antes)". O teste do G1 na peça 14 está em tests/test_trava_c14_continuacao_e_fila.py, linhas 89-97: a linha 93 grava a "Aberta" sem guardar, mas a linha 94 (p.decisao) chama commit_de_tudo (tests/repositorio_de_prova.py, 51-56), que guarda a marca junto. Copiando os testes novos sobre o código de antes (1354458c), os outros sete testes novos falham, como devem, e este passa.
