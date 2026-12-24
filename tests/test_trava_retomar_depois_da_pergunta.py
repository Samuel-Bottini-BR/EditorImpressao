"""A volta do mesmo agente depois de uma pergunta respondida pelo Samuel (D-1143, D-1017, etapa 1 da D-1146).

O furo (23/12/2026): o agente da terceira parte do motor da prévia parou com uma pergunta no ONDE-PAREI (D-1017), o Samuel
respondeu (D-1137) e aprovou a ordem de continuação (D-1140); ao retomar o mesmo agente, a trava recusou: a peça 28 só deixava
o mesmo agente voltar na volta 1, depois de uma conferência (D-1001). Estes testes cobram que a trava passa a deixar esse caso,
e só ele: tudo o que ela já recusava continua recusado.

Na etapa 1 (D-1146), a ordem antiga deixa de contar como "trabalhando" pelo estado que já existe: a marca "Parada", que a
gerente põe com o comando `parar` e a decisão do Samuel no Livro (D-938, D-945). Nenhuma peça de mentira: git, Livro, ordens,
ramos, cópias e a linha de comando da trava de verdade, num projeto de prova (o mesmo de `test_trava_linha_de_comando.py`).
"""

import json

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.livro import Livro
from regras_dos_agentes.trava import __main__ as trava
from regras_dos_agentes.trava.comum import agentes, fila, marcas, ordem_lida
from regras_dos_agentes.trava.pecas import c10_decisoes_do_livro as c10
from regras_dos_agentes.trava.pecas import c11_erros_possiveis as c11
from tests.test_trava_c28_agente_retomado import _cadeia, _gravar_no_ramo, _nascer, _retomar, VOLTA2
from tests.test_trava_linha_de_comando import PROVA, _abrir_json, _rodar, p  # noqa: F401 — `p` é o projeto de prova certo
from tests.trava_ordem_de_exemplo import CAMINHO

PASTA = "relatorios/trabalho-de-prova"
ONDE_PAREI = f"{PASTA}/ONDE-PAREI.md"
CONTINUACAO = f"{PASTA}/ORDEM-continuacao.md"
RESPOSTA = "D-971"            # a resposta do Samuel à pergunta, no Livro, citando a ordem antiga
PODE_DA_CONTINUACAO = "D-972"

COM_PERGUNTA = ("# ONDE-PAREI\n\n## O que foi feito\nMetade.\n\n## Perguntas para o Samuel\n\n"
                "### Três testes antigos cobram o jeito de antes\n\nO que você escolhe: A (sugestão) ou B.\n")
SEM_PERGUNTA = "# ONDE-PAREI\n\n## O que foi feito\nMetade.\n\n## Perguntas para o Samuel\n\nNenhuma.\n"


def _parado_na_pergunta(p, onde_parei=COM_PERGUNTA):
    """A ordem antiga aberta pela trava, o agente `ag-1` ligado a ela, e o trabalho dele guardado no ramo com o ONDE-PAREI
    (com a pergunta, ou sem). Devolve a ponta do ramo. A ordem antiga é a do projeto de prova com o ONDE-PAREI no "Pode
    mexer" (como toda ordem de verdade; senão a peça 14 acusa o ONDE-PAREI fora do "Pode mexer" no ramo continuado)."""
    antiga = ordem_lida.ler(p.ordem_texto, CAMINHO)
    pode_mexer = antiga.lista("Pode mexer").caminhos + [f"novo:{ONDE_PAREI}"]
    p.ordem_texto = p.ordem(**{"Decisões": antiga.campos["Decisões"], "Plano": antiga.campos["Plano"],
                               "Erros possíveis deste serviço": "\n".join(
                                   c11.linhas_dos_erros(pode_mexer, "regras dos agentes", p.copia)),
                               "Prova que falha antes e passa depois": antiga.campos["Prova que falha antes e passa depois"],
                               "Páginas de teste": antiga.campos["Páginas de teste"],
                               "Pode mexer": "\n".join(f"- `{c}`" for c in pode_mexer)})
    p.gravar_ordem(p.ordem_texto)
    assert _rodar(p, "pode", CAMINHO, "D-968").returncode == 0
    p.repo.commit("guarda o pode")
    r = _rodar(p, "gancho", entrada=_abrir_json())
    assert r.returncode == 0, r.stderr
    p.repo.commit("guarda a marca aberta")
    _nascer(p, "ag-1", "implementador")
    return _gravar_no_ramo(p.copia, {"regras_dos_agentes/exemplo.py": "X = 2\n", ONDE_PAREI: onde_parei},
                           "Item 1 do plano: parado na pergunta")


