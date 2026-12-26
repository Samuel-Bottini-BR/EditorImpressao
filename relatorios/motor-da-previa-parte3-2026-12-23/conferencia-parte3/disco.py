"""Item 3: a página guardada no disco. Cada passo é um processo novo do programa (fechar e abrir de verdade), na mesma pasta de
dados do rascunho. Uso: disco.py <passo> <livro> [outro]"""
import copy as _copy
import json
import pickle
import subprocess
import sys
from pathlib import Path

from comum import *  # noqa: F403

import core.pipeline as P
try:
    from core import paginas_guardadas as G
except ImportError:                  # o programa de antes não guarda no disco (só o passo "falha" roda nele)
    class G:
        esperar_gravacoes = staticmethod(lambda *_a: True)
from core.filtros import MAGICO_PRO, PRETO_E_BRANCO

passo, livro = sys.argv[1], Path(sys.argv[2])
PAG = 2
desenhos = []
_desenhar = P._desenhar_a_pagina


def _espia(*a, **k):
    pagina = next((x for x in list(a) + list(k.values()) if type(x).__name__ == "ConfigPagina"), None)
    desenhos.append(None if pagina is None else pagina.indice)
    return _desenhar(*a, **k)


P._desenhar_a_pagina = _espia


def do_zero(t, i):
    """A página desenhada do começo, sem a tela, sem a memória e sem o disco."""
    from core.pdf_io import abrir_pdf
    from core.pipeline import renderizar_pagina
    pr = _copy.deepcopy(t.projeto)
    doc = abrir_pdf(pr.caminho_entrada)
    try:
        return renderizar_pagina(doc, pr, pr.paginas[i], dpi=pr.qualidade_dpi)[0]
    finally:
        doc.close()


def mostrada(t, i):
    t.ir_para_pagina(i)
    esperar(lambda: t.previas.ja_pronta(i, t._dpi_atual) is not None, 300, f"página {i + 1}")
    assentar(t)
    return t.previas.ja_pronta(i, t.projeto.qualidade_dpi)


def igual(a, b):
    a = a if a.ndim == 3 else cv2.cvtColor(a, cv2.COLOR_GRAY2BGR)
    b = b if b.ndim == 3 else cv2.cvtColor(b, cv2.COLOR_GRAY2BGR)
    return a.shape == b.shape and bool(np.array_equal(a, b))


def pastas():
    r = G.raiz()
    return {p.name: sorted(x.name for x in p.iterdir()) for p in r.iterdir()} if r.exists() else {}


def diz(**k):
    print(passo, json.dumps(k, ensure_ascii=False, default=str), flush=True)


def reabrir_e_medir(qual):
    desenhos.clear()
    j = janela_com(livro)
    t = j.tela_conferir
    m = mostrada(t, PAG)
    n = desenhos.count(PAG)
    d = do_zero(t, PAG)
    diz(caso=qual, filtro=t.projeto.paginas[PAG].filtro, desenhou_de_novo=n, igual_a_desenhada_do_comeco=igual(m, d))
    return j, t


if passo == "primeira":
    j = janela_com(livro)
    t = j.tela_conferir
    t.ir_para_pagina(PAG)
    t._escolher_filtro(MAGICO_PRO)
    m = mostrada(t, PAG)
    G.esperar_gravacoes(60)
    diz(igual=igual(m, do_zero(t, PAG)), arquivos={k: len(v) for k, v in pastas().items()})
    ini = time.monotonic(); fechar(j); diz(fechar_s=round(time.monotonic() - ini, 2))
elif passo == "reabrir":
    j, t = reabrir_e_medir("só reabrir")
    fechar(j)
elif passo == "mudar":
    j, t = reabrir_e_medir("antes de mudar")
    for nome, f in (("Preto e branco", lambda: t._escolher_filtro(PRETO_E_BRANCO)), ("força", lambda: t._escolher_forca("mais_escuro")),
                    ("corte", lambda: t._mover_recorte((0.1, 0.1, 0.8, 0.8))), ("desfazer o corte", t.desfazer), ("refazer o corte", t.refazer),
                    ("de volta ao Mágico pro", lambda: t._escolher_filtro(MAGICO_PRO))):
        f()
        assentar(t)
        diz(depois_de=nome, igual=igual(mostrada(t, PAG), do_zero(t, PAG)))
    G.esperar_gravacoes(60)
    fechar(j)
