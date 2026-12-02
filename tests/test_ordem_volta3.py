"""As provas da volta 3 da trava da ordem de serviço (passo 2 da construção; conferência da volta 2, `fe601e18`).

A conferência da volta 2 (`relatorios/construcao-2026-12-01/passo2/conferencia-volta2.md`) deu "NÃO ESTÁ PRONTO" com 4
médios (N1 a N4) e 5 pequenos (N5 a N9). Cada teste cita o achado e a escolha da gerente
(`relatorios/construcao-2026-12-01/ORDEM-passo2-volta3.md`). Rodados contra o código de `fe601e18` (cópia tirada com
`git archive`, fora do repositório, com os testes novos por cima): os que dizem "falhava antes" falharam lá; o resultado
está no ONDE-PAREI do passo 2, seção "# Volta 3", "Entrega".

O repositório de prova é o de `tests/test_ordem.py` (`Prova`: git de verdade, cópias de verdade, o Livro e os papéis do
projeto).

Volta 4 (D-923, campos de forma fixa): os testes daqui que liam texto livre (as aspas das Decisões, a linha "Fechada"
solta, as leituras internas que saíram) mudaram porque o formato mudou, não para a trava passar; cada um diz "MUDOU NA
VOLTA 4" e o porquê; a lista está no ONDE-PAREI do passo 2, "# Volta 4", "Os testes que mudam".
"""

from __future__ import annotations

import inspect
import json

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes import formulario, ordem
from regras_dos_agentes.livro import VERSAO_DE_TESTE
from tests.test_ordem import BASES, CERTA, PASTA, RAIZ, Prova, _entrada, _outra, _pedido_com, _recusas
from tests.test_ordem_resumo import URL, _aba_certa, _com_relatorio

EXEMPLO = "- `novo:regras_dos_agentes/exemplo.py`"


@pytest.fixture
def prova(tmp_path):
    return Prova(tmp_path, list(BASES.values()))


# ----------------------------------------------------------------------------------------------------------------------
# N1 — o caminho do Dentro limpo num lugar só (`..`, `./`, `//`, barra invertida, maiúscula)
# ----------------------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("dentro", ["- `novo:core/../regras_dos_agentes/exemplo.py`",
                                    "- `novo:regras_dos_agentes/./exemplo.py`",
                                    "- `novo:Regras_dos_agentes//exemplo.py`"],
                         ids=["ponto-ponto", "ponto-barra", "barra-dupla-e-maiuscula"])
def test_n1_o_mesmo_arquivo_escrito_de_outro_jeito_e_em_comum(prova, dentro):
    """N1 (médio): o mesmo arquivo escrito com `..`, `./` ou `//` no meio passava como outro. Falhava antes. (A barra
    invertida já era tratada; o ajudante `_outra` não aceita a barra invertida no texto, por isso a prova dela fica em
    `test_n1_a_limpeza_mora_num_lugar_so`.)"""
    prova.gravar("ORDEM-a.md", _outra("ramo-a", EXEMPLO))
    r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", dentro)))
    assert "arquivo em comum" in _recusas(r), _recusas(r)


@pytest.mark.parametrize("caminho", ["../fora.py", "regras_dos_agentes/../../fora.py"])
def test_n1_caminho_que_sai_da_pasta_do_projeto_e_recusado(prova, caminho):
    """N1: caminho que sai da raiz do repositório é recusado ao ler o Dentro. Falhava antes (passava, como "novo")."""
    r = ordem.conferir(prova.gravar("ORDEM-prova.md", BASES[CERTA].replace(EXEMPLO, f"- `novo:{caminho}`")))
    assert "sai da pasta do projeto" in _recusas(r), _recusas(r)


def test_n1_a_limpeza_mora_num_lugar_so():
    """N1: o "em comum" e a entrega comparam pelo mesmo caminho limpo. MUDOU NA VOLTA 4: a limpeza vale para todas as
    listas da ordem (escolha 2), e a função que `_forma` usa passou a se chamar `caminho_da_lista`."""
    assert "caminho_da_lista(" in inspect.getsource(ordem._forma)
    assert ordem.em_comum("core/../regras_dos_agentes/x.py", "REGRAS_DOS_AGENTES/x.py")
    assert ordem.em_comum(".\\regras_dos_agentes\\x.py", "regras_dos_agentes//x.py")
    assert ordem.coberto("regras_dos_agentes/./sub//x.py", ["Regras_dos_agentes"])