def _responder_e_parar(p, parar=True):
    """O Samuel responde (a decisão no Livro cita a ordem antiga) e, se `parar`, a gerente marca a antiga "Parada" com a
    resposta, pelo comando que já existe (D-938), e guarda."""
    p.decisao(RESPOSTA, f"| {RESPOSTA} | 09/12/2026 | à pergunta da ordem `{CAMINHO}`: \"A\" | x | x | x | x | x | x |")
    if parar:
        r = _rodar(p, "parar", CAMINHO, RESPOSTA, "09/12/2026")
        assert r.returncode == 0, r.stderr
        p.repo.commit("guarda a parada")


def _continuacao(p, ponta, caminho=CONTINUACAO, com_resposta=True, com_pode=True, ramo="continuacao"):
    """A ordem de continuação, certa em tudo: continua a antiga, cópia e ramo próprios saindo da ponta dela (D-929, D-945),
    a resposta nas Decisões (se `com_resposta`) e o "pode" próprio (se `com_pode`, D-926)."""
    copia = (p.raiz.parent / ramo).resolve()
    git._rodar_para_escrever(p.raiz, "worktree", "add", "-q", "-b", ramo, str(copia), ponta)
    p.decisao(PODE_DA_CONTINUACAO,
              f"| {PODE_DA_CONTINUACAO} | 09/12/2026 | \"pode\" à ordem `{caminho}` | x | x | x | x | x | x |")
    livro = Livro.do_repositorio(p.raiz)
    numeros = ["D-605", "D-957"] + ([RESPOSTA] if com_resposta else [])
    pode_mexer = ["regras_dos_agentes/exemplo.py"]
    texto = p.ordem(cabecalho={"Cópia de trabalho": f"`{copia.as_posix()}`", "Ramo": f"`{ramo}`",
                               "Commit de partida": f"`{ponta[:8]}`"},
                    **{"Decisões": "\n".join(c10.linha_certa(livro, n) for n in numeros),
                       "Erros possíveis deste serviço": "\n".join(c11.linhas_dos_erros(pode_mexer, "regras dos agentes",
                                                                                     p.raiz)),
                       "Prova que falha antes e passa depois": "- **Tipo de prova:** teste\n- `tests/test_exemplo.py`",
                       "Plano": f"- **Completo:**\n  2. continuar.\n- **Resumo:** x\n"
                                f"- **Sim do Samuel:** {PODE_DA_CONTINUACAO}",
                       "Páginas de teste": "- palatino_p005: não deve mudar", "Guia de leitura": "- `CLAUDE.md`",
                       "Pode mexer": "\n".join(f"- `{c}`" for c in pode_mexer), "Continua a ordem": f"`{CAMINHO}`"})
    p.gravar_ordem(texto, caminho)
    if com_pode:
        r = _rodar(p, "pode", caminho, PODE_DA_CONTINUACAO)
        assert r.returncode == 0, r.stderr
        p.repo.commit(f"guarda o pode de {caminho}")
    return copia


def _marcas(p, caminho):
    return marcas.ler((p.raiz / caminho).read_text(encoding="utf-8"), caminho)


# --- passa a abrir (falha na partida 0af03d1e, passa depois) -------------------------------------------------------------

