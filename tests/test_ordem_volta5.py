"""As provas da volta 5 da trava da ordem de serviço (passo 2 da construção; conferência da volta 4, ponta `2c13d396`).

A conferência (`relatorios/construcao-2026-12-01/passo2/conferencia-volta4.md`) deu "NÃO ESTÁ PRONTO" com 1 grave
(G-v4-1), 4 médios (M-v4-1 a M-v4-4) e 7 pequenos (P-v4-1 a P-v4-7). Cada teste cita o achado e a escolha da gerente
(`relatorios/construcao-2026-12-01/ORDEM-passo2-volta5.md`). Rodados contra o código de `2c13d396` (o `ordem.py` e o
`formulario.py` daquele commit, com estes testes por cima, numa cópia fora do repositório): o resultado está no
ONDE-PAREI do passo 2, "# Volta 5", "Entrega".

O repositório de prova é o de `tests/test_ordem.py` (`Prova`: git de verdade, cópias de verdade, o Livro, o plano, os
papéis e a tabela de erros do projeto). Nada toca o repositório do projeto.
"""

from __future__ import annotations

import json

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes import formulario, ordem
from regras_dos_agentes.livro import VERSAO_DE_TESTE
from tests.test_ordem import BASES, CERTA, PASTA, RAIZ, Prova, _entrada, _outra, _pedido_com, _recusas
from tests.test_ordem_resumo import RELATORIO, URL, _aba_certa, _com_relatorio

EXEMPLO = "- `novo:regras_dos_agentes/exemplo.py`"


@pytest.fixture
def prova(tmp_path):
    return Prova(tmp_path, list(BASES.values()))


def _commit_na_copia(copia, caminho: str, texto: str, mensagem: str) -> None:
    (copia / caminho).parent.mkdir(parents=True, exist_ok=True)
    (copia / caminho).write_text(texto, encoding="utf-8")
    git.commit_de_tudo(copia, mensagem)


# ----------------------------------------------------------------------------------------------------------------------
# G-v4-1 — a entrega conta o que o ramo mudou depois da partida e que não está no ramo único
# ----------------------------------------------------------------------------------------------------------------------

def _ordem_da_conferencia(ramo: str, partida: str) -> str:
    """A ordem de quem confere, no mesmo ramo: o Dentro é só o relatório dela; a partida é a ponta do ramo de agora."""
    texto = _outra(ramo, f"- `novo:{PASTA}/{ramo}/conferencia.md`")
    return texto.replace("`{PARTIDA}`", f"`{partida}`").replace("prova/ONDE-PAREI.md", f"{ramo}/conferencia.md")


def test_g_v4_1_a_conferencia_num_ramo_ainda_nao_juntado(prova):
    """G-v4-1 (grave; o caso A10 da conferência): o implementador mexeu em `regras_dos_agentes/exemplo.py` no ramo, que
    ainda não foi juntado; o verificador, no mesmo ramo, com partida na ponta e Dentro só com o relatório dele, entrega
    só o relatório: passa. Falhava antes (a resposta 6, desde o `merge-base`, contava o arquivo do implementador)."""
    prova.gravar("ORDEM-a.md", _outra("ramo-x", EXEMPLO))
    copia = prova.copia("ramo-x")
    _commit_na_copia(copia, "regras_dos_agentes/exemplo.py", "X = 1\n", "o trabalho do implementador")
    ponta = git.commit_completo(copia, "HEAD")
    b = prova.gravar("ORDEM-conferencia-a.md", _ordem_da_conferencia("ramo-x", ponta))
    _commit_na_copia(copia, f"{PASTA}/ramo-x/conferencia.md", "a conferência\n", "o relatório do verificador")
    r = ordem.conferir_entrega(b)
    assert r.passou, _recusas(r)


