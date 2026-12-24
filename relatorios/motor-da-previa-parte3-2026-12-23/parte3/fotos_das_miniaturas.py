"""As fotos da entrega da terceira parte do motor (item 8): em cada página de teste, pelo caminho dela, a miniatura da tira
e a figurinha de "Todas as páginas" (pelo "ver todas" e pelo "escolher páginas..." do Automático), ao lado da página do
PDF diminuída ao mesmo tamanho, com a diferença embaixo.

COMO (o mesmo jeito de relatorios/motor-da-previa-parte2-retomada-2026-12-21/parte2/fotos_dos_lugares.py, cujas ajudas
`foto` e `medir` são usadas daqui): o programa de verdade, escondido (QT_QPA_PLATFORM=offscreen: nenhuma janela na tela do
Samuel; a janela é "mostrada" na plataforma escondida, para a tira e a grade saberem o que está à vista), uma pasta de
dados só desta rodada, cada página num livro só dela (cópia da página-gabarito), aberto do zero; o CAMINHO dela (o campo
"caminho" de gabarito/lista.json; o Siebmacher 9 e o Marial 7, o da segunda parte, D-1096) pelo Automático: as etapas
ligadas e o filtro, "Rodar"; o PDF de verdade (as imagens entregues ao escritor do PDF).

Uso: python fotos_das_miniaturas.py <pasta dos PDFs de uma página> <pasta das fotos> pagina1,pagina2,... [caminhos.json]
"""

from __future__ import annotations

import copy
import importlib.util
import json
import os
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
sys.path.insert(0, str(RAIZ))
os.environ["QT_QPA_PLATFORM"] = "offscreen"

_spec = importlib.util.spec_from_file_location(
    "fotos_dos_lugares", RAIZ / "relatorios/motor-da-previa-parte2-retomada-2026-12-21/parte2/fotos_dos_lugares.py")
_lugares = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_lugares)
foto = _lugares.foto


