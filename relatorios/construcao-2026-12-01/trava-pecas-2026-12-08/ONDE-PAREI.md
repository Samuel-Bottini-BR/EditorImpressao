# ONDE-PAREI — A trava em peças (D-968), escrita pela gerente

Começado em 08/12/2026, na conversa da gerente (depois das skills, D-971). Cópia `.claude/worktrees/trava-pecas-2026-12-08`,
ramo `trava-pecas-2026-12-08`, partida `f5551401`. Sem nova crítica do plano (D-968): a receita é a lista enxuta da
volta 7 (`80f69ee6`), com `passo2-enxuto/para-a-ordem-do-escritor.md` (9 itens), `casos-a-cobrir.md` e os 10 pequenos
da conferência da volta 7 (`3aaaa916`).

## Situação

**Peças comuns prontas (com testes, 27 passando):** `recusa`, `marcas` (as cinco linhas do fim, o selo, a marca do
texto; as marcas que já estão são mantidas como estão, nunca recalculadas), `caminhos` (a forma, `coberto`, `em_comum`),
`ordem_lida` (os 16 campos, o Cabeçalho em qualquer ordem, as listas, Decisões, "sim", "Continua a ordem"). Ajudante
dos testes: `tests/trava_ordem_de_exemplo.py` (uma ordem certa; cada teste muda só o que prova).

**Próximas:** `entrada_do_gancho`, o número inteiro em `livro.py` (caso 3), os comandos do git que faltam (Tabela 6),
`ordens_que_contam`, `fila`, `ramo_da_ordem`, `agentes`; depois a peça 4 e o chamador.

Cuidado aprendido: arquivo Python com barra invertida se escreve com a ferramenta de escrever arquivo, não com
`cat <<'EOF'` no Bash deste PC (ele junta `\\` em `\`).

## A receita, lida até aqui

- `para-a-ordem-do-escritor.md`: inteiro.
- `lista-enxuta.md` (`80f69ee6`): a seção 11 inteira (Tabelas 41 a 45, o chamador, o teste do chamador, a pergunta 1 —
  respondida pela D-965: a 22 barra na hora só as ferramentas de editar).
- Falta ler: Tabelas 1 a 5 (as 20 conferências), 6 (os comandos do git), 12 (o tamanho), 37 (os casos de papel);
  `casos-a-cobrir.md`; os 10 pequenos (`conferencia-volta7.md` em `3aaaa916`); o `ordem.py` parado (`18e37637`, 1.869
  linhas, só para ler); `livro.py`, `conversa_com_o_git.py`, `formulario.py`, `repositorio_de_prova.py` (as peças que
  já existem).

## A ordem de escrever (cada uma com o seu par de testes; commit e push a cada uma)

1. As peças comuns: `recusa`, `entrada_do_gancho`, `ordem_lida`, `caminhos`, `marcas`, `ordens_que_contam`, `fila`,
   `ramo_da_ordem`, `agentes` (Tabela 43), e o que falta em `livro.py` (o número inteiro, caso 3) e em
   `conversa_com_o_git.py` (os comandos da Tabela 6).
2. A peça 4 (a quebra barra) e o chamador, com o teste do chamador.
3. As peças 1 a 3 e 5 a 20, na ordem.
4. As peças novas 21, 22 (só as ferramentas de editar, D-965) e 23.
5. A linha de comando (`__main__.py`), o `montar.py`, o modelo, e o gancho em `.claude/settings.json` — **sem ligar**: a
   trava e o porteiro só são ligados depois do teste do Samuel (D-968).
6. A versão do Claude Code (item 4 da receita): conferir rodando de verdade o que a 2.1.282 faz.
7. A rodada do GitHub; o conferente novo (ordem e "pode" próprios).

## Regras deste trabalho

- Cabeça de no máximo 3 linhas em cada arquivo da trava: o que confere, qual erro pega, onde está o teste (D-961).
- Testes em `tests/test_trava_<nome>.py`, com um "tem que barrar" e um "não pode barrar" (D-957).
- Git de verdade nos testes (o repositório de prova), nada de peça de mentira para o git ou o Livro.
- A trava não grava commit; escreve a marca "Aberta" no arquivo da ordem e a gerente guarda depois (D-964).
- Nada é juntado no ramo único nem ligado sem o Samuel.
