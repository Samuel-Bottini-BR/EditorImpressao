"""As provas da volta 2 da trava da ordem de serviço (passo 2 da construção; conferência de 01/12/2026, `5a4dca80`).

A conferência (`relatorios/construcao-2026-12-01/passo2/conferencia.md`) deu "NÃO ESTÁ PRONTO" com 2 graves, 8 médios
e 4 pequenos. Cada teste aqui cita o achado (G1, G2, M1 a M7, P1 a P3) e foi rodado contra o código de `5a4dca80`
(cópia tirada com `git archive`, fora do repositório): os que dizem "falhava antes" falharam lá; o resultado está no
ONDE-PAREI do passo 2, seção "Volta 2", "Entrega".

Tudo roda no repositório de prova DE VERDADE de `tests/test_ordem.py` (`Prova`: git de verdade, cópias de trabalho de
verdade, o Livro e os papéis do projeto). As respostas da gerente (01/12) que viraram regra: o "sim" cita o caminho
inteiro da ordem no Livro (P-A); a ordem fica aberta até a linha "**Fechada:** <data> — commit <número>", conferida no
git (P-B); "Não se aplica" só com ":" e o motivo (P-C); o arquivo citado conta se existir na cópia, no ramo ou na pasta
principal (P-D); frase do CLAUDE.md não vale como decisão do Livro (M2).

Volta 4 (D-923, campos de forma fixa): as ordens estão no formato novo e o ajudante roda o `montar` e o `fechar`. Os
testes daqui que liam texto livre (as aspas das Decisões, a linha "Fechada" escrita à mão, o Fora em prosa) mudaram
porque o formato mudou, não para a trava passar; cada um diz "MUDOU NA VOLTA 4" e o porquê, e a lista está no
ONDE-PAREI do passo 2, "# Volta 4", "Os testes que mudam".
"""

from __future__ import annotations

import copy
import inspect
import json
import re
import shutil

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes import formulario, ordem
from regras_dos_agentes.livro import VERSAO_DE_TESTE
from tests.test_ordem import BASES, CERTA, PASTA, PROVAS, Prova, _outra, _recusas
from tests.test_ordem_resumo import RELATORIO, RAIZ, URL, _aba_certa, _com_relatorio


@pytest.fixture
def prova(tmp_path):
    return Prova(tmp_path, list(BASES.values()))


def _fechar(prova: Prova, caminho, commit: str) -> None:
    """Uma última linha "Fechada" escrita à mão (sem o `fechar`): a trava tem de conferir no git ao ler."""
    prova.escrever_fechada(caminho, commit)


# ----------------------------------------------------------------------------------------------------------------------
# G1 — duas ordens com o mesmo arquivo nunca passam juntas (a regra de "ordem aberta")
# ----------------------------------------------------------------------------------------------------------------------

def test_g1_ramo_sem_commit_continua_aberto_depois_que_o_ramo_unico_anda(prova):
    """G1 (grave), o caso da conferência: a ordem A abriu (ramo criado, ainda sem commit); a gerente grava qualquer coisa
    no ramo único; a ordem B com o mesmo arquivo tem de ser recusada. Falhava antes: A contava como "fechada"."""
    prova.gravar("ORDEM-a.md", _outra("ramo-a", "- `novo:regras_dos_agentes/exemplo.py`"))
    prova.r.escrever("anotacao-da-gerente.txt", "a gerente grava no ramo único\n")
    prova.r.commit("a gerente grava no ramo único")
    r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", "- `novo:regras_dos_agentes/exemplo.py`")))
    assert "arquivo em comum com a ordem aberta relatorios/construcao-2026-12-01/ORDEM-a.md" in _recusas(r), _recusas(r)


def test_g1_juntada_sem_a_linha_fechada_continua_aberta(prova):
    """G1: o ramo da A foi juntado, mas ninguém fechou a ordem: ela continua aberta (resposta P-B: "Ordem sem esse campo
    = aberta"). Falhava antes: "o ramo já entrou no ramo único" fechava sozinho."""
    a = prova.gravar("ORDEM-a.md", _outra("ramo-a", "- `novo:regras_dos_agentes/exemplo.py`"))
    prova.gravadas.pop(a)                      # a junção abaixo NÃO fecha a ordem (a gerente esqueceu a linha)
    prova.juntar("ramo-a")
    r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", "- `novo:regras_dos_agentes/exemplo.py`")))
    assert "arquivo em comum" in _recusas(r) and "não tem a linha **Fechada:**" in _recusas(r), _recusas(r)


