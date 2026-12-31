"""Os passos do teste, uma página por vez. Nada aqui muda o código deles nem o nosso.

    ferramenta(png, ...)   Tesseract (hOCR) e depois `recode_pdf`, do jeito que o manual deles manda (--from-imagestack).
    programa(...)          o nosso programa pelo Automático (as etapas pedidas) até o PDF (`pipeline.processar`, o "Processar").

Uso (com o Python do programa):
    python passar.py ferramenta|programa|hoje|depois|leve|tudo <nome> [<nome>...]
      ferramenta: imagens/<nome>.png -> saidas/<nome>-ia.pdf (a ferramenta ANTES de dividir, endireitar e cortar)
      programa:   saidas/<nome>-ia.pdf -> saidas/<nome>-ia-final.pdf (dividir, endireitar, cortar, "Tirar o fundo")
      hoje:       paginas/<nome>.pdf -> saidas/<nome>-hoje.pdf (o mesmo caminho, Preto e branco de fábrica)
      depois:     item 3: primeiro dividir, endireitar e cortar; a ferramenta depois; "Tirar o fundo" no fim
      leve:       item 4, só para achar a causa: a ferramenta com duas opções dela mesma mudadas (LEVE), depois o nosso programa
Arriscado mudar: DPI (a janela da conta deles é DPI/4) e LINGUA (linha lida com confiança < 20 é pulada)."""
from __future__ import annotations

import json
import subprocess
import sys
import threading
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lugares as L  # noqa: E402

DUPLAS = {"destino-018", "pedagogia-100", "pedagogia-204", "sabedoria-031"}
LINGUA = {"escola": "por", "destino": "por", "pedagogia": "por", "sabedoria": "por", "marial": "por+lat",
          "boecio": "por+lat", "graduale": "lat", "horas": "fra+lat"}
# A resolução de verdade de cada foto. Do PDF: Escola, Dicionário, Boécio, Sabedoria. Estimada pelo nosso programa (o PDF diz 72 ou
# mede errado): Horas, Graduale, Marial. Destino: dedução pela distância entre as linhas.
DPI = {"escola-005": 200, "escola-041": 200, "escola-007": 200, "escola-035": 200, "destino-018": 300, "pedagogia-100": 200,
       "pedagogia-204": 200, "horas-013": 138, "horas-047": 141, "graduale-221": 129, "marial-007": 93, "boecio-003": 150,
       "boecio-008": 150, "sabedoria-031": 342}
# As duas opções oficiais deles que o passo "leve" muda: não tirar pontinhos da máscara e comprimir menos as cores (as duas camadas).
LEVE = ["--denoise-mask", "none", "--hq-pages", "1", '--hq-fg-compression-flags=quality_mode:"rates";quality_layers:[20]',
        '--hq-bg-compression-flags=quality_mode:"rates";quality_layers:[20]']
MEMORIA_LIVRE = 3e9       # só começa um passo pesado com 3 GB livres (a ordem)


def esperar_memoria() -> None:
    import psutil
    if psutil.virtual_memory().available < MEMORIA_LIVRE:
        raise SystemExit(f"só {psutil.virtual_memory().available / 1e9:.1f} GB livres; o passo não começou")


class Medidor:
    """Roda um comando e mede o tempo e o pico de memória (ele e os filhos somados, a cada 30 ms)."""

    def __init__(self, comando, log: Path | None = None):
        import psutil
        self.pico = 0
        t = time.perf_counter()
        self.proc = subprocess.Popen([str(c) for c in comando], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                     creationflags=subprocess.CREATE_NO_WINDOW)

        def olhar():
            try:
                eu = psutil.Process(self.proc.pid)
            except psutil.Error:
                return
            while self.proc.poll() is None:
                soma = 0
                try:
                    todos = [eu, *eu.children(recursive=True)]
                except psutil.Error:
                    break
                for q in todos:
                    try:
                        soma += q.memory_info().rss
                    except psutil.Error:
                        pass
                self.pico = max(self.pico, soma)
                time.sleep(0.03)

        fio = threading.Thread(target=olhar, daemon=True)
        fio.start()
        self.texto = self.proc.communicate()[0].decode("utf8", "replace")
        self.segundos = time.perf_counter() - t
        fio.join(1)
        self.codigo = self.proc.returncode
        if log:
            log.write_text(" ".join(str(c) for c in comando) + f"\n\n[{self.codigo}] {self.segundos:.2f}s pico "
                           f"{self.pico / 1e6:.0f} MB\n\n{self.texto}", "utf8")
        if self.codigo:
            raise RuntimeError(f"{comando[0]} saiu com {self.codigo}:\n{self.texto[-3000:]}")


def ferramenta(png: Path, nome: str, dpi: int, lingua: str, extra=(), pilha: Path | None = None) -> dict:
    """O caminho deles, inteiro: devolve os tempos. Saída: TESTE/saidas/<nome>-ia.pdf e o hOCR. Para várias
    páginas (medir.py), `png` é a lista das fotos num .txt e `pilha` o padrão com * que a ferramenta deles recebe."""
    esperar_memoria()
    L.SAIDAS.mkdir(exist_ok=True)
    base = L.SAIDAS / f"{nome}-ocr"
    t = Medidor([L.TESSERACT, "--tessdata-dir", L.TESSDATA, "-l", lingua, "--dpi", dpi, png, base, "hocr"],
                L.SAIDAS / f"{nome}-tesseract.log")
    pdf = L.SAIDAS / f"{nome}-ia.pdf"
    r = Medidor([L.PY312, L.RECODE, "--from-imagestack", pilha or png, "--hocr-file", f"{base}.hocr", "--dpi", dpi,
                 "--mask-compression", "ccitt", "-J", "pillow", "--tmp-dir", L.TESTE / "tmp", *extra, "-o", pdf],
                L.SAIDAS / f"{nome}-recode.log")
    return {"nome": nome, "dpi": dpi, "lingua": lingua, "ocr_s": round(t.segundos, 2), "ocr_mb": round(t.pico / 1e6),
            "recode_s": round(r.segundos, 2), "recode_mb": round(r.pico / 1e6), "pdf_kb": pdf.stat().st_size // 1024,
            "saida": r.texto.strip()[-200:]}


