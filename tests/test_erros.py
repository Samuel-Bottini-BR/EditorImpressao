"""Provas da tabela de erros etiquetada (passo 3 da construção, plano 2.10 / D-898).

Palavras do plano (D-898): "cada erro da tabela ganha etiqueta (arquivos / tipo de serviço) que nasce da investigação;
erro sem etiqueta não entra; na hora do plano, um programa lista pelas etiquetas só os erros possíveis daquele serviço;
na entrega conferem-se só esses; a lista inteira roda no GitHub."

As quatro provas da ordem (`relatorios/construcao-2026-12-01/ORDEM-passo3-erros.md`):
  1. três serviços de exemplo devolvem a lista esperada (escrita aqui antes do código; a gerente conferiu em 01/12);
  2. erro sem etiqueta é recusado, com o motivo;
  3. todos os erros (os 31 tipos da triagem e os dois novos da construção) têm etiqueta, contados;
  4. a conferência da lista inteira, sem filtro, roda aqui (e portanto no GitHub).
Mais as defesas dos erros possíveis deste próprio serviço: tipo desconhecido recusado (E14), o mesmo caminho escrito de
vários jeitos dá a mesma lista (E15), e o serviço de documentos não recebe erro de tela (E16).

Todos os testes chamam as funções e conferem o que elas devolvem (E12: nada de procurar palavra em arquivo), menos a
conferência dos códigos contra a tabela da triagem e o catálogo, que é justamente ler esses dois `.md`.

Seguro mexer: acrescentar caso. Arriscado: mudar uma lista esperada da prova 1 (só com a gerente, que confere as
etiquetas com o Samuel).
"""

from __future__ import annotations

import copy
import json
import re
from pathlib import Path

import pytest

from regras_dos_agentes import catalogo, erros

RAIZ = Path(__file__).resolve().parent.parent
TRIAGEM = RAIZ / "relatorios" / "triagem-das-regras-2026-11-27" / "tabela-erros.md"
CATALOGO_MD = RAIZ / "memoria" / "catalogo-de-erros.md"

# --- Prova 1: as três listas, escritas antes do código (ONDE-PAREI do passo 3, conferidas pela gerente em 01/12;
#     o C0-ger-1 vale para os 8 tipos por resposta dela no mesmo dia) ---
# Volta 2 (01/12, achado 4 da conferência): o E10 e o E25 passaram a valer também para conserto de ferramenta; a (a)
# ganhou os dois (antes 22, agora 24). A (b) e a (c) não mudaram.
# Volta 4 (01/12, D-921): o erro novo C1-ag-1 entra na (a) (24 -> 25) e na (b) (19 -> 20); a (c) não muda (12).
# Acréscimo de 08/12 (D-974, "Item 3 pode mudar os testes"): os erros de quem confere e da gerente valem para todos os
# tipos e arquivos (D-937, D-926): o E14 e o E16 passam a entrar nas três listas, e os três novos (C2-conf-1,
# C2-conf-2, C2-ger-1) também. Nada mais mudou nas listas.
LISTA_A = ["E01", "E02", "E03", "E04", "E05", "E06", "E07", "E09", "E10", "E12", "E14", "E16", "E17", "E18", "E19",
           "E20", "E21", "E22", "E23", "E25", "E26", "E28", "E29", "E30", "C0-ag-1", "C0-ger-1", "C1-ag-1", "C2-conf-1",
           "C2-conf-2", "C2-ger-1"]
LISTA_B = ["E01", "E02", "E05", "E08", "E09", "E10", "E11", "E12", "E13", "E14", "E15", "E16", "E20", "E21", "E22",
           "E23", "E29", "E30", "C0-ag-1", "C0-ger-1", "C1-ag-1", "C2-conf-1", "C2-conf-2", "C2-ger-1"]
LISTA_C = ["E14", "E16", "E20", "E21", "E22", "E23", "E24", "E27", "E28", "E29", "E30", "E31", "C0-ag-1", "C0-ger-1",
           "C2-conf-1", "C2-conf-2", "C2-ger-1"]

SERVICOS = {
    "a": ("conserto de ferramenta", ["ui/tela_conferir.py", "core/girar.py"], LISTA_A),
    "b": ("windows", ["core/windows.py", "atualizacao.py"], LISTA_B),
    "c": ("documentos", ["docs/plano/CONSTRUCAO-2026-11-30.md"], LISTA_C),
}


def _codigos(arquivos, tipo, dados=None):
    lista, _avisos = erros.erros_possiveis(arquivos, tipo, RAIZ, dados=dados)
    return [e["codigo"] for e in lista]


@pytest.mark.parametrize("nome", sorted(SERVICOS))
def test_prova1_tres_servicos_de_exemplo_devolvem_a_lista_esperada(nome):
    """Prova 1: (a) conserto do girar na tela, (b) atualizador, (c) só documentos: a lista exata."""
    tipo, arquivos, esperada = SERVICOS[nome]
    assert _codigos(arquivos, tipo) == esperada