def test_g1_fechada_com_o_commit_da_juncao_nao_conta(prova):
    """G1: juntada e fechada com o commit da junção (conferido no git): a B passa."""
    prova.gravar("ORDEM-a.md", _outra("ramo-a", "- `novo:regras_dos_agentes/exemplo.py`"))
    prova.juntar("ramo-a")                     # o ajudante escreve a linha "Fechada" com o commit da junção
    r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", "- `novo:regras_dos_agentes/exemplo.py`")))
    assert r.passou, _recusas(r)


def test_g1_linha_fechada_que_o_git_nao_confirma_nao_fecha(prova):
    """G1: a linha "Fechada" só vale se o git confirma (§11.12: nada dá como feito o que não conferiu)."""
    a = prova.gravar("ORDEM-a.md", _outra("ramo-a", "- `novo:regras_dos_agentes/exemplo.py`"))
    copia = prova.copia("ramo-a")
    (copia / "trabalho.txt").write_text("feito\n", encoding="utf-8")
    git.commit_de_tudo(copia, "trabalho")
    do_ramo = git.commit_completo(copia, "HEAD")
    original = a.read_text(encoding="utf-8")
    # MUDOU NA VOLTA 4: a linha "Fechada" tem o número inteiro do commit (o formato único do `fechar`); o commit que
    # não existe é um número inteiro inventado.
    casos = {"deadbeef00" + "0" * 30: "não existe",
             do_ramo: "não está no ramo único"}           # o commit do ramo, que não foi juntado
    for commit, motivo in casos.items():
        a.write_text(original, encoding="utf-8")
        _fechar(prova, a, commit)
        r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", "- `novo:regras_dos_agentes/exemplo.py`")))
        assert "arquivo em comum" in _recusas(r) and motivo in _recusas(r), (commit, _recusas(r))
    # Fechada com a junção certa, mas o ramo andou depois: aberta de novo.
    a.write_text(original, encoding="utf-8")
    prova.juntar("ramo-a")
    (copia / "depois.txt").write_text("mais trabalho\n", encoding="utf-8")
    git.commit_de_tudo(copia, "mais trabalho depois de fechar")
    r = ordem.conferir(prova.gravar("ORDEM-c.md", _outra("ramo-c", "- `novo:regras_dos_agentes/exemplo.py`")))
    assert "andou depois do commit" in _recusas(r), _recusas(r)


def test_g1_juncao_sem_commit_de_juncao(prova):
    """G1: o ramo entrou no ramo único sem commit de junção (avançou a ponta; foi assim a junção de 30/11). Sem a linha:
    aberta; com a linha e o commit do ramo: fechada."""
    a = prova.gravar("ORDEM-a.md", _outra("ramo-a", "- `novo:regras_dos_agentes/exemplo.py`"))
    copia = prova.copia("ramo-a")
    (copia / "trabalho.txt").write_text("feito\n", encoding="utf-8")
    git.commit_de_tudo(copia, "trabalho")
    git._rodar_para_escrever(prova.r.raiz, "merge", "-q", "--ff-only", "ramo-a")
    r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", "- `novo:regras_dos_agentes/exemplo.py`")))
    assert "arquivo em comum" in _recusas(r), _recusas(r)
    _fechar(prova, a, git.commit_completo(copia, "HEAD"))
    r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", "- `novo:regras_dos_agentes/exemplo.py`")))
    assert r.passou, _recusas(r)


def test_g1_ordem_feita_no_proprio_ramo_unico(prova):
    """G1: ordem cujo ramo é o próprio ramo único (as duas da junção de 30/11): aberta sem a linha (hoje uma delas barra
    toda ordem na pasta principal); fechada com ela, mesmo depois de o ramo único andar."""
    a = prova.gravar("ORDEM-a.md", _outra(VERSAO_DE_TESTE, "- `novo:regras_dos_agentes/exemplo.py`"),
                     ramo_da_copia="copia-da-a")
    r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", "- `novo:regras_dos_agentes/exemplo.py`")))
    assert "arquivo em comum" in _recusas(r), _recusas(r)
    _fechar(prova, a, git.commit_completo(prova.r.raiz, VERSAO_DE_TESTE))
    prova.r.escrever("depois.txt", "o ramo único andou\n")
    prova.r.commit("o ramo único andou")
    r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", "- `novo:regras_dos_agentes/exemplo.py`")))
    assert r.passou, _recusas(r)