# ----------------------------------------------------------------------------------------------------------------------
# N2 — ordem só em relatorios/ da pasta principal; o Livro sempre da pasta principal
# ----------------------------------------------------------------------------------------------------------------------

def test_n2_ordem_fora_de_relatorios_e_recusada(prova):
    """N2 (médio): uma ordem em `docs/ordens/` passava e ficava invisível para as outras. Falhava antes."""
    r = ordem.conferir(prova.gravar("ORDEM-prova.md", BASES[CERTA], pasta="docs/ordens"))
    assert "tem de estar em relatorios/ da pasta principal" in _recusas(r), _recusas(r)


def test_n2_ordem_dentro_da_copia_de_trabalho_e_recusada_tambem_pelo_gancho(prova):
    """N2: a ordem guardada dentro da cópia de trabalho (com o Livro da cópia, que o agente pode mudar) é recusada, na
    conferência e no gancho. Falhava antes (passava, e o gancho saía 0)."""
    certa = prova.gravar("ORDEM-prova.md", BASES[CERTA])
    copia = prova.copia("prova-2026-12-01")
    dentro_da_copia = copia / PASTA / "ORDEM-na-copia.md"
    dentro_da_copia.parent.mkdir(parents=True, exist_ok=True)
    dentro_da_copia.write_text(certa.read_text(encoding="utf-8"), encoding="utf-8")
    r = ordem.conferir(dentro_da_copia)
    assert "tem de estar em relatorios/ da pasta principal" in _recusas(r), _recusas(r)
    codigo, msg = ordem.gancho(_entrada("Agent", subagent_type="implementador", prompt=_pedido_com(dentro_da_copia),
                                        description="x"), RAIZ)
    assert codigo == 2 and "relatorios/ da pasta principal" in msg, msg


def test_n2_a_pasta_principal_de_uma_copia_e_a_do_repositorio(prova):
    """N2: a pasta principal é a mesma vista da cópia de trabalho e da pasta principal (o git a diz)."""
    copia = prova.copia("prova-2026-12-01")
    assert ordem.pasta_principal(copia).resolve() == prova.r.raiz.resolve()
    assert ordem.pasta_principal(prova.r.raiz).resolve() == prova.r.raiz.resolve()


# ----------------------------------------------------------------------------------------------------------------------
# N3 — as palavras do Samuel só valem na própria linha do Livro
# ----------------------------------------------------------------------------------------------------------------------

def test_n3_frase_do_claude_md_nao_vale_mesmo_quando_o_livro_cita_o_claude_md(prova):
    """N3 (médio): a D-605 cita o CLAUDE.md; a frase dele passava como palavra do Samuel. MUDOU NA VOLTA 4 (D-923): ao
    lado do número só valem as palavras da linha do Livro (o `montar` as escreve); a frase do CLAUDE.md é recusada ali,
    e no texto livre as aspas são recusadas."""
    linha = ordem.Livro.do_repositorio(prova.r.raiz).linhas["D-605"]
    assert "CLAUDE.md" in linha, "a prova precisa de uma decisão cuja linha cita o CLAUDE.md"
    frase = "Uma lista (campos do filtro, etapas, opções) é escrita uma vez e importada"
    assert frase in (RAIZ / "CLAUDE.md").read_text(encoding="utf-8")
    caminho = prova.gravar("ORDEM-prova.md", BASES[CERTA])
    prova.trocar(caminho, "- D-605: ", f"- D-605: {frase}. ")
    assert "as palavras ao lado de D-605 não são as da linha do Livro" in _recusas(ordem.conferir(caminho))
    texto = BASES[CERTA].replace("Nada muda no programa do Kaique.", f"D-605; CLAUDE.md (\"{frase}\").")
    r = ordem.conferir(prova.gravar("ORDEM-texto.md", texto))
    assert "tem aspas" in _recusas(r), _recusas(r)