def test_prova1_as_listas_incluem_os_erros_pedidos_na_ordem():
    """Os erros que a ordem pede em cada lista estão lá; o serviço de documentos não recebe o E18 (tela ≠ PDF)."""
    assert {"E04", "E05", "E06", "E07", "E17", "E18"} <= set(_codigos(*SERVICOS["a"][1::-1]))
    assert {"E10", "E11", "E12", "E13", "E21"} <= set(_codigos(*SERVICOS["b"][1::-1]))
    c = set(_codigos(*SERVICOS["c"][1::-1]))
    assert {"E24", "E28", "E29"} <= c and "E18" not in c


def test_e16_o_servico_de_documentos_nao_recebe_erro_de_tela():
    """E16 (lista grande demais): nenhum erro que só acontece em tela entra num serviço de documentos."""
    dados = erros.carregar()
    so_de_tela = {e["codigo"] for e in dados["erros"] if "TODO" not in e["arquivos"] and "TELA" in e["arquivos"]
                  and "documentos" not in e["servicos"]}
    assert so_de_tela, "a prova não prova nada se não houver erro só de tela"
    assert not so_de_tela & set(_codigos(["docs/plano/CONSTRUCAO-2026-11-30.md"], "documentos"))


# --- Prova 2: erro sem etiqueta é recusado ---

def _dados_com(erro_novo):
    dados = copy.deepcopy(erros.carregar())
    dados["erros"].append(erro_novo)
    return dados


def _erro_bom(**troca):
    e = {"codigo": "X99", "nome": "erro de prova", "exemplo": "um exemplo", "arquivos": ["TELA"],
         "servicos": ["conserto de ferramenta"], "etiquetas": "proposta", "fonte": "teste"}
    e.update(troca)
    return e


@pytest.mark.parametrize("troca, palavra", [
    (dict(arquivos=[]), "arquivos"),
    (dict(servicos=[]), "servicos"),
    (dict(arquivos=None), "arquivos"),
])
def test_prova2_erro_sem_etiqueta_e_recusado_com_o_motivo(troca, palavra):
    """Prova 2: acrescentar um erro sem etiqueta faz a conferência recusar e dizer por quê (com o código do erro)."""
    motivos = erros.conferir(_dados_com(_erro_bom(**troca)))
    assert any("X99" in m and palavra in m for m in motivos), motivos


def test_prova2_erro_sem_a_chave_da_etiqueta_tambem_e_recusado():
    e = _erro_bom()
    del e["servicos"]
    assert any("X99" in m and "servicos" in m for m in erros.conferir(_dados_com(e)))


def test_prova2_com_dados_recusados_o_programa_nao_lista_nada():
    """Dados com erro sem etiqueta: a lista não sai (nunca uma lista pela metade)."""
    with pytest.raises(erros.DadosInvalidos) as recusa:
        erros.erros_possiveis(["ui/tela_conferir.py"], "conserto de ferramenta", RAIZ,
                              dados=_dados_com(_erro_bom(arquivos=[])))
    assert "X99" in str(recusa.value)


def test_prova2_acrescentar_sem_etiqueta_recusa_e_nao_grava(tmp_path):
    """O comando de acrescentar recusa o erro sem etiqueta e deixa o arquivo como estava."""
    arquivo = tmp_path / "erros.json"
    arquivo.write_text(erros.ARQUIVO_DOS_DADOS.read_text(encoding="utf-8"), encoding="utf-8")
    antes = arquivo.read_bytes()
    with pytest.raises(erros.DadosInvalidos):
        erros.acrescentar(_erro_bom(servicos=[]), arquivo)
    assert arquivo.read_bytes() == antes
    assert erros.main(["acrescentar", "--dados", str(arquivo), json.dumps(_erro_bom(arquivos=[]))]) != 0
    assert arquivo.read_bytes() == antes


def test_acrescentar_um_erro_bom_grava_e_ele_passa_a_ser_listado(tmp_path):
    arquivo = tmp_path / "erros.json"
    arquivo.write_text(erros.ARQUIVO_DOS_DADOS.read_text(encoding="utf-8"), encoding="utf-8")
    assert erros.main(["acrescentar", "--dados", str(arquivo), json.dumps(_erro_bom())]) == 0
    dados = erros.carregar(arquivo)
    assert "X99" in _codigos(["ui/tela_conferir.py"], "conserto de ferramenta", dados)
    with pytest.raises(erros.DadosInvalidos):          # o mesmo código de novo
        erros.acrescentar(_erro_bom(), arquivo)


# --- Prova 3: todos os erros têm etiqueta, contados ---

