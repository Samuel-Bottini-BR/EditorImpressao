"""Provas do mapa do projeto (`docs/plano/mapa/montar_mapa.py`, D-987, 08/12/2026).

O mapa é a página que mostra, de cima, os planos do projeto e a situação de cada passo, tirada só das fontes escritas
(o Livro de decisões, os planos e o git). A regra que estas provas cobram (CLAUDE.md §11.12, ponto 2): **nada aparece
como feito sem a fonte dizer**; onde as fontes não dizem, a página diz "as fontes não dizem".

Cada prova monta um repositório git de prova pequeno (numa pasta temporária, com as peças de escrever de
`regras_dos_agentes/conversa_com_o_git.py`), com um Livro, um Plano Definitivo, um plano da construção e um Estado atual
de poucas linhas, e roda o montador de verdade sobre ele (o git de verdade, sem peça de mentira). Confere o que o
montador decidiu (os dados) e o que a página mostra (o atributo `data-situacao` de cada item), não só um texto.

Seguro mexer: acrescentar casos. Arriscado: trocar as fontes de prova por arquivos do projeto (a prova passaria a
depender do Livro de verdade, que muda todo dia).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(RAIZ / "docs" / "plano" / "mapa"))

from regras_dos_agentes import conversa_com_o_git as git  # noqa: E402
import montar_mapa as mm  # noqa: E402

LIVRO = """# Livro de prova

| Número | Data | Palavras | Na prática | Toca em | Prova | Situação | Dono | Fonte |
|---|---|---|---|---|---|---|---|---|
| D-001 | 01/10/2026 | "pode fazer" | Faz a coisa um. | tela | teste um | construída | Construção, passo 0; gerente | chat |
| D-002 | 02/10/2026 | "quero isso" | Faz a coisa dois. | tela | teste dois | não construída | Construção, passo 1 | chat |
| D-003 | 03/10/2026 | "e aquilo" | Faz a coisa três. | tela | — | ver o relatório | Gerente | chat |
| D-004 | 04/10/2026 | "outra" | Faz a coisa quatro. | tela | — | substituída por D-005 | Gerente | chat |
| D-005 | 05/10/2026 | "nova" | Faz a coisa cinco. | tela | — | pronta para conferir | Etapa 3 | chat |
"""

PLANO = """# PLANO DEFINITIVO

Discutido ponto por ponto com o Samuel e aprovado por ele em 24/09/2026.

## 4. As fases

### FASE 0 — Arrumar a casa

- [x] 0.1 Fazer a cópia de segurança.
- [~] 0.2 Apagar o atalho antigo.
- [ ] 0.3 Montar a pasta.

### FASE 2 — As outras ferramentas

| # | Ferramenta |
|---|---|
| 2.1 | Dividir a folha |

## 7. Registro de mudanças

| 26/10/2026 | **Plano do conserto aprovado** (`x.md`): etapa 0 conferir as decisões; 1 o feito à mão vale no PDF; 2 todas as ferramentas à vista. | Pedido | Samuel |
"""

CONSTRUCAO = """# PLANO DA CONSTRUÇÃO — "arrumar a casa" (30/11/2026)

## 1. Por que esta construção existe

- Conclusão do Samuel: **regra escrita o agente ignora; o que segura é trava provada.**

## 4. A ordem da construção

### Passo 0 — Juntar os dois ramos
Texto do passo zero.

### Passo 1 — Ligar o porteiro
Texto do passo um.

### Passo 2 — A trava
**Saiu do plano em 08/12/2026.**

## 5. O que fica fora
"""

ESTADO = """# ESTADO ATUAL

