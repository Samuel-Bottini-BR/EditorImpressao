"""As 7 paginas que o Samuel ja viu, nos tres filtros: a tela antes do motor, a tela agora e o PDF (item 6 da ordem).

O caminho e o de relatorios/investigacao-previa-2026-12-11/previa_contra_pdf.py: a copia do livro, recem-aberta no programa
de verdade (escondido), sem o Automatico; a pagina; o filtro, pelo mesmo metodo do clique no cartao; a tela assentar. A
pagina sai inteira, sem cortar nem endireitar. O PDF e gerado so daquela pagina, pelo processar.

Uso (da raiz da copia):
  python .../prints.py fotografar antes      (EDITOR_CODIGO = a pasta do codigo de antes)
  python .../prints.py fotografar depois
  python .../prints.py montar                grava prints/<livro>-p<pagina>-<filtro>.jpg, prints/resumo.png (as 7 paginas
                                             no Melhorar, so o pedaco que diferia) e prints/medidas.json (aqui ao lado)
As fotos soltas ficam em _tmp/prints/ (fora do git). So le o acervo: os livros sao copiados para la.

A imagem montada tem tres faixas, no mesmo enquadramento: azul (a tela antes), verde (a tela agora) e cinza (o PDF,
diminuido ao tamanho da tela pela conta do programa). A esquerda, a pagina inteira; a direita, ampliado, o pedaco em que a
tela de antes mais diferia do PDF, com o lugar em volta marcado de vermelho nas tres.
"""
from __future__ import annotations

import copy
import json
import os
import shutil
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
sys.path.insert(0, os.environ.get("EDITOR_CODIGO") or str(RAIZ))
TMP = RAIZ / "_tmp" / "prints"
ACERVO = Path("D:/programas/EditorImpressao-arquivos/TESTES EDITOR DE IMPRESSAO/LIVROS PARA TESTE")
# comeco do nome do arquivo, nome curto, nome na imagem, paginas (de 1 em diante)
LIVROS = [("Na escola", "escola", "Na escola de Jesus", (5, 41)), ("Giovambattista", "palatino", "Palatino", (66, 67)),
          ("Schön", "siebmacher", "Siebmacher", (9, 11)), ("Marial", "marial", "Marial", (7,))]
FILTROS = {"preto_e_branco": "Preto e branco", "melhorar": "Melhorar", "magico_pro": "Mágico pro"}


def gravar(caminho: Path, img) -> None:
    import cv2
    caminho.parent.mkdir(parents=True, exist_ok=True)
    cv2.imencode(".png", img)[1].tofile(str(caminho))


def ler(caminho: Path):
    import cv2
    import numpy as np
    img = cv2.imdecode(np.fromfile(str(caminho), np.uint8), cv2.IMREAD_UNCHANGED)
    return img if img.ndim == 3 else cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)