def test_prova3_os_31_tipos_e_os_dois_erros_novos_tem_etiqueta():
    """Os tipos e os erros novos da tabela têm etiqueta. Licença pelo nome: D-1026."""
    dados = erros.carregar()
    codigos = [e["codigo"] for e in dados["erros"]]
    tipos = [c for c in codigos if re.fullmatch(r"E\d\d", c)]
    assert tipos == [f"E{n:02d}" for n in range(1, 32)]
    assert {"C0-ag-1", "C0-ger-1"} <= set(codigos)
    assert len(codigos) == 37 == len(set(codigos))      # volta 4 (D-921): 34; acréscimo de 08/12 (D-974): 37
    assert all(e["arquivos"] and e["servicos"] for e in dados["erros"])


def test_os_codigos_batem_com_a_tabela_da_triagem():
    """E05: a tabela da triagem (só leitura) e os dados têm os mesmos 31 códigos."""
    da_triagem = re.findall(r"^\| (E\d\d) \|", TRIAGEM.read_text(encoding="utf-8"), flags=re.M)
    dos_dados = [e["codigo"] for e in erros.carregar()["erros"] if re.fullmatch(r"E\d\d", e["codigo"])]
    assert sorted(da_triagem) == dos_dados


def test_o_catalogo_aponta_para_codigos_que_existem():
    """E05: cada linha "Etiquetas" do catálogo aponta para um código dos dados; as dez famílias e os dois erros novos
    têm a sua linha; e a família aponta para o mesmo tipo que os dados dizem."""
    texto = CATALOGO_MD.read_text(encoding="utf-8")
    dados = erros.carregar()
    codigos = {e["codigo"] for e in dados["erros"]}
    apontados = re.findall(r"\*\*Etiquetas:\*\* .*?código `([^`]+)`", texto)
    assert apontados and set(apontados) <= codigos
    for familia, tipo in dados["familias_do_catalogo"].items():
        bloco = re.search(rf"^#### {familia} ·.*?(?=^#### |\Z)", texto, flags=re.M | re.S)
        assert bloco, familia
        assert re.search(rf"\*\*Etiquetas:\*\* .*?código `{tipo}`", bloco.group(0)), familia
    for novo in ("C0-ag-1", "C0-ger-1"):
        bloco = re.search(rf"^### {novo} ·.*?(?=^### |\Z)", texto, flags=re.M | re.S)
        assert bloco and re.search(rf"\*\*Etiquetas:\*\* .*?código `{novo}`", bloco.group(0)), novo


# --- Prova 4: a lista inteira, sem filtro ---

def test_prova4_a_conferencia_de_todos_os_erros_passa():
    """A conferência de todos os erros, sem filtro: etiqueta presente, do vocabulário, tipo da lista fechada."""
    assert erros.conferir(json.loads(erros.ARQUIVO_DOS_DADOS.read_text(encoding="utf-8"))) == []
    assert erros.main(["conferir"]) == 0


def test_prova4_etiqueta_fora_do_vocabulario_e_recusada():
    motivos = erros.conferir(_dados_com(_erro_bom(arquivos=["TELAS"])))
    assert any("X99" in m and "TELAS" in m for m in motivos)
    motivos = erros.conferir(_dados_com(_erro_bom(servicos=["conserto"])))
    assert any("X99" in m and "conserto" in m for m in motivos)


def test_o_vocabulario_e_o_da_tabela_dos_arquivos_importado():
    """E05: o vocabulário das etiquetas de arquivo é o do catálogo das regras, o mesmo que a tabela dos arquivos usa."""
    assert erros.VOCABULARIO is catalogo.ETIQUETAS


@pytest.mark.parametrize("campo, valor", [("etiquetas", "confirmado"), ("etiquetas", ""), ("nome", ""),
                                          ("exemplo", None), ("fonte", "")])
def test_campos_obrigatorios_do_erro(campo, valor):
    assert any("X99" in m for m in erros.conferir(_dados_com(_erro_bom(**{campo: valor}))))


def test_codigo_repetido_e_familia_apontando_para_codigo_que_nao_existe_sao_recusados():
    assert erros.conferir(_dados_com(_erro_bom(codigo="E01")))
    dados = copy.deepcopy(erros.carregar())
    dados["familias_do_catalogo"]["F1"] = "E99"
    assert any("F1" in m for m in erros.conferir(dados))


def test_json_quebrado_e_recusado(tmp_path):
    arquivo = tmp_path / "erros.json"
    arquivo.write_text("{ isto não é json", encoding="utf-8")
    with pytest.raises(erros.DadosInvalidos):
        erros.carregar(arquivo)
    assert erros.main(["conferir", "--dados", str(arquivo)]) != 0


# --- E14: o tipo de serviço vem da lista fechada ---

@pytest.mark.parametrize("tipo", ["", "todos", "conserto", "qualquer", "documento"])
def test_e14_tipo_desconhecido_e_recusado_e_nao_vira_todos(tipo):
    with pytest.raises(erros.Recusado) as recusa:
        erros.erros_possiveis(["ui/tela_conferir.py"], tipo, RAIZ)
    assert "documentos" in str(recusa.value)        # a recusa diz os tipos que existem


