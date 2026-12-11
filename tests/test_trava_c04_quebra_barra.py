"""Peça 4 (E10): o que não se lê ou não se confere não passa; a quebra de uma peça vira recusa dela."""

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from regras_dos_agentes.trava.comum.contexto import Contexto
from regras_dos_agentes.trava.comum.recusa import Recusa
from regras_dos_agentes.trava.pecas import c04_quebra_barra as c04


class Peca:
    """Uma peça de prova (o objeto que a 4 roda; não é peça de mentira do git: a quebra é a do próprio git)."""

    __name__ = "regras_dos_agentes.trava.pecas.c99_prova"
    NUMERO = 9

    def __init__(self, faz):
        self.faz = faz

    def conferir(self, ctx):
        return self.faz(ctx)


def test_tem_que_barrar_a_quebra_e_o_git_que_falha_e_a_leitura_que_falhou(tmp_path):
    ctx = Contexto(tmp_path, eg.ABRIR_AGENTE)
    r = c04.rodar(Peca(lambda c: git.commit_completo(c.raiz, "ramo-que-nao-existe-em-lugar-nenhum")), ctx)  # o git falha
    assert r[0].peca == 9 and "quebrou" in r[0].motivo
    assert c04.rodar(Peca(lambda c: 1 / 0), ctx)[0].peca == 9
    assert c04.rodar(Peca(lambda c: "passou"), ctx)[0].peca == 4
    ctx.erros_de_leitura.append("a entrada do gancho não é JSON")
    assert c04.conferir(ctx)[0].motivo.startswith("não deu para conferir")


def test_nao_pode_barrar_peca_que_passa_e_leitura_sem_erro(tmp_path):
    ctx = Contexto(tmp_path, eg.ABRIR_AGENTE)
    assert c04.rodar(Peca(lambda c: []), ctx) == []
    assert c04.conferir(ctx) == []
    assert c04.rodar(Peca(lambda c: [Recusa(9, "x")]), ctx) == [Recusa(9, "x")]
