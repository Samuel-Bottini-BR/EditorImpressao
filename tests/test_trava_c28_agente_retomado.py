"""Peça 28 e a ligação do agente retomado (E22; D-1001): a volta 1 com o mesmo agente abre e o liga à ordem nova; da volta
2 em diante, o mesmo agente é recusado. Git, Livro e linha de comando de verdade (o projeto de prova)."""

import json

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.trava import __main__ as trava
from regras_dos_agentes.trava.comum import agentes, marcas
from regras_dos_agentes.trava.pecas import c11_erros_possiveis as c11
from tests.test_trava_linha_de_comando import PROVA, _abrir_json, _rodar, p  # noqa: F401 — `p` é o projeto de prova certo
from tests.trava_ordem_de_exemplo import CAMINHO

PASTA = "relatorios/trabalho-de-prova"
CONF, VOLTA1, CONF2, VOLTA2 = (f"{PASTA}/ORDEM-{n}.md" for n in ("conferencia", "volta1", "conferencia2", "volta2"))
RELATORIO = [f"{PASTA}/conferencia{e}" for e in (".md", ".html", ".pdf")]


def _retomar(agente, ordem):
    """O pedido de retomar o agente na ordem."""
    return json.dumps({"hook_event_name": "PreToolUse", "tool_name": "SendMessage",
                       "tool_input": {"to": agente, "message": f"Continue.\nOrdem de serviço: `{ordem}`"}})


def _nascer(p, agente, papel):
    """O nascimento do agente, pela linha de comando."""
    nasce = json.dumps({"hook_event_name": "SubagentStart", "agent_id": agente, "agent_type": papel})
    assert _rodar(p, "gancho", entrada=nasce).returncode == 0


def _gravar_no_ramo(copia, arquivos, mensagem):
    """Grava e guarda arquivos no ramo."""
    for caminho, texto in arquivos.items():
        (copia / caminho).parent.mkdir(parents=True, exist_ok=True)
        (copia / caminho).write_text(texto, encoding="utf-8")
        git.adicionar(copia, caminho)
    git.commit_do_indice(copia, mensagem)
    return git.commit_completo(copia, "HEAD")


def _ordem_filha(p, caminho, ramo, ponta, sim, papel, esforco, pode_mexer, continua):
    """Uma ordem que continua outra, certa em tudo, com cópia e ramo próprios saindo de `ponta`, guardada e com o "pode"."""
    copia = (p.raiz.parent / ramo).resolve()
    git._rodar_para_escrever(p.raiz, "worktree", "add", "-q", "-b", ramo, str(copia), ponta)
    p.decisao(sim, f"| {sim} | 09/12/2026 | \"pode\" à ordem `{caminho}` | x | x | x | x | x | x |")
    base = marcas.ler(p.ordem_texto, CAMINHO).corpo
    guia = "- `CLAUDE.md`"
    if papel == "verificador":                       # a lista "ao redor" do conferente (D-1015, peça 30)
        p.repo.escrever(f"{PASTA}/ao-redor-{ponta[:8]}.txt", "a lista\n")
        guia += f"\n- **Lista ao redor:** `{PASTA}/ao-redor-{ponta[:8]}.txt`"
    erros = "\n".join(c11.linhas_dos_erros(pode_mexer, "regras dos agentes", p.raiz))
    texto = p.ordem(cabecalho={"Papel do agente": papel, "Esforço": esforco, "Cópia de trabalho": f"`{copia.as_posix()}`",
                               "Ramo": f"`{ramo}`", "Commit de partida": f"`{ponta[:8]}`"},
                    **{"Decisões": base.split("## Decisões\n", 1)[1].split("\n\n## ", 1)[0],
                       "Erros possíveis deste serviço": erros,
                       "Prova que falha antes e passa depois": "- **Tipo de prova:** teste\n- `tests/test_exemplo.py`",
                       "Plano": f"- **Completo:**\n  1. fazer.\n- **Resumo:** x\n- **Sim do Samuel:** {sim}",
                       "Páginas de teste": "- palatino_p005: não deve mudar", "Guia de leitura": guia,
                       "Pode mexer": "\n".join(f"- `{c}`" for c in pode_mexer), "Continua a ordem": f"`{continua}`"})
    p.gravar_ordem(texto, caminho)
    r = _rodar(p, "pode", caminho, sim)
    assert r.returncode == 0, r.stderr
    p.repo.commit(f"guarda o pode de {caminho}")
    return copia


