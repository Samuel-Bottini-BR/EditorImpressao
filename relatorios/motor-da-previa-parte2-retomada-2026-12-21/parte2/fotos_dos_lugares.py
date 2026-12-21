"""As fotos da entrega (ordem de 21/12/2026, item 6: "os prints das páginas de teste em cada lugar, abertos um por um"):
cada lugar desta parte, numa página de teste, ao lado da página do PDF.

COMO. O programa de verdade, escondido (QT_QPA_PLATFORM=offscreen: nenhuma janela na tela do Samuel), com uma pasta de
dados só desta rodada. Cada página de teste vai num livro só dela (cópia da página-gabarito), aberto do zero, e faz o
CAMINHO dela, o do campo "caminho" de gabarito/lista.json (D-1004), pelo Automático: as etapas ligadas e o filtro.
  1. Antes de rodar: a janela do Automático com essas etapas e esse filtro marcados -> o depois (lugar 11), a tela cheia
     dele (12), o "comparar" da tela cheia (13: a página como está no livro e o depois) e, com "Montar cadernos"
     marcada, a folha do caderno (14).
  2. "Rodar" (o Automático de verdade, com as mesmas marcas, sem os cadernos) e o PDF.
  3. Na área de trabalho, a página pronta: os quatro cartões da ferramenta Filtro (6; as figurinhas do painel, 7, são as
     mesmas imagens), "Filtros em tela cheia" no filtro dela (8), o "Ver de perto" (9) e o "comparar" dele com o
     Original (10).
Cada foto: à esquerda o que a tela mostra, à direita a página do PDF diminuída ao mesmo tamanho, e embaixo a diferença
(a média em tons e a fração de pontos com mais de 48 tons). O PDF de cada filtro dos cartões é o do programa depois de
a pessoa escolher aquele filtro no painel (e voltar).

Uso: python fotos_dos_lugares.py <pasta com os PDFs de uma página> <pasta das fotos> pagina1,pagina2,... [caminhos.json]
Só páginas com o caminho escrito (D-1004: "sem caminho escrito, para e pergunta, não inventa"). `caminhos.json`
(opcional): o caminho de páginas que ainda não o têm em gabarito/lista.json, no mesmo formato do campo "caminho" de lá,
com a fonte (ex.: o Siebmacher 9 e o Marial 7, filtro escolhido pelo Samuel em 21/12/2026, D-1096; etapas da proposta
aceita em 11/12, D-1032). Ele vale só para esta rodada: a lista não é mexida.
"""

from __future__ import annotations

import copy
import json
import os
import sys
import time
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))

import cv2  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

DIFERENTE = 48


def _bgr(img):
    return img if img.ndim == 3 else cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)


def medir(tela: np.ndarray, pdf: np.ndarray) -> tuple[float, float, np.ndarray]:
    """(média de tons, fração > 48 tons, o PDF diminuído ao tamanho da tela): a conta de tests/test_motor_da_previa_
    parte2._medir."""
    t = _bgr(tela)
    r = _bgr(cv2.resize(pdf, (t.shape[1], t.shape[0]), interpolation=cv2.INTER_AREA))
    d = np.abs(t.astype(np.int16) - r.astype(np.int16))
    return float(d.mean()), float((d.max(axis=2) > DIFERENTE).mean()), r