def programa(entrada: Path, saida: Path, etapas: list[str], filtro: str = "") -> dict:
    """O nosso programa, de fábrica, da entrada ao PDF. `etapas`: "dividir", "endireitar", "cortar", "limpar"; `filtro`: "preto" ou
    "tirar_fundo", só com "limpar"."""
    esperar_memoria()
    L.abrir_programa()
    from core import automatico as A
    from core import camadas, pipeline
    from core.filtros import PRETO_E_BRANCO, TIRAR_FUNDO
    from core.pdf_io import abrir_pdf, info_paginas
    from modelos import Projeto

    p = Projeto(caminho_entrada=str(entrada), caminho_saida=str(saida), nome=saida.stem)
    doc = abrir_pdf(str(entrada))
    p.tem_camadas = camadas.pdf_tem_camadas(doc)
    A.livro_leve(p, [(i.largura_pt, i.altura_pt) for i in info_paginas(doc)])
    doc.close()
    opcoes = {"filtro_padrao": PRETO_E_BRANCO if filtro == "preto" else TIRAR_FUNDO} if "limpar" in etapas else {}
    A.rodar(p, A.Pedido(etapas=etapas, opcoes=opcoes))
    saida.unlink(missing_ok=True)
    pipeline._DECISOES_DO_FUNDO.clear()
    t = time.perf_counter()
    feito = pipeline.processar(p)
    return {"saida": Path(str(feito)).name, "tem_camadas": p.tem_camadas, "s": round(time.perf_counter() - t, 2),
            "paginas": [{"metade": g.metade, "filtro": g.filtro, "alertas": g.alertas} for g in p.paginas_ativas],
            "decisao_do_fundo": {str(k[-1]): v for k, v in pipeline._DECISOES_DO_FUNDO.items()}}


def do_livro_novo(nome: str) -> list[str]:
    return (["dividir"] if nome in DUPLAS else []) + ["endireitar", "cortar"]


def depois(n: str) -> dict:
    """Item 3: dividir, endireitar e cortar primeiro (sem filtro), a ferramenta em cada página pronta, "Tirar o fundo" no fim."""
    L.abrir_programa()
    import fitz
    folha = L.SAIDAS / f"{n}-folha.pdf"        # a mesma foto, no tamanho de papel de verdade
    with fitz.open() as d:
        pix = fitz.Pixmap(str(L.TESTE / "imagens" / f"{n}.png"))
        pg = d.new_page(width=pix.width * 72 / DPI[n], height=pix.height * 72 / DPI[n])
        pg.insert_image(pg.rect, filename=str(L.TESTE / "imagens" / f"{n}.png"))
        d.save(folha)
    r = {"cortar": programa(folha, L.SAIDAS / f"{n}-cortada.pdf", do_livro_novo(n))}
    with fitz.open(L.SAIDAS / f"{n}-cortada.pdf") as d:
        for i, pg in enumerate(d):
            x = pg.get_images()[0]
            dpi = round(x[2] / pg.rect.width * 72)
            png = L.SAIDAS / f"{n}-cortada-{i + 1}.png"
            fitz.Pixmap(d, x[0]).save(png)
            nome = f"{n}-depois-{i + 1}"
            r[nome] = ferramenta(png, nome, dpi, LINGUA[n.split("-")[0]])
            r[nome + "-final"] = programa(L.SAIDAS / f"{nome}-ia.pdf", L.SAIDAS / f"{nome}-final.pdf", ["limpar"], "tirar_fundo")
    return r


def main() -> None:
    passo, nomes = sys.argv[1], sys.argv[2:]
    for n in nomes:
        for p in (("ferramenta", "programa", "hoje") if passo == "tudo" else (passo,)):
            if p == "ferramenta":
                r = ferramenta(L.TESTE / "imagens" / f"{n}.png", n, DPI[n], LINGUA[n.split("-")[0]])
            elif p == "programa":
                r = programa(L.SAIDAS / f"{n}-ia.pdf", L.SAIDAS / f"{n}-ia-final.pdf", do_livro_novo(n) + ["limpar"], "tirar_fundo")
            elif p == "hoje":
                r = programa(L.PAGINAS / f"{n}.pdf", L.SAIDAS / f"{n}-hoje.pdf", do_livro_novo(n) + ["limpar"], "preto")
            elif p == "leve":
                r = {"ia": ferramenta(L.TESTE / "imagens" / f"{n}.png", f"{n}-leve", DPI[n], LINGUA[n.split("-")[0]], LEVE),
                     "final": programa(L.SAIDAS / f"{n}-leve-ia.pdf", L.SAIDAS / f"{n}-leve-final.pdf",
                                       do_livro_novo(n) + ["limpar"], "tirar_fundo")}
            else:
                r = depois(n)
            linha = json.dumps({"passo": p, "pagina": n, **r}, ensure_ascii=False, default=str)
            print(linha, flush=True)
            with open(L.TESTE / "passos.jsonl", "a", encoding="utf8") as f:
                f.write(linha + "\n")


if __name__ == "__main__":
    main()
