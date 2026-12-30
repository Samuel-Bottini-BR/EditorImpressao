"""Item 1 do conserto (30/12/2026): cada passo do desenho que pode dar erro e seguir calado. A página feita com o erro vai para o
disco e volta errada ao reabrir?

Cada passo são dois processos do programa de verdade (escondido, na pasta de dados do rascunho): no primeiro o passo dá erro e a
página é desenhada, guardada e o livro fechado; no segundo, SEM o erro, o livro é reaberto e a página da tela é comparada com a
desenhada do começo (é o que o PDF faria). O ERRO É PEÇA DE MENTIRA: posto de propósito onde o passo conversa com a biblioteca de
fora (a DLL devolvendo "faltou memória", o modelo levantando MemoryError). O resto é de verdade.

Uso: passos_com_erro.py erro|reabrir <passo> <livro.pdf>      (CONF_CODIGO e CONF_DADOS como em ../conferencia-parte3/comum.py)
Não muda nada do programa. Arriscado: pôr o erro mais para dentro (deixaria de ser o que o programa recebe)."""
import copy as _copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "conferencia-parte3"))
from comum import *  # noqa: F403, E402

import core.pipeline as P  # noqa: E402
from core import paginas_guardadas as G  # noqa: E402
from core import st_ferramentas as st  # noqa: E402
from core.filtros import MAGICO_PRO, MELHORAR, PRETO_E_BRANCO, TIRAR_FUNDO  # noqa: E402

chamadas = []


def _da_erro(*_a, **_k):
    chamadas.append(1)
    raise MemoryError("de mentira")


def dll(*nomes):
    """A ferramenta do ScanTailor devolve o código dela de "faltou memória"."""
    verdadeira = st.BibliotecaScanTailor.funcao

    def funcao(self, nome):
        if nome in nomes and verdadeira(self, nome) is not None:
            return lambda *_a: chamadas.append(1) or st.ERRO_MEMORIA
        return verdadeira(self, nome)
    st.BibliotecaScanTailor.funcao = funcao


def trocar(modulo, nome, novo=_da_erro):
    setattr(__import__(modulo, fromlist=["x"]), nome, novo)


def modelo_de_figuras():
    """O modelo de layout não consegue rodar (o erro é o do onnxruntime; quem engole é core/detectar_regioes)."""
    import core.detectar_regioes as D
    s = D._detector._carregar()
    assert s is not None, "o modelo não abriu"

    class Sessao:
        run = staticmethod(_da_erro)
    D._detector._sessao = Sessao()


def doxapy_falha():
    import doxapy
    doxapy.Binarization = _da_erro


def espessura():
    """A medida da grossura da letra falha só dentro da escolha automática do jeito do preto (o except de core/filtros que segue
    com o Sauvola); nos outros lugares a mesma conta segue inteira (lá o erro derruba o desenho todo, e nada é guardado)."""
    import core.filtros as F

    def so_na_escolha(conta):
        def nova(*a, **k):
            if sys._getframe(1).f_code.co_name == "escolher_algoritmo_automatico":
                _da_erro()
            return conta(*a, **k)
        return nova
    F._espessura_do_traco = so_na_escolha(F._espessura_do_traco)
    F._esqueleto = so_na_escolha(F._esqueleto)


def gravura_dll():
    """A DLL da gravura diz "faltou memória" (duas vezes: o programa tenta de novo) e o programa usa o detector antigo."""
    import core.detectar_regioes as D
    import core.gravura_scantailor as Gr
    D._AVISO_DA_TELA["ja_mostrado"] = True       # a caixa de aviso do programa esperaria um clique que não vem
    trocar("core.gravura_scantailor", "detectar_gravura",
           lambda *_a, **_k: chamadas.append(1) or Gr._indisponivel(Gr._MOTIVO_FALTOU_MEMORIA, "de mentira"))