def _fonte(tamanho: int):
    for nome in ("arial.ttf", "segoeui.ttf", "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(nome, tamanho)
        except OSError:
            continue
    return ImageFont.load_default()


def foto(pares: list[tuple[str, np.ndarray, np.ndarray]], titulo: str, legenda: str, destino: Path) -> list[dict]:
    """Uma foto: para cada (nome, tela, pdf), a tela e o PDF lado a lado, com a diferença embaixo. Devolve as medidas."""
    altura = 520
    blocos, medidas = [], []
    for n, (nome, tela, pdf) in enumerate(pares):
        media, fora, reduzido = medir(tela, pdf)
        if os.environ.get("FOTOS_CRUAS"):       # para achar a causa de uma diferença: as duas imagens, cruas
            np.savez_compressed(Path(os.environ["FOTOS_CRUAS"]) / f"{destino.stem}-{n}.npz", tela=tela, pdf=pdf)
        medidas.append({"o que": nome, "media": round(media, 3), "fora": round(fora, 5),
                        "tamanho": list(tela.shape[:2])})
        escala = altura / tela.shape[0]
        lado = [cv2.resize(_bgr(x), (max(1, int(x.shape[1] * escala)), altura), interpolation=cv2.INTER_AREA)
                for x in (tela, reduzido)]
        bloco = np.full((altura + 90, lado[0].shape[1] * 2 + 30, 3), 255, np.uint8)
        bloco[40:40 + altura, :lado[0].shape[1]] = lado[0]
        bloco[40:40 + altura, lado[0].shape[1] + 30:] = lado[1]
        blocos.append((bloco, nome, media, fora, lado[0].shape[1]))
    largura = sum(b[0].shape[1] for b in blocos) + 40 * (len(blocos) + 1)
    medida = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    texto = max(medida.textlength(titulo, font=_fonte(30)), medida.textlength(legenda, font=_fonte(20)))
    tela_toda = Image.new("RGB", (int(max(largura, 1400, texto + 80)), altura + 90 + 150), "white")
    desenho = ImageDraw.Draw(tela_toda)
    desenho.text((40, 15), titulo, fill=(20, 20, 20), font=_fonte(30))
    desenho.text((40, 60), legenda, fill=(60, 60, 60), font=_fonte(20))
    x = 40
    for bloco, nome, media, fora, meia in blocos:
        tela_toda.paste(Image.fromarray(cv2.cvtColor(bloco, cv2.COLOR_BGR2RGB)), (x, 110))
        desenho.text((x, 112), f"{nome}: na tela", fill=(0, 70, 160), font=_fonte(20))
        desenho.text((x + meia + 30, 112), "a página do PDF", fill=(0, 120, 60), font=_fonte(20))
        cor = (0, 120, 60) if media == 0 else (180, 0, 0)
        desenho.text((x, 110 + 40 + altura + 15),
                     f"diferença: {media:.2f} tons em média; {100 * fora:.2f}% dos pontos com mais de {DIFERENTE} tons",
                     fill=cor, font=_fonte(20))
        x += bloco.shape[1] + 40
    tela_toda.save(destino)
    return medidas


def main() -> None:
    from pasta_de_dados_dos_scripts import isolar_pasta_de_dados

    dados = isolar_pasta_de_dados("fotos_dos_lugares")
    import projetos
    from PySide6.QtCore import QCoreApplication, Qt
    from PySide6.QtWidgets import QApplication

    import core.pipeline as P
    from core import automatico as A
    from core.cadernos import montar_a_folha
    from core.filtros import NOMES_AMIGAVEIS, ORIGINAL
    from core.motor_da_pagina import diminuir
    from tests.test_motor_da_previa_na_tela import _numpy
    from ui.automatico import _guardiao
    from ui.janela_principal import JanelaPrincipal
    from ui.tela_ampliada import TelaAmpliada
    from ui.widgets.filtros_tela_cheia import FiltrosEmTelaCheia
    from ui.widgets.folhas_do_caderno import DPI_DA_FOLHA
    from ui.widgets.trilha_agrupada import FERRAMENTA_FILTROS

    app = QApplication.instance() or QApplication([])
    (dados / "projetos").mkdir(exist_ok=True)
    projetos.pasta_dos_projetos = lambda: dados / "projetos"
    pasta_pdfs, saida = Path(sys.argv[1]), Path(sys.argv[2])
    saida.mkdir(parents=True, exist_ok=True)
    lista = json.loads((RAIZ / "gabarito" / "lista.json").read_text(encoding="utf-8"))["paginas"]
    pelo_nome = {v: k for k, v in A.NOMES.items()}
    filtro_pelo_nome = {v: k for k, v in NOMES_AMIGAVEIS.items()}
    resultado: dict = {}

    def esperar(condicao, motivo, segundos=600.0):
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
            return n[0] > 8
        esperar(ok, motivo)

    def pdf_do(projeto, nome, sem_margens=False):
        """As imagens que o processar entrega ao escritor do PDF (sem cadernos), na ordem do PDF. `sem_margens`: o
        mesmo livro com as margens iguais desligadas (o "Ver de perto" mostra a página sem elas: a lista dos lugares
        que as mostram é a da D-547, e ele não está nela)."""
        entregues = []
        escrever = P._escrever
        P._escrever = lambda e, img, mono, p: (entregues.append(img.copy()), escrever(e, img, mono, p))[1]
        try:
            c = copy.deepcopy(projeto)
            c.montar_cadernos = False
            if sem_margens:
                c.margens_iguais = False
            c.caminho_saida = str(dados / f"{nome}.pdf")
            P.processar(c)
        finally:
            P._escrever = escrever
        return entregues

    extras = json.loads(Path(sys.argv[4]).read_text(encoding="utf-8")) if len(sys.argv) > 4 else {}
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
        livro = dados / f"{nome}.pdf"
        livro.write_bytes((pasta_pdfs / f"{nome}.pdf").read_bytes())
        janela.abrir_livro(str(livro))
        tela = janela.tela_conferir
        esperar(lambda: tela.projeto is not None, "o livro")
        if getattr(janela, "aviso_do_fundo", None) is not None:
            janela.aviso_do_fundo.done(0)
        como_estava = pdf_do(janela.projeto, f"{nome}-como-estava")[0]
        fotos = {}

        # 1. o Automático, antes de rodar
        grande = janela.abrir_o_automatico()
        painel = grande.antes_e_depois
        calmo(lambda: not painel.calculando(), "a janela do Automático")
        for etapa in A.ETAPAS:
            item = grande.lista.item_da_etapa(etapa)
            querida = Qt.Checked if etapa in etapas else Qt.Unchecked
            if item.checkState() != querida:
                item.setCheckState(querida)
        grande.radios_de_filtro[filtro].click()
        calmo(lambda: not painel.calculando(), "o depois")
        depois = painel._depois[1].copy()
        painel.abrir_em_tela_cheia()
        calmo(lambda: not painel.calculando(), "a tela cheia")
        cheia = painel.tela_cheia
        depois_cheia = cheia.visor._crus[1].copy()
        cheia.botao_comparar.setChecked(True)
        cheia._alternar_comparar()
        calmo(lambda: not painel.calculando() and cheia.vista_a._pixmap is not None
              and cheia.vista_b._pixmap is not None and not cheia.vista_a.carregando
              and not cheia.vista_b.carregando, "o comparar")
        comparar_a, comparar_b = _numpy(cheia.vista_a._pixmap), _numpy(cheia.vista_b._pixmap)
        cheia.reject()
        grande.lista.item_da_etapa(A.CADERNOS).setCheckState(Qt.Checked)
        grande.painel_de_opcoes.lista.setCurrentItem(grande.painel_de_opcoes.lista.item_da_etapa(A.CADERNOS))
        folhas = grande.folhas_do_caderno
        calmo(lambda: not folhas.calculando() and folhas.faces() is not None, "o caderno")
        frente = folhas.faces()[0].copy()
        folha = folhas.folhas()[folhas.posicao]
        grande.lista.item_da_etapa(A.CADERNOS).setCheckState(Qt.Unchecked)
        janela._fechar_a_janela_do_automatico()
        for tarefa in list(_guardiao().tarefas):
            tarefa.wait(600000)

        # 2. rodar e o PDF
        assert janela.rodar_o_automatico(esperar=True, perguntar=False)
        calmo(lambda: not tela.previas._pedidas and tela.previas._pool.activeThreadCount() == 0, "a tela parar")
        do_pdf = pdf_do(janela.projeto, f"{nome}-depois")[0]
        dpi = janela.projeto.qualidade_dpi
        posicoes = [p for lado in folha for p in (lado.esquerda, lado.direita) if p is not None and p < 1]
        frente_do_pdf = montar_a_folha(folha[0], folha[1], {p: diminuir(do_pdf, dpi, DPI_DA_FOLHA) for p in posicoes})[0]
        assert janela.projeto.paginas[0].filtro == filtro, (janela.projeto.paginas[0].filtro, filtro)
        fotos["11-12-o-depois-do-automatico"] = ("o depois do Automático e a tela cheia dele (lugares 11 e 12)",
                                                 [("o depois", depois, do_pdf), ("a tela cheia", depois_cheia, do_pdf)])
        fotos["13-o-comparar-do-automatico"] = ("o \"comparar\" da tela cheia do Automático (lugar 13)",
                                                [("como está no livro", comparar_a, como_estava),
                                                 ("o depois", comparar_b, do_pdf)])
        fotos["14-o-caderno"] = ("a frente da folha do caderno, etapa 7 do Automático (lugar 14)",
                                 [("a frente", frente, frente_do_pdf)])

        # 3. a área de trabalho, com a página pronta
        tela.ir_para_pagina(0)
        tela.escolher_ferramenta(FERRAMENTA_FILTROS)

        def parado():
            pv = tela.previas
            return not pv._pedidas and pv._pool.activeThreadCount() == 0
        calmo(lambda: parado() and all(c.ultima_amostra is not None for c in tela.cartoes.values()), "os cartões")
        cartoes = {f: c.ultima_amostra.copy() for f, c in tela.cartoes.items()}
        pdf_com = {}
        for f in cartoes:
            if f != filtro:
                tela.paineis.filtro_da_pagina.filtro_escolhido.emit(f)
                calmo(parado, "a página no outro filtro")
            pdf_com[f] = pdf_do(janela.projeto, f"{nome}-{f}")[0]
            if f != filtro:
                tela.desfazer()
                calmo(parado, "voltar o filtro")
        assert janela.projeto.paginas[0].filtro == filtro
        fotos["06-07-os-cartoes-do-filtro"] = ("os quatro cartões da ferramenta Filtro e as figurinhas (lugares 6 e 7)",
                                               [(NOMES_AMIGAVEIS[f], img, pdf_com[f]) for f, img in cartoes.items()])
        cheia_f = FiltrosEmTelaCheia(tela, parent=janela)
        cheia_f.escolher(filtro)
        calmo(lambda: parado() and cheia_f._imagem(filtro) is not None, "a tela cheia dos filtros")
        cheia_f.atualizar()
        fotos["08-filtros-em-tela-cheia"] = ("\"Filtros em tela cheia\" (lugar 8)",
                                             [("a página grande", _numpy(cheia_f.vista.depois), do_pdf)])
        cheia_f.reject()
        perto = TelaAmpliada(tela, parent=janela)
        calmo(lambda: parado() and perto.vista._pixmap is not None and not perto.vista.carregando, "o Ver de perto")
        perto.atualizar()
        img_perto = _numpy(perto.vista._pixmap)
        perto.botao_comparar.setChecked(True)
        perto._alternar_comparar()
        perto.combo_comparar.setCurrentIndex(perto.ordem_dos_filtros.index(ORIGINAL))
        calmo(lambda: parado() and perto.vista_b._pixmap is not None and not perto.vista_b.carregando
              and perto._imagem_do_outro_filtro() is not None, "o comparar do Ver de perto")
        perto.atualizar()
        img_comparar = _numpy(perto.vista_b._pixmap)
        perto.close()
        if getattr(janela.projeto, "margens_iguais", False):
            # o "Ver de perto" mostra a página sem as margens iguais (como sempre foi; D-547 não o inclui): compara-se
            # com a página do PDF sem elas
            perto_pdf = pdf_do(janela.projeto, f"{nome}-sem-margens", sem_margens=True)[0]
            tela.paineis.filtro_da_pagina.filtro_escolhido.emit(ORIGINAL)
            calmo(parado, "a página no Original")
            perto_original = pdf_do(janela.projeto, f"{nome}-original-sem-margens", sem_margens=True)[0]
            tela.desfazer()
            calmo(parado, "voltar o filtro")
            nota = " (sem as margens iguais)"
        else:
            perto_pdf, perto_original, nota = do_pdf, pdf_com[ORIGINAL], ""
        fotos["09-ver-de-perto"] = ("o \"Ver de perto\" (lugar 9)", [("a página" + nota, img_perto, perto_pdf)])
        fotos["10-o-comparar-do-ver-de-perto"] = ("o \"comparar\" do \"Ver de perto\", com o Original (lugar 10)",
                                                  [("o Original" + nota, img_comparar, perto_original)])

        resultado[nome] = {"caminho": legenda, "fotos": {}}
        for chave, (titulo, pares) in fotos.items():
            arquivo = saida / f"{nome}-{chave}.png"
            resultado[nome]["fotos"][arquivo.name] = foto(pares, f"{rotulo} — {titulo}", legenda, arquivo)
            print(arquivo.name, json.dumps(resultado[nome]["fotos"][arquivo.name], ensure_ascii=False), flush=True)
        tela.previas.parar()
        janela.close()
        QCoreApplication.processEvents()
    (saida / "medidas.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