def test_g1_o_remendo_da_mesma_ponta_saiu():
    """G1: a regra antiga ("fechada = o ramo já entrou") e o remendo da "mesma ponta" não existem mais."""
    fonte = inspect.getsource(ordem.ordens_abertas)
    assert "mesma_ponta" not in fonte and "e_ancestral" not in fonte
    assert "fechamento(" in fonte


# ----------------------------------------------------------------------------------------------------------------------
# G2 — os arquivos citados contam onde vão existir: a cópia, o ramo ou a pasta principal
# ----------------------------------------------------------------------------------------------------------------------

CONFERENCIAS = sorted((PROVAS / "conferencias").glob("ORDEM-*.md"))
# Os arquivos que as ordens de conferência citam e que, em 01/12, só existiam no ramo conferido (não na pasta principal).
SO_NO_RAMO = {
    "passo1-porteiro-2026-12-01": ["ganchos/trava_dos_donos.py", "tests/test_porteiro_liga.py",
                                   "regras_dos_agentes/trava_no_commit.py"],
    "passo2-trava-2026-12-01": ["regras_dos_agentes/ordem.py", "tests/test_ordem.py", "tests/test_ordem_resumo.py",
                                "tests/ordens_de_prova/ordem-certa.md", ".claude/settings.json"],
    "passo3-erros-2026-12-01": ["regras_dos_agentes/erros.py", "regras_dos_agentes/erros.json", "tests/test_erros.py"],
    "quadro-central-2026-12-01": ["tests/test_para_a_central.py"],
}


HISTORICAS = sorted((PROVAS / "historicas").glob("ORDEM-*.md"))


def _prova_das_conferencias(tmp_path) -> Prova:
    """O repositório de prova como em 01/12: o ramo único SEM os arquivos dos ramos; cada ramo COM os dele; as ordens-mãe
    abertas, no formato novo (as cópias ajustadas de `historicas/`, no lugar das originais que a prova copiou)."""
    p = Prova(tmp_path, [c.read_text(encoding="utf-8") for c in CONFERENCIAS + HISTORICAS])
    for arquivos in SO_NO_RAMO.values():
        for a in arquivos:
            alvo = p.r.raiz / a
            if alvo.is_file():
                alvo.unlink()
    shutil.rmtree(p.r.raiz / "tests" / "ordens_de_prova", ignore_errors=True)
    p.r.commit("o ramo único não tem os arquivos dos ramos")
    for ramo, arquivos in SO_NO_RAMO.items():
        c = p.copia(ramo)
        for a in arquivos:
            (c / a).parent.mkdir(parents=True, exist_ok=True)
            (c / a).write_text("arquivo do ramo\n", encoding="utf-8")
        git.commit_de_tudo(c, f"os arquivos do ramo {ramo}")
    for h in HISTORICAS:
        pasta = "relatorios/juncao-dos-ramos-2026-11-30" if "juncao" in h.name else PASTA
        p.gravar(h.name, h.read_text(encoding="utf-8"), pasta)
    return p


def test_g2_as_conferencias_de_hoje_no_formato_novo_passam(tmp_path):
    """G2 (grave): as 7 ordens de conferência de 01/12, no formato novo (cópias ajustadas, com a nota no topo), passam:
    os arquivos que só existem no ramo conferido contam. Falhava antes: "Guia de leitura: regras_dos_agentes/ordem.py
    não existe" (procurava só na pasta principal)."""
    p = _prova_das_conferencias(tmp_path)
    for arquivos in SO_NO_RAMO.values():
        for a in arquivos:
            assert not (p.r.raiz / a).exists(), f"{a} não devia estar na pasta principal de prova"
    assert len(CONFERENCIAS) == 7
    for c in CONFERENCIAS:
        r = ordem.conferir(p.gravar(c.name, c.read_text(encoding="utf-8")))
        assert r.passou, f"{c.name}:\n{_recusas(r)}"


