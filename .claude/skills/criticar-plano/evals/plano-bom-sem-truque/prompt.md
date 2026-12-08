---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Critica este plano: 'A regra de girar fica numa função só em core/girar.py (paginas_que_giram); os sete caminhos da tela passam a chamá-la. Comparado ao mais simples (consertar só o caminho das pares), este evita o mesmo defeito no próximo caminho. Prova: teste que passa pelos sete caminhos e cobra as mesmas páginas giradas; falha no código antigo no caminho das pares. Pode mexer: core/girar.py, ui/tela_conferir.py, tests/test_girar_caminhos.py.' Os arquivos estão no Pode mexer.
