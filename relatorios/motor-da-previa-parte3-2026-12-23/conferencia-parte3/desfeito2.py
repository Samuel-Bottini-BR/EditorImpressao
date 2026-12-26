"""Item 2, a página 3 do passo "desfeito": o PDF e a página grande (e a miniatura, no programa de agora) antes de mexer, depois de
girar só a página, e depois de desfazer. Roda nos dois programas. Uso: desfeito.py <livro de folhas duplas> <saida>"""
import copy
import hashlib
import json
import sys
from pathlib import Path

from comum import *  # noqa: F403

from core import automatico as A
from core.filtros import MAGICO_PRO
from ui.automatico import _guardiao

saida = Path(sys.argv[2]); saida.mkdir(parents=True, exist_ok=True)
SEM_MARGENS = len(sys.argv) > 3 and sys.argv[3] == "sem-margens"
j = janela_com(sys.argv[1]); t = j.tela_conferir
g = j.abrir_o_automatico()
for e in A.ETAPAS:
    it = g.lista.item_da_etapa(e)
    q = Qt.Unchecked if SEM_MARGENS and A.NOMES[e] == "Margens iguais" else Qt.Checked
    if it.checkState() != q:
        it.setCheckState(q)
g.radios_de_filtro[MAGICO_PRO].click()
j._fechar_a_janela_do_automatico()
for tarefa in list(_guardiao().tarefas):
    tarefa.wait(600000)
assert j.rodar_o_automatico(esperar=True, perguntar=False)
soma = lambda im: hashlib.blake2b(im.tobytes(), digest_size=5).hexdigest() + str(im.shape[:2])


def composta(grande):
    """A página grande posta como sai no PDF pela conta da tela (a mesma nos dois programas: "Duas lado a lado", antes/depois)."""
    c = t._como_sai_no_pdf(limitar(grande), 2)
    return c if c.ndim == 3 else cv2.cvtColor(c, cv2.COLOR_GRAY2BGR)


def limitar(im):
    return t.previas.ja_pronta(2, t._dpi_atual)


def foto(nome):
    t.ir_para_pagina(2)
    assentar(t, 900, nome)
    esperar(lambda: t.previas.ja_pronta(2, t._dpi_atual) is not None, 300)
    grande = t.previas.ja_pronta(2, t.projeto.qualidade_dpi)
    grande = grande if grande is not None else t.previas.ja_pronta(2, t._dpi_atual)
    pdf = pdf_de_verdade(t.projeto, set(range(len(t.projeto.paginas))), "d")[2]
    p, f = t.projeto.paginas[2], t.projeto.folhas[t.projeto.paginas[2].folha]
    campos = {k: str(v)[:80] for k, v in {**{"p." + a: b for a, b in vars(p).items()}, **{"f." + a: b for a, b in vars(f).items()}}.items()}
    mini = comparar(da_tira(t, 2), pdf)[:4]
    print(nome, json.dumps({"pdf": soma(pdf), "grande": soma(grande), "miniatura x pdf": mini,
                            "página grande no lugar dela x pdf": comparar(composta(grande), pdf)[:4], "recorte": p.recorte, "angulo": p.angulo_manual,
                            "folha angulo": f.angulo_detectado}, ensure_ascii=False, default=str), flush=True)
    cv2.imwrite(str(saida / f"{nome}-pdf.png"), cv2.resize(pdf, None, fx=0.25, fy=0.25, interpolation=cv2.INTER_AREA))
    cv2.imwrite(str(saida / f"{nome}-tela.png"), cv2.resize(grande, None, fx=0.25, fy=0.25, interpolation=cv2.INTER_AREA))
    return campos


def todas(nome):
    """O mesmo caminho do rapido.py: o PDF inteiro, a grade aberta e fechada; a página da vez não muda."""
    assentar(t, 900, nome)
    n = len(t.projeto.paginas)
    pdf = pdf_de_verdade(t.projeto, set(range(n)), "d")
    mini = {i + 1: comparar(da_tira(t, i), pdf[i])[0] for i in range(n)}
    t.miniaturas.botao_ver_todas.click(); assentar(t, 900)
    t.todas.voltar.emit(); QCoreApplication.processEvents()
    p = t.projeto.paginas[2]
    f = t.projeto.folhas[p.folha]
    from core.pipeline import conta_das_margens_para_a_tela
    guardada = t.tira._como_sai.get(2, ("", None))
    copia = copy.deepcopy(t.projeto)
    print("   diagnóstico", {"conta das margens agora": conta_das_margens_para_a_tela(t.projeto) is not None,
                             "e numa cópia": conta_das_margens_para_a_tela(copia) is not None, "vezes": t._vezes_das_margens,
                             "a tira tem a chave de agora": guardada[0] == t._chave_da_miniatura(2),
                             "tamanho na tira": None if guardada[1] is None else guardada[1].shape[:2]}, flush=True)
    if t.previas.ja_pronta(2, t._dpi_atual) is not None:
        print("   a página grande 3, posta no lugar dela pela tela, x PDF:", comparar(composta(None), pdf[2])[:4], composta(None).shape, flush=True)
    print(nome, json.dumps({"página da vez": t.indice_pagina + 1, "pdf": {i + 1: soma(pdf[i]) for i in pdf}, "miniatura x pdf": mini}, ensure_ascii=False), flush=True)
    cv2.imwrite(str(saida / f"{nome}-pdf.png"), cv2.resize(pdf[2], None, fx=0.25, fy=0.25, interpolation=cv2.INTER_AREA))
    return {**{"p." + x: str(y) for x, y in vars(p).items()}, **{"f." + x: str(y) for x, y in vars(f).items()}}


# PEDIDOS: cada miniatura da página 3 pedida ao motor, com ou sem a conta das margens
if hasattr(t.previas, "pedir_miniatura"):
    _pedir = t.previas.pedir_miniatura

    def pedir(indice, altura, assinatura, conta):
        r = _pedir(indice, altura, assinatura, conta)
        if indice == 2:
            print("      pedida a miniatura da 3: com a conta das margens?", conta is not None, "| vezes", t._vezes_das_margens, "|", assinatura[-30:], flush=True)
        return r
    t.previas.pedir_miniatura = pedir

a = todas("1-antes")
t.ir_para_pagina(2)
t._girar_so_a_pagina(90)
t._mover_da_tira(1, 5)
todas("2-mexida")
t.desfazer(); t.desfazer()
c = todas("3-desfeita")
print("campos da página 3 que não voltaram:", {k: (a[k][:300], c[k][:300]) for k in a if a[k] != c.get(k)}, flush=True)
t.ir_para_pagina(5); assentar(t)
todas("4-depois-de-ver-outra")
t.ir_para_pagina(2); assentar(t)
todas("5-depois-de-ver-a-3")
fechar(j)