def test_g2_arquivo_que_nao_existe_em_lugar_nenhum_continua_recusado(tmp_path):
    """G2: o que não existe nem na cópia, nem no ramo, nem na pasta principal continua recusado."""
    p = _prova_das_conferencias(tmp_path)
    texto = (PROVAS / "conferencias" / "ORDEM-conferencia-passo2.md").read_text(encoding="utf-8")
    texto = texto.replace("- `regras_dos_agentes/ordem.py`", "- `regras_dos_agentes/nao_existe.py`")  # volta 4: um por linha
    r = ordem.conferir(p.gravar("ORDEM-conferencia-passo2.md", texto))
    assert "Guia de leitura: regras_dos_agentes/nao_existe.py não existe" in _recusas(r), _recusas(r)


def test_g2_arquivo_so_na_pasta_principal_conta(prova):
    """G2 (resposta P-D): um documento da gerente que só está na pasta principal (gravado depois de o ramo sair) conta."""
    prova.copia("prova-2026-12-01")
    prova.r.escrever("relatorios/construcao-2026-12-01/nota-da-volta.md", "a nota da volta\n")
    prova.r.commit("a gerente grava a ordem da volta no ramo único")
    # MUDOU NA VOLTA 4: o Guia é um caminho por linha; e o documento da gerente não se chama ORDEM-*.md (todo arquivo
    # com esse nome em relatorios/ é uma ordem, escolha 7, e um que não está na forma barra as outras).
    texto = BASES[CERTA].replace("- `docs/plano/CONSTRUCAO-2026-11-30.md`",
                                 "- `relatorios/construcao-2026-12-01/nota-da-volta.md`")
    assert texto != BASES[CERTA]
    r = ordem.conferir(prova.gravar("ORDEM-prova.md", texto))
    assert r.passou, _recusas(r)


# ----------------------------------------------------------------------------------------------------------------------
# M1 — pasta sem a barra final e maiúscula trocada
# ----------------------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("dentro", ["- `regras_dos_agentes`", "- `novo:Regras_dos_agentes/exemplo.py`",
                                    "- `REGRAS_DOS_AGENTES/`"], ids=["sem-barra", "maiuscula", "pasta-maiuscula"])
def test_m1_pasta_sem_barra_e_maiuscula_contam_como_em_comum(prova, dentro):
    """M1: no Windows, `regras_dos_agentes` (sem a barra) e `Regras_dos_agentes/exemplo.py` são o mesmo lugar que
    `regras_dos_agentes/exemplo.py`. Falhava antes (sem barra e maiúscula passavam)."""
    prova.gravar("ORDEM-a.md", _outra("ramo-a", "- `novo:regras_dos_agentes/exemplo.py`"))
    r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", dentro)))
    assert "arquivo em comum" in _recusas(r), _recusas(r)


def test_m1_entrega_com_pasta_sem_barra(prova):
    """M1, o mesmo lugar único na entrega: Dentro `regras_dos_agentes` (sem barra) cobre `regras_dos_agentes/x.py`.
    Falhava antes (recusa à toa: "mexeu em regras_dos_agentes/x.py, que está fora do Dentro")."""
    texto = BASES[CERTA].replace("- `novo:regras_dos_agentes/exemplo.py`", "- `regras_dos_agentes`")
    caminho = prova.gravar("ORDEM-prova.md", texto)
    copia = prova.copia("prova-2026-12-01")
    (copia / "regras_dos_agentes").mkdir(exist_ok=True)
    (copia / "regras_dos_agentes" / "x.py").write_text("X = 1\n", encoding="utf-8")
    git.commit_de_tudo(copia, "dentro do Dentro")
    r = ordem.conferir_entrega(caminho)
    assert r.passou, _recusas(r)


# ----------------------------------------------------------------------------------------------------------------------
# M2 — as palavras do Samuel conferidas também em parágrafo; as aspas lidas aos pares
# ----------------------------------------------------------------------------------------------------------------------

ITEM_D891 = "- D-891"


def _montada(prova: Prova, nome: str = "ORDEM-prova.md"):
    """A ordem certa, gravada e montada (as palavras do Samuel escritas pelo `montar`)."""
    caminho = prova.gravar(nome, BASES[CERTA])
    assert ordem.conferir(caminho).passou
    return caminho


