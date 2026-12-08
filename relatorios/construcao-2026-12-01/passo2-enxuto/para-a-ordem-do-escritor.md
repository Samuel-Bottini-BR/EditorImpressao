# Para a ordem do escritor da trava — o que já está decidido que ela leva

Anotações da gerente, a partir de 08/12/2026. Quando a ordem do escritor for montada, tudo o que está aqui entra nela como
exigência, com as palavras do Samuel. Nada aqui substitui o Livro: cada linha cita a decisão.

1. **Os casos a cobrir 1 a 4**, cada um com o seu par de testes (tem que barrar / não pode barrar): `casos-a-cobrir.md`
   (D-953, D-955).
2. **A trava em peças** (D-957): uma peça por conferência, num arquivo pequeno e separado, com o par de testes; um chamador
   que chama todas; um teste do chamador que confere que ele chama todas as peças da pasta. As três peças novas da D-956.
3. **A explicação no começo de cada arquivo tem no máximo 3 linhas: o que confere, qual erro pega, onde está o teste**
   (D-961, Samuel, 08/12: "E anota para a ordem do escritor: a explicação no começo de cada arquivo tem no máximo 3 linhas:
   o que confere, qual erro pega, onde está o teste").
4. **A versão do Claude Code** (achado da volta 7, a conferir pela conferência da volta 7): pela documentação, o gancho que
   quebra ou passa do prazo deixa passar, salvo `"onFailure": "block"`, que só existe a partir da 2.1.295; este PC tinha a
   2.1.282 em 08/12. O escritor confere rodando de verdade (CLAUDE.md §11.12, ponto 4) e diz o que precisa ser atualizado.
5. **Os pequenos das conferências** que a regra da D-949 manda para o escritor: os da conferência da volta 6 estão nos
   casos a cobrir; **os 10 da conferência da volta 7 (P-v7c-1 a P-v7c-10)** estão em
   `passo2-enxuto/conferencia-volta7.md`, ramo `passo2-enxuto-volta7-conferencia-2026-12-08`, commit `3aaaa916` (D-964:
   "os 10 pequenos vão para a ordem do escritor").
6. **A marca "aberta"** (D-964, Samuel, 08/12: "Fica a 1, sem oitava rodada."; a opção 1: "A trava escreve a marca no
   arquivo da ordem, aqui no PC, e eu guardo na versão única depois"): a trava escreve a marca no arquivo da ordem na pasta
   principal e a lê direto do arquivo; a gerente guarda na versão única depois, como a marca de "entregue". **A trava não
   grava commit.** No relatório da volta 7 (Tabela 45, "vizinho do caso 1") está o contrário: vale esta linha.
7. **Os testes "do lado"** (D-957) ficam em `tests/`, com o mesmo nome da peça: a rodada do GitHub só roda `tests/test_*.py`
   (dedução da volta 7, conferida pela conferência da volta 7). Dito ao Samuel na Central em 08/12.
8. **A receita é o relatório da volta 7** (`lista-enxuta.md`, ponta `80f69ee6`, ramo `passo2-enxuto-volta7-2026-12-08`),
   com a resposta do Samuel à pergunta 1 (a peça 22): **D-965**, "sim a todos" à sugestão "Ela só consegue barrar quando o
   agente usa a ferramenta de editar. Quando ele grava rodando um programa, só pega na entrega. Sugestão: aceitar assim."
   A peça 22 barra na hora só as ferramentas de editar; o resto fica com a 17, na entrega.
9. **Os papéis (D-962, Adendo 4):** o escritor é um agente de "trabalho"; o papel que a peça 2 confere segue o que o
   passo 4 deixar (até lá, os nomes de hoje, D-967). Cada volta do escritor precisa de resumo e "pode" do Samuel (D-967);
   o plano do escritor é criticado por um conferente novo, Opus 5.5 com esforço alto, antes do "sim" dele (D-962, D-967).