> **Onde o projeto está em 08/12/2026 (vale sobre tudo abaixo):**
> - **O plano que manda é o da construção** (com os adendos).
> - **Passo 0 feito: os dois ramos viraram um.**
>
> **Antes (01/12), já superado:**
"""


def _escrever(pasta: Path, caminho: str, texto: str) -> None:
    alvo = pasta / caminho
    alvo.parent.mkdir(parents=True, exist_ok=True)
    alvo.write_text(texto, encoding="utf-8")


@pytest.fixture()
def repo_de_prova(tmp_path: Path) -> Path:
    """Um repositório com o ramo único (`livro.VERSAO_DE_TESTE`), um ramo juntado e um ramo com 2 commits fora."""
    pasta = tmp_path / "repo"
    git.criar_repositorio(pasta)
    _escrever(pasta, "docs/plano/DECISOES.md", LIVRO)
    _escrever(pasta, "docs/plano/PLANO-DEFINITIVO.md", PLANO)
    _escrever(pasta, "docs/plano/CONSTRUCAO-2026-11-30.md", CONSTRUCAO)
    _escrever(pasta, "docs/plano/ESTADO-ATUAL.md", ESTADO)
    assert git.commit_de_tudo(pasta, "fontes de prova").returncode == 0
    git.criar_e_ir_para_o_ramo(pasta, mm.livro.VERSAO_DE_TESTE)
    git.criar_e_ir_para_o_ramo(pasta, "trabalho-juntado")
    git.criar_e_ir_para_o_ramo(pasta, "trabalho-parado")
    for n in (1, 2):
        _escrever(pasta, f"novo{n}.txt", "x")
        assert git.commit_de_tudo(pasta, f"commit fora {n}").returncode == 0
    return pasta


def _item(mapa: dict, plano_id: str, item_id: str) -> dict:
    plano = next(p for p in mapa["planos"] if p["id"] == plano_id)
    return next(i for i in plano["itens"] if i["id"] == item_id)


def _situacao_na_pagina(html: str, chave: str) -> str:
    """O `data-situacao` do elemento da página que tem `data-chave="<chave>"` (o que a página mostra para o item)."""
    m = re.search(r'data-chave="' + re.escape(chave) + r'"[^>]*data-situacao="([^"]+)"', html)
    assert m, f"a página não tem o item {chave}"
    return m.group(1)


def test_decisao_construida_aparece_feita_e_nao_construida_aberta(repo_de_prova: Path):
    """(1) Do Livro: "construída" → feito; "não construída" → aberto; nos dados e na página."""
    mapa = mm.montar(repo_de_prova)
    html = mm.gerar_html(mapa)
    decisoes = {d["numero"]: d for d in mapa["decisoes"]}
    assert decisoes["D-001"]["situacao"] == mm.FEITO
    assert decisoes["D-002"]["situacao"] == mm.ABERTO
    assert decisoes["D-004"]["situacao"] == mm.SUBSTITUIDA
    assert _situacao_na_pagina(html, "decisao:D-001") == mm.FEITO
    assert _situacao_na_pagina(html, "decisao:D-002") == mm.ABERTO
    # cada decisão leva o link para a linha dela no Livro
    assert decisoes["D-002"]["fonte"]["caminho"] == "docs/plano/DECISOES.md"
    assert decisoes["D-002"]["fonte"]["linha"] == 6
    # as marcas do Plano Definitivo: [x] feito, [~] aberto, [ ] aberto
    assert _item(mapa, "definitivo", "0.1")["situacao"] == mm.FEITO
    assert _item(mapa, "definitivo", "0.2")["situacao"] == mm.ABERTO
    assert _item(mapa, "definitivo", "0.3")["situacao"] == mm.ABERTO
    # o passo da construção conta as decisões que o Livro dá a ele
    assert _item(mapa, "construcao", "0")["decisoes"] == {mm.FEITO: ["D-001"]}
    assert _item(mapa, "construcao", "1")["decisoes"] == {mm.ABERTO: ["D-002"]}


def test_ramo_com_commits_fora_do_ramo_unico_aparece_parado(repo_de_prova: Path):
    """(2) Do git: um ramo com commits que o ramo único não tem → "parado em ramo separado"; juntado → juntado."""
    mapa = mm.montar(repo_de_prova)
    html = mm.gerar_html(mapa)
    ramos = {r["nome"]: r for r in mapa["ramos"]}
    assert ramos["trabalho-parado"]["situacao"] == mm.PARADO
    assert ramos["trabalho-parado"]["commits_fora"] == 2
    assert ramos["trabalho-juntado"]["situacao"] == mm.JUNTADO
    assert ramos["trabalho-juntado"]["commits_fora"] == 0
    assert mm.livro.VERSAO_DE_TESTE not in ramos  # o próprio ramo único não entra na lista
    assert _situacao_na_pagina(html, "ramo:trabalho-parado") == mm.PARADO


def test_o_que_as_fontes_nao_dao_nunca_aparece_como_feito(repo_de_prova: Path):
    """(3) Situação que a fonte não dá → "as fontes não dizem", nunca "feito"."""
    mapa = mm.montar(repo_de_prova)
    html = mm.gerar_html(mapa)
    decisoes = {d["numero"]: d for d in mapa["decisoes"]}
    assert decisoes["D-003"]["situacao"] == mm.NAO_DIZEM          # "ver o relatório": texto que não diz a situação
    assert _situacao_na_pagina(html, "decisao:D-003") == mm.NAO_DIZEM
    assert _item(mapa, "definitivo", "2.1")["situacao"] == mm.NAO_DIZEM   # linha de tabela sem marca
    assert _item(mapa, "construcao", "1")["situacao"] == mm.NAO_DIZEM     # o Estado atual não fala do passo 1
    assert _item(mapa, "construcao", "0")["situacao"] == mm.FEITO         # "Passo 0 feito" no Estado atual
    assert _item(mapa, "construcao", "2")["situacao"] == mm.SAIU          # "Saiu do plano" no próprio plano
    # a etapa 3 da obra não tem ramo no git: a situação não sai do git, sai "as fontes não dizem"
    assert _item(mapa, "obra", "3")["situacao"] == mm.NAO_DIZEM
    assert _item(mapa, "obra", "3")["decisoes"] == {mm.ABERTO: ["D-005"]}
    # nenhum item marcado feito sem uma frase da fonte que diga isso
    for plano in mapa["planos"]:
        for item in plano["itens"]:
            if item["situacao"] == mm.FEITO:
                assert item["por_que"], f"{plano['id']} {item['id']} feito sem a frase da fonte"
    assert html.count('data-situacao="' + mm.FEITO + '"') == sum(
        1 for p in mapa["planos"] for i in p["itens"] if i["situacao"] == mm.FEITO
    ) + sum(1 for d in mapa["decisoes"] if d["situacao"] == mm.FEITO)


def test_sem_o_ramo_unico_o_montador_para_com_aviso(tmp_path: Path):
    """Sem o ramo único, o montador não inventa: levanta `GitFalhou` com o motivo (a linha de comando vira aviso)."""
    pasta = tmp_path / "vazio"
    git.criar_repositorio(pasta)
    _escrever(pasta, "a.txt", "a")
    assert git.commit_de_tudo(pasta, "um").returncode == 0
    with pytest.raises(git.GitFalhou):
        mm.montar(pasta)
