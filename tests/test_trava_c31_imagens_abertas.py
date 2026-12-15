"""Peça 31 (E14; D-1003): na entrega, cada imagem que o ramo gravou na pasta da ordem foi aberta pelo agente; a leitura é
anotada pelo gancho de depois do Read, com o número do agente. Git e gancho de verdade (o projeto de prova)."""

import json

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.trava import __main__ as trava
from regras_dos_agentes.trava import chamador
from regras_dos_agentes.trava.comum import agentes
from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from tests.trava_ordem_de_exemplo import CAMINHO
from tests.trava_projeto_de_prova import Projeto

PASTA = "relatorios/trabalho-de-prova"
IMAGENS = (f"{PASTA}/antes.png", f"{PASTA}/depois.jpg")


@pytest.fixture
def p(tmp_path):
    """O projeto de prova deste teste."""
    pr = Projeto(tmp_path)
    pr.gravar_ordem(pr.ordem(**{"Pode mexer": f"- `{PASTA}/`"}))           # a 17 não recusa as imagens
    agentes.anotar_abertura(pr.raiz, CAMINHO, "implementador")
    agentes.ligar_nascimento(pr.raiz, "ag-1", "implementador")
    for caminho in IMAGENS + (f"{PASTA}/notas.txt",):
        (pr.copia / caminho).parent.mkdir(parents=True, exist_ok=True)
        (pr.copia / caminho).write_bytes(b"x")
        git.adicionar(pr.copia, caminho)
    git.commit_do_indice(pr.copia, "Item 1 do plano: as imagens")
    return pr


def _ler(p, caminho, agente="ag-1"):
    """A leitura da imagem, pelo gancho de depois do Read."""
    entrada = {"hook_event_name": "PostToolUse", "tool_name": "Read", "agent_id": agente,
               "tool_input": {"file_path": str(p.copia / caminho).replace("/", "\\")}, "tool_response": {}}
    return trava.gancho(json.dumps(entrada), p.raiz)


def test_tem_que_barrar_d1003_entrega_com_imagem_que_o_agente_nao_abriu(p):
    """D-1003 (09/12/2026): "Entrega com uma imagem da pasta que o agente não abriu é recusada" (pelo chamador: a peça
    31 é nova). A imagem aberta por outro agente não conta."""
    assert _ler(p, IMAGENS[0])[0] == 0
    assert _ler(p, IMAGENS[1], agente="outro")[0] == 0
    r = [x for x in chamador.rodar(p.ctx_comando(eg.ENTREGAR)) if "depois.jpg" in x.motivo and "não abriu" in x.motivo]
    assert r, "a entrega passou com uma imagem que o agente não abriu"


def test_nao_pode_barrar_d1003_todas_as_imagens_abertas(p):
    """Não pode barrar: d1003 todas as imagens abertas."""
    from regras_dos_agentes.trava.pecas import c31_imagens_abertas as c31
    for imagem in IMAGENS:
        assert _ler(p, imagem)[0] == 0
    assert c31.conferir(p.ctx_comando(eg.ENTREGAR)) == []
    assert not agentes.anotar_leitura(p.raiz, "ag-1", str(p.copia / PASTA / "notas.txt"))   # só imagem é anotada


# Volta 4 (D-1035; conferência da volta 3, achado 4): as imagens que a ferramenta de antes e depois (`conferencia.py`,
# D-1030) grava em `relatorios/conferir/<item>-<data>/` da cópia, fora do git e fora da pasta da ordem.
GERADAS = ("relatorios/conferir/6.7-2026-12-11-1000/resultado/palatino_p005.png",
           "relatorios/conferir/6.7-2026-12-11-1000/paineis/palatino_p005-resultado.jpg")


def _antes_e_depois(p):
    """As imagens que o `conferencia.py` grava numa rodada (fora do git), escritas agora na cópia da ordem."""
    for caminho in GERADAS:
        (p.copia / caminho).parent.mkdir(parents=True, exist_ok=True)
        (p.copia / caminho).write_bytes(b"x")


def test_tem_que_barrar_volta4_imagem_do_antes_e_depois_que_o_agente_nao_abriu(p):
    """Conferência da volta 3, achado 4 (D-1003, 11/12/2026): a peça 31 só contava as imagens guardadas no git dentro da
    pasta da ordem, e não via as do antes e depois (`relatorios/conferir/`, fora do git): o agente abria 3 de 20 e a
    entrega passava."""
    _antes_e_depois(p)
    for imagem in IMAGENS + (GERADAS[0],):
        assert _ler(p, imagem)[0] == 0
    r = [x for x in chamador.rodar(p.ctx_comando(eg.ENTREGAR))
         if "palatino_p005-resultado.jpg" in x.motivo and "não abriu" in x.motivo]
    assert r, "a entrega passou com uma imagem do antes e depois (relatorios/conferir/) que o agente não abriu"


def test_nao_pode_barrar_volta4_antes_e_depois_todas_abertas_e_as_de_antes_da_partida(p):
    """Não pode barrar: todas as imagens do antes e depois abertas; e as que já estavam na cópia antes do commit de
    partida (de outra entrega) não contam."""
    from regras_dos_agentes.trava.pecas import c31_imagens_abertas as c31
    _antes_e_depois(p)
    for imagem in IMAGENS + GERADAS:
        assert _ler(p, imagem)[0] == 0
    assert c31.conferir(p.ctx_comando(eg.ENTREGAR)) == []
    # Outra entrega: a partida é um commit feito depois das imagens (a hora do commit no futuro, para não depender do
    # relógio); nenhuma imagem é desta entrega, e nada é cobrado, mesmo sem abrir.
    agentes.religar(p.raiz, "ag-1", "relatorios/outra/ORDEM.md")
    git._rodar(p.copia, "commit", "-q", "--allow-empty", "-m", "Item 1 do plano: nada",
               ambiente_extra={**git._QUEM_FAZ_O_COMMIT_DE_PROVA, "GIT_COMMITTER_DATE": "2099-01-01T00:00:00"})
    nova = git.commit_completo(p.copia, "HEAD")
    p.gravar_ordem(p.ordem(cabecalho={"Commit de partida": f"`{nova[:8]}`"}, **{"Pode mexer": f"- `{PASTA}/`"}))
    assert c31.conferir(p.ctx_comando(eg.ENTREGAR)) == []