def fotografar(qual: str) -> None:
    os.environ["QT_QPA_PLATFORM"] = "offscreen"
    os.environ["LOCALAPPDATA"] = str(TMP / "dados")
    # Uma pasta nova por rodada: o programa reconhece o livro pelo conteudo e reabriria o projeto da outra
    guardados = TMP / "projetos" / f"{time.time_ns()}"
    guardados.mkdir(parents=True)
    (TMP / "livros").mkdir(exist_ok=True)
    import projetos
    projetos.pasta_dos_projetos = lambda: guardados
    from PySide6.QtWidgets import QApplication

    from core import pipeline as P
    from core.pdf_io import abrir_pdf, pagina_para_array
    from ui.janela_principal import JanelaPrincipal

    app = QApplication.instance() or QApplication([])

    def esperar(condicao, segundos=600.0):
        fim = time.monotonic() + segundos
        while time.monotonic() < fim:
            app.processEvents()
            if condicao():
                return
            time.sleep(0.01)
        raise TimeoutError("a tela nao ficou pronta")

    for comeco, curto, _nome, paginas in LIVROS:
        faltam = [(n, f) for n in paginas for f in FILTROS if not (TMP / qual / f"{curto}-p{n}-{f}-pdf.png").exists()]
        if not faltam:
            continue
        livro = TMP / "livros" / f"{curto}.pdf"
        if not livro.exists():
            shutil.copyfile(next(p for p in ACERVO.glob("*.pdf") if p.name.startswith(comeco)), livro)
        janela = JanelaPrincipal()
        janela.resize(1400, 860)
        janela.abrir_livro(str(livro))
        tela = janela.tela_conferir
        esperar(lambda: tela.projeto is not None and tela.previas is not None)
        if getattr(janela, "aviso_do_fundo", None) is not None:
            janela.aviso_do_fundo.done(0)
        assert {p.filtro for p in tela.projeto.paginas} == {"original"}, "o livro nao abriu do zero"
        pv = tela.previas

        def assentar(i):
            calma = [0]

            def calmo():
                parado = (pv.ja_pronta(i, tela._dpi_atual) is not None and not pv._pedidas
                          and not getattr(pv, "_medidas_a_espera", None) and pv._pool.activeThreadCount() == 0)
                calma[0] = calma[0] + 1 if parado else 0
                return calma[0] > 100                     # um segundo seguido sem nada na fila
            esperar(calmo)

        for n, filtro in faltam:
            i = n - 1
            tela.ir_para_pagina(i)
            tela._escolher_filtro(filtro)
            assentar(i)
            base = TMP / qual / f"{curto}-p{n}-{filtro}"
            gravar(Path(f"{base}-tela.png"), pv.ja_pronta(i, tela._dpi_atual))
            so_ela = copy.deepcopy(tela.projeto)
            for p in so_ela.paginas:
                p.apagada = p.indice != so_ela.paginas[i].indice
            so_ela.montar_cadernos = False
            so_ela.caminho_saida = f"{base}.pdf"
            entregues = []
            escrever = P._escrever
            P._escrever = lambda e, img, mono, p: (entregues.append(img.copy()), escrever(e, img, mono, p))[1]
            try:
                feito = P.processar(so_ela)
            finally:
                P._escrever = escrever
            gravar(Path(f"{base}-entregue.png"), entregues[0])
            doc = abrir_pdf(feito)
            assert len(doc) == len(entregues) == 1
            gravar(Path(f"{base}-pdf.png"), pagina_para_array(doc, 0, dpi=300))
            doc.close()
            print(qual, base.name, flush=True)
        pv.parar()
        janela.close()
        app.processEvents()