@pytest.mark.parametrize("escrito", ["Windows", "WINDOWS", "  windows "])
def test_tipo_com_maiuscula_ou_espaco_vale_o_mesmo(escrito):
    assert _codigos(["core/windows.py"], escrito) == _codigos(["core/windows.py"], "windows")


def test_tipo_com_acento_vale_o_mesmo():
    assert erros.normalizar_tipo("Função nova") == "funcao nova"
    assert erros.normalizar_tipo("Investigação") == "investigacao"


def test_a_lista_dos_tipos_tem_os_oito():
    assert list(erros.TIPOS_DE_SERVICO) == ["conserto de ferramenta", "funcao nova", "windows", "regras dos agentes",
                                            "documentos", "pergunta ao samuel", "investigacao", "juntar ramos"]


def test_servico_sem_arquivos_e_recusado():
    with pytest.raises(erros.Recusado):
        erros.erros_possiveis([], "windows", RAIZ)


# --- E15: o mesmo caminho escrito de vários jeitos ---

@pytest.mark.parametrize("escrito", [
    "ui\\tela_conferir.py", "UI/Tela_Conferir.py", "./ui/tela_conferir.py", ' "ui/tela_conferir.py" ',
    str(RAIZ / "ui" / "tela_conferir.py"), str(RAIZ / "ui" / "tela_conferir.py").upper(),
    "ui//tela_conferir.py",
])
def test_e15_o_mesmo_caminho_escrito_de_varios_jeitos_da_a_mesma_lista(escrito):
    assert erros.normalizar_caminho(escrito, RAIZ) == "ui/tela_conferir.py"
    assert _codigos([escrito], "conserto de ferramenta") == _codigos(["ui/tela_conferir.py"], "conserto de ferramenta")


def test_e15_pasta_com_espaco_e_arquivo_novo_mantem_o_nome():
    assert erros.normalizar_caminho("relatorios/pasta com espaço/x.md", RAIZ) == "relatorios/pasta com espaço/x.md"
    assert erros.normalizar_caminho("Docs\\Plano\\", RAIZ) == "docs/plano/"


@pytest.mark.parametrize("fora", ["../fora.py", "ui/../../fora.py", "C:\\Windows\\System32\\x.dll", "/d/x.py", ""])
def test_e15_caminho_fora_da_copia_e_recusado(fora):
    with pytest.raises(erros.Recusado):
        erros.normalizar_caminho(fora, RAIZ)


def test_arquivo_fora_da_tabela_vem_com_o_aviso_da_tabela():
    lista, avisos = erros.erros_possiveis(["novo:pasta_que_nao_existe/x.dat"], "conserto de ferramenta", RAIZ)
    assert avisos and lista


# --- a linha de comando ---

def test_linha_de_comando_listar(capsys):
    assert erros.main(["listar", "--tipo", "documentos", "docs/plano/CONSTRUCAO-2026-11-30.md"]) == 0
    saida = capsys.readouterr().out
    assert all(c in saida for c in LISTA_C) and "E18" not in saida


def test_linha_de_comando_tipo_desconhecido_sai_com_erro(capsys):
    assert erros.main(["listar", "--tipo", "todos", "ui/tela_conferir.py"]) != 0


def test_proposta_conta_pelo_programa():
    """E29: a contagem da proposta para o Samuel sai dos dados, não escrita à mão."""
    texto = erros.texto_da_proposta(erros.carregar())
    n = len(erros.carregar()["erros"])
    assert f"{n} " in texto and texto.count("\n| ") >= n


# --- Volta 2: os achados da conferência de 01/12 (relatorios/construcao-2026-12-01/passo3/conferencia.md) ---

ERROS_DE_PERGUNTA = {"E24", "E25", "E26", "E27", "E28"}


@pytest.mark.parametrize("tipo, pasta", [
    ("pergunta ao samuel", "relatorios/construcao-2026-12-01/passo3/"),
    ("investigacao", "relatorios/investiga-x/"),
])
def test_achado1_so_a_pasta_do_relatorio_no_dentro_recebe_os_erros_de_pergunta(tipo, pasta):
    """Bug de 01/12/2026 (conferência do passo 3, prova 6): com o "Dentro" = só a pasta do relatório, os erros de
    pergunta e de relatório (E24 a E28) sumiam, porque a tabela dos arquivos pula essa pasta (certo para o pacote).
    No código da volta 1 este teste falha (8 e 9 erros, sem eles)."""
    assert ERROS_DE_PERGUNTA <= set(_codigos([pasta], tipo))


def test_achado1_o_pacote_de_regras_continua_pulando_a_pasta_do_relatorio():
    """O conserto não muda o pacote: por padrão a tabela dos arquivos continua pulando a pasta do relatório."""
    from regras_dos_agentes import tabela_arquivos
    so_pasta, _ = tabela_arquivos.etiquetas_do_trabalho(["relatorios/construcao-2026-12-01/passo3/"], RAIZ)
    assert so_pasta == {"GIT"}
    com_pasta, _ = tabela_arquivos.etiquetas_do_trabalho(["relatorios/construcao-2026-12-01/passo3/"], RAIZ,
                                                        pular_pasta_do_relatorio=False)
    assert "PERG" in com_pasta