def test_g_v4_1_commit_fora_do_dentro_depois_da_partida_continua_recusado(prova):
    """G-v4-1, o outro lado: um commit fora do Dentro depois da partida continua recusado."""
    prova.gravar("ORDEM-a.md", _outra("ramo-x", EXEMPLO))
    copia = prova.copia("ramo-x")
    ponta = git.commit_completo(copia, "HEAD")
    b = prova.gravar("ORDEM-conferencia-a.md", _ordem_da_conferencia("ramo-x", ponta))
    _commit_na_copia(copia, "core/filtros.py", "# mexido\n", "fora do Dentro")
    assert "mexeu em core/filtros.py, que está fora do Dentro" in _recusas(ordem.conferir_entrega(b))


def test_g_v4_1_o_ramo_unico_juntado_no_ramo_nao_conta(prova):
    """G-v4-1: o que a gerente gravou no ramo único depois da partida e chegou ao ramo por junção não é do agente."""
    a = prova.gravar("ORDEM-a.md", _outra("ramo-x", EXEMPLO))
    copia = prova.copia("ramo-x")
    prova.r.escrever("docs/plano/nota-da-gerente.md", "a gerente grava no ramo único\n")
    prova.r.commit("a gerente grava no ramo único")
    git._rodar_para_escrever(copia, "merge", "-q", "--no-edit", VERSAO_DE_TESTE)
    _commit_na_copia(copia, "regras_dos_agentes/exemplo.py", "X = 1\n", "o trabalho")
    r = ordem.conferir_entrega(a)
    assert r.passou, _recusas(r)


def test_g_v4_1_a_regra_e_uma_so():
    """G-v4-1, §11.12: a entrega conta os arquivos por `arquivos_do_trabalho` (a partida do Cabeçalho e o ramo único
    de fora), e não pelo `merge-base` nem pelo `HEAD` da pasta."""
    import inspect
    fonte = inspect.getsource(ordem.conferir_entrega)
    assert "arquivos_do_trabalho(" in fonte and "merge-base" not in fonte and "mudados_entre" not in fonte
    regra = inspect.getsource(ordem.arquivos_do_trabalho)
    assert "cab.partida" in regra and "VERSAO_DE_TESTE" in regra and "HEAD" not in regra.split('"""')[2]


# ----------------------------------------------------------------------------------------------------------------------
# M-v4-1 — a entrega lê o ramo da ordem, não o HEAD da pasta
# ----------------------------------------------------------------------------------------------------------------------

def test_m_v4_1_a_copia_trocada_para_um_ramo_limpo(prova):
    """M-v4-1 (caso A16): commit fora do Dentro no ramo da ordem e a cópia trocada para um ramo limpo: recusada (o
    commit está no ramo; e a cópia não está no ramo da ordem). Falhava antes (a entrega olhava o HEAD da cópia)."""
    a = prova.gravar("ORDEM-a.md", _outra("ramo-x", EXEMPLO))
    copia = prova.copia("ramo-x")
    _commit_na_copia(copia, "core/filtros.py", "# mexido\n", "fora do Dentro")
    git._rodar_para_escrever(copia, "checkout", "-q", "-b", "ramo-limpo", VERSAO_DE_TESTE)
    recusas = _recusas(ordem.conferir_entrega(a))
    assert "mexeu em core/filtros.py" in recusas and "não no ramo da ordem ramo-x" in recusas, recusas


# ----------------------------------------------------------------------------------------------------------------------
# M-v4-2 — o pedido diz o modelo e o esforço da ordem
# ----------------------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("dados,frase", [
    ({}, "não diz o modelo"),
    ({"model": "opus"}, "não diz o esforço"),
    ({"effort": "medium"}, "não diz o modelo"),
    ({"model": "opus", "effort": "high"}, "e o pedido abre high"),
], ids=["sem-os-dois", "sem-esforco", "sem-modelo", "esforco-diferente"])
def test_m_v4_2_sem_modelo_ou_esforco_e_recusado(prova, dados, frase):
    """M-v4-2 (caso A13): sem `model` ou sem `effort`, o agente abriria com os da conversa da gerente: recusado.
    Falhava antes (sem os dois, passava)."""
    caminho = prova.gravar("ORDEM-prova.md", BASES[CERTA])
    codigo, msg = ordem.gancho(_entrada("Agent", subagent_type="implementador", prompt=_pedido_com(caminho),
                                        description="x", **dados), RAIZ)
    assert codigo == 2 and frase in msg, msg