elif passo == "estragar":
    pasta = [p for p in G.raiz().iterdir()][0]
    for jeito in ("bytes trocados", "PNG inteiro com outros pontos", "cortado ao meio", "vazio", "tmp"):
        arqs = sorted(pasta.glob("*.pagina"))
        for a in arqs:
            b = bytearray(a.read_bytes())
            if jeito == "bytes trocados":
                for k in range(len(b) // 2, len(b) // 2 + 200):
                    b[k] ^= 0x5A
            elif jeito == "PNG inteiro com outros pontos":
                c = len(G._COMECO)
                tam = int.from_bytes(b[c:c + 4], "little")
                cab = json.loads(bytes(b[c + 4:c + 4 + tam]))
                ini = c + 4 + tam
                img = cv2.imdecode(np.frombuffer(bytes(b[ini:ini + cab["png"]]), np.uint8), cv2.IMREAD_UNCHANGED)
                if img is None:                                         # estragado no jeito anterior e nunca lido de novo
                    a.unlink()
                    continue
                img[img.shape[0] // 3:img.shape[0] // 2] = 0          # uma tarja preta, bem visível
                png = cv2.imencode(".png", img)[1].tobytes()
                resto = bytes(b[ini + cab["png"]:])
                cab["png"] = len(png)                                   # tudo certo, menos a soma dos pontos
                novo = json.dumps(cab).encode("utf-8")
                b = G._COMECO + len(novo).to_bytes(4, "little") + novo + png + resto
            elif jeito == "cortado ao meio":
                b = b[:len(b) // 2]
            elif jeito == "vazio":
                b = b""
            elif jeito == "tmp":
                a.with_name(a.stem + ".999.888.tmp").write_bytes(bytes(b[:len(b) // 3]))
                continue
            a.write_bytes(bytes(b))
        j, t = reabrir_e_medir(jeito + f" ({len(arqs)} arquivos)")
        G.esperar_gravacoes(60)
        diz(caso=jeito, pela_metade_na_pasta=len(list(pasta.glob("*.tmp"))), guardados=len(list(pasta.glob("*.pagina"))))
        fechar(j)
elif passo == "gravando":          # o processo que vai ser fechado à força no meio de uma gravação
    j = janela_com(livro)
    t = j.tela_conferir
    k = 0
    while True:
        t.ir_para_pagina(k % len(t.projeto.paginas))
        t._registrar("ajuste_filtro", "pagina", [t.indice_pagina], {"intensidade_magico": 10 + k % 80, "filtro": MAGICO_PRO}, "x")
        esperar(lambda: t.previas.ja_pronta(t.indice_pagina, t._dpi_atual) is not None, 300)
        k += 1
elif passo == "matar":
    vezes = 0
    for tentativa in range(6):
        p = subprocess.Popen([sys.executable, __file__, "gravando", str(livro)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        fim = time.monotonic() + 240
        pegou = False
        while time.monotonic() < fim:
            if G.raiz().exists() and list(G.raiz().glob("*/*.tmp")):
                p.kill()                       # só o processo que este programa abriu
                pegou = True
                break
        else:
            p.kill()
        p.wait()
        sobra = [(x.name[:12], x.stat().st_size) for x in G.raiz().glob("*/*.tmp")]
        diz(tentativa=tentativa + 1, fechado_durante_a_gravacao=pegou, pela_metade_que_ficou=sobra)
        if sobra:
            vezes += 1
        j, t = reabrir_e_medir("depois de fechado à força")
        diz(pela_metade_depois_de_abrir=len(list(G.raiz().glob("*/*.tmp"))), paginas=len(t.projeto.paginas))
        fechar(j)
        if vezes >= 2:
            break
elif passo == "dois":
    outro = Path(sys.argv[3])
    for volta in range(2):
        for qual in (livro, outro):
            desenhos.clear()
            j = janela_com(qual)
            t = j.tela_conferir
            certo = []
            for i in range(4):
                if volta == 0:
                    t.ir_para_pagina(i)
                    t._escolher_filtro(MAGICO_PRO)
                m = mostrada(t, i)
                certo.append((desenhos.count(i), igual(m, do_zero(t, i))))
            G.esperar_gravacoes(60)
            diz(volta=volta + 1, livro=qual.name, pasta=Path(t.previas.pasta_do_disco).name, desenhos_e_igual=certo)
            fechar(j)
elif passo == "trocado":          # o PDF de entrada é trocado por outro, com o mesmo nome e o mesmo número de páginas
    outro = Path(sys.argv[3])
    j = janela_com(livro)
    fechar(j)
    livro.write_bytes(outro.read_bytes())
    desenhos.clear()
    j = janela_com(livro)
    t = j.tela_conferir
    diz(caso="arquivo trocado", igual=igual(mostrada(t, 0), do_zero(t, 0)), pasta=Path(t.previas.pasta_do_disco).name)
    fechar(j)
elif passo == "falha":            # suspeita F: a procura da gravura falha uma vez (peça de mentira) e a página fica guardada
    import core.detectar_regioes as D
    verdadeira = D.detectar

    def quebra(*a, **k):
        raise MemoryError("de mentira")
    j = janela_com(livro)
    t = j.tela_conferir
    D.detectar = quebra
    t.ir_para_pagina(PAG)
    t._escolher_filtro(PRETO_E_BRANCO)
    com_falha = mostrada(t, PAG)
    D.detectar = verdadeira
    G.esperar_gravacoes(60)
    fechar(j)
    desenhos.clear()
    j = janela_com(livro)
    t = j.tela_conferir
    m = mostrada(t, PAG)
    vezes = desenhos.count(PAG)
    pdf = pdf_de_verdade(t.projeto, {PAG}, "falha")[PAG]
    diz(caso="gravura falhou uma vez", desenhou_de_novo=vezes, igual_a_falhada=igual(m, com_falha), igual_ao_pdf=igual(m, pdf),
        media=round(float(np.abs(cv2.cvtColor(m, cv2.COLOR_GRAY2BGR).astype(int) - pdf).mean()) if m.ndim == 2 and m.shape[:2] == pdf.shape[:2]
                    else float(np.abs(m.astype(int) - pdf).mean()) if m.shape == pdf.shape else -1, 2))
    cv2.imwrite(str(Path(sys.argv[3]) / "falha-tela.png"), cv2.resize(m, None, fx=0.25, fy=0.25, interpolation=cv2.INTER_AREA))
    cv2.imwrite(str(Path(sys.argv[3]) / "falha-pdf.png"), cv2.resize(pdf, None, fx=0.25, fy=0.25, interpolation=cv2.INTER_AREA))
    t._escolher_filtro(MAGICO_PRO)
    assentar(t)
    t._escolher_filtro(PRETO_E_BRANCO)
    assentar(t)
    diz(caso="trocar o filtro e voltar", igual_a_falhada=igual(mostrada(t, PAG), com_falha), igual_ao_pdf=igual(mostrada(t, PAG), pdf))
    fechar(j)