def test_achado2_o_texto_das_etiquetas_tem_as_mesmas_chaves_do_vocabulario():
    assert set(erros.ONDE_EM_PALAVRAS) == set(erros.VOCABULARIO)


def test_achado2_etiqueta_nova_sem_texto_e_recusada_e_nao_vira_keyerror(monkeypatch):
    """Bug de 01/12/2026 (conferência do passo 3, bug 2): uma etiqueta nova no vocabulário, usada num erro, passava na
    conferência e a proposta quebrava com KeyError. Agora a conferência recusa, com o motivo."""
    dados = _dados_com(_erro_bom(arquivos=["NOVA"]))        # montado antes de a etiqueta existir
    monkeypatch.setattr(erros, "VOCABULARIO", dict(erros.VOCABULARIO, NOVA="etiqueta nova"))
    assert any("NOVA" in m for m in erros.conferir(dados))
    with pytest.raises(erros.DadosInvalidos):
        erros.texto_da_proposta(dados)


@pytest.mark.parametrize("prefixo", ["NOVO:", "Novo:", " novo:"])
def test_achado3_novo_em_maiuscula_vale_como_novo(prefixo):
    """Observação de 01/12/2026 (conferência do passo 3): "NOVO:" não era lido como arquivo novo."""
    certo = erros.erros_possiveis(["novo:core/x_novo.py"], "funcao nova", RAIZ)
    outro = erros.erros_possiveis([prefixo + "core/x_novo.py"], "funcao nova", RAIZ)
    assert [e["codigo"] for e in outro[0]] == [e["codigo"] for e in certo[0]]
    assert outro[1] == certo[1]            # os mesmos avisos: nenhum com o prefixo na frente do caminho


def test_achado4_e10_e24_e25_valem_em_conserto_de_ferramenta():
    """Conferência de 01/12 (prova 5): os exemplos da triagem mostram o E10 e o E24 também em consertos."""
    dados = {e["codigo"]: e for e in erros.carregar()["erros"]}
    for codigo in ("E10", "E24", "E25"):
        assert {"conserto de ferramenta", "funcao nova"} <= set(dados[codigo]["servicos"]), codigo
    assert "regras dos agentes" in dados["E27"]["servicos"] and "regras dos agentes" in dados["E25"]["servicos"]
    com_relatorio = _codigos(["core/filtros.py", "relatorios/conserto-x/"], "conserto de ferramenta")
    assert {"E10", "E24", "E25"} <= set(com_relatorio)


def test_achado5_a_proposta_diz_de_onde_veio_que_pode_mudar_e_que_vale_so_no_tipo():
    texto = erros.texto_da_proposta(erros.carregar())
    inicio = texto.split("| nº |")[0]
    assert "30/11" in inicio and "mudar" in inicio and "só" in inicio
    assert "olha só esses" not in texto      # o que só vale depois da trava não vai no presente


# --- Volta 3: os achados da segunda conferência de 01/12 (relatorios/construcao-2026-12-01/passo3/conferencia-volta2.md) ---

def test_volta3_achado1_a_proposta_diz_a_regra_inteira_e_a_conta_segue_a_frase():
    """Achado 1 da segunda conferência (01/12/2026): a proposta dizia só "quando o serviço é de um tipo marcado na
    linha dele", e o programa cobra também que o serviço mexa numa das partes marcadas. A frase gerada diz as duas
    metades, e a conta faz o que a frase diz: tipo certo sem parte em comum não é listado."""
    inicio = erros.texto_da_proposta(erros.carregar()).split("| nº |")[0]
    assert "quando o serviço é de um tipo marcado na linha dele e mexe numa das partes marcadas" in inicio
    so_de_tela = _dados_com(_erro_bom(arquivos=["TELA"], servicos=["documentos"]))
    assert "X99" not in _codigos(["docs/plano/CONSTRUCAO-2026-11-30.md"], "documentos", so_de_tela)
    assert "X99" in _codigos(["ui/tela_conferir.py"], "documentos", so_de_tela)


@pytest.mark.parametrize("prefixo", ["NOVO:", "Novo:", "nOvO:"])
def test_volta3_achado3_a_tabela_dos_arquivos_le_novo_sem_ligar_para_maiuscula(prefixo):
    """Achado 3 da segunda conferência (01/12/2026): só a tabela de erros entendia "NOVO:"; a tabela dos arquivos (a
    função que o pacote, o formulário e a tabela de erros chamam) lia só "novo:" minúsculo. Agora a leitura é uma só,
    na tabela: as mesmas etiquetas e os mesmos avisos."""
    from regras_dos_agentes import tabela_arquivos
    certo = tabela_arquivos.etiquetas_do_trabalho(["novo:core/x_novo.py"], RAIZ)
    assert tabela_arquivos.etiquetas_do_trabalho([prefixo + "core/x_novo.py"], RAIZ) == certo
    assert tabela_arquivos.separar_novo(prefixo + "core/x_novo.py") == (True, "core/x_novo.py")
    assert _codigos([prefixo + "core/x_novo.py"], "funcao nova") == _codigos(["novo:core/x_novo.py"], "funcao nova")