def test_m_v4_2_com_os_dois_iguais_abre(prova):
    """M-v4-2, o outro lado: com o modelo e o esforço da ordem, abre."""
    caminho = prova.gravar("ORDEM-prova.md", BASES[CERTA])
    codigo, msg = ordem.gancho(_entrada("Agent", subagent_type="implementador", prompt=_pedido_com(caminho),
                                        description="x", model="opus", effort="medium"), RAIZ)
    assert codigo == 0, msg


# ----------------------------------------------------------------------------------------------------------------------
# M-v4-3 e M-v4-4 — a Central: uma lista dos não lidos; o "nenhum: motivo" pela regra de vazio
# ----------------------------------------------------------------------------------------------------------------------

def _central(acao: str, **dados) -> str:
    entrada = {"action": acao, "url": URL, "collection": "conferencias", "doc_id": "c", **dados}
    return json.dumps({"tool_name": "ArtifactData", "tool_input": entrada})


def test_m_v4_3_aba_inteira_so_com_ressalvas_pede_o_relatorio():
    """M-v4-3 (caso A09): `set` só com o nome e as ressalvas (que o Samuel lê) passa pela conferência inteira: sem o
    relatório dito, recusa. Falhava antes (passava sem relatório)."""
    codigo, msg = ordem.gancho(_central("set", data={"nome": "x", "ressalvas": ["uma ressalva"]}), RAIZ)
    assert codigo == 2 and "diga qual relatório" in msg, msg


def test_m_v4_3_o_nome_e_lido():
    """M-v4-3: o `nome` é o título da aba que o Samuel lê; por pedaço, recusado. Falhava antes (estava na lista do
    permitido)."""
    assert "nome" not in ordem.NAO_LIDOS_PELO_SAMUEL
    assert ordem.gancho(_central("update", data={"nome": "outro"}), RAIZ)[0] == 2
    assert ordem.gancho(_central("str_replace", field="nome", old_str="a", new_str="b"), RAIZ)[0] == 2


def test_m_v4_3_uma_lista_so_para_pedaco_e_aba_inteira():
    """M-v4-3, §11.12: o pedaço e a aba inteira decidem pela mesma lista; o que só mexe em campo não lido passa nos
    dois."""
    for campo in ordem.NAO_LIDOS_PELO_SAMUEL:
        assert ordem.gancho(_central("update", data={campo: "x"}), RAIZ)[0] == 0, campo
        assert ordem.gancho(_central("set", data={campo: "x"}), RAIZ)[0] == 0, campo
    assert not hasattr(ordem, "PERMITIDOS_NA_GRAVACAO_PARCIAL") and not hasattr(ordem, "LIDO_PELO_SAMUEL")


@pytest.mark.parametrize("motivo", ["nenhum: ..........", "nenhum: ver acima.", "nenhum: a preencher depois",
                                    "nenhum:"])
def test_m_v4_4_nenhum_sem_motivo_de_verdade(motivo):
    """M-v4-4 (caso A09): o "nenhum: motivo" usa a regra de vazio única; sai a conta de 10 caracteres. Falhava antes
    (os três primeiros passavam)."""
    aba = _aba_certa()
    aba[ordem.CAMPO_DO_RELATORIO] = motivo
    codigo, msg = ordem.gancho(_central("set", data=aba), RAIZ)
    assert codigo == 2, msg


def test_m_v4_4_nenhum_com_motivo_passa():
    """M-v4-4, o outro lado: com motivo de verdade, passa (mesmo curto)."""
    aba = _aba_certa()
    aba[ordem.CAMPO_DO_RELATORIO] = "nenhum: pergunta solta"
    assert ordem.gancho(_central("set", data=aba), RAIZ)[0] == 0
    certa = _com_relatorio(_aba_certa())
    assert ordem.gancho(_central("set", data=certa), RAIZ)[0] == 0
    assert RELATORIO in certa.values()


# ----------------------------------------------------------------------------------------------------------------------
# P-v4-1 a P-v4-7 e as duas observações
# ----------------------------------------------------------------------------------------------------------------------