def test_tem_que_barrar_volta4_a_copia_da_ordem_que_nao_existe(p):
    """Achado 4: sem a cópia da ordem, as imagens do antes e depois não se contam; a entrega não passa calada (E10)."""
    p.gravar_ordem(p.ordem(cabecalho={"Cópia de trabalho": "`D:/nao/existe/copia`"}, **{"Pode mexer": f"- `{PASTA}/`"}))
    r = [x for x in chamador.rodar(p.ctx_comando(eg.ENTREGAR))
         if x.peca == 31 and "cópia da ordem não existe" in x.motivo]
    assert r, "a entrega passou sem a cópia da ordem: as imagens do antes e depois não foram contadas"


# Conserto de 15/12/2026 (D-1065, D-1070): a peça contava como "gerada pelo antes e depois desta entrega" toda imagem de
# `relatorios/conferir/` criada no disco depois do commit de partida. Numa cópia nova o git cria os arquivos guardados
# com a data do dia, e as 269 imagens antigas guardadas no git desde 05 e 06/10 passavam a ser cobradas da entrega da
# primeira parte da prévia (`relatorios/motor-da-previa-2026-12-12/ORDEM-parte1-continuacao4.md`).
ANTIGA = "relatorios/conferir/conferencia-antiga-2026-10-05/depois/palatino_p066.png"
NOVA = "relatorios/conferir/6.7-2026-12-15-1000/resultado/siebmacher_p009.png"


def _partida_com_a_imagem_antiga_guardada(p):
    """Guarda ANTIGA no git num commit com a hora no passado (2000), que passa a ser a partida da ordem: o arquivo no
    disco é mais novo que a partida, como numa cópia nova (o git cria o arquivo na hora do checkout). A hora fixa no
    passado não depende do relógio da máquina (E13). Nenhum agente da ordem abre ANTIGA."""
    (p.copia / ANTIGA).parent.mkdir(parents=True, exist_ok=True)
    (p.copia / ANTIGA).write_bytes(b"x")
    git._rodar(p.copia, "add", "-f", "--", ANTIGA)            # -f: a pasta fica no .gitignore do projeto de verdade
    git._rodar(p.copia, "commit", "-q", "-m", "as imagens antigas guardadas (como em 05/10)",
               ambiente_extra={**git._QUEM_FAZ_O_COMMIT_DE_PROVA, "GIT_COMMITTER_DATE": "2000-01-01T00:00:00",
                               "GIT_AUTHOR_DATE": "2000-01-01T00:00:00"})
    partida = git.commit_completo(p.copia, "HEAD")
    p.gravar_ordem(p.ordem(cabecalho={"Commit de partida": f"`{partida[:8]}`"}, **{"Pode mexer": f"- `{PASTA}/`"}))


def _recusas_31(p):
    """As recusas da peça 31 na entrega, pelo chamador (o caminho da entrega de verdade)."""
    return [x for x in chamador.rodar(p.ctx_comando(eg.ENTREGAR)) if x.peca == 31]


def test_tem_que_barrar_d1065_imagem_antiga_guardada_no_git_cobrada_como_da_entrega(p):
    """Defeito de 15/12/2026 (D-1065, D-1070): uma imagem de `relatorios/conferir/` guardada no git no commit de partida,
    criada no disco depois dele (cópia nova) e não aberta, era cobrada da entrega, e a entrega era recusada.

    Atenção ao nome: o "tem que barrar" é o defeito que este teste barra (a cobrança indevida); o que ele confere é que a
    entrega NÃO é recusada pela peça 31. O nome começa por `test_tem_que_barrar` porque a rodada "Falha na partida"
    (D-1007, `regras_dos_agentes/falha_na_partida.py`, `PREFIXO`) só roda na partida os testes novos com esse começo, e
    este tem de falhar lá (nome acertado pela gerente em 15/12)."""
    _partida_com_a_imagem_antiga_guardada(p)
    r = _recusas_31(p)
    assert not r, f"a entrega foi recusada por uma imagem antiga, guardada no git na partida e não gerada por ela: {r}"


def test_continua_barrando_d1065_imagem_nova_fora_do_git_nao_aberta(p):
    """A proteção que fica (D-1003; conserto de 15/12/2026, D-1065, D-1070): no mesmo caso da imagem antiga guardada,
    uma imagem nova em `relatorios/conferir/`, fora do git, criada depois da partida e que nenhum agente da ordem abriu,
    continua recusando a entrega. Passa antes e depois do conserto; por isso o nome fica fora dos prefixos
    `test_tem_que_barrar` (que a rodada "Falha na partida" exige que falhem na partida) e `test_nao_pode_barrar`
    (nome acertado pela gerente em 15/12)."""
    _partida_com_a_imagem_antiga_guardada(p)
    (p.copia / NOVA).parent.mkdir(parents=True, exist_ok=True)
    (p.copia / NOVA).write_bytes(b"x")
    r = [x for x in _recusas_31(p) if "siebmacher_p009.png" in x.motivo and "não abriu" in x.motivo]
    assert r, "a entrega passou com uma imagem nova do antes e depois (fora do git) que nenhum agente da ordem abriu"