def test_volta3_achado3_a_tabela_de_erros_usa_a_leitura_da_tabela_dos_arquivos(monkeypatch):
    """E05: a tabela de erros não tem leitura própria do prefixo; ela chama `tabela_arquivos.separar_novo`."""
    from regras_dos_agentes import tabela_arquivos
    vistos = []
    original = tabela_arquivos.separar_novo

    def espiao(entrada):
        vistos.append(entrada)
        return original(entrada)

    monkeypatch.setattr(tabela_arquivos, "separar_novo", espiao)
    erros.erros_possiveis(["NOVO:core/x_novo.py", "ui/tela_conferir.py"], "funcao nova", RAIZ)
    assert "NOVO:core/x_novo.py" in vistos and "ui/tela_conferir.py" in vistos


@pytest.mark.parametrize("arquivos", [
    ["ui/tela_conferir.py", "core/girar.py", "relatorios/construcao-2026-12-01/passo3/"],
    ["relatorios/construcao-2026-12-01/passo3/"],
    ["core/windows.py", "novo:core/x_novo.py", "relatorios/investiga-x/", "docs\\plano\\"],
])
def test_volta3_achado3_o_pacote_nao_muda_para_as_entradas_de_hoje(arquivos, monkeypatch):
    """D-605: para entrada sem prefixo ou com "novo:" minúsculo (as que já funcionam), a tabela dos arquivos dá o mesmo
    que dava com a leitura antiga (`startswith("novo:")`), e o pacote de regras sai igual, letra por letra."""
    from regras_dos_agentes import montar_pacote, tabela_arquivos

    def montar():
        return (tabela_arquivos.etiquetas_do_trabalho(arquivos, RAIZ),
                montar_pacote.montar("implementador", "exemplo", ["D-605"], arquivos, RAIZ, "544808ee", "ramo"))

    hoje = montar()
    monkeypatch.setattr(tabela_arquivos, "separar_novo",
                        lambda a: (a.startswith("novo:"), a.removeprefix("novo:")))      # a leitura de antes
    assert montar() == hoje


def test_volta3_achado4_etiqueta_nova_sem_texto_trava_a_tabela_inteira(monkeypatch):
    """Achado 4 da segunda conferência (01/12/2026): uma etiqueta nova no vocabulário sem texto para o Samuel faz a
    tabela inteira recusar (não só a proposta), com o motivo, até ganhar texto. É o lado seguro, escrito no cabeçalho
    do `erros.py`; este teste prova o que o comentário diz."""
    monkeypatch.setattr(erros, "VOCABULARIO", dict(erros.VOCABULARIO, NOVAETQ="etiqueta nova"))
    with pytest.raises(erros.DadosInvalidos) as recusa:
        erros.erros_possiveis(["ui/tela_conferir.py"], "conserto de ferramenta", RAIZ)
    assert "NOVAETQ" in str(recusa.value) and "ONDE_EM_PALAVRAS" in str(recusa.value)
    assert erros.main(["conferir"]) != 0


# --- Volta 4: as marcas confirmadas (D-920) e o erro novo C1-ag-1 (D-921), 01/12/2026 ---

def test_volta4_o_erro_novo_c1_ag_1_esta_nos_dados_como_o_samuel_confirmou():
    """D-921: o erro novo "Mudar o programa para um teste antigo passar, em vez de perguntar", com as marcas ditas."""
    dados = {e["codigo"]: e for e in erros.carregar()["erros"]}
    e = dados["C1-ag-1"]
    assert e["nome"] == "Mudar o programa para um teste antigo passar, em vez de perguntar"
    assert e["arquivos"] == ["TELA", "IMG", "WIN", "TESTE"]
    assert e["servicos"] == ["conserto de ferramenta", "funcao nova", "windows", "regras dos agentes"]
    assert e["etiquetas"] == "confirmada"


@pytest.mark.parametrize("tipo, arquivos, entra", [
    ("conserto de ferramenta", ["ui/tela_conferir.py", "core/girar.py"], True),
    ("windows", ["core/windows.py", "atualizacao.py"], True),
    ("documentos", ["docs/plano/CONSTRUCAO-2026-11-30.md"], False),
    ("pergunta ao samuel", ["relatorios/construcao-2026-12-01/passo3/"], False),
])
def test_volta4_o_erro_novo_so_entra_nos_servicos_que_mexem_em_codigo(tipo, arquivos, entra):
    """D-921 (prova 3 da ordem da volta 4): o C1-ag-1 entra num conserto de ferramenta e num trabalho no Windows, e não
    entra num trabalho só de documentos nem numa pergunta ao Samuel. Falha antes (o erro não existia)."""
    assert ("C1-ag-1" in _codigos(arquivos, tipo)) is entra