def _o_lugar(antes, pdf, janela):
    """O canto (x, y) do pedaco de tamanho `janela` (largura, altura) em que mais falta (ou sobra) tinta de verdade: o ponto
    que nao tem igual na outra imagem nem no ponto vizinho (a letra so mais grossa nao conta tanto quanto a que falta). E a
    diferenca da pagina inteira, em % dos pontos, pela mesma conta da investigacao de 12/12."""
    import cv2
    import numpy as np
    cinza = lambda a: cv2.GaussianBlur(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), (3, 3), 0).astype(int)
    dif = (np.abs(cinza(antes) - cinza(pdf)) > 48).astype(np.float32)
    a, b = (cv2.cvtColor(i, cv2.COLOR_BGR2GRAY) for i in (antes, pdf))
    vizinhos = np.ones((3, 3), np.uint8)
    sem_igual = lambda de, em: np.maximum(de.astype(int) - cv2.dilate(em, vizinhos), cv2.erode(em, vizinhos).astype(int) - de)
    falta = (np.maximum(sem_igual(a, b), sem_igual(b, a)) > 64).astype(np.float32)
    h, w = falta.shape                           # a beirada do scanner nao interessa: so o miolo da pagina
    falta[:int(0.03 * h)] = falta[int(0.97 * h):] = 0
    falta[:, :int(0.1 * w)] = falta[:, int(0.9 * w):] = 0
    soma = cv2.boxFilter(falta, -1, janela, normalize=False, anchor=(0, 0), borderType=cv2.BORDER_CONSTANT)
    altura, largura = dif.shape
    soma = soma[:max(1, altura - janela[1]), :max(1, largura - janela[0])]
    y, x = np.unravel_index(int(soma.argmax()), soma.shape)
    ys, xs = np.nonzero(falta[y:y + janela[1], x:x + janela[0]])      # o meio do que falta, no meio do pedaco
    if len(ys):
        x = min(max(0, x + int(xs.mean()) - janela[0] // 2), largura - janela[0])
        y = min(max(0, y + int(ys.mean()) - janela[1] // 2), altura - janela[1])
    return int(x), int(y), 100 * float(dif.mean())


def _o_resumo(paginas, letra) -> None:
    """Uma imagem so, no modelo dos prints de pergunta: uma faixa por situacao, as mesmas paginas na mesma ordem."""
    import cv2
    from PIL import Image, ImageDraw

    largo, alto, vezes = 290, 230, 2                  # o pedaco de cada pagina, ampliado `vezes`
    quadro = Image.new("RGB", (20 + (largo + 12) * len(paginas) + 8, 120 + 3 * (alto + 112)), "white")
    p = ImageDraw.Draw(quadro)
    p.text((20, 10), "As 7 páginas no filtro Melhorar: a tela agora é a do PDF", font=letra(38, True), fill="black")
    p.text((20, 64), "Livro recém-aberto, sem o Automático. De cada página, o pedaço em que a tela de antes mais diferia do PDF, "
           "ampliado.", font=letra(23), fill=(60, 60, 60))
    for f in range(3):
        topo = 110 + f * (alto + 112)
        cor, titulo, frase, _img = paginas[0][1][f]
        p.rectangle((0, topo, quadro.width, topo + 52), fill=cor)
        p.text((20, topo + 6), titulo, font=letra(30, True), fill="white")
        p.text((30 + p.textlength(titulo, font=letra(30, True)), topo + 13), frase, font=letra(23), fill="white")
        for c, (nome, faixas, cx, cy) in enumerate(paginas):
            img, (w, h) = faixas[f][3], (largo // vezes, alto // vezes)
            x = min(max(0, cx - w // 2), img.shape[1] - w)
            y = min(max(0, cy - h // 2), img.shape[0] - h)
            perto = cv2.resize(img[y:y + h, x:x + w], (largo, alto), interpolation=cv2.INTER_CUBIC)
            ox, oy = 20 + c * (largo + 12), topo + 88
            p.text((ox, topo + 57), nome.replace("Na escola de Jesus", "Escola"), font=letra(21, True), fill="black")
            quadro.paste(Image.fromarray(cv2.cvtColor(perto, cv2.COLOR_BGR2RGB)), (ox, oy))
            p.rectangle((ox, oy, ox + largo, oy + alto), outline=(220, 0, 0) if f == 0 else (150, 150, 150), width=3 if f == 0 else 1)
    quadro.save(AQUI / "prints" / "resumo.png", optimize=True)


def montar() -> None:
    import cv2
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont

    from core.motor_da_pagina import diminuir

    letra = lambda t, forte=False: ImageFont.truetype("C:/Windows/Fonts/" + ("segoeuib.ttf" if forte else "segoeui.ttf"), t)
    AZUL, VERDE, CINZA = (31, 78, 160), (24, 120, 60), (90, 90, 90)
    LARGURA, ALTO = 1700, 560
    medidas, do_resumo = {}, []
    for _comeco, curto, nome, paginas in LIVROS:
        for n in paginas:
            for filtro, nome_do_filtro in FILTROS.items():
                caso = f"{curto}-p{n}-{filtro}"
                antes, agora = (ler(TMP / q / f"{caso}-tela.png") for q in ("antes", "depois"))
                entregue = ler(TMP / "depois" / f"{caso}-entregue.png")
                assert np.array_equal(entregue, ler(TMP / "antes" / f"{caso}-entregue.png")), f"{caso}: o PDF mudou"
                pdf = diminuir(entregue, 300, 110)
                do_arquivo = diminuir(ler(TMP / "depois" / f"{caso}-pdf.png"), 300, 110)
                if do_arquivo.shape != pdf.shape:
                    do_arquivo = cv2.resize(do_arquivo, (pdf.shape[1], pdf.shape[0]), interpolation=cv2.INTER_AREA)
                if antes.shape != pdf.shape:
                    antes = cv2.resize(antes, (pdf.shape[1], pdf.shape[0]), interpolation=cv2.INTER_AREA)
                altura, largura = pdf.shape[:2]
                # o pedaco ampliado: a area da direita, tres vezes o tamanho da tela (ou o que couber)
                inteira = max(1, round(largura * ALTO / altura))
                a_direita = LARGURA - inteira - 60
                vezes = max(3.0, a_direita / largura, ALTO / altura)
                pw, ph = min(largura, int(a_direita / vezes)), min(altura, int(ALTO / vezes))
                lugar = (min(pw, max(24, pw // 5)), min(ph, max(16, ph // 4)))
                lx, ly, dif_antes = _o_lugar(antes, pdf, lugar)
                x = min(max(0, lx + lugar[0] // 2 - pw // 2), largura - pw)
                y = min(max(0, ly + lugar[1] // 2 - ph // 2), altura - ph)
                dif_agora = _o_lugar(agora, pdf, lugar)[2] if agora.shape == pdf.shape else 100.0
                medidas[caso] = {
                    "a tela de antes difere do PDF em % dos pontos": round(dif_antes, 2),
                    "a tela de agora difere do PDF em % dos pontos": round(dif_agora, 2),
                    "a tela de agora e a do PDF, ponto por ponto": bool(np.array_equal(agora, pdf)),
                    "o arquivo do PDF contra a tela de agora, diferenca media por ponto (0 a 255)":
                        round(float(np.abs(do_arquivo.astype(int) - agora.astype(int)).mean()), 3)
                        if agora.shape == do_arquivo.shape else None}
                faixas = [(AZUL, "ANTES: a tela do programa", "o que a página grande mostrava", antes),
                          (VERDE, "AGORA: a tela do programa", "o que a página grande mostra", agora),
                          (CINZA, "O PDF", "a página que sai, no tamanho da tela", pdf)]
                if filtro == "melhorar":
                    do_resumo.append((f"{nome}, {n}", faixas, lx + lugar[0] // 2, ly + lugar[1] // 2))
                quadro = Image.new("RGB", (LARGURA, 130 + 3 * (ALTO + 74)), "white")
                p = ImageDraw.Draw(quadro)
                p.text((20, 12), f"{nome}, página {n}: {nome_do_filtro}", font=letra(40, True), fill="black")
                p.text((20, 70), f"Livro recém-aberto, sem o Automático, filtro {nome_do_filtro}. À direita, "
                       "o pedaço ampliado; em vermelho, onde a tela de antes mais diferia do PDF.", font=letra(23), fill=(60, 60, 60))
                topo = 120
                for cor, titulo, frase, img in faixas:
                    p.rectangle((0, topo, LARGURA, topo + 52), fill=cor)
                    p.text((20, topo + 6), titulo, font=letra(30, True), fill="white")
                    p.text((30 + p.textlength(titulo, font=letra(30, True)), topo + 13), frase, font=letra(23), fill="white")
                    rgb = lambda a: Image.fromarray(cv2.cvtColor(a, cv2.COLOR_BGR2RGB))
                    quadro.paste(rgb(cv2.resize(img, (inteira, ALTO), interpolation=cv2.INTER_AREA if altura > ALTO
                                                else cv2.INTER_CUBIC)), (20, topo + 62))
                    esc = ALTO / altura
                    p.rectangle((20, topo + 62, 20 + inteira, topo + 62 + ALTO), outline=(150, 150, 150))
                    p.rectangle((20 + x * esc, topo + 62 + y * esc, 20 + (x + pw) * esc, topo + 62 + (y + ph) * esc),
                                outline=(200, 0, 0), width=3)
                    perto = cv2.resize(img[y:y + ph, x:x + pw], (round(pw * vezes), round(ph * vezes)),
                                       interpolation=cv2.INTER_CUBIC)
                    ox, oy = 40 + inteira, topo + 62
                    quadro.paste(rgb(perto), (ox, oy))
                    p.rectangle((ox, oy, ox + perto.shape[1], oy + perto.shape[0]), outline=(150, 150, 150))
                    folga = 34
                    p.ellipse((max(ox + 2, ox + (lx - x) * vezes - folga), max(oy + 2, oy + (ly - y) * vezes - folga),
                               min(ox + perto.shape[1] - 2, ox + (lx - x + lugar[0]) * vezes + folga),
                               min(oy + perto.shape[0] - 2, oy + (ly - y + lugar[1]) * vezes + folga)),
                              outline=(220, 0, 0), width=4)
                    topo += ALTO + 74
                (AQUI / "prints").mkdir(exist_ok=True)
                quadro.save(AQUI / "prints" / f"{caso}.jpg", quality=88, optimize=True)        # (em PNG dariam 37 MB)
                print(caso, medidas[caso], flush=True)
    _o_resumo(do_resumo, letra)
    (AQUI / "prints" / "medidas.json").write_text(json.dumps(medidas, indent=1, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    fotografar(sys.argv[2]) if sys.argv[1] == "fotografar" else montar()