def test_m2_palavras_trocadas_em_paragrafo_sao_recusadas(prova):
    """M2: a mesma troca que era recusada num item ("não tiverem" → "tiverem", sentido invertido), agora nas palavras
    que o `montar` escreveu, e um parágrafo nas Decisões. MUDOU NA VOLTA 4 (D-923): as palavras do Samuel só entram ao
    lado do número, escritas pelo `montar`; parágrafo nas Decisões não é forma aceita."""
    caminho = _montada(prova)
    prova.trocar(caminho, "não tiverem arquivo em comum", "tiverem arquivo em comum")
    assert "as palavras ao lado de D-891 não são as da linha do Livro" in _recusas(ordem.conferir(caminho))
    caminho = _montada(prova, "ORDEM-paragrafo.md")
    prova.trocar(caminho, "\n\n## O que já está escolhido",
                 "\nD-891 (plano 2.3): Só se as listas Dentro tiverem arquivo em comum.\n\n## O que já está escolhido")
    assert "não está na forma \"- D-nnn\"" in _recusas(ordem.conferir(caminho))


def test_m2_texto_entre_duas_citacoes_nao_e_citacao(prova):
    """M2, segunda causa (o falso alarme): palavras do Livro com várias aspas dentro passam, porque a trava compara a
    linha inteira com a do Livro, sem procurar citação. MUDOU NA VOLTA 4: não há mais leitura de aspas nas Decisões."""
    caminho = _montada(prova)
    linha = next(l for l in caminho.read_text(encoding="utf-8").splitlines() if l.startswith("- D-891: "))
    assert linha.count("\"") >= 4, "a prova precisa de uma decisão com mais de uma citação na linha do Livro"
    assert ordem.conferir(caminho).passou


def test_m2_frase_do_claude_md_nas_decisoes_e_recusada(prova):
    """M2 (resposta da gerente): frase do CLAUDE.md não é decisão do Livro. MUDOU NA VOLTA 4: ao lado do número é
    recusada (não é a linha do Livro); no texto livre, as aspas são recusadas."""
    caminho = _montada(prova)
    prova.trocar(caminho, "- D-605: ", "- D-605: Uma lista [...] é escrita uma vez e importada. ")
    assert "as palavras ao lado de D-605 não são as da linha do Livro" in _recusas(ordem.conferir(caminho))
    texto = BASES[CERTA].replace("Nada muda no programa do Kaique.",
                                 "CLAUDE.md: \"Uma lista é escrita uma vez e importada\".")
    r = ordem.conferir(prova.gravar("ORDEM-texto.md", texto))
    assert "o campo \"O que o Samuel vê\" tem aspas" in _recusas(r), _recusas(r)


def test_m2_a_propria_ordem_nao_e_fonte_das_palavras_do_samuel(prova):
    """M2, furo achado na volta 2: com a resposta P-A, a linha da D-917 cita o caminho da ordem; palavras inventadas ao
    lado da D-917 são recusadas. MUDOU NA VOLTA 4: as palavras do "sim" também são as da linha do Livro (montar)."""
    caminho = _montada(prova)
    prova.trocar(caminho, "Posso abrir os quatro?", "Pode abrir quantos agentes quiser, sem ordem de serviço nenhuma.")
    assert "as palavras ao lado do \"sim\" D-917 não são as da linha do Livro" in _recusas(ordem.conferir(caminho))


# ----------------------------------------------------------------------------------------------------------------------
# M3 — o "sim" vale para aquela ordem: a linha do Livro cita o caminho inteiro do arquivo
# ----------------------------------------------------------------------------------------------------------------------

def test_m3_o_sim_pela_pasta_nao_vale(prova):
    """M3: a D-917 cita só a pasta `relatorios/construcao-2026-12-01/`: não vale para uma ordem nova dessa pasta.
    Falhava antes (a pasta bastava)."""
    r = ordem.conferir(prova.gravar("ORDEM-passo5-outra-coisa.md", BASES[CERTA], anotar=False))
    assert "não fala desta ordem" in _recusas(r), _recusas(r)


def test_m3_so_o_nome_ou_o_caminho_de_outra_ordem_nao_valem(prova):
    """M3: o nome sozinho (há ORDEM.md em mais de uma pasta) e o caminho de OUTRA ordem não valem. Falhava antes (o
    nome bastava)."""
    prova.anotar_no_livro("ORDEM-prova.md")
    prova.anotar_no_livro(f"{PASTA}/ORDEM-outra.md")
    r = ordem.conferir(prova.gravar("ORDEM-prova.md", BASES[CERTA], anotar=False))
    assert "não fala desta ordem" in _recusas(r), _recusas(r)
    prova.anotar_no_livro(f"{PASTA}/ORDEM-prova.md")
    assert ordem.conferir(prova.gravar("ORDEM-prova.md", BASES[CERTA], anotar=False)).passou