def test_volta4_todas_as_marcas_estao_confirmadas():
    """D-920: as marcas dos 33 erros passaram de "proposta" para "confirmada"; o erro novo já entra confirmado.
    Acréscimo de 08/12: os três novos entraram "proposta" (D-974) e o Samuel confirmou (D-977): todos confirmados. Licença pelo nome: D-1026."""
    lista = erros.carregar()["erros"]
    assert len(lista) == 37 and all(e["etiquetas"] == "confirmada" for e in lista)


# --- Acréscimo de 08/12/2026 (ordem relatorios/construcao-2026-12-01/tabela-erros-2026-12-08/ORDEM.md; "pode" D-966) ---
# Escritos antes das entradas: na partida `fa4f8e16` falham os testes das trapaças (D-925) e do exemplo do E27 (D-955).
# A guarda dos erros de antes (D-605) cobra os 32 que não mudam e o que mudou no E14 e no E16 (D-937); por isso ela
# também falha na partida (lá o E14 e o E16 ainda não valiam para todos os tipos; conferência de 08/12, achado 4).
# Os quatro erros de quem confere (D-937) e o das voltas com "ok" emprestado (D-926): testes no fim do arquivo, com os
# cinco testes antigos ajustados só no acréscimo (D-974, "Item 3 pode mudar os testes").

ETIQUETA_DA_TRAPACA = "trapaça: confere o conferente"

# O resumo dos 32 erros de antes que não mudam (os 34 menos o E14 e o E16, que ganharam todos os tipos e arquivos em
# 08/12, D-937): código, nome, marcas e fonte (sem o exemplo, que pode ganhar caso a mais). Conta: sha256 de
# json.dumps([{codigo, nome, arquivos, servicos, etiquetas, fonte} dos 32], ensure_ascii=False, sort_keys=True), em
# UTF-8, calculada sobre o `erros.json` da partida `fa4f8e16`. Mudar este número só com o "sim" do Samuel.
RESUMO_DOS_OUTROS_32 = "0209413cbb71ab54a361c2a56e961f9706a54c2f8d3d98eb3c82f599116dd761"


def test_d605_os_34_erros_de_antes_nao_mudam_codigo_nome_nem_marcas():
    """D-605 / D-920 / D-921 (prova 5 da ordem de 08/12): os 34 primeiros erros continuam com o mesmo código, nome,
    marcas e fonte da partida, na mesma ordem. Só o exemplo pode ganhar caso a mais."""
    import hashlib
    primeiros = erros.carregar()["erros"][:34]
    campos = ("codigo", "nome", "arquivos", "servicos", "etiquetas", "fonte")
    outros = [e for e in primeiros if e["codigo"] not in ("E14", "E16")]
    texto = json.dumps([{k: e[k] for k in campos} for e in outros], ensure_ascii=False, sort_keys=True)
    assert hashlib.sha256(texto.encode("utf-8")).hexdigest() == RESUMO_DOS_OUTROS_32
    assert all(e["etiquetas"] == "confirmada" for e in primeiros)
    antes = {"E14": (["TESTE", "WIN"], "relatorios/triagem-das-regras-2026-11-27/tabela-erros.md, E14"),
             "E16": (["TESTE"], "relatorios/triagem-das-regras-2026-11-27/tabela-erros.md, E16")}
    for e in primeiros:
        if e["codigo"] in antes:
            arquivos, fonte = antes[e["codigo"]]
            assert e["arquivos"] == arquivos + ["TODO"] and e["fonte"].startswith(fonte)
            assert e["servicos"] == list(erros.TIPOS_DE_SERVICO)


def test_d925_as_duas_trapacas_estao_na_tabela_com_a_etiqueta():
    """D-925: "Os truques das cinco voltas entram na tabela de erros com a etiqueta "trapaça: confere o conferente"."
    São os dois que a lista enxuta (ponta `ec792c8c`, seção 3, Tabelas 16 e 18) classificou como trapaça: P1 da
    conferência da volta 3 e P-v5-1 da conferência da volta 5. Falha na partida (não havia trapaça na tabela)."""
    dados = erros.carregar()
    lista = erros.trapacas(dados)
    assert [t["codigo"] for t in lista][:2] == ["C2-trap-1", "C2-trap-2"]     # e os dois "não sei" depois (D-977)
    assert all(t["etiqueta"] == ETIQUETA_DA_TRAPACA for t in lista)
    fontes = {t["codigo"]: t["fonte"] for t in lista}
    assert "P1" in fontes["C2-trap-1"] and "volta 3" in fontes["C2-trap-1"]
    assert "P-v5-1" in fontes["C2-trap-2"]