NOVE = ["´", "ˮ", "ʺ", "❝❞", "❛❜", "‴", "《》", "〃", "״"]


@pytest.mark.parametrize("aspa", NOVE)
def test_p_v4_1_as_nove_aspas_da_conferencia(prova, aspa):
    """P-v4-1 (caso A07): as nove que passavam são aspas (Unicode Pi/Pf, nome com QUOTATION, ou da lista a mais).
    Falhavam antes."""
    assert ordem.tem_aspas(f"o Samuel disse {aspa}pode{aspa}")
    texto = BASES[CERTA].replace("Nada muda no programa do Kaique.", f"O Samuel disse {aspa}pode apagar{aspa}.")
    r = ordem.conferir(prova.gravar("ORDEM-prova.md", texto))
    assert "\"O que o Samuel vê\" tem aspas" in _recusas(r), _recusas(r)


def test_p_v4_1_as_aspas_saem_do_unicode():
    """P-v4-1: as aspas não são lista escrita à mão: todo Pi/Pf e todo nome com QUOTATION estão; a crase não."""
    import unicodedata
    import sys
    for codigo in range(sys.maxunicode + 1):
        c = chr(codigo)
        if unicodedata.category(c) in ("Pi", "Pf") or "QUOTATION" in unicodedata.name(c, ""):
            assert c in ordem.ASPAS or c == "`", f"U+{codigo:04X}"
    assert "`" not in ordem.ASPAS and "'" in ordem.ASPAS


def test_p_v4_2_comentario_html_e_recusado_e_a_ordem_fecha(prova):
    """P-v4-2 (caso A05): a ordem que cita `<!--` é recusada pela trava (texto escondido); e o `fechar` não tem mais
    regra própria para isso (uma ordem assim, depois de juntada, fecha). Falhava antes (passava, e depois não fechava)."""
    texto = _outra("ramo-a", EXEMPLO).replace("Uma ordem que passa na trava", "Uma ordem que cita <!-- e passa")
    a = prova.gravar("ORDEM-a.md", texto)
    assert "comentário HTML" in _recusas(ordem.conferir(a))
    prova.juntar("ramo-a")                        # o ajudante fecha pelo `fechar` e confere que passou
    assert ordem.ler_ordem(a.read_text(encoding="utf-8")).fechada is not None


@pytest.mark.parametrize("de,para,campo", [
    ("Uma ordem que passa na trava, para as ordens erradas saírem dela.", "1", "A regra do programa / O objetivo"),
    ("Nada muda no programa do Kaique.", "0.", "O que o Samuel vê"),
    ("- **Resumo:** um exemplo para a prova da trava.", "- **Resumo:** 3", "Plano: Resumo"),
    ("Não se aplica: não é conserto de raiz.", "Não se aplica: 1234567890", "Todas as cópias conhecidas"),
], ids=["objetivo", "samuel-ve", "plano", "nao-se-aplica"])
def test_p_v4_3_texto_livre_so_com_numero(prova, de, para, campo):
    """P-v4-3 (caso A17): o texto livre da ordem precisa de uma palavra com letras (a forma do campo, D-923). Falhava
    antes (passava)."""
    r = ordem.conferir(prova.gravar("ORDEM-prova.md", BASES[CERTA].replace(de, para)))
    assert f"\"{campo}\" não tem nenhuma palavra com letras" in _recusas(r), _recusas(r)


def test_p_v4_3_a_regra_de_vazio_do_formulario_nao_muda():
    """P-v4-3: não é uma segunda regra de vazio; a do formulário da entrega continua aceitando "0." (D-605)."""
    assert not formulario.vazio("0.") and not formulario.vazio("46735946667")