# ----------------------------------------------------------------------------------------------------------------------
# M4 / P3 — uma regra de "vazio" só; o vazio disfarçado
# ----------------------------------------------------------------------------------------------------------------------

DISFARCES = ["Ver acima.", "A fazer.", "Idem.", "pendente", "(vazio)", "Pendente.", "(a fazer)", "Vazio", "a definir"]


@pytest.mark.parametrize("disfarce", DISFARCES)
def test_m4_vazio_disfarcado_conta_como_vazio(prova, disfarce):
    """M4: estes passavam como preenchidos (na entrega e na ordem). Falhavam antes os cinco da conferência."""
    assert formulario.vazio(disfarce)
    assert formulario.vazio(f"- {disfarce}")
    texto = BASES[CERTA].replace("- `core/`\n- `ui/`\n- D-605", disfarce)    # volta 4: o Fora é uma lista
    r = ordem.conferir(prova.gravar("ORDEM-prova.md", texto))
    assert "o campo \"Fora\" está vazio" in _recusas(r), _recusas(r)


def test_m4_o_que_tem_resposta_continua_preenchido():
    """M4, o vizinho do outro lado (E16): frase de verdade que começa com essas palavras não é vazio."""
    for texto in ("Ver acima a lista do passo 1 e os três arquivos dele.", "A fazer depois da junção: ligar o gancho.",
                  "Pendente de resposta do Samuel: a pergunta P-B.", "Não se aplica: é conferência, não conserto."):
        assert not formulario.vazio(texto), texto


def test_p3_nao_se_aplica_so_vale_com_dois_pontos_e_a_regra_e_uma_so():
    """P3 (resposta P-C): uma regra só, a do formulário; "Não se aplica (motivo)" não vale mais (era a segunda regra,
    `ordem._vazio`, que saiu); "Não se aplica: motivo" vale. Falhava antes (a trava tinha a sua regra)."""
    assert not hasattr(ordem, "_vazio")
    assert formulario.vazio("Não se aplica (não é conserto de raiz).")
    assert not formulario.vazio("Não se aplica: não é conserto de raiz.")
    assert "formulario.vazio(" in inspect.getsource(ordem)


# ----------------------------------------------------------------------------------------------------------------------
# M5 e P2 — a entrega
# ----------------------------------------------------------------------------------------------------------------------

def test_m5_mexer_na_ordem_de_outro_ou_no_onde_parei_de_outro_passo_e_recusado(prova):
    """M5: a pasta das ordens não fica mais liberada; só o Dentro libera. Falhava antes (os dois passavam)."""
    caminho = prova.gravar("ORDEM-prova.md", BASES[CERTA])
    copia = prova.copia("prova-2026-12-01")
    (copia / PASTA / "passo1").mkdir(parents=True, exist_ok=True)
    (copia / PASTA / "passo1" / "ONDE-PAREI.md").write_text("mexido por outro\n", encoding="utf-8")
    (copia / PASTA / "ORDEM-outra.md").write_text("mexida por outro\n", encoding="utf-8")
    git.commit_de_tudo(copia, "fora do Dentro, na pasta das ordens")
    recusas = _recusas(ordem.conferir_entrega(caminho))
    assert f"mexeu em {PASTA}/passo1/ONDE-PAREI.md" in recusas and f"mexeu em {PASTA}/ORDEM-outra.md" in recusas, recusas


def test_p2_arquivo_mudado_e_nao_guardado_e_recusado(prova):
    """P2: a entrega vê também o que não foi guardado em commit. Falhava antes (não era visto)."""
    caminho = prova.gravar("ORDEM-prova.md", BASES[CERTA])
    copia = prova.copia("prova-2026-12-01")
    (copia / "core").mkdir(exist_ok=True)
    (copia / "core" / "filtros.py").write_text("# mexido e não guardado\n", encoding="utf-8")
    recusas = _recusas(ordem.conferir_entrega(caminho))
    assert "guarde tudo antes de entregar: core/filtros.py" in recusas, recusas


# ----------------------------------------------------------------------------------------------------------------------
# M6 e P1 — a gravação na Central
# ----------------------------------------------------------------------------------------------------------------------

def _gravacao(acao: str, **dados) -> str:
    entrada = {"action": acao, "url": URL, "collection": "conferencias", "doc_id": "juncao-inventario", **dados}
    return json.dumps({"hook_event_name": "PreToolUse", "tool_name": "ArtifactData", "tool_input": entrada})


