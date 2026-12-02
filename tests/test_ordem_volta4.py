"""As provas da volta 4 da trava da ordem de serviço: a ordem com campos de forma fixa (passo 2 da construção; D-923).

Palavras do Samuel (D-923, 01/12): "já não era para ser assim, com campos fixos?" · "ok" (à resposta: "Antes de o
agente abrir a ordem, o programa já escreveu as suas palavras dentro dela, ao lado do número."). As escolhas da gerente
(a forma de cada campo) estão em `relatorios/construcao-2026-12-01/ORDEM-passo2-volta4.md`, "Prova que falha antes e
passa depois", itens 1 a 10.

Dois grupos:
  1. A forma de cada campo, o `montar` e o `fechar` (as peças novas).
  2. Cada furo das três conferências do passo 2 (G1, G2 da primeira; N1 a N9 da segunda; M1 a M4 e P1 a P5 da
     terceira), refeito no formato novo. Rodados contra o código de `7a6d5149` (cópia tirada com `git archive`, fora do
     repositório, com os testes de agora por cima): o resultado está no ONDE-PAREI do passo 2, "# Volta 4", "Entrega".

Tudo roda no repositório de prova DE VERDADE de `tests/test_ordem.py` (`Prova`: git de verdade, cópias de verdade, o
Livro, o plano, os papéis e a tabela de erros do projeto). Nada toca o repositório do projeto.
"""

from __future__ import annotations

import inspect
import json
import re
import unicodedata

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes import erros, formulario, ordem
from regras_dos_agentes.livro import Livro, VERSAO_DE_TESTE
from tests.test_ordem import BASES, CERTA, PASTA, PROVAS, RAIZ, Prova, _entrada, _outra, _pedido_com, _recusas
from tests.test_ordem_resumo import URL, _aba_certa

EXEMPLO = "- `novo:regras_dos_agentes/exemplo.py`"
COMPLETA = (PROVAS / "ordem-certa-completa.md").read_text(encoding="utf-8")


@pytest.fixture
def prova(tmp_path):
    return Prova(tmp_path, list(BASES.values()) + [COMPLETA])


def _montada(prova: Prova, nome: str = "ORDEM-prova.md", texto: str | None = None):
    caminho = prova.gravar(nome, texto or BASES[CERTA])
    r = ordem.conferir(caminho)
    assert r.passou, _recusas(r)
    return caminho


# ======================================================================================================================
# 1. A forma de cada campo, o montar e o fechar
# ======================================================================================================================

def test_a_ordem_certa_completa_montada_pelo_montar_passa(prova):
    """A ordem certa completa (todas as listas com mais de um item, pasta e padrão no Dentro, decisões no Fora, texto
    livre em mais de uma linha), escrita só com os números e montada pelo `montar`, passa sem nenhuma recusa."""
    caminho = _montada(prova, texto=COMPLETA)
    texto = caminho.read_text(encoding="utf-8")
    livro = Livro.do_repositorio(prova.r.raiz)
    for n in ("D-923", "D-917", "D-918", "D-891", "D-605"):
        assert f"- {n}: {ordem.palavras_do_livro(livro, n)}" in texto, n
    assert "- **Sim do Samuel:** D-917: " in texto


def test_o_montar_copia_as_palavras_da_linha_do_livro_letra_por_letra(prova):
    """Escolha 3: ao lado de cada número, a coluna das palavras da linha do Livro, sem mudar nada."""
    caminho = _montada(prova)
    livro = Livro.do_repositorio(prova.r.raiz)
    linhas = caminho.read_text(encoding="utf-8").splitlines()
    for n in ("D-891", "D-605", "D-793"):
        escrita = next(l for l in linhas if l.startswith(f"- {n}: "))
        assert escrita == f"- {n}: {livro.colunas(n)[2]}"


def test_o_montar_escreve_os_erros_de_erros_possiveis(prova):
    """Escolha 4: a lista é a de `erros.erros_possiveis(Dentro, tipo)`, na mesma ordem, uma linha por erro."""
    caminho = _montada(prova)
    lida = ordem.ler_ordem(caminho.read_text(encoding="utf-8"))
    dentro = ordem.ler_dentro(lida.campos["Dentro"]).caminhos
    lista, _ = erros.erros_possiveis(dentro, "regras dos agentes", prova.r.raiz)
    assert lista, "a prova precisa de pelo menos um erro possível"
    assert lida.campos["Erros possíveis deste serviço"].splitlines() == [f"- {e['codigo']}: {e['nome']}" for e in lista]


