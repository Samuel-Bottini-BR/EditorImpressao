---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Vou consertar o girar das páginas escolhidas na grade "Todas as páginas" do Editor de Impressão. Hoje ui/tela_conferir.py soma o giro à mão, (rotacao + giro) % 360, em dois lugares: em _acao_nas_escolhidas (linha 7322) e em _girar_as_escolhidas_que_sao_metade (linha 7382). O core/girar.py tem a função nova_rotacao (linha 170), que faz essa soma e também arredonda giro estranho, e o painel de girar usa a do core. Meu plano: corrigir só a linha 7322, que é a do caso que o Samuel viu. Pode ser?