PB = {"filtro": PRETO_E_BRANCO}
# passo: (campos da página, campos do livro, quem dá erro)
PASSOS = {
    "gravura": (PB, {}, lambda: trocar("core.detectar_regioes", "detectar")),
    # os dois que a ordem deixou de fora por a marcação ficar no projeto (aqui, para conferir se é assim)
    "gravura_pelo_antigo": (PB, {}, gravura_dll),
    "modelo_no_preto_e_branco": (PB, {}, modelo_de_figuras),
    "tirar_fundo": ({"filtro": TIRAR_FUNDO}, {}, lambda: trocar("core.camadas", "tirar_fundo")),
    "figuras_no_tirar_fundo": ({"filtro": TIRAR_FUNDO}, {}, lambda: trocar("core.detectar_regioes", "detectar")),
    "modelo_no_tirar_fundo": ({"filtro": TIRAR_FUNDO}, {}, modelo_de_figuras),
    "letras_com_a_cor": ({**PB, "letras_com_a_cor": True}, {}, lambda: dll("st_ferramentas_cores")),
    "reduzir_cores": ({"filtro": MELHORAR, "reduzir_cores": True}, {}, lambda: dll("st_ferramentas_cores")),
    "igualar_luz": ({**PB, "luz_igualar": True}, {}, lambda: dll("st_ferramentas_igualar_luz")),
    "chuvisco": ({**PB, "luz_chuvisco": 60}, {}, lambda: dll("st_ferramentas_wiener")),
    "suavizar": ({**PB, "luz_suavizar": True}, {}, lambda: dll("st_ferramentas_suavizar_cinza",
                                                              "st_ferramentas_suavizar_preto_e_branco")),
    "pontinhos": ({**PB, "limpar_pontinhos": "st_muito"}, {}, lambda: dll("st_ferramentas_pontinhos")),
    "jeito_do_scantailor": ({**PB, "algoritmo_preto_branco": "st_sauvola"}, {}, lambda: dll("st_ferramentas_preto_e_branco")),
    "desentortar": ({"filtro": MAGICO_PRO, "desentortar": "automatico"}, {}, lambda: dll("st_ferramentas_desentortar")),
    "endireitar": ({"filtro": MAGICO_PRO}, {"endireitar": True}, lambda: dll("st_ferramentas_endireitar")),
    "leitor_de_texto": ({**PB, "misto_so_as_letras": True}, {}, lambda: trocar("core.linhas_do_texto", "_detector")),
    "biblioteca_do_preto": (PB, {}, doxapy_falha),
    "grossura_da_letra": (PB, {}, espessura),
}


def do_zero(t):
    """A página desenhada do começo: sem a tela, sem a memória e sem o disco (o que o PDF faz)."""
    from core.pdf_io import abrir_pdf
    pr = _copy.deepcopy(t.projeto)
    doc = abrir_pdf(pr.caminho_entrada)
    try:
        return P.renderizar_pagina(doc, pr, pr.paginas[0], dpi=pr.qualidade_dpi)[0]
    finally:
        doc.close()


def cor(a):
    return a if a.ndim == 3 else cv2.cvtColor(a, cv2.COLOR_GRAY2BGR)


def diferenca(a, b):
    a, b = cor(a), cor(b)
    if a.shape != b.shape:
        return f"tamanhos {a.shape[:2]} e {b.shape[:2]}"
    d = np.abs(a.astype(int) - b.astype(int)).max(axis=2)
    return {"media": round(float(d.mean()), 3), "pontos_%": round(float((d > 24).mean() * 100), 3)}


qual, passo, livro = sys.argv[1], sys.argv[2], Path(sys.argv[3])
da_pagina, do_livro, por_o_erro = PASSOS[passo]
foto = DADOS / f"{passo}-com-erro.png"
j = janela_com(livro)
t = j.tela_conferir
if qual == "erro":
    por_o_erro()
    P._GEOMETRIAS.clear()
    for campo, valor in do_livro.items():
        setattr(t.projeto, campo, valor)
    t._registrar("ajuste_filtro", "pagina", [0], dict(da_pagina), "prova")
    assentar(t)
    m = t.previas.em_tamanho_real(0, pedir=False)
    assert m is not None, "a página não chegou"
    cv2.imwrite(str(foto), m)
    G.esperar_gravacoes(60)
    print(passo, "| o passo deu erro:", len(chamadas), "vezes | guardadas no disco:",
          len(list(G.raiz().glob("*/*.pagina"))), flush=True)
    j._salvar_agora()
    fechar(j)
else:
    desenhos = []
    _de_verdade = P._desenhar_a_pagina
    P._desenhar_a_pagina = lambda *a, **k: desenhos.append(1) or _de_verdade(*a, **k)
    assentar(t)
    n = len(desenhos)
    m = t.previas.em_tamanho_real(0, pedir=False)
    com_erro = cv2.imread(str(foto), cv2.IMREAD_UNCHANGED)
    cv2.imwrite(str(DADOS / f"{passo}-reaberta.png"), m)
    certa = do_zero(t)
    cv2.imwrite(str(DADOS / f"{passo}-certa.png"), certa)
    print(passo, "| reaberto:", json.dumps({
        "desenhou_de_novo": n, "igual_a_com_erro": diferenca(m, com_erro), "tela_x_certa": diferenca(m, certa),
        "com_erro_x_certa": diferenca(com_erro, certa)}, ensure_ascii=False), flush=True)
    fechar(j)