def test_nao_pode_barrar_d1143_o_mesmo_agente_volta_depois_da_pergunta_respondida(p):
    """D-1143 (23/12/2026: "isso ai é um furo né? [...] Pode adicionar esse mecanismo na trava agora.") e D-1017 ("ela leva
    ao Samuel e, com a resposta, retoma o mesmo agente"). O agente que parou com a pergunta no ONDE-PAREI, retomado numa
    ordem que continua a dele, com o "pode" próprio e a resposta do Samuel no Livro: a trava deixa, liga o agente à ordem
    nova e marca a nova "Aberta"; a antiga, parada pela gerente com a resposta (etapa 1, D-1146), não conta mais como
    trabalhando. Falhava na partida: a peça 28 só deixava o mesmo agente voltar depois de uma conferência."""
    ponta = _parado_na_pergunta(p)
    _responder_e_parar(p)
    _continuacao(p, ponta)
    r = _rodar(p, "gancho", entrada=_retomar("ag-1", CONTINUACAO))
    assert r.returncode == 0, f"a volta depois da pergunta foi recusada: {r.stderr}"
    assert agentes.ordem_do_agente(p.raiz, "ag-1") == CONTINUACAO
    assert _marcas(p, CONTINUACAO).tem("Aberta")
    antiga = ordem_lida.ler((p.raiz / CAMINHO).read_text(encoding="utf-8"), CAMINHO)
    assert not fila.trabalhando(fila.da_ordem(antiga, Livro.do_repositorio(p.raiz)))


def test_nao_pode_barrar_d1143_a_volta_depois_da_pergunta_e_depois_a_entrega_da_continuacao(p):
    """D-1143: depois de voltar, o agente trabalha na ordem nova (o "Pode mexer" dela vale para ele, a peça 22) e a entrega
    dela passa pela trava como qualquer outra (a peça 14 da entrega: o ramo da antiga não andou)."""
    ponta = _parado_na_pergunta(p)
    _responder_e_parar(p)
    copia = _continuacao(p, ponta)
    assert _rodar(p, "gancho", entrada=_retomar("ag-1", CONTINUACAO)).returncode == 0
    p.repo.commit("guarda a continuação aberta")
    editar = json.dumps({"hook_event_name": "PreToolUse", "tool_name": "Edit", "agent_id": "ag-1",
                         "tool_input": {"file_path": str(copia / "regras_dos_agentes" / "exemplo.py")}})
    r = _rodar(p, "gancho", entrada=editar)
    assert r.returncode == 0, r.stderr
    _gravar_no_ramo(copia, {"regras_dos_agentes/exemplo.py": "X = 3\n",
                            PROVA: "def test_d605():\n    '''D-605.'''\n\n\ndef test_d957():\n    '''D-957.'''\n\n\n"
                                   "def test_d971():\n    '''D-971.'''\n",
                            ONDE_PAREI: SEM_PERGUNTA}, "Item 2 do plano: continuado")
    r = _rodar(p, "entregar", CONTINUACAO)
    assert r.returncode == 0, r.stderr


# --- continua recusado (passa na partida e depois) -----------------------------------------------------------------------

def test_tem_que_barrar_d1143_a_volta_sem_pergunta_no_onde_parei(p):
    """D-1143 vale para "o agente que parou com a pergunta no ONDE-PAREI": sem pergunta aberta no ONDE-PAREI da ordem antiga
    (na ponta do ramo dela), o mesmo agente não volta sem conferência (D-1001)."""
    ponta = _parado_na_pergunta(p, SEM_PERGUNTA)
    _responder_e_parar(p)
    _continuacao(p, ponta)
    codigo, _, erro = trava.gancho(_retomar("ag-1", CONTINUACAO), p.raiz)
    assert codigo == 2 and "conferência 28" in erro, erro
    assert agentes.ordem_do_agente(p.raiz, "ag-1") == CAMINHO and not _marcas(p, CONTINUACAO).tem("Aberta")