def test_n3_nenhum_arquivo_citado_vale_como_fonte():
    """N3: sai a "fonte" (e o remendo pelo nome ORDEM*): as palavras vêm só da linha do Livro. MUDOU NA VOLTA 4: a
    função é `palavras_do_livro` (o montar escreve, a trava compara), no lugar de `_palavras_no_livro`."""
    fonte = inspect.getsource(ordem.palavras_do_livro)
    assert "read_text" not in fonte and "ORDEM" not in fonte
    assert not hasattr(ordem, "_palavras_na_fonte") and not hasattr(ordem, "_palavras_no_livro")


# ----------------------------------------------------------------------------------------------------------------------
# N4 — vazio pelo conteúdo, não por lista
# ----------------------------------------------------------------------------------------------------------------------

VAZIOS = ["Vide acima.", "Conforme acima.", "Em aberto.", "(em aberto)", "N.A.", "xxx", "<preencher>", "ver acima…",
          "Não se aplica: ver acima.", "Não se aplica: a preencher", "Não se aplica: ..........", "conforme abaixo",
          "N/A", "(a preencher; obrigatório antes de ir ao agente que tenta quebrar)", "- ...\n- idem",
          "- 1. ver acima\n- 2. idem"]


@pytest.mark.parametrize("texto", VAZIOS)
def test_n4_sem_palavra_propria_e_vazio(texto):
    """N4 (médio): os disfarces da conferência e vizinhos. Falhavam antes (menos os que a lista pegava). O número que só
    marca item de lista não conta como palavra ("- 1. ver acima")."""
    assert formulario.vazio(texto), texto


@pytest.mark.parametrize("texto", ["Nenhuma.", "(nenhuma)", "(ver `git log 27b4c52..`)", "Ver acima a lista do passo 1.",
                                   "Não se aplica: é conferência, não conserto.", "Pendente de resposta do Samuel.",
                                   "0.", "46735946667"])
def test_n4_com_palavra_propria_continua_preenchido(texto):
    """N4: o outro lado (E16): respostas certas de hoje (tiradas das entregas guardadas) continuam preenchidas. O
    número é resposta ("0." perguntas do Windows: o teste antigo `test_conferencias_formulario.py::test_trabalho_do_
    windows_...` pegou isso na volta 3, antes da entrega)."""
    assert not formulario.vazio(texto), texto


def test_n4_a_regra_e_pelo_conteudo_e_uma_so(prova):
    """N4: a ordem usa a mesma regra; "Vide acima." no Fora é vazio. Falhava antes."""
    texto = BASES[CERTA].replace("- `core/`\n- `ui/`\n- D-605", "Vide acima.")    # volta 4: o Fora é uma lista
    r = ordem.conferir(prova.gravar("ORDEM-prova.md", texto))
    assert "o campo \"Fora\" está vazio" in _recusas(r), _recusas(r)
    assert formulario.PALAVRAS_PROPRIAS_NO_MINIMO == 1


# ----------------------------------------------------------------------------------------------------------------------
# N5 e N6 — a linha "Fechada"
# ----------------------------------------------------------------------------------------------------------------------

def test_n5_fechada_em_bloco_de_codigo_nao_fecha(prova):
    """N5: uma linha "Fechada" de exemplo, dentro de um bloco de código, não fecha a ordem. MUDOU NA VOLTA 4 (escolha
    6): só a última linha do arquivo conta; o bloco de código que a cerca a tira do fim."""
    a = prova.gravar("ORDEM-a.md", _outra("ramo-a", EXEMPLO))
    prova.juntar("ramo-a")
    texto = a.read_text(encoding="utf-8")
    linha = texto.rstrip().splitlines()[-1]
    assert linha.startswith("**Fechada:**")
    a.write_text(texto.replace(linha, f"```\n{linha}\n```"), encoding="utf-8")
    r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", EXEMPLO)))
    assert "arquivo em comum" in _recusas(r), _recusas(r)