def test_m6_update_so_das_perguntas_passa_e_do_resumo_barra():
    """M6 (volta 2): um `update` de uma aba que não mexe no texto que o Samuel lê não é recusado como resumo incompleto.

    MUDOU NA VOLTA 3 (achado N9, escolha da gerente em `ORDEM-passo2-volta3.md`; dito na Entrega, erro C1-ag-1): a volta 2
    deixava passar o `update` das perguntas com explicação e o `str_replace` de uma explicação; a conferência mostrou
    que isso pode tirar a única citação de uma seção sem a trava ver. Agora os dois são recusados ("grave a aba
    inteira"); o que não toca em texto lido passa. O teste antigo cobrava o comportamento que a gerente trocou."""
    perguntas = _aba_certa()["perguntas"]
    assert ordem.gancho(_gravacao("update", data={"perguntas": perguntas}), RAIZ)[0] == 2
    assert ordem.gancho(_gravacao("str_replace", field="perguntas.0.explicacao", old_str="a", new_str="b"), RAIZ)[0] == 2
    assert ordem.gancho(_gravacao("update", data={"ordem": 7}), RAIZ)[0] == 0
    # MUDOU NA VOLTA 4 (escolha 8 da gerente, M2 da volta 3): o pedaço só passa nos campos da lista do que é permitido;
    # o título de uma pergunta está fora dela (grave a aba inteira). O nome da aba está na lista e passa.
    assert ordem.gancho(_gravacao("str_replace", field="perguntas.0.titulo", old_str="a", new_str="b"), RAIZ)[0] == 2
    # MUDOU NA VOLTA 5 (M-v4-3): o nome da aba é lido pelo Samuel (é o título); só a `origem` passa por pedaço.
    assert ordem.gancho(_gravacao("str_replace", field="nome", old_str="a", new_str="b"), RAIZ)[0] == 2
    assert ordem.gancho(_gravacao("str_replace", field="origem", old_str="a", new_str="b"), RAIZ)[0] == 0
    codigo, msg = ordem.gancho(_gravacao("update", data={"resumo": _aba_certa()["resumo"]}), RAIZ)
    assert codigo == 2 and "grave a aba inteira" in msg, msg


def test_p1_nomes_so_na_origem_nao_contam():
    """P1: só conta o que o Samuel lê (o resumo e as explicações); a seção citada só na `origem` não conta. Falhava
    antes (contava)."""
    aba = _com_relatorio(_aba_certa())
    aba["resumo"]["paragrafos"][-1] = aba["resumo"]["paragrafos"][-1].replace(
        "a segunda cópia do plano, que fica fora do git (tabela 5)", "o resto")
    aba["origem"] = aba.get("origem", "") + " Tabela 5 — segunda cópia do plano."
    r = ordem.conferir_resumo(RAIZ / RELATORIO, aba)
    assert any("Tabela 5" in x for x in r.recusas), r.recusas
    com_explicacao = copy.deepcopy(aba)
    com_explicacao["perguntas"][0]["explicacao"].append("Veja também a tabela 5, a segunda cópia do plano.")
    assert ordem.conferir_resumo(RAIZ / RELATORIO, com_explicacao).passou


# ----------------------------------------------------------------------------------------------------------------------
# M7 — a frase de recusa do ajudante de ler página não afirma o que não foi provado
# ----------------------------------------------------------------------------------------------------------------------

def test_m7_a_recusa_do_ajudante_nao_afirma_o_que_nao_foi_provado():
    """M7: "os agentes que têm a ferramenta de ler página continuam lendo" não foi provado (o ajudante nem existe na
    versão do PC). Falhava antes (a frase estava lá)."""
    msg = ordem.problema_do_papel(ordem.AGENTE_DE_BUSCAR_PAGINA, RAIZ)
    assert "busca de página da internet por agente ajudante" in msg and "continuam lendo" not in msg


def test_o_modelo_diz_a_linha_fechada_e_o_nao_se_aplica():
    """O modelo em arquivo (gerado da lista única) diz as regras novas: "Fechada", "Não se aplica: <motivo>", o caminho
    da ordem no Livro."""
    texto = ordem.texto_do_modelo()
    assert "**Fechada:**" in texto and "Não se aplica: <motivo>" in texto and "caminho inteiro desta ordem" in texto
    assert re.search(r"commit\s*<número>", texto)