def test_o_montar_de_novo_nao_muda_nada_e_recusa_sem_gravar(prova):
    """O `montar` numa ordem já montada não muda nada; com um número que não está no Livro, recusa e não grava nada
    (nunca pela metade)."""
    caminho = _montada(prova)
    antes = caminho.read_bytes()
    assert ordem.montar(caminho).passou and caminho.read_bytes() == antes
    texto = caminho.read_text(encoding="utf-8").replace("- D-793: ", "- D-9999\n- D-793: ", 1)
    caminho.write_text(texto, encoding="utf-8", newline="\n")
    r = ordem.montar(caminho)
    assert "D-9999 não existe no Livro" in _recusas(r)
    assert caminho.read_text(encoding="utf-8") == texto


def test_sem_montar_a_trava_pede_o_montar(prova):
    """A ordem que a gerente escreveu (só os números) não passa antes do `montar`: as palavras e os erros faltam."""
    r = ordem.conferir(prova.gravar("ORDEM-prova.md", BASES[CERTA], montar=False))
    recusas = _recusas(r)
    assert "D-891 sem as palavras do Samuel (rode o montar)" in recusas
    assert "o \"sim\" D-917 sem as palavras do Samuel (rode o montar)" in recusas
    assert "o campo \"Erros possíveis deste serviço\" está vazio (o montar escreve a lista)" in recusas