def test_n5_duas_linhas_fechada_sao_recusadas(prova):
    """N5: um exemplo "**Fechada:** <data> — commit <número>" antes da linha verdadeira deixava a ordem aberta para
    sempre. MUDOU NA VOLTA 4 (escolha 6): só a última linha conta, então o exemplo no meio não atrapalha a de verdade (a
    ordem fecha); e a própria ordem com a linha fora do fim é recusada ao abrir agente."""
    a = prova.gravar("ORDEM-a.md", _outra("ramo-a", EXEMPLO))
    prova.juntar("ramo-a")
    texto = a.read_text(encoding="utf-8")
    a.write_text(texto.replace("## Fora", "**Fechada:** <data> — commit <número>\n\n## Fora"), encoding="utf-8")
    assert ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", EXEMPLO))).passou
    c = prova.gravar("ORDEM-c.md", _outra("ramo-c", "- `novo:tests/test_outro.py`").replace(
        "## Fora", "**Fechada:** <data> — commit <número>\n\n## Fora"))
    assert "fora do fim ou fora do formato" in _recusas(ordem.conferir(c))


def test_n6_fechada_com_commit_anterior_a_partida_nao_fecha(prova):
    """N6: ordem feita no próprio ramo único, fechada com um commit de antes da partida (o primeiro do repositório):
    continua aberta. Volta 4: a linha é escrita à mão (o `fechar` recusa esse commit)."""
    a = prova.gravar("ORDEM-a.md", _outra(VERSAO_DE_TESTE, EXEMPLO), ramo_da_copia="copia-da-a")
    primeiro = git._rodar(prova.r.raiz, "rev-list", "--max-parents=0", "HEAD").stdout.split()[0]
    assert not ordem.fechar(a, primeiro).passou
    prova.escrever_fechada(a, primeiro)
    r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", EXEMPLO)))
    assert "arquivo em comum" in _recusas(r) and "não vem depois da partida" in _recusas(r), _recusas(r)


def test_n6_fechada_com_a_propria_partida_nao_fecha(prova):
    """N6: o commit da linha "Fechada" não pode ser a própria partida. MUDOU NA VOLTA 4: a partida é sempre o número do
    Cabeçalho (escolha 5); a linha é escrita à mão (o `fechar` recusa)."""
    a = prova.gravar("ORDEM-a.md", _outra(VERSAO_DE_TESTE, EXEMPLO), ramo_da_copia="copia-da-a")
    cab = ordem.ler_cabecalho(ordem.ler_ordem(a.read_text(encoding="utf-8")).campos["Cabeçalho"])
    partida = git.commit_completo(prova.r.raiz, cab.partida)
    assert not ordem.fechar(a, partida).passou
    prova.escrever_fechada(a, partida)
    r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", EXEMPLO)))
    assert "não vem depois da partida" in _recusas(r), _recusas(r)


# ----------------------------------------------------------------------------------------------------------------------
# N8 — cada leitura num lugar só
# ----------------------------------------------------------------------------------------------------------------------

def test_n8_itens_e_pedacos_saem_da_mesma_leitura():
    """N8: uma leitura só para as listas. MUDOU NA VOLTA 4: `_itens`, `_pedacos` e `_blocos` saíram (não há mais
    texto livre a quebrar em pedaços); todas as listas de caminhos passam por `ler_lista`, e o mesmo texto dá o mesmo
    resultado no Dentro, no Fora e no Guia."""
    for nome in ("_itens", "_pedacos", "_blocos"):
        assert not hasattr(ordem, nome), nome
    assert "ler_lista(" in inspect.getsource(ordem.ler_dentro)
    corpo = "- `regras_dos_agentes/x.py`\n- `novo:tests/test_x.py`"
    for nome in ("Dentro", "Fora", "Guia de leitura"):
        assert ordem.ler_lista(nome, corpo).caminhos == ["regras_dos_agentes/x.py", "novo:tests/test_x.py"]


