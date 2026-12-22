"""Os tempos e a memória dos lugares 6 a 15 (itens 1 e 7 da ordem da segunda parte), iguais antes e depois.

O programa de verdade, escondido (QT_QPA_PLATFORM=offscreen: nenhuma janela na tela), com um livro feito das 6 páginas de
teste da ordem (cópia em _tmp; os arquivos do gabarito só são lidos), aberto do zero. Em cada página e em cada um dos
três filtros, mede do clique até o lugar ter a imagem e nada mais estar sendo feito por trás ("tudo pronto"):

  grupo "filtro" (um processo):
    cartoes      a ferramenta Filtro aberta, escolher o filtro: até os quatro cartões (e as figurinhas, que são os
                 mesmos) estarem prontos
    tela cheia   abrir "Filtros em tela cheia" com o filtro escolhido: até a página grande dela
    ver de perto abrir o "Ver de perto": até a página
    comparar     ligar o "comparar" do "Ver de perto", com o Original do outro lado: até as duas
  grupo "automatico" (outro processo):
    depois       a janela do Automático, "Limpar a folha" marcada, clicar o filtro: até o depois
    comparar     a tela cheia do Automático, o "comparar": até as duas telas
    caderno      "Montar cadernos" marcada, a etapa 7 aberta: até a folha do caderno

"Tudo pronto" é medido pela fila do programa (nada pedido nem andando), e não pela imagem posta: o jeito novo deixa a
imagem de antes na tela até a nova chegar (D-1046), e a imagem posta não diria nada. Cada grupo grava o máximo de memória
do processo.

Uso: python medir.py filtro|automatico SAIDA.json      (EDITOR_CODIGO = a pasta do programa a medir; vazio = esta
cópia). Mede só o que existe nas duas versões do programa (os mesmos botões e as mesmas peças da tela).
Seguro mudar: as páginas e a ordem das medidas (mudando junto para antes e depois). Arriscado: medir com outro programa
rodando no PC (os números servem só para comparar antes e depois feitos na mesma hora).
"""
from __future__ import annotations

import ctypes
import json
import os
import statistics
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
sys.path.insert(0, os.environ.get("EDITOR_CODIGO") or str(RAIZ))
TMP = RAIZ / "_tmp"
LIMITE_S = 120.0                 # o tempo máximo de uma medida
PAGINAS = ["palatino_p066", "palatino_p067", "siebmacher_p009", "marial_p007", "escola_p035", "graduale_p221"]


def memoria_mb() -> tuple[float, float]:
    """(o máximo de memória que este processo já usou, quanto usa agora), em MB (Windows, GetProcessMemoryInfo)."""
    class C(ctypes.Structure):
        _fields_ = [("cb", ctypes.c_ulong), ("falhas", ctypes.c_ulong)] + [
            (n, ctypes.c_size_t) for n in ("pico", "agora", "a", "b", "c", "d", "e", "f")]
    c = C()
    c.cb = ctypes.sizeof(c)
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.GetCurrentProcess.restype = ctypes.c_void_p
    p = ctypes.WinDLL("psapi", use_last_error=True)
    p.GetProcessMemoryInfo.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_ulong]
    if not p.GetProcessMemoryInfo(k.GetCurrentProcess(), ctypes.byref(c), c.cb):
        raise OSError("não consegui ler a memória do processo")
    return round(c.pico / 1024 / 1024, 1), round(c.agora / 1024 / 1024, 1)


def livro_de_teste() -> Path:
    """As 6 páginas de teste num PDF só (cópia em _tmp)."""
    import fitz
    lista = json.loads((RAIZ / "gabarito" / "lista.json").read_text(encoding="utf-8"))["paginas"]
    destino = TMP / "medir-parte2.pdf"
    if not destino.exists():
        junto = fitz.open()
        for nome in PAGINAS:
            with fitz.open(str(RAIZ / "gabarito" / lista[nome]["pdf"])) as um:
                junto.insert_pdf(um)
        junto.save(str(destino))
        junto.close()
    return destino


