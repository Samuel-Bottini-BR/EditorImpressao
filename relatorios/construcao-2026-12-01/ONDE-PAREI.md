# ONDE-PAREI — Passos 1, 2 e 3 da construção e o quadro da Central (01/12/2026)

## 01/12/2026 — as quatro ordens escritas pela gerente

Pedido do Samuel (chat, 01/12): "ok, então vamos para o proximo passo", depois de "pode concertar, mas e o restante do
plano, tem mais alguma coisa que pode ser feita junto?" (ao quadro da Central).

Ordens: `ORDEM-passo1-porteiro.md`, `ORDEM-passo2-trava.md`, `ORDEM-passo3-erros.md`, `ORDEM-quadro-central.md`.
Nenhum agente aberto: cada um espera o "pode" do Samuel ao resumo (regra 3 e 12 da seção 0 do plano).

### Conferência à mão contra o modelo (seção 3 do plano)
As quatro têm os 16 campos: passo do plano · objetivo · onde mora · todas as cópias · Dentro · Fora · prova que falha
antes e passa depois · o que o Samuel vê · cabeçalho (papel, cópia, ramo, partida, modelo e esforço) · decisões ·
o que já está escolhido e testado · erros possíveis · guia de leitura · tamanho da conferência · plano (completo,
resumo, crítica, "sim") · entrega. O esforço do passo 2 espera a escolha do Samuel (seção 6 do plano).

### Arquivos em comum entre as quatro listas "Dentro" (plano, regra 2 da seção 0)
- Nenhum. Conferido em 01/12:
  - `regras_dos_agentes/__main__.py` seria comum aos três passos; ficou **fora** dos três: os passos 2 e 3 ganham a
    própria linha de comando (`python -m regras_dos_agentes.ordem` / `.erros`), e o passo 1 só mexe no gancho e no
    porteiro. Escolha técnica da gerente (o plano dizia `python -m regras_dos_agentes conferir-ordem`); o passo 4 pode
    juntar os comandos.
  - `regras_dos_agentes/tabela_arquivos.py`: só no Dentro do passo 3 (o passo 2 só importa). Os arquivos novos dos
    quatro serviços já caem em linhas existentes (`regras_dos_agentes/*`, `tests/*`, `.claude/*`, `docs/plano/*`).
  - `tests/`: cada serviço só cria arquivos novos com nome próprio (`test_porteiro_liga.py`, `test_ordem*.py`,
    `test_erros*.py`, `test_para_a_central.py`).

### Divergências entre o plano e o que existe (plano, regra 10)
- O plano põe `.github/workflows/` no Dentro do passo 1, mas o arquivo da rodada mora no ramo
  `claude/list-server-files-gkos8v`, não no `obra-2026-10-26`. Na ordem: o agente só propõe; a gerente grava, com o
  "pode".
- O arquivo da rodada ainda tem `fase-1` como ramo padrão das entradas (linhas 56, 76, 84, 402, 507). Não atrapalha
  (todo pedido diz o ramo); anotado para o passo 4 (troca do nome do ramo, D-901).
- O plano diz "matcher Task"; nesta conversa a ferramenta de abrir agente se chama "Agent". O passo 2 lê a
  documentação e trata os dois nomes.
- **Ligar o porteiro na pasta principal** muda a configuração de todas as cópias de uma vez; com quatro agentes
  trabalhando ao mesmo tempo, os commits deles passariam a ser barrados no meio. Na ordem do passo 1: o agente prova numa
  cópia descartável; a gerente liga depois da conferência, com o "pode". (Escolha da gerente, dita no resumo.)
- A vistoria de segurança (D-906) continua sem lugar no plano: perguntada ao Samuel em 01/12, sem resposta.