def test_p_v4_4_linha_do_livro_sem_as_nove_colunas(prova):
    """P-v4-4 (caso A03): um " | " dentro das palavras corta a coluna; o `montar` recusa (não grava) e a trava também.
    Falhava antes (o montar escrevia só o pedaço e a trava aceitava)."""
    livro = prova.r.raiz / "docs/plano/DECISOES.md"
    linhas = livro.read_text(encoding="utf-8").split("\n")
    i = next(i for i, l in enumerate(linhas) if l.startswith("| D-793 |"))
    colunas = linhas[i].split(" | ")
    colunas[2] = colunas[2] + " | pode apagar"
    linhas[i] = " | ".join(colunas)
    livro.write_text("\n".join(linhas), encoding="utf-8", newline="\n")
    prova.guardar("uma linha do Livro com um | dentro")
    caminho = prova.gravar("ORDEM-prova.md", BASES[CERTA], montar=False)
    antes = caminho.read_text(encoding="utf-8")
    r = ordem.montar(caminho)
    assert "D-793 no Livro tem 10 colunas" in _recusas(r) and caminho.read_text(encoding="utf-8") == antes
    assert "D-793 no Livro tem 10 colunas" in _recusas(ordem.conferir(caminho))


def test_p_v4_5_numero_repetido_nas_decisoes(prova):
    """P-v4-5 (caso A02): o mesmo número duas vezes é recusado (no montar e na trava). Falhava antes."""
    caminho = prova.gravar("ORDEM-prova.md", BASES[CERTA].replace("- D-891\n- D-605\n", "- D-891\n- D-605\n- D-891\n", 1), montar=False)
    assert "D-891 está repetida" in _recusas(ordem.montar(caminho))
    assert "D-891 está repetida" in _recusas(ordem.conferir(caminho))


def test_p_v4_6_os_erros_leem_a_copia_de_trabalho(prova):
    """P-v4-6 (caso A11): `tests/test_ordem.py` só existe no ramo (com `subprocess` dentro: fala com o Windows); a
    lista dos erros lê o arquivo na cópia de trabalho do Cabeçalho e traz o E02. Falhava antes (lia na pasta principal
    e perdia o E02)."""
    copia = prova.copia("prova-2026-12-01")
    _commit_na_copia(copia, "tests/test_ordem.py", (RAIZ / "tests/test_ordem.py").read_text(encoding="utf-8"),
                     "o arquivo que só existe no ramo")
    assert not (prova.r.raiz / "tests/test_ordem.py").exists()
    texto = BASES[CERTA].replace("- `novo:regras_dos_agentes/exemplo.py`\n- `novo:tests/test_exemplo.py`\n"
                                 "- `novo:relatorios/construcao-2026-12-01/prova/`", "- `tests/test_ordem.py`")
    caminho = prova.gravar("ORDEM-prova.md", texto)
    assert "\n- E02: " in caminho.read_text(encoding="utf-8")
    assert ordem.conferir(caminho).passou, _recusas(ordem.conferir(caminho))


def test_observacao_texto_depois_da_fechada(prova):
    """Observação da conferência: texto depois da linha "Fechada" é recusado pela trava (a "Fechada" tem de ser a
    última linha), e o `fechar` recusa ordem que já tem linha "Fechada" (não escreve uma segunda)."""
    a = prova.gravar("ORDEM-a.md", _outra("ramo-a", EXEMPLO))
    prova.juntar("ramo-a")
    texto = a.read_text(encoding="utf-8").rstrip("\n") + "\n\nUma linha a mais.\n"
    a.write_text(texto, encoding="utf-8", newline="\n")
    assert "fora do fim ou fora do formato" in _recusas(ordem.conferir(a))
    juncao = git.commit_completo(prova.r.raiz, "HEAD")
    r = ordem.fechar(a, juncao)
    assert "já tem uma linha \"Fechada\"" in _recusas(r) and a.read_text(encoding="utf-8") == texto


def test_a_entrega_do_modelo_ainda_passa(prova):
    """O que já passava (E16): a entrega certa da ordem certa continua passando com a regra nova."""
    caminho = prova.gravar("ORDEM-prova.md", BASES[CERTA])
    copia = prova.copia("prova-2026-12-01")
    _commit_na_copia(copia, "regras_dos_agentes/exemplo.py", "X = 1\n", "dentro do Dentro")
    _commit_na_copia(copia, f"{PASTA}/prova/ONDE-PAREI.md", "ok\n", "o relatório")
    assert ordem.conferir_entrega(caminho).passou, _recusas(ordem.conferir_entrega(caminho))