def main() -> None:
    from pasta_de_dados_dos_scripts import isolar_pasta_de_dados

    dados = isolar_pasta_de_dados("fotos_das_miniaturas", RAIZ / "_tmp")
    import projetos
    from PySide6.QtCore import QCoreApplication, Qt
    from PySide6.QtWidgets import QApplication

    import core.pipeline as P
    from core import automatico as A
    from core.filtros import NOMES_AMIGAVEIS
    from tests.test_motor_da_previa_na_tela import _numpy
    from ui.automatico import _guardiao
    from ui.janela_principal import JanelaPrincipal

    app = QApplication.instance() or QApplication([])
    (dados / "projetos").mkdir(exist_ok=True)
    projetos.pasta_dos_projetos = lambda: dados / "projetos"
    pasta_pdfs, saida = Path(sys.argv[1]), Path(sys.argv[2])
    saida.mkdir(parents=True, exist_ok=True)
    lista = json.loads((RAIZ / "gabarito" / "lista.json").read_text(encoding="utf-8"))["paginas"]
    extras = json.loads(Path(sys.argv[4]).read_text(encoding="utf-8")) if len(sys.argv) > 4 else {}
    pelo_nome = {v: k for k, v in A.NOMES.items()}
    filtro_pelo_nome = {v: k for k, v in NOMES_AMIGAVEIS.items()}
    resultado: dict = {}

    def esperar(condicao, motivo, segundos=900.0):
        fim = time.monotonic() + segundos
        while time.monotonic() < fim:
            app.processEvents()
            if condicao():
                return
            time.sleep(0.01)
        raise SystemExit(f"não chegou a tempo: {motivo}")

    def calmo(condicao, motivo):
        n = [0]

        def ok():
            n[0] = n[0] + 1 if condicao() else 0
            return n[0] > 12
        esperar(ok, motivo)

    for nome in sys.argv[3].split(","):
        caminho = lista[nome].get("caminho") or extras.get(nome)
        if not caminho:
            print(nome, "sem caminho escrito: fora (D-1004)", flush=True)
            continue
        etapas = {pelo_nome[n] for n, v in caminho["etapas"].items() if v == "ligada"}
        filtro = filtro_pelo_nome[caminho["filtro"]]
        ligadas = ", ".join(n for n, v in caminho["etapas"].items() if v == "ligada")
        rotulo = f"{lista[nome]['livro'].split(chr(92))[-1][:40]}, página {lista[nome]['pagina']}"
        legenda = f"caminho: livro aberto do zero; Automático com {ligadas}; filtro {caminho['filtro']}"
        janela = JanelaPrincipal()
        janela.resize(1400, 860)
        janela.show()
        janela.move(-3000, -3000)
        livro = dados / f"{nome}.pdf"
        livro.write_bytes((pasta_pdfs / f"{nome}.pdf").read_bytes())
        janela.abrir_livro(str(livro))
        tela = janela.tela_conferir
        esperar(lambda: tela.projeto is not None, "o livro")
        if getattr(janela, "aviso_do_fundo", None) is not None:
            janela.aviso_do_fundo.done(0)
        grande = janela.abrir_o_automatico()
        for etapa in A.ETAPAS:
            item = grande.lista.item_da_etapa(etapa)
            querida = Qt.Checked if etapa in etapas else Qt.Unchecked
            if item.checkState() != querida:
                item.setCheckState(querida)
        grande.radios_de_filtro[filtro].click()
        janela._fechar_a_janela_do_automatico()
        for tarefa in list(_guardiao().tarefas):
            tarefa.wait(600000)
        assert janela.rodar_o_automatico(esperar=True, perguntar=False)

        def parado():
            pv = tela.previas
            return (not pv._pedidas and pv._pool.activeThreadCount() == 0 and tela.tira._pool.activeThreadCount() == 0
                    and tela.todas._pool.activeThreadCount() == 0)

        def da_tira():
            return tela.tira._como_sai.get(0, ("",))[0] == tela._chave_da_miniatura(0)
        calmo(lambda: parado() and da_tira(), "a miniatura da tira")
        tira = _numpy(tela.tira._miniaturas[0]._pixmap)
        entregues = []
        escrever = P._escrever
        P._escrever = lambda e, img, mono, p: (entregues.append(img.copy()), escrever(e, img, mono, p))[1]
        try:
            c = copy.deepcopy(janela.projeto)
            c.montar_cadernos = False
            c.caminho_saida = str(dados / f"{nome}-pdf.pdf")
            P.processar(c)
        finally:
            P._escrever = escrever
        do_pdf = entregues[0]
        figurinhas = {}
        for nome_do_caminho, abrir in (("ver todas", tela.miniaturas.botao_ver_todas.click),
                                       ("escolher páginas...", tela.paineis.automatico.botao_escolher.click)):
            abrir()
            calmo(lambda: parado() and tela.todas.quadros and tela.todas.quadros[0].pixmaps[0] is not None,
                  f"a figurinha ({nome_do_caminho})")
            figurinhas[nome_do_caminho] = _numpy(tela.todas.quadros[0].pixmaps[0])
            tela.todas.voltar.emit()
            app.processEvents()
        pares = [("a tira", tira, do_pdf)] + [(f"Todas as páginas ({k})", v, do_pdf) for k, v in figurinhas.items()]
        arquivo = saida / f"{nome}-miniaturas.png"
        resultado[nome] = {"caminho": legenda, "medidas": foto(
            pares, f"{rotulo} — a miniatura da tira e a figurinha de \"Todas as páginas\"", legenda, arquivo)}
        print(arquivo.name, json.dumps(resultado[nome]["medidas"], ensure_ascii=False), flush=True)
        tela.previas.parar()
        janela.close()
        QCoreApplication.processEvents()
    (saida / "medidas.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