def test_n8_a_partida_e_lida_num_lugar_so():
    """N8: a partida é lida num lugar só. MUDOU NA VOLTA 4: é a linha "Commit de partida" do Cabeçalho, lida por
    `ler_cabecalho` (a única leitura do Cabeçalho), que o fechamento, a entrega e a conferência usam; `ler_partida`
    saiu (não há mais "a ponta do <ramo>": a partida é sempre um número, escolha 5)."""
    assert not hasattr(ordem, "ler_partida")
    for funcao in (ordem.fechamento, ordem.conferir_entrega, ordem.conferir):
        assert "ler_cabecalho(" in inspect.getsource(funcao), funcao.__name__
    corpo = ("- **Papel do agente:** implementador\n- **Tipo de serviço:** documentos\n- **Cópia de trabalho:** `D:\\x`\n"
             "- **Ramo:** `r`\n- **Commit de partida:** `fe601e18`\n- **Modelo:** opus\n- **Esforço:** alto")
    assert ordem.ler_cabecalho(corpo).partida == "fe601e18"


def test_n8_o_que_o_samuel_le_numa_lista_so():
    """N8: os campos da aba que o Samuel lê estão numa lista só; uma aba gravada inteira só com a `pergunta` (singular)
    também é conferida. Falhava antes (as duas listas divergiam e ela passava)."""
    assert not hasattr(ordem, "CAMPOS_DO_TEXTO_DA_ABA")
    aba = {"nome": "x", "pergunta": {"titulo": "y", "explicacao": ["um texto"]}}
    entrada = json.dumps({"tool_name": "ArtifactData", "tool_input": {"action": "set", "url": URL,
                          "collection": "conferencias", "doc_id": "x", "data": aba}})
    codigo, msg = ordem.gancho(entrada, RAIZ)
    assert codigo == 2 and "diga qual relatório" in msg, msg


# ----------------------------------------------------------------------------------------------------------------------
# N9 — gravação de um pedaço que mexe no resumo ou numa explicação
# ----------------------------------------------------------------------------------------------------------------------

def _parcial(acao: str, **dados) -> str:
    entrada = {"action": acao, "url": URL, "collection": "conferencias", "doc_id": "juncao-inventario", **dados}
    return json.dumps({"tool_name": "ArtifactData", "tool_input": entrada})


def test_n9_pedaco_que_mexe_numa_explicacao_e_recusado():
    """N9 (escolha da gerente): o `update` das perguntas com explicação e o `str_replace` de uma explicação são
    recusados ("grave a aba inteira"). Falhavam antes (a volta 2 deixava passar)."""
    perguntas = _com_relatorio(_aba_certa())["perguntas"]
    codigo, msg = ordem.gancho(_parcial("update", data={"perguntas": perguntas}), RAIZ)
    assert codigo == 2 and "grave a aba inteira" in msg, msg
    codigo, msg = ordem.gancho(_parcial("str_replace", field="perguntas.0.explicacao", old_str="a", new_str="b"), RAIZ)
    assert codigo == 2 and "grave a aba inteira" in msg, msg
    codigo, msg = ordem.gancho(_parcial("update", data={"quadros": [{"id": "q", "explicacao": ["x"]}]}), RAIZ)
    assert codigo == 2, msg
    # Trocar a lista inteira das perguntas, mesmo sem explicação nelas, apaga as explicações que o Samuel lia.
    assert ordem.gancho(_parcial("update", data={"perguntas": [{"id": "p", "opcoes": []}]}), RAIZ)[0] == 2


def test_n9_pedaco_que_nao_mexe_no_que_o_samuel_le_passa():
    """N9: o que não mexe em texto que o Samuel lê continua passando. MUDOU NA VOLTA 4 (escolha 8, M2 da volta 3): o
    pedaço só passa nos campos da lista do que é permitido (`PERMITIDOS_NA_GRAVACAO_PARCIAL`); o título e as opções de
    uma pergunta ficaram fora dela (são do que o Samuel lê na aba) e pedem a aba inteira."""
    assert ordem.gancho(_parcial("update", data={"ordem": 3}), RAIZ)[0] == 0
    assert ordem.gancho(_parcial("str_replace", field="origem", old_str="a", new_str="b"), RAIZ)[0] == 0
    assert ordem.gancho(_parcial("str_replace", field="perguntas.0.titulo", old_str="a", new_str="b"), RAIZ)[0] == 2
    assert ordem.gancho(_parcial("update", data={"perguntas.0.opcoes": []}), RAIZ)[0] == 2