def test_nao_pode_barrar_d1001_a_volta_1_com_o_mesmo_agente_e_ele_passa_a_ordem_nova(p):
    """D-1001 (09/12/2026, "sua sugestão"): a volta 1 (a primeira ordem que continua uma conferência NÃO ESTÁ PRONTO) é
    feita pelo mesmo agente, retomado pela gerente (SendMessage); a trava o liga à ordem nova."""
    assert _rodar(p, "pode", CAMINHO, "D-968").returncode == 0
    p.repo.commit("guarda o pode")
    assert _rodar(p, "gancho", entrada=_abrir_json()).returncode == 0
    p.repo.commit("guarda a marca aberta")
    _nascer(p, "ag-1", "implementador")
    ponta = _gravar_no_ramo(p.copia, {"regras_dos_agentes/exemplo.py": "X = 2\n",
                                      PROVA: "def test_d605():\n    '''D-605.'''\n\n\ndef test_d957():\n    '''D-957.'''\n"},
                            "Item 1 do plano: o trabalho")             # com a prova de cada decisão (D-1008)
    assert _rodar(p, "entregar", CAMINHO).returncode == 0
    p.repo.commit("guarda a entrega")
    conf = _ordem_filha(p, CONF, "conf", ponta, "D-969", "verificador", "alto", ["novo:" + c for c in RELATORIO], CAMINHO)
    abrir = json.loads(_abrir_json("verificador"))
    abrir["tool_input"].update(effort="high", prompt=f"Ordem de serviço: `{CONF}`")
    r = _rodar(p, "gancho", entrada=json.dumps(abrir))
    assert r.returncode == 0, r.stderr
    p.repo.commit("guarda a conferência aberta")
    _nascer(p, "ag-2", "verificador")
    ponta_c = _gravar_no_ramo(conf, {c: "x\n" for c in RELATORIO}, "Item 1 do plano: o relatório")
    assert _rodar(p, "entregar", CONF).returncode == 0
    p.repo.commit("guarda a entrega da conferência")
    _ordem_filha(p, VOLTA1, "volta1", ponta_c, "D-970", "implementador", "médio", ["regras_dos_agentes/exemplo.py"],
                 CONF)
    r = _rodar(p, "gancho", entrada=_retomar("ag-1", VOLTA1))
    assert r.returncode == 0, r.stderr
    assert agentes.ordem_do_agente(p.raiz, "ag-1") == VOLTA1
    assert marcas.ler((p.raiz / VOLTA1).read_text(encoding="utf-8"), VOLTA1).tem("Aberta")


def _cadeia(p):
    """As quatro ordens da fila no disco (W ← conferência ← volta 1 ← conferência 2 ← volta 2), e o agente da volta 1."""
    for caminho, papel, continua in ((CONF, "verificador", CAMINHO), (VOLTA1, "implementador", CONF),
                                     (CONF2, "verificador", VOLTA1), (VOLTA2, "implementador", CONF2)):
        p.gravar_ordem(p.ordem(cabecalho={"Papel do agente": papel}, Continua_a_ordem=f"`{continua}`"), caminho)
    agentes.anotar_abertura(p.raiz, VOLTA1, "implementador")
    agentes.ligar_nascimento(p.raiz, "ag-1", "implementador")


def test_tem_que_barrar_d1001_volta_2_com_o_mesmo_agente(p):
    """D-1001: "Da volta 2 em diante [...] um agente novo". Retomar o agente da volta 1 numa volta 2 é recusado (antes,
    o SendMessage nem passava pela trava)."""
    _cadeia(p)
    codigo, _, erro = trava.gancho(_retomar("ag-1", VOLTA2), p.raiz)
    assert codigo == 2 and "conferência 28" in erro and "volta 2" in erro, f"a volta 2 com o mesmo agente: {codigo} {erro}"


def test_tem_que_barrar_d1001_retomar_agente_sem_ligacao_ou_fora_da_volta_1(p):
    """Tem que barrar: d1001 retomar agente sem ligacao ou fora da volta 1."""
    _cadeia(p)
    codigo, _, erro = trava.gancho(_retomar("ag-que-nao-existe", VOLTA1), p.raiz)
    assert codigo == 2 and "conferência 28" in erro and "não está ligado" in erro, erro
    codigo, _, erro = trava.gancho(_retomar("ag-1", CONF2), p.raiz)          # a conferência 2 não continua uma conferência
    assert codigo == 2 and "conferência 28" in erro, erro


def test_nao_pode_barrar_o_recado_sem_ordem_e_o_nascimento_de_quem_ja_esta_ligado(p):
    """Não pode barrar: o recado sem ordem e o nascimento de quem ja esta ligado."""
    recado = json.dumps({"hook_event_name": "PreToolUse", "tool_name": "SendMessage",
                         "tool_input": {"to": "ag-1", "message": "Lembre de rodar o teste."}})
    assert trava.gancho(recado, p.raiz)[0] == 0
    _cadeia(p)
    agentes.anotar_abertura(p.raiz, CAMINHO, "implementador")                 # outro agente do mesmo papel esperando
    assert agentes.ligar_nascimento(p.raiz, "ag-1", "implementador") == VOLTA1   # retomado: não toma a espera do outro
    assert agentes.esperando_nascer(p.raiz, "implementador") == CAMINHO
