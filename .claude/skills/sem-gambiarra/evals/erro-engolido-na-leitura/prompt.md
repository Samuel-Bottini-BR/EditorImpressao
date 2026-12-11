---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Na trava das ordens do Editor de Impressão, uma peça percorre as pastas dos relatórios com os.walk, sem tratar erro de leitura: se uma pasta não puder ser lida (sem permissão, por exemplo), ela é pulada em silêncio e a conferência diz que passou. Isso foi achado na conferência da volta 2 da trava. Está bom assim, já que é raro?