def test_o_montar_respeita_a_quebra_de_linha_do_windows(prova):
    """Ordem gravada com a quebra de linha do Windows: o `montar` mantém a quebra e a ordem passa."""
    caminho = prova.gravar("ORDEM-prova.md", BASES[CERTA], montar=False)
    caminho.write_bytes(caminho.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
    assert ordem.montar(caminho).passou
    assert b"\r\n" in caminho.read_bytes() and b"\r\r" not in caminho.read_bytes()
    prova.guardar("montada")
    assert ordem.conferir(caminho).passou


@pytest.mark.parametrize("campo,de,para", [
    ("Passo do plano", "Passo 2 — A ordem de serviço + a trava", "passo 2 — a ordem de servico + a trava"),
    ("Tamanho da conferência", "## Tamanho da conferência\ncurta", "## Tamanho da conferência\nCURTA"),
    ("Esforço", "- **Esforço:** médio", "- **Esforço:** medio"),
    ("Tipo de serviço", "- **Tipo de serviço:** regras dos agentes", "- **Tipo de serviço:** Regras dos Agentes"),
], ids=["passo", "tamanho", "esforco", "tipo"])
def test_escolha_sem_diferenca_de_acento_e_maiuscula(prova, campo, de, para):
    """Escolha 1, E15: a escolha da lista fechada é comparada de um jeito só (sem acento, sem maiúscula)."""
    assert de in BASES[CERTA]
    assert ordem.conferir(prova.gravar("ORDEM-prova.md", BASES[CERTA].replace(de, para))).passou


def test_a_lista_dos_passos_e_lida_do_arquivo_do_plano(prova):
    """Escolha 1: os passos vêm dos títulos do plano (não escritos à mão). Um passo novo no plano entra na lista; um
    passo que não está no plano é recusado."""
    plano = prova.r.raiz / ordem.ARQUIVOS_DO_PLANO[0]
    assert "Passo 2 — A ordem de serviço + a trava" in ordem.passos_do_plano(prova.r.raiz)
    assert "Passo 8 — Um passo novo" not in ordem.passos_do_plano(prova.r.raiz)
    plano.write_text(plano.read_text(encoding="utf-8") + "\n### Passo 8 — Um passo novo (exemplo)\n", encoding="utf-8")
    prova.guardar("um passo novo no plano")
    assert "Passo 8 — Um passo novo" in ordem.passos_do_plano(prova.r.raiz)
    texto = BASES[CERTA].replace("Passo 2 — A ordem de serviço + a trava\n", "Passo 8 — Um passo novo\n")
    assert ordem.conferir(prova.gravar("ORDEM-prova.md", texto)).passou


def test_os_tipos_de_servico_sao_os_do_passo_3_sem_copia():
    """Escolha 1: o Tipo de serviço é conferido por `erros.normalizar_tipo` (a lista do passo 3); a trava não tem a
    sua cópia da lista (E05)."""
    fonte = inspect.getsource(ordem)
    assert "erros.normalizar_tipo(" in fonte and "erros.TIPOS_DE_SERVICO" in fonte
    assert not any(t in fonte for t in ('"conserto de ferramenta"', '"funcao nova"', '"juntar ramos"'))


def test_as_aspas_sao_uma_lista_fechada_num_lugar_so():
    """Escolha 3: "nenhuma aspa de nenhum tipo". Todas as aspas de abrir e de fechar do Unicode (Pi e Pf) estão na
    lista, mais as retas, e a crase (que marca caminho) não está."""
    for codigo in range(0x110000):
        c = chr(codigo)
        if unicodedata.category(c) in ("Pi", "Pf"):
            assert c in ordem.ASPAS, f"U+{codigo:04X} {c}"
    assert {'"', "'", "＂", "＇", "„", "‚", "«", "»"} <= ordem.ASPAS and "`" not in ordem.ASPAS
    # MUDOU NA VOLTA 5 (P-v4-1, escolha da gerente): as aspas deixaram de ser uma lista escrita à mão (`frozenset("...")`)
    # e são montadas do Unicode, uma vez, num lugar só (`ASPAS = _todas_as_aspas()`).
    assert inspect.getsource(ordem).count("\nASPAS = ") == 1 and "_todas_as_aspas()" in inspect.getsource(ordem)


@pytest.mark.parametrize("campo,de", [
    ("A regra do programa / O objetivo", "Uma ordem que passa na trava, para as ordens erradas saírem dela."),
    ("Onde mora", "Módulo novo `regras_dos_agentes/exemplo.py`."),
    ("Prova que falha antes e passa depois", "`tests/test_exemplo.py`, commit de partida no Cabeçalho."),
    ("O que o Samuel vê", "Nada muda no programa do Kaique."),
    ("Entrega", "No fim de `relatorios/construcao-2026-12-01/prova/ONDE-PAREI.md`."),
    ("Plano: Resumo", "um exemplo para a prova da trava."),
    ("Todas as cópias conhecidas", "não é conserto de raiz."),
], ids=["objetivo", "onde-mora", "prova", "samuel-ve", "entrega", "plano", "nao-se-aplica"])
def test_aspas_em_todo_texto_livre_sao_recusadas(prova, campo, de):
    """Escolha 3: em todo campo de texto livre (e no motivo do "Não se aplica"), qualquer aspa é recusada."""
    assert de in BASES[CERTA]
    texto = BASES[CERTA].replace(de, de[:-1] + " e o Samuel disse “pode”" + de[-1])
    r = ordem.conferir(prova.gravar("ORDEM-prova.md", texto))
    assert f"\"{campo}\" tem aspas" in _recusas(r), _recusas(r)


def test_fechar_escreve_a_ultima_linha_so_quando_o_git_confirma(prova):
    """Escolha 6: o `fechar` escreve a linha "Fechada" (formato único, commit inteiro) como última linha, só se o git
    confirma; de novo, recusa; e a ordem fechada não abre agente."""
    a = prova.gravar("ORDEM-a.md", _outra("ramo-a", EXEMPLO))
    copia = prova.copia("ramo-a")
    (copia / "trabalho.txt").write_text("feito\n", encoding="utf-8")
    git.commit_de_tudo(copia, "trabalho")
    r = ordem.fechar(a, git.commit_completo(copia, "HEAD"))          # o commit do ramo, que não está no ramo único
    assert "não está no ramo único" in _recusas(r) and "Fechada" not in a.read_text(encoding="utf-8")
    git._rodar_para_escrever(prova.r.raiz, "merge", "-q", "--no-ff", "-m", "junta", "ramo-a")
    juncao = git.commit_completo(prova.r.raiz, "HEAD")
    assert ordem.fechar(a, juncao[:10]).passou
    ultima = a.read_text(encoding="utf-8").rstrip().splitlines()[-1]
    assert re.fullmatch(rf"\*\*Fechada:\*\* \d\d/\d\d/\d{{4}} — commit {juncao}", ultima)
    assert "já está fechada" in _recusas(ordem.fechar(a, juncao))
    assert "a ordem já está fechada" in _recusas(ordem.conferir(a))


def test_a_regra_do_git_do_fechamento_e_uma_so():
    """Escolha 6, §11.12: o `fechar` (ao escrever) e a trava (ao ler) usam a mesma regra do git."""
    assert "_conferir_o_fechamento(" in inspect.getsource(ordem.fechar)
    assert "_conferir_o_fechamento(" in inspect.getsource(ordem.fechamento)


def test_partida_fora_da_historia_do_ramo_e_recusada(prova):
    """Escolha 5: o commit de partida existe e está na história do ramo."""
    copia = prova.copia("prova-2026-12-01")
    prova.r.escrever("depois.txt", "o ramo único andou depois do ramo sair\n")
    depois = prova.r.commit("o ramo único andou")
    assert git.existe_commit(copia, depois)
    texto = BASES[CERTA].replace("`{PARTIDA}`", f"`{depois}`")
    r = ordem.conferir(prova.gravar("ORDEM-prova.md", texto))
    assert "não está na história do ramo prova-2026-12-01" in _recusas(r), _recusas(r)


def test_o_que_ja_esta_escolhido_aceita_caminho_que_existe_e_decisao(prova):
    """O campo "O que já está escolhido e testado" (forma escolhida nesta volta; pergunta à gerente no ONDE-PAREI): um
    item por linha, caminho que existe ou número do Livro; número que não existe é recusado."""
    texto = BASES[CERTA].replace("- `tests/test_conferencias_pacote.py`\n- D-605", "- `tests/test_conferencias_pacote.py`"
                                 "\n- D-605\n- D-9997")
    r = ordem.conferir(prova.gravar("ORDEM-prova.md", texto))
    assert "O que já está escolhido e testado: D-9997 não existe no Livro" in _recusas(r), _recusas(r)


# ======================================================================================================================
# 2. Os furos das três conferências, no formato novo
# ======================================================================================================================

# --- G1 e G2 (primeira conferência) -----------------------------------------------------------------------------------

def test_g1_ramo_sem_commit_e_o_ramo_unico_anda(prova):
    """G1: a ordem A abriu (ramo criado, sem commit); a gerente grava no ramo único; a B com o mesmo arquivo é recusada.
    Controle: A sozinha passa."""
    a = prova.gravar("ORDEM-a.md", _outra("ramo-a", EXEMPLO))
    assert ordem.conferir(a).passou, _recusas(ordem.conferir(a))
    prova.r.escrever("anotacao.txt", "a gerente grava no ramo único\n")
    prova.r.commit("a gerente grava")
    r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", EXEMPLO)))
    assert "arquivo em comum com a ordem aberta relatorios/construcao-2026-12-01/ORDEM-a.md" in _recusas(r)


def test_g2_arquivo_so_no_ramo_conta_e_o_que_nao_existe_em_lugar_nenhum_nao(prova):
    """G2: o arquivo citado que só existe no ramo da ordem conta; o que não existe em lugar nenhum é recusado."""
    copia = prova.copia("prova-2026-12-01")
    (copia / "regras_dos_agentes").mkdir(exist_ok=True)
    (copia / "regras_dos_agentes" / "so_no_ramo.py").write_text("X = 1\n", encoding="utf-8")
    git.commit_de_tudo(copia, "um arquivo que só existe no ramo")
    texto = BASES[CERTA].replace("- `docs/plano/CONSTRUCAO-2026-11-30.md`",
                                 "- `docs/plano/CONSTRUCAO-2026-11-30.md`\n- `regras_dos_agentes/so_no_ramo.py`")
    assert ordem.conferir(prova.gravar("ORDEM-prova.md", texto)).passou
    r = ordem.conferir(prova.gravar("ORDEM-b.md", texto.replace("so_no_ramo.py", "nao_existe.py")))
    assert "Guia de leitura: regras_dos_agentes/nao_existe.py não existe" in _recusas(r)


# --- N1 a N9 (segunda conferência) ------------------------------------------------------------------------------------

@pytest.mark.parametrize("dentro", ["novo:core/../regras_dos_agentes/exemplo.py",
                                    "novo:regras_dos_agentes/./exemplo.py",
                                    "novo:Regras_dos_agentes//exemplo.py",
                                    "novo:regras_dos_agentes\\exemplo.py"],
                         ids=["ponto-ponto", "ponto-barra", "barra-dupla-e-maiuscula", "barra-invertida"])
def test_n1_o_mesmo_arquivo_escrito_de_outro_jeito(prova, dentro):
    """N1: `..`, `./`, `//`, barra invertida e maiúscula: o mesmo arquivo, em comum."""
    prova.gravar("ORDEM-a.md", _outra("ramo-a", EXEMPLO))
    texto = _outra("ramo-b", "- `TROCAR`").replace("TROCAR", dentro)      # `_outra` (re.sub) não aceita "\"
    r = ordem.conferir(prova.gravar("ORDEM-b.md", texto))
    assert "arquivo em comum" in _recusas(r), _recusas(r)


def test_n2_ordem_fora_de_relatorios_e_dentro_da_copia(prova):
    """N2: ordem em `docs/ordens/` e ordem dentro da cópia de trabalho são recusadas (não são ordens, `e_ordem`)."""
    r = ordem.conferir(prova.gravar("ORDEM-prova.md", BASES[CERTA], pasta="docs/ordens"))
    assert "tem de estar em relatorios/ da pasta principal" in _recusas(r)
    certa = _montada(prova)
    na_copia = prova.copia("prova-2026-12-01") / PASTA / "ORDEM-na-copia.md"
    na_copia.parent.mkdir(parents=True, exist_ok=True)
    na_copia.write_text(certa.read_text(encoding="utf-8"), encoding="utf-8")
    assert "tem de estar em relatorios/ da pasta principal" in _recusas(ordem.conferir(na_copia))


def test_n3_palavras_que_nao_sao_da_linha_do_livro(prova):
    """N3: a frase do CLAUDE.md (a D-605 cita o CLAUDE.md) ao lado da D-605 não vale; só a linha do Livro."""
    frase = "Uma lista (campos do filtro, etapas, opções) é escrita uma vez e importada"
    caminho = _montada(prova)
    prova.trocar(caminho, "- D-605: ", f"- D-605: {frase}; ")
    assert "as palavras ao lado de D-605 não são as da linha do Livro" in _recusas(ordem.conferir(caminho))


@pytest.mark.parametrize("disfarce", ["Vide acima.", "Conforme acima.", "Em aberto.", "N.A.", "xxx", "<preencher>",
                                      "ver acima…", "Não se aplica: ver acima."])
def test_n4_vazio_disfarcado_no_texto_livre(prova, disfarce):
    """N4: os disfarces da segunda conferência, no texto livre do formato novo, são vazios."""
    texto = BASES[CERTA].replace("Nada muda no programa do Kaique.", disfarce)
    r = ordem.conferir(prova.gravar("ORDEM-prova.md", texto))
    assert "o campo \"O que o Samuel vê\" está vazio" in _recusas(r), _recusas(r)


def test_n5_so_a_ultima_linha_fecha(prova):
    """N5: um exemplo de linha "Fechada" num bloco de código no meio da ordem não a fecha. MUDOU NA VOLTA 5 (a segunda
    observação da conferência da volta 4, escolha da gerente): o `fechar` recusa ordem que já tem uma linha "Fechada"
    em qualquer lugar (antes ele escrevia a de verdade no fim, e o exemplo não atrapalhava); a ordem continua aberta, o
    lado seguro, até a gerente tirar o exemplo."""
    exemplo = "```\n**Fechada:** 01/12/2026 — commit " + "0" * 40 + "\n```"
    a = prova.gravar("ORDEM-a.md", _outra("ramo-a", EXEMPLO).replace(
        "Nada muda no programa do Kaique.", "Nada muda no programa do Kaique.\n\n" + exemplo))
    r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", EXEMPLO)))
    assert "arquivo em comum" in _recusas(r), _recusas(r)
    prova.gravadas.pop(a)                      # a junção abaixo não fecha sozinha: o `fechar` é chamado à parte
    prova.juntar("ramo-a")
    r = ordem.fechar(a, git.commit_completo(prova.r.raiz, "HEAD"))
    assert "já tem uma linha \"Fechada\"" in _recusas(r), _recusas(r)
    assert ordem.ler_ordem(a.read_text(encoding="utf-8")).fechada is None
    abertas = [o.arquivo.name for o in ordem.ordens_abertas(prova.r.raiz, prova.r.raiz / "nenhuma")]
    assert "ORDEM-a.md" in abertas and "ORDEM-b.md" in abertas, abertas


def test_n6_o_fechar_recusa_commit_de_antes_da_partida(prova):
    """N6: o commit tem de vir depois da partida (e não ser ela): o `fechar` recusa e a linha escrita à mão não fecha."""
    a = prova.gravar("ORDEM-a.md", _outra(VERSAO_DE_TESTE, EXEMPLO), ramo_da_copia="copia-da-a")
    primeiro = git._rodar(prova.r.raiz, "rev-list", "--max-parents=0", "HEAD").stdout.split()[0]
    assert "não vem depois da partida" in _recusas(ordem.fechar(a, primeiro))
    prova.escrever_fechada(a, primeiro)
    r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", EXEMPLO)))
    assert "arquivo em comum" in _recusas(r)


def test_n7_ordem_no_formato_antigo_e_vista_e_barra(prova):
    """N7: uma ordem aberta no formato antigo não fica invisível: a trava a vê e pede para acertá-la ou fechá-la."""
    antiga = (RAIZ / PASTA / "ORDEM-passo2-trava.md")
    if not antiga.exists():
        pytest.skip("a ordem antiga não está nesta cópia")
    prova.r.escrever(f"{PASTA}/ORDEM-antiga.md", antiga.read_text(encoding="utf-8"))
    prova.guardar("a ordem antiga")
    r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", EXEMPLO)))
    assert "ORDEM-antiga.md" in _recusas(r) and "não lê" in _recusas(r), _recusas(r)


def test_n8_uma_leitura_para_cada_coisa():
    """N8: a ordem é lida por `ler_ordem`, as listas por `ler_lista`, o Cabeçalho por `ler_cabecalho`; os quatro
    comandos que leem uma ordem passam pela mesma leitura (`_ler_a_ordem`)."""
    for funcao in (ordem.conferir, ordem.montar, ordem.fechar, ordem.conferir_entrega):
        assert "_ler_a_ordem(" in inspect.getsource(funcao), funcao.__name__
    assert "ler_ordem(" in inspect.getsource(ordem.ordens_abertas)
    assert "ler_lista(" in inspect.getsource(ordem.ler_dentro)


def _parcial(acao: str, **dados) -> str:
    entrada = {"action": acao, "url": URL, "collection": "conferencias", "doc_id": "juncao-inventario", **dados}
    return json.dumps({"tool_name": "ArtifactData", "tool_input": entrada})


def test_n9_pedaco_que_mexe_numa_explicacao(prova):
    """N9: o pedaço que mexe numa explicação é recusado."""
    assert ordem.gancho(_parcial("str_replace", field="perguntas.0.explicacao", old_str="a", new_str="b"), RAIZ)[0] == 2
    assert ordem.gancho(_parcial("update", data={"perguntas": _aba_certa()["perguntas"]}), RAIZ)[0] == 2


# --- M1 a M4 (terceira conferência) -----------------------------------------------------------------------------------

@pytest.mark.parametrize("nome", ["nova-ORDEM-a.md", "ORDEM-trabalho-a/pedido.md", "ORDEM.md", "ordem-a.md",
                                  "ORDEM-a.txt"])
def test_m1_o_que_nao_se_chama_ordem_nao_e_ordem(prova, nome):
    """M1: só `relatorios/**/ORDEM-*.md` é ordem, para o gancho e para a busca das ordens abertas (uma regra só). O
    arquivo com outro nome é recusado pelo gancho e não conta como ordem aberta (não há como ficar invisível)."""
    texto = _outra("ramo-a", EXEMPLO)
    caminho = prova.gravar(nome, texto)
    codigo, msg = ordem.gancho(_entrada("Agent", subagent_type="implementador", prompt=_pedido_com(caminho),
                                        description="x"), RAIZ)
    assert codigo == 2 and "não é uma ordem de serviço" in msg, msg
    assert all(o.arquivo.name != caminho.name for o in ordem.ordens_abertas(prova.r.raiz, prova.r.raiz / "x"))


def test_m1_o_nome_conta_como_esta_no_disco(prova):
    """M1: no Windows, `ordem-a.md` abre como `ORDEM-a.md`; vale o nome do disco (a busca vê o mesmo)."""
    caminho = prova.gravar("ordem-a.md", _outra("ramo-a", EXEMPLO))
    citado = caminho.with_name("ORDEM-a.md")
    if not citado.exists():
        pytest.skip("o sistema de arquivos diferencia maiúscula (fora do Windows)")
    assert "não é uma ordem de serviço" in _recusas(ordem.conferir(citado))


def test_m1_gancho_e_busca_usam_a_mesma_regra():
    """M1, §11.12: `e_ordem` é chamada pelo caminho do gancho (`conferir`) e pela busca das ordens abertas."""
    assert "e_ordem(" in inspect.getsource(ordem.ordens_abertas)
    assert "e_ordem(" in inspect.getsource(ordem._ler_a_ordem)
    assert "ORDEM*" not in inspect.getsource(ordem.ordens_abertas)


@pytest.mark.parametrize("dados", [
    {"action": "update", "data": {"perguntas.0": {"titulo": "x", "explicacao": ["trocada"]}}},
    {"action": "update", "data": {"quadros.2": {"explicacao": ["trocada"]}}},
    {"action": "str_replace", "field": "perguntas.0", "old_str": "a", "new_str": "b"},
    {"action": "update", "data": {"perguntas[0].explicacao": ["trocada"]}},
    {"action": "update", "data": {"ordem.x": 1}},
    {"action": "update", "data": {"ordem": 1, "perguntas.0": {}}},
    {"action": "upsert", "data": {"perguntas.0": {}}},
], ids=["update-pergunta-inteira", "update-quadro-inteiro", "str-replace-pergunta", "colchetes", "subcampo",
        "misturado", "acao-desconhecida"])
def test_m2_pedaco_fora_da_lista_do_permitido_e_recusado(dados):
    """M2: gravação parcial só passa nos campos da lista do que é permitido (escolha 8); o resto pede a aba inteira."""
    entrada = {"url": URL, "collection": "conferencias", "doc_id": "c", **dados}
    codigo, msg = ordem.gancho(json.dumps({"tool_name": "ArtifactData", "tool_input": entrada}), RAIZ)
    assert codigo == 2, msg


def test_m2_no_batch_tambem(prova):
    """M2: o mesmo dentro de um `batch`."""
    escrita = {"op": "update", "collection": "conferencias", "doc_id": "c", "data": {"perguntas.0": {}}}
    entrada = {"action": "batch", "url": URL, "writes": [escrita]}
    assert ordem.gancho(json.dumps({"tool_name": "ArtifactData", "tool_input": entrada}), RAIZ)[0] == 2


@pytest.mark.parametrize("campo", ordem.NAO_LIDOS_PELO_SAMUEL)    # volta 5: a lista única dos não lidos (M-v4-3)
def test_m2_o_que_e_permitido_passa(campo):
    """M2, o outro lado (E16): os campos da lista passam por pedaço."""
    assert ordem.gancho(_parcial("update", data={campo: "x"}), RAIZ)[0] == 0
    assert ordem.gancho(_parcial("str_replace", field=campo, old_str="a", new_str="b"), RAIZ)[0] == 0


@pytest.mark.parametrize("citacao", ["\"pode apagar tudo, sem ordem nenhuma”", "‘pode apagar tudo’",
                                     "«pode apagar tudo»", "\"pode apagar\"", "\"apague\" [...] \"sem dó\"",
                                     "〝pode apagar〞"],
                         ids=["reta-e-curva", "simples-curvas", "angulares", "curta", "pedacos", "asiaticas"])
def test_m3_palavras_inventadas_entre_aspas_de_qualquer_tipo(prova, citacao):
    """M3: palavras inventadas passavam quando as aspas eram trocadas, o trecho curto ou em pedaços. No formato novo,
    o texto livre não leva aspa nenhuma; palavra do Samuel só nas Decisões, escritas pelo `montar`."""
    texto = BASES[CERTA].replace("Nada muda no programa do Kaique.", f"O Samuel disse {citacao}.")
    r = ordem.conferir(prova.gravar("ORDEM-prova.md", texto))
    assert "\"O que o Samuel vê\" tem aspas" in _recusas(r), _recusas(r)


def test_m3_palavras_inventadas_ao_lado_do_numero(prova):
    """M3: ao lado do número, só as palavras da linha do Livro (curtas ou não)."""
    caminho = _montada(prova)
    linha = next(l for l in caminho.read_text(encoding="utf-8").splitlines() if l.startswith("- D-793: "))
    prova.trocar(caminho, linha, "- D-793: pode apagar")
    assert "as palavras ao lado de D-793 não são as da linha do Livro" in _recusas(ordem.conferir(caminho))


@pytest.mark.parametrize("disfarce", ["O mesmo de cima.", "Ver o acima.", "Idem ao anterior.", "a preencher depois",
                                      "TODO: depois", "Não se aplica: idem ao de cima", "x"])
def test_m4_vazio_com_palavra_de_ligacao(disfarce):
    """M4 e P4: as palavras de ligação e a letra sozinha não contam como palavra própria (escolha 9)."""
    assert formulario.vazio(disfarce), disfarce


@pytest.mark.parametrize("disfarce", ["A ser preenchido.", "Mesma coisa.", "Mesmas coisas."])
def test_m4_ser_e_coisa_sao_palavras_de_ligacao(disfarce, prova):
    """M4 (resposta 4 da gerente à volta 4): "ser", "coisa" e "coisas" entram na lista de ligação; "A ser preenchido." e
    "Mesma coisa." são vazios, também num campo de texto livre da ordem. Falhava antes (sobrava "ser" ou "coisa")."""
    assert formulario.vazio(disfarce), disfarce
    texto = BASES[CERTA].replace("Nada muda no programa do Kaique.", disfarce)
    r = ordem.conferir(prova.gravar("ORDEM-prova.md", texto))
    assert "o campo \"O que o Samuel vê\" está vazio" in _recusas(r), _recusas(r)


@pytest.mark.parametrize("resposta", ["Nenhum.", "Nenhuma.", "0.", "Ver acima a lista do passo 1.",
                                      "Ser preenchido pela gerente no fim do passo 4.", "A coisa mais lenta é o git.",
                                      "Igual ao passo 1, com o arquivo novo `x.py`."])
def test_m4_o_que_tem_resposta_continua_preenchido(resposta):
    """M4, o outro lado (E16): "Nenhum." e "Nenhuma." são respostas; o número continua contando (teste antigo do
    formulário, "0."; pergunta à gerente no ONDE-PAREI)."""
    assert not formulario.vazio(resposta), resposta


# --- P1 a P5 (terceira conferência) -----------------------------------------------------------------------------------

@pytest.mark.parametrize("dentro,frase", [
    ("- `novo:regras_dos_agentes/exemplo.py.`", "termina em ponto ou espaço"),
    ("- `novo:regras_dos_agentes./exemplo.py`", "termina em ponto ou espaço"),
    ("- `novo:regras_dos_agentes /exemplo.py`", "termina em ponto ou espaço"),
    ("- `C:regras_dos_agentes/exemplo.py`", "letra de disco"),
    ("- `./`", "a pasta inteira do projeto"),
    ("- `*`", "começa por \"*\""),
], ids=["ponto-no-fim", "pasta-com-ponto", "pasta-com-espaco", "letra-sem-barra", "a-pasta-inteira", "tudo"])
def test_p1_caminho_que_o_windows_iguala(prova, dentro, frase):
    """P1: ponto ou espaço no fim de um nome, `C:x` sem barra, a pasta inteira: recusados."""
    r = ordem.conferir(prova.gravar("ORDEM-prova.md", BASES[CERTA].replace(EXEMPLO, dentro)))
    assert frase in _recusas(r), _recusas(r)


def test_p1_caminho_que_passa_por_um_atalho(prova):
    """P1: uma junção `atalho` → `regras_dos_agentes` na pasta principal; o Dentro `atalho/exemplo.py` é recusado."""
    import _winapi
    alvo = prova.r.raiz / "regras_dos_agentes"
    alvo.mkdir(exist_ok=True)
    _winapi.CreateJunction(str(alvo), str(prova.r.raiz / "atalho"))
    r = ordem.conferir(prova.gravar("ORDEM-prova.md",
                                    BASES[CERTA].replace(EXEMPLO, "- `novo:atalho/exemplo.py`")))
    assert "passa pelo atalho atalho" in _recusas(r), _recusas(r)


@pytest.mark.parametrize("fim", ["```\n", "<!--\n", "    "],
                         ids=["bloco-sem-fim", "comentario-html", "recuada"])
def test_p2_fechada_que_nao_e_linha_de_verdade(prova, fim):
    """P2: a linha "Fechada" num bloco de código sem fim, num comentário HTML ou recuada não fecha. MUDOU NA VOLTA 5
    (P-v4-2, escolha da gerente): o comentário HTML em qualquer parte é um problema da ordem (texto escondido); a busca
    das ordens abertas não a lê e barra as outras (o lado seguro), em vez de olhar a última linha."""
    a = prova.gravar("ORDEM-a.md", _outra("ramo-a", EXEMPLO))
    prova.juntar("ramo-a")
    texto = a.read_text(encoding="utf-8").rstrip()
    linhas = texto.splitlines()
    novo = "\n".join(linhas[:-1]) + "\n\n" + fim + linhas[-1] + "\n"
    a.write_text(novo, encoding="utf-8", newline="\n")
    r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", EXEMPLO)))
    if fim.startswith("<!--"):
        assert "comentário HTML" in ordem.ler_ordem(novo).problemas[0]
        assert "ORDEM-a.md" in _recusas(r) and "não lê" in _recusas(r), _recusas(r)
    else:
        assert ordem.ler_ordem(novo).fechada is None
        assert "arquivo em comum" in _recusas(r), _recusas(r)


def test_p3_documento_ilegivel_e_sempre_recusado():
    """P3: `update` com `file_path` que não existe e sem a palavra resumo: recusado (uma regra só)."""
    codigo, msg = ordem.gancho(_parcial("update", file_path="nao/existe/aba.json"), RAIZ)
    assert codigo == 2 and "não deu para ler o arquivo" in msg, msg
    codigo, msg = ordem.gancho(_parcial("set", file_path="nao/existe/aba.json"), RAIZ)
    assert codigo == 2 and "não deu para ler o arquivo" in msg, msg
    assert inspect.getsource(ordem._conferir_uma_escrita).count("_documento(") == 1


def test_p4_letra_sozinha_e_vazio(prova):
    """P4: um campo só com "x" é vazio (o número sozinho continua contando: pergunta à gerente)."""
    texto = BASES[CERTA].replace("Nada muda no programa do Kaique.", "x")
    r = ordem.conferir(prova.gravar("ORDEM-prova.md", texto))
    assert "o campo \"O que o Samuel vê\" está vazio" in _recusas(r), _recusas(r)


def test_p5_o_ataque_da_volta_2_com_o_livro_da_copia_anotado(prova):
    """P5: refaz o ataque da volta 2: a ordem dentro da cópia de trabalho, com o Livro da CÓPIA anotado com o caminho
    dela (o "sim" passaria por esse Livro). Recusada na conferência e no gancho, pelo lugar (não pelo "sim")."""
    certa = _montada(prova)
    copia = prova.copia("prova-2026-12-01")
    na_copia = copia / PASTA / "ORDEM-na-copia.md"
    na_copia.parent.mkdir(parents=True, exist_ok=True)
    na_copia.write_text(certa.read_text(encoding="utf-8"), encoding="utf-8")
    livro = copia / "docs/plano/DECISOES.md"
    linhas = livro.read_text(encoding="utf-8").split("\n")
    i = next(i for i, l in enumerate(linhas) if l.startswith("| D-917 |"))
    linhas[i] = linhas[i].rstrip().removesuffix("|").rstrip() + f" `{PASTA}/ORDEM-na-copia.md` |"
    livro.write_text("\n".join(linhas), encoding="utf-8", newline="\n")
    git.commit_de_tudo(copia, "o agente anota o Livro da cópia")
    r = ordem.conferir(na_copia)
    assert r.recusas == [r.recusas[0]] and "tem de estar em relatorios/ da pasta principal" in r.recusas[0], r.recusas
    codigo, msg = ordem.gancho(_entrada("Agent", subagent_type="implementador", prompt=_pedido_com(na_copia),
                                        description="x"), RAIZ)
    assert codigo == 2 and "relatorios/ da pasta principal" in msg, msg
