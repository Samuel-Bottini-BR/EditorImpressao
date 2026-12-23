"""Peças comuns dos programas da investigação do corte (23/12/2026).

O que faz: monta, numa cópia, o projeto de cada livro com as MESMAS opções da
edição de 22/12 (lidas no projeto.json que a edição deixou na cópia dela,
`saida_teste/dados/EditorImpressao/projetos/<livro>/projeto.json`, ramo
edicao-livros-2026-12-22) e passa as páginas pelas funções do próprio
programa (core/pipeline.py), sem janela:

    medir_conteudo_do_livro  (a passada do "seguindo o conteúdo", a mesma que
                              o PDF faz antes de gerar)
    renderizar_pagina        (a página como sai, a mesma função do PDF)
    _caixa_do_livro          (o corte que vale, com o tamanho do livro)
    _medida_da_pagina        (a caixa do ScanTailor como a DLL devolveu,
                              antes das proteções do programa)

Nada do programa muda; nenhum livro de verdade é aberto para gravar (só as
cópias em rascunho_corte/livros/). A pasta de dados do programa fica em
rascunho_corte/dados (pasta_de_dados_dos_scripts), nunca a do Samuel.

O único passo que este arquivo escreve por conta própria é levar a página até
a página reta (girar pelo ângulo que o programa guardou), para medir de novo a
caixa crua do ScanTailor: é a mesma linha de _geometria_endireitando_antes
(rotacionar no cinza; a cunha preta para a borda preta) e serve só para
mostrar, não muda nada.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

RASCUNHO = RAIZ / "rascunho_corte"
LIVROS = RASCUNHO / "livros"
PROVAS = Path(__file__).resolve().parent

_isolada = False


def isolar():
    """LOCALAPPDATA numa pasta da cópia (nunca a pasta de dados do Samuel)."""
    global _isolada
    if _isolada:
        return
    from pasta_de_dados_dos_scripts import isolar_pasta_de_dados
    (RASCUNHO / "dados").mkdir(parents=True, exist_ok=True)
    isolar_pasta_de_dados("corte", raiz=RASCUNHO / "dados")
    _isolada = True


# As 16 páginas do conferente (número da página no PDF editado, igual ao do
# scan nos dois livros: nada foi tirado deles).
VERSOS = [1, 2, 3, 7, 18, 21, 22, 27, 54, 72]
MARXISMO = [124, 143, 144, 194, 201, 207]

# Os cortes que a edição de 22/12 gravou (projeto.json da edição,
# paginas[i].geometria_das_zonas.recorte: x, y, largura, altura em fração da
# página reta), copiados à mão com a ferramenta de ler. Servem para conferir
# que a cópia refez o MESMO corte.
CORTE_DA_EDICAO_VERSOS = {
    1: (0.020444300568837573, 0.03354867760367224, 0.8232790731871941, 0.8952280936384805),
    2: (0.0884074874558455, 0.056461188290477575, 0.823279073187194, 0.8952280936384807),
    3: (0.0, 0.0, 0.8232790731871941, 0.8952280936384805),
    7: (0.08750731279509041, 0.04723253815273662, 0.8232790731871941, 0.8952280936384805),
    18: (0.0, 0.0, 0.823279073187194, 0.8952280936384805),
    21: (0.0884074874558455, 0.0510219063615195, 0.823279073187194, 0.8952280936384805),
    22: (0.0884074874558455, 0.03673097075461745, 0.823279073187194, 0.8952280936384805),
    27: (0.0884074874558455, 0.0, 0.823279073187194, 0.8952280936384805),
    54: (0.0884074874558455, 0.0, 0.823279073187194, 0.8952280936384805),
    72: (0.088857574786223, 0.03864034664518461, 0.8232790731871941, 0.8952280936384805),
}
CORTE_DA_EDICAO_MARXISMO = {
    124: (0.01415929203539823, 0.002849814762040467, 0.8909766319532639, 0.9917355371900827),
    143: (0.024269748539497118, 0.0, 0.8909766319532639, 0.9967574942274422),
    144: (0.0706407162814326, 0.0, 0.8909766319532639, 0.9967574942274422),
    194: (0.09967297434594873, 0.0, 0.8909766319532639, 0.9967574942274422),
    201: (0.02265684531369067, 5.3854767156641804e-05, 0.8909766319532639, 0.9967574942274422),
    207: (0.013785877571755149, 0.0014787621481768592, 0.8909766319532639, 0.9967574942274422),
}


def projeto_versos(caminho: str):
    """MFS-010 como na edição (projeto.json da edição, 21h20 de 22/12):
    Automático só com Cortar seguindo o conteúdo e Margens iguais; sem
    endireitar, sem borda preta, sem filtro (Original)."""
    from modelos import ConfigFolha, ConfigPagina, Projeto
    import fitz
    n = fitz.open(caminho).page_count
    p = Projeto(caminho_entrada=caminho, nome="MFS-010", dividir_folhas=False,
                cortar_pelo_conteudo=True, borda_preta=False, limpar=False,
                filtro_padrao="original", endireitar=False, endireitar_como="scantailor",
                ordem_do_preparo="endireitar_antes", cortar_bordas=True,
                montar_cadernos=False, qualidade_dpi=300, detectar_regioes=True,
                margens_iguais=True, margens_mm=[10.0, 5.0, 10.0, 5.0])
    p.folhas = [ConfigFolha(indice=i, dividir=False) for i in range(n)]
    p.paginas = [ConfigPagina(indice=i, folha=i, filtro="original") for i in range(n)]
    return p


# MFS-006 (projeto.json da edição, PDF 4 das 22h04): as folhas 31 e 50
# giradas (rotacao 270), a capa com o corte a mão (0, 0, 1, 1: "não cortar
# esta") e Mágico pro, os 11 versos deixados em branco.
MARXISMO_GIRADAS = (30, 49)                 # índice da folha
MARXISMO_EM_BRANCO = (12, 24, 50, 64, 82, 84, 108, 128, 136, 154, 178)


def projeto_marxismo(caminho: str):
    """MFS-006 como na edição: Endireitar (ScanTailor), Cortar seguindo o
    conteúdo com a borda preta "até a moldura" pintando de branco, Limpar a
    folha em Preto e branco, Margens iguais."""
    from modelos import ConfigFolha, ConfigPagina, Projeto
    import fitz
    n = fitz.open(caminho).page_count
    p = Projeto(caminho_entrada=caminho, nome="MFS-006", dividir_folhas=False,
                cortar_pelo_conteudo=True, borda_preta=True, borda_preta_ate="ate_a_moldura",
                borda_preta_fazer="pintar", limpar=True, filtro_padrao="preto_e_branco",
                endireitar=True, endireitar_como="scantailor",
                ordem_do_preparo="endireitar_antes", cortar_bordas=True,
                montar_cadernos=False, qualidade_dpi=300, detectar_regioes=False,
                margens_iguais=True, margens_mm=[10.0, 5.0, 10.0, 5.0])
    p.folhas = [ConfigFolha(indice=i, dividir=False,
                            rotacao=270 if i in MARXISMO_GIRADAS else 0) for i in range(n)]
    p.paginas = [ConfigPagina(indice=i, folha=i, filtro="preto_e_branco") for i in range(n)]
    p.paginas[0].recorte = (0.0, 0.0, 1.0, 1.0)
    p.paginas[0].filtro = "magico_pro"
    for i in MARXISMO_EM_BRANCO:
        p.paginas[i].em_branco = True
    return p


def detalhe_do_corte(projeto, doc, indice: int) -> dict:
    """Tudo o que o programa decidiu sobre o corte de uma página, lido nas
    funções dele (depois da passada do livro):
      reta: a página reta (cinza), onde o corte é feito;
      st_crua: a caixa do ScanTailor como a DLL devolveu (pontos da reta);
      limite: a página dentro da borda preta (None sem a borda preta);
      st: a caixa depois das proteções do programa (_caixa_sem_comer);
      corte: o corte que vale (com o tamanho do livro), em pontos;
      recorte: o mesmo em fração (x, y, largura, altura);
      livro: (largura, altura) do livro em mm;
      tiradas: as peças que o próprio programa acha que ficaram de fora (o
               aviso "Corte deixou algo de fora");
      pecas_comum: quantas peças o corte comum achou (None = nenhuma conta)."""
    import cv2
    import numpy as np
    from core import pipeline, corte_pelo_conteudo as cc
    from core.endireitar import rotacionar, ANGULO_MINIMO
    from core.pdf_io import pagina_para_array
    from core import etapas

    pagina = projeto.paginas[indice]
    folha = projeto.folhas[pagina.folha]
    grande = pagina_para_array(doc, folha.indice, dpi=projeto.qualidade_dpi)
    pipeline._guardar_geometria(folha, pagina, projeto, grande, doc)
    geometria = pipeline._geometria_guardada(folha, pagina, projeto)
    angulo = float(geometria[1] or 0.0) if geometria else 0.0
    base = pipeline.preparar_para_recorte(grande, folha, pagina, projeto)
    cinza = base if base.ndim == 2 else cv2.cvtColor(base, cv2.COLOR_BGR2GRAY)
    girar = etapas.endireita(projeto, pagina) and abs(angulo) >= ANGULO_MINIMO
    reta = rotacionar(cinza, angulo) if girar else cinza
    cunha = (rotacionar(base, angulo, fundo=0) if girar else base) if pipeline._corta_pela_borda(projeto, pagina) else None
    dpi_scan = pipeline._dpi_do_scan(doc, folha)
    crua, _ = pipeline._medida_da_pagina(reta, projeto.qualidade_dpi, dpi_scan, projeto, cunha)
    achado = pipeline._caixa_do_livro(folha, pagina, projeto)
    # item 2.14: o que NAO e pintado de branco (fracao x0, y0, x1, y1 da reta);
    # None quando nao pinta (a funcao do programa decide)
    area = pipeline._area_que_fica(folha, pagina, projeto)
    saida = {"indice": indice, "angulo": angulo, "reta": reta,
             "area_que_fica": None if area is None else [float(v) for v in area],
             "st_crua": crua.caixa, "limite": crua.limite,
             "st": None, "corte": None, "recorte": geometria[0] if geometria else None,
             "livro": None, "tiradas": [], "pecas_comum": None, "candidatas": 0}
    if achado is not None:
        medido, caixa, livro = achado
        saida.update(st=medido.medida.caixa, corte=caixa,
                     livro=None if livro is None else livro.como_tupla(),
                     tiradas=cc.tiradas_do_corte(caixa, medido.candidatas),
                     pecas_comum=None if medido.pecas is None else len(medido.pecas),
                     candidatas=len(medido.candidatas))
        saida["recorte"] = cc.em_fracao(caixa, medido.medida.largura, medido.medida.altura)
    return saida


def tinta_fora(reta, corte, mm_por_ponto: float, minimo_mm: float = 1.0):
    """Conta independente (não é a do programa): as manchas de tinta da página
    reta que ficam INTEIRAS ou EM PARTE fora do corte, com 1 mm ou mais nos
    dois sentidos, sem as que encostam na beirada da imagem (fundo do scanner).
    Devolve [(x0, y0, x1, y1, fora_inteira)], em pontos. Tinta = mais escuro
    que a metade do tom do papel (o mesmo critério do aviso do programa,
    corte_pelo_conteudo.ESCURA_COMO_TINTA, aqui por ponto)."""
    import cv2
    import numpy as np
    papel = float(np.percentile(reta, 60))
    tinta = (reta < 0.5 * papel).astype(np.uint8)
    # junta as letras de uma mesma palavra/número (2 mm na horizontal)
    k = max(1, int(round(2.0 / mm_por_ponto)))
    junta = cv2.dilate(tinta, np.ones((max(1, k // 3), k), np.uint8))
    n, _rot, stats, _c = cv2.connectedComponentsWithStats(junta, connectivity=8)
    h, w = reta.shape[:2]
    x0c, y0c, x1c, y1c = corte
    minimo = minimo_mm / mm_por_ponto
    fora = []
    for i in range(1, n):
        x, y, ww, hh, area = stats[i]
        if ww < minimo or hh < minimo:
            continue
        if x <= 1 or y <= 1 or x + ww >= w - 1 or y + hh >= h - 1:
            continue
        a0, b0, a1, b1 = x, y, x + ww, y + hh
        dentro = a0 >= x0c and b0 >= y0c and a1 <= x1c and b1 <= y1c
        if dentro:
            continue
        inteira_fora = a1 <= x0c or a0 >= x1c or b1 <= y0c or b0 >= y1c
        fora.append((a0, b0, a1, b1, bool(inteira_fora)))
    return fora


def tinta_perdida(reta, regiao, mm_por_ponto: float, minimo_mm: float = 1.0):
    """Como tinta_fora, mas conta os PONTOS DE TINTA de verdade de cada mancha
    que ficam fora de `regiao` (x0, y0, x1, y1): a mancha engordada só serve
    para juntar as letras de um número ou de uma palavra. Devolve
    [(x0, y0, x1, y1, pontos_fora, fracao_fora)] das manchas com tinta fora.
    Assim a mancha que só passa da beirada por ter sido engordada não conta."""
    import cv2
    import numpy as np
    papel = float(np.percentile(reta, 60))
    tinta = (reta < 0.5 * papel).astype(np.uint8)
    k = max(1, int(round(2.0 / mm_por_ponto)))
    junta = cv2.dilate(tinta, np.ones((max(1, k // 3), k), np.uint8))
    n, rot, stats, _c = cv2.connectedComponentsWithStats(junta, connectivity=8)
    h, w = reta.shape[:2]
    rx0, ry0, rx1, ry1 = (int(round(v)) for v in regiao)
    dentro = np.zeros_like(tinta)
    dentro[max(0, ry0):max(0, ry1), max(0, rx0):max(0, rx1)] = 1
    minimo = minimo_mm / mm_por_ponto
    saida = []
    for i in range(1, n):
        x, y, ww, hh, _area = stats[i]
        if ww < minimo or hh < minimo:
            continue
        if x <= 1 or y <= 1 or x + ww >= w - 1 or y + hh >= h - 1:
            continue
        sl = (slice(y, y + hh), slice(x, x + ww))
        da_mancha = (rot[sl] == i) & (tinta[sl] > 0)
        total = int(da_mancha.sum())
        if total == 0:
            continue
        fora = int((da_mancha & (dentro[sl] == 0)).sum())
        if fora:
            saida.append((int(x), int(y), int(x + ww), int(y + hh), fora, fora / total))
    return saida