class Programa:
    """O programa aberto, escondido, com uma cópia do livro de teste, do zero."""

    def __init__(self) -> None:
        os.environ["QT_QPA_PLATFORM"] = "offscreen"
        import projetos
        guardados = TMP / "projetos-medir" / f"{time.time_ns()}"
        guardados.mkdir(parents=True)
        projetos.pasta_dos_projetos = lambda: guardados      # cada processo abre o livro do zero
        from PySide6.QtWidgets import QApplication

        from ui.janela_principal import JanelaPrincipal

        self.app = QApplication.instance() or QApplication([])
        livro = TMP / f"medir-{os.getpid()}.pdf"
        livro.write_bytes(livro_de_teste().read_bytes())
        self.janela = JanelaPrincipal()
        self.janela.resize(1400, 860)
        self.janela.abrir_livro(str(livro))
        self.t = self.janela.tela_conferir
        self.esperar(lambda: self.t.projeto is not None and self.t.previas is not None)
        assert {p.filtro for p in self.t.projeto.paginas} == {"original"}, "o livro não abriu do zero"
        if getattr(self.janela, "aviso_do_fundo", None) is not None:
            self.janela.aviso_do_fundo.done(0)
        self.esperar(lambda: getattr(self.janela, "medida_ao_abrir", None) is None
                     or not self.janela.medida_ao_abrir.isRunning())
        self.medidas: dict[str, list] = {}

    def esperar(self, condicao, segundos: float = 600.0) -> None:
        fim = time.perf_counter() + segundos
        while time.perf_counter() < fim:
            self.app.processEvents()
            if condicao():
                return
            time.sleep(0.004)
        raise TimeoutError("a tela não ficou pronta")

    def parado(self) -> bool:
        """Nada pedido nem andando na tela de conferir (nem os cartões)."""
        pv = self.t.previas
        cartoes = getattr(pv, "_pool_cartoes", None)
        return (not pv._pedidas and pv._pool.activeThreadCount() == 0
                and (cartoes is None or cartoes.activeThreadCount() == 0))

    def assentar(self, condicao=lambda: True, segundos: float = 600.0) -> None:
        """Até `condicao` e a fila parada valerem juntas por 0,35 s seguidos (TimeoutError depois de `segundos`)."""
        fim = time.perf_counter() + segundos
        calmo = time.perf_counter()
        while time.perf_counter() - calmo < 0.35:
            self.esperar(lambda: condicao() and self.parado(), max(0.1, fim - time.perf_counter()))
            self.app.processEvents()
            if not (condicao() and self.parado()):
                calmo = time.perf_counter()
            time.sleep(0.004)

    def medir(self, nome: str, acao, pronto) -> None:
        """O tempo do clique até `pronto()` e a fila parada (os 0,35 s de calma descontados). Se não fica pronto em
        LIMITE_S, anota -1 ("não terminou") e segue: no código de partida, a tela cheia dos filtros na Graduale 221 fica
        desenhando sem parar (a página e o que ela guarda passam do limite de memória, e a imagem pedida sai da memória
        logo que chega; ver o ONDE-PAREI)."""
        ini = time.perf_counter()
        acao()
        try:
            self.assentar(pronto, LIMITE_S)
            tempo = round(time.perf_counter() - ini - 0.35, 3)
        except TimeoutError:
            tempo = -1.0
        self.medidas.setdefault(nome, []).append(tempo)
        print(nome, self.t.indice_pagina + 1, tempo, memoria_mb(), flush=True)

    def fechar(self) -> dict:
        resumo = {k: {"mediana": statistics.median([x for x in v if x >= 0] or [-1.0]),
                      "maior": max(v), "nao_terminou": sum(1 for x in v if x < 0), "por_pagina": v}
                  for k, v in self.medidas.items()}
        self.t.previas.parar()
        self.janela.close()
        self.app.processEvents()
        return {"medidas": resumo, "pico_mb": memoria_mb()[0]}


