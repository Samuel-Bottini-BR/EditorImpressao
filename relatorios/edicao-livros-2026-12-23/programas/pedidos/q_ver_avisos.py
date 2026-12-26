# Na janela "Antes de processar" (aberta pelo p29): lê a lista inteira (páginas e motivos), guarda as páginas em
# GUARDA["lista_avisos"], clica "ver" (como o Kaique: volta às páginas, sem processar) e, para CADA página da lista, vai
# até ela na tela e desenha a página como ela vai sair, com a MESMA função da área de trabalho e do PDF
# (core.pipeline.renderizar_pagina, D-1041), num mosaico com o número e o motivo. Eu abro o mosaico antes de continuar
# (lição de 21/12 e 23/12: continuar sem abrir as páginas da lista foi erro). Não muda nada no projeto além do que a
# própria tela faz ao mostrar a página (os avisos que dependem do desenho).
# Continuação de 24/12. Seguro mudar: o tamanho das figurinhas. Arriscado: clicar "continuar" aqui.
import fitz
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from core import avisos as AV
from core import pipeline as PL
m = modal()
if m is None or type(m).__name__ != "JanelaDosAvisos":
    escreva("NÃO HÁ janela 'Antes de processar' aberta:", type(m).__name__ if m else None)
else:
    p = J.projeto
    linhas = {}
    for a in m.avisos:
        if a.alvo == AV.FOLHA:
            nums = [pg.indice + 1 for pg in p.paginas if pg.folha == a.indice and not pg.apagada]
        else:
            nums = [a.indice + 1]
        for n in nums:
            linhas.setdefault(n, []).append(a.titulo)
    escreva("frase:", m.rotulo.text())
    escreva("lista (%d linhas, %d páginas):" % (len(m.avisos), len(linhas)))
    for n in sorted(linhas):
        escreva(f"  p. {n}: {'; '.join(linhas[n])}")
    # só desenho as páginas que eu ainda não abri neste livro e nesta variante (as outras já estão nos mosaicos de antes)
    ja = GUARDA.get("lista_avisos", {}) if GUARDA.get("lista_de") == (GUARDA.get("nome"), GUARDA.get("variante")) else {}
    desenhar = [n for n in sorted(linhas) if n not in ja]
    escreva("a desenhar (ainda não abertas):", desenhar)
    GUARDA["lista_avisos"] = {**ja, **linhas}
    # cada vez que a lista cresce, o mosaico novo ganha um número (a, b, c...), para não apagar o que eu ainda vou abrir
    GUARDA["lista_vez"] = GUARDA.get("lista_vez", 0) + 1 if ja else 1
    GUARDA["lista_de"] = (GUARDA.get("nome"), GUARDA.get("variante"))
    m.botao_ver.click()
    esperar(5, lambda: modal() is None)
    c = J.tela_conferir
    doc = fitz.open(p.caminho_entrada)
    figs = []
    fonte = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 16)
    fonte_p = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 12)
    for n in desenhar:
        c.ir_para_pagina(n - 1)
        esperar(0.5)
        img, _mono = PL.renderizar_pagina(doc, p, p.paginas[n - 1], dpi=50)
        arr = np.asarray(img)
        if arr.ndim == 3:
            arr = arr[..., ::-1]
        im = Image.fromarray(arr).convert("RGB")
        im.thumbnail((330, 440))
        cel = Image.new("RGB", (340, 480), "#888")
        cel.paste(im, ((340 - im.width) // 2, 36))
        d = ImageDraw.Draw(cel)
        d.text((4, 2), f"p. {n}", fill="red", font=fonte)
        d.text((4, 18), "; ".join(linhas[n])[:48], fill="black", font=fonte_p)
        figs.append(cel)
    doc.close()
    por_imagem = 24
    caminhos = []
    for k in range(0, len(figs), por_imagem):
        grupo = figs[k:k + por_imagem]
        col = 6
        lin = (len(grupo) + col - 1) // col
        mos = Image.new("RGB", (col * 340, lin * 480), "white")
        for i, f in enumerate(grupo):
            mos.paste(f, ((i % col) * 340, (i // col) * 480))
        dest = CONF / f"{GUARDA.get('nome','x')}-avisos-{GUARDA.get('variante','')}-{chr(96 + GUARDA['lista_vez'])}{k // por_imagem + 1}.png"
        dest.parent.mkdir(parents=True, exist_ok=True)
        mos.save(dest)
        caminhos.append(str(dest))
    escreva("mosaicos:", caminhos)