def test_tem_que_barrar_d1143_a_volta_sem_a_resposta_do_samuel_nas_decisoes(p):
    """D-1017: o agente volta "com a resposta". Sem uma decisão do Samuel nas Decisões da ordem nova, mais nova que o "pode"
    da antiga e citando a antiga, a volta é recusada."""
    ponta = _parado_na_pergunta(p)
    _responder_e_parar(p)
    _continuacao(p, ponta, com_resposta=False)
    codigo, _, erro = trava.gancho(_retomar("ag-1", CONTINUACAO), p.raiz)
    assert codigo == 2 and "conferência 28" in erro, erro
    assert agentes.ordem_do_agente(p.raiz, "ag-1") == CAMINHO


def test_tem_que_barrar_d926_a_volta_sem_o_pode_da_ordem_nova(p):
    """D-926: "Voltas de conserto não têm 'sim' emprestado". A volta depois da pergunta sem o "pode" da ordem nova é
    recusada."""
    ponta = _parado_na_pergunta(p)
    _responder_e_parar(p)
    _continuacao(p, ponta, com_pode=False)
    codigo, _, erro = trava.gancho(_retomar("ag-1", CONTINUACAO), p.raiz)
    assert codigo == 2 and "conferência 21" in erro, erro
    assert agentes.ordem_do_agente(p.raiz, "ag-1") == CAMINHO


def test_tem_que_barrar_d945_a_volta_sem_a_parada_da_ordem_antiga(p):
    """D-945 e etapa 1 da D-1146: continuar uma ordem que não terminou exige que ela esteja "Parada" (a gerente marca com a
    decisão do Samuel). Sem a parada, a antiga continua trabalhando na pasta, e a volta é recusada (peça 14)."""
    ponta = _parado_na_pergunta(p)
    _responder_e_parar(p, parar=False)
    _continuacao(p, ponta)
    codigo, _, erro = trava.gancho(_retomar("ag-1", CONTINUACAO), p.raiz)
    assert codigo == 2 and "conferência 14" in erro and "trabalhando" in erro, erro
    assert agentes.ordem_do_agente(p.raiz, "ag-1") == CAMINHO


def test_tem_que_barrar_d1001_outro_agente_que_nao_e_o_da_ordem_continuada(p):
    """D-1001 e D-1143: só o agente da ordem continuada volta. Outro agente, ligado a outra ordem, retomado na continuação,
    é recusado (peça 28)."""
    ponta = _parado_na_pergunta(p)
    _responder_e_parar(p)
    _continuacao(p, ponta)
    outra = "relatorios/outro-trabalho/ORDEM.md"
    p.gravar_ordem(p.ordem(), outra)
    agentes.anotar_abertura(p.raiz, outra, "implementador")
    agentes.ligar_nascimento(p.raiz, "ag-2", "implementador")
    codigo, _, erro = trava.gancho(_retomar("ag-2", CONTINUACAO), p.raiz)
    assert codigo == 2 and "conferência 28" in erro, erro
    assert agentes.ordem_do_agente(p.raiz, "ag-2") == outra and not _marcas(p, CONTINUACAO).tem("Aberta")


def test_tem_que_barrar_d1001_a_volta_2_de_conserto_com_o_mesmo_agente(p):
    """D-1001: "Da volta 2 em diante [...] um agente novo". A regra nova não abre a volta 2 para o mesmo agente."""
    _cadeia(p)
    codigo, _, erro = trava.gancho(_retomar("ag-1", VOLTA2), p.raiz)
    assert codigo == 2 and "conferência 28" in erro and "volta 2" in erro, erro


def test_tem_que_barrar_d929_a_continuacao_de_outro_trabalho(p):
    """D-929: a ordem continuada é do mesmo trabalho (a mesma pasta). A continuação, noutra pasta, da ordem do agente
    parado na pergunta é recusada (peça 14)."""
    ponta = _parado_na_pergunta(p)
    _responder_e_parar(p)
    _continuacao(p, ponta, caminho="relatorios/outro-trabalho/ORDEM-continuacao.md")
    codigo, _, erro = trava.gancho(_retomar("ag-1", "relatorios/outro-trabalho/ORDEM-continuacao.md"), p.raiz)
    assert codigo == 2 and "conferência 14" in erro, erro
    assert agentes.ordem_do_agente(p.raiz, "ag-1") == CAMINHO