def filtro() -> dict:
    from core.filtros import MAGICO_PRO, MELHORAR, ORIGINAL, PRETO_E_BRANCO
    from ui.tela_ampliada import TelaAmpliada
    from ui.widgets.filtros_tela_cheia import FiltrosEmTelaCheia
    from ui.widgets.trilha_agrupada import FERRAMENTA_FILTROS

    p = Programa()
    t = p.t
    p.assentar()
    for i in range(len(PAGINAS)):
        t.ir_para_pagina(i)
        t.escolher_ferramenta(FERRAMENTA_FILTROS)
        p.assentar()
        for qual in (PRETO_E_BRANCO, MELHORAR, MAGICO_PRO):
            p.medir("cartoes", lambda: t._escolher_filtro(qual),
                    lambda: all(c.ultima_amostra is not None for c in t.cartoes.values()))
            cheia = FiltrosEmTelaCheia(t, parent=p.janela)
            p.medir("tela cheia", lambda: cheia.escolher(qual), lambda: cheia._imagem(qual) is not None)
            cheia.reject()
            perto = []
            p.medir("ver de perto", lambda: perto.append(TelaAmpliada(t, parent=p.janela)),
                    lambda: perto[0].vista._pixmap is not None and not perto[0].vista.carregando)

            def comparar():
                perto[0].botao_comparar.setChecked(True)
                perto[0]._alternar_comparar()
                perto[0].combo_comparar.setCurrentIndex(perto[0].ordem_dos_filtros.index(ORIGINAL))
            p.medir("comparar do ver de perto", comparar,
                    lambda: perto[0].vista_b._pixmap is not None and not perto[0].vista_b.carregando)
            perto[0].close()
    return p.fechar()


def automatico() -> dict:
    from PySide6.QtCore import Qt

    from core import automatico as A
    from core.filtros import MAGICO_PRO, MELHORAR, PRETO_E_BRANCO

    p = Programa()
    t, janela = p.t, p.janela
    p.assentar()
    for i in range(len(PAGINAS)):
        t.ir_para_pagina(i)
        p.assentar()
        for qual in (PRETO_E_BRANCO, MELHORAR, MAGICO_PRO):
            grande = janela.abrir_o_automatico(A.LIMPAR)
            painel = grande.antes_e_depois
            p.esperar(lambda: not painel.calculando())
            for etapa in A.ETAPAS:
                item = grande.lista.item_da_etapa(etapa)
                querida = Qt.Checked if etapa == A.LIMPAR else Qt.Unchecked
                if item.checkState() != querida:
                    item.setCheckState(querida)
            p.esperar(lambda: not painel.calculando())

            def depois():
                grande.radios_de_filtro[qual].click()
                painel.pedir(agora=True)
            p.medir("automatico, depois", depois, lambda: not painel.calculando() and painel._depois is not None)
            painel.abrir_em_tela_cheia()
            cheia = painel.tela_cheia

            def comparar():
                cheia.botao_comparar.setChecked(True)
                cheia._alternar_comparar()
            p.medir("automatico, comparar", comparar,
                    lambda: not painel.calculando() and cheia.vista_a._pixmap is not None
                    and cheia.vista_b._pixmap is not None)
            cheia.reject()

            def caderno():
                grande.lista.item_da_etapa(A.CADERNOS).setCheckState(Qt.Checked)
                grande.painel_de_opcoes.lista.setCurrentItem(grande.painel_de_opcoes.lista.item_da_etapa(A.CADERNOS))
            folhas = []

            def pronto():
                f = getattr(grande, "folhas_do_caderno", None)
                if f is not None and not folhas:
                    folhas.append(f)
                return bool(folhas) and not folhas[0].calculando() and folhas[0].faces() is not None
            p.medir("caderno", caderno, pronto)
            janela._fechar_a_janela_do_automatico()
            from ui.automatico import _guardiao
            for tarefa in list(_guardiao().tarefas):
                tarefa.wait(600000)
    return p.fechar()


def main() -> None:
    qual, saida = sys.argv[1], Path(sys.argv[2])
    (TMP / "dados-medir").mkdir(parents=True, exist_ok=True)
    os.environ["LOCALAPPDATA"] = str(TMP / "dados-medir")
    r = {"filtro": filtro, "automatico": automatico}[qual]()
    saida.parent.mkdir(parents=True, exist_ok=True)
    saida.write_text(json.dumps(r, indent=1, ensure_ascii=False), encoding="utf-8")
    print("pico", r["pico_mb"], "MB")
    print(json.dumps({k: v["mediana"] for k, v in r["medidas"].items()}, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