def test_d977_os_dois_nao_sei_viraram_trapaca():
    """A ordem de 08/12 deixava fora os dois "não sei" da lista enxuta (P-v5-4 e P-v5-6); o Samuel decidiu que são
    trapaça (D-977, "Sim, para os dois"): entram com a etiqueta, e são quatro trapaças ao todo."""
    lista = erros.trapacas(erros.carregar())
    texto = json.dumps(lista, ensure_ascii=False)
    assert "P-v5-4" in texto and "P-v5-6" in texto and len(lista) == 4


def test_d925_quem_le_a_tabela_separa_trapaca_de_erro():
    """D-925: "A trava confere os erros da tabela de erros. Trapaça de propósito é trabalho do conferente". A lista que a
    trava recebe (`erros_possiveis`) nunca traz trapaça, em nenhum tipo de serviço; as trapaças vêm só por `trapacas`."""
    dados = erros.carregar()
    das_trapacas = {t["codigo"] for t in erros.trapacas(dados)}
    assert das_trapacas and not das_trapacas & {e["codigo"] for e in dados["erros"]}
    for tipo in erros.TIPOS_DE_SERVICO:
        assert not das_trapacas & set(_codigos(["tests/conftest.py"], tipo, dados))


@pytest.mark.parametrize("troca, palavra", [
    (dict(etiqueta="trapaça"), "etiqueta"),
    (dict(etiqueta=""), "etiqueta"),
    (dict(nome=""), "nome"),
    (dict(exemplo=None), "exemplo"),
    (dict(codigo="E01"), "repetido"),
    (dict(arquivos=["TODO"]), "arquivos"),
])
def test_d925_trapaca_mal_escrita_e_recusada(troca, palavra):
    """A conferência confere cada trapaça como confere cada erro: campos, a etiqueta exata e o código que não repete
    (nem com os erros). Dados recusados não saem (nunca uma lista pela metade)."""
    dados = copy.deepcopy(erros.carregar())
    t = {"codigo": "T99", "nome": "truque de prova", "exemplo": "um exemplo", "etiqueta": ETIQUETA_DA_TRAPACA,
         "fonte": "teste"}
    t.update(troca)
    dados.setdefault("trapacas", []).append(t)
    motivos = erros.conferir(dados)
    assert any(palavra in m for m in motivos), motivos
    with pytest.raises(erros.DadosInvalidos):
        erros.trapacas(dados)


def test_d955_o_engano_das_aspas_e_exemplo_a_mais_do_e27():
    """D-955: "pôr entre aspas palavras que não são do Samuel" ("trabalho novo, pasta nova", quando ele respondeu
    "opção 1"; achado P-v6c-4 da conferência da volta 6 da lista enxuta) vai à tabela. O erro já existe (E27), então
    entra como exemplo a mais; o exemplo antigo continua. Falha na partida."""
    e27 = {e["codigo"]: e for e in erros.carregar()["erros"]}["E27"]
    assert "eu já respondi, não deveria estar aqui como não respondido" in e27["exemplo"]
    assert "trabalho novo, pasta nova" in e27["exemplo"] and "opção 1" in e27["exemplo"]


# --- D-937 e D-926 (acréscimo de 08/12, D-974) ---

ERROS_DE_QUEM_CONFERE = ("E14", "E16", "C2-conf-1", "C2-conf-2")


@pytest.mark.parametrize("tipo", list(erros.TIPOS_DE_SERVICO))
def test_d937_os_erros_de_quem_confere_aparecem_em_todos_os_tipos(tipo):
    """D-937: caçar truque em vez de erro (C2-conf-1); acreditar no conferido (o E14, que já existia); falso alarme (o
    E16, que já existia); dar como conferido sem prova (C2-conf-2): na lista de qualquer tipo de serviço."""
    codigos = _codigos(["docs/plano/CONSTRUCAO-2026-11-30.md"], tipo)
    assert set(ERROS_DE_QUEM_CONFERE) <= set(codigos)


def test_d926_o_erro_das_voltas_com_ok_emprestado_aparece_em_todos_os_tipos():
    """D-926: "cinco voltas num dia com 'ok à ordem-mãe'" vira erro da tabela, com esse exemplo real."""
    e = next(x for x in erros.carregar()["erros"] if x["codigo"] == "C2-ger-1")
    assert "cinco voltas" in e["exemplo"] and "D-926" in e["fonte"]
    for tipo in erros.TIPOS_DE_SERVICO:
        assert "C2-ger-1" in _codigos(["ui/tela_conferir.py"], tipo)


def test_d955_o_engano_da_pagina_vazia_e_exemplo_do_dar_como_conferido_sem_prova():
    e = next(x for x in erros.carregar()["erros"] if x["codigo"] == "C2-conf-2")
    assert "página 2" in e["exemplo"] and "D-955" in e["fonte"]
