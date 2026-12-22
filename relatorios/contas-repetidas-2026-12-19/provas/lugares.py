"""Conta o que cada lugar do programa refaz para a MESMA pagina (item 3 da ordem): abrir a folha, medir o corte, procurar
a gravura, filtrar a pagina. Sem janela: chama as funcoes do nucleo que cada tela chama, com a resolucao dela, na ordem em
que o Kaique passaria pelos lugares (lidos em ui/tarefas.py, ui/tela_conferir.py, ui/tela_ampliada.py,
ui/widgets/filtros_tela_cheia.py, ui/automatico.py, ui/widgets/tira_miniaturas.py e todas_as_paginas.py). Nao mede tempo.

A "segunda parte da previa" (ramo motor-da-previa-parte2-2026-12-15, so lido) nao roda aqui: os lugares dela sao imitados
com a mesma funcao que ela chama (renderizar_com_filtro na resolucao do PDF, com os guardados da pagina da vez).

Uso: python lugares.py PAGINA SAIDA.json"""
import comum

import copy
import json
import sys
from pathlib import Path

import core.automatico as A
import core.detectar_regioes as D
import core.filtros as F
import core.pdf_io as pdf_io
import core.endireitar as E
import core.pipeline as P
import core.recortar as R
from core import etapas
from core.motor_da_pagina import Guardados, usando
from core.pdf_io import abrir_pdf

agora: dict = {}


def _contando(onde, nome, rotulo):
    """Troca onde.nome por uma que anota a chamada (rotulo devolve (conta, detalhe), ou None para nao anotar)."""
    de_verdade = getattr(onde, nome)

    def nova(*a, **k):
        texto = rotulo(*a, **k)
        if texto:
            agora.setdefault(texto[0], []).append(texto[1])
        return de_verdade(*a, **k)
    setattr(onde, nome, nova)
    return nova


def _qual_filtro(img, filtro, *a, **k):
    return ("filtrar a pagina", filtro) if filtro not in ("original", "tirar_fundo") else None


def instalar() -> None:
    P.pagina_para_array = _contando(pdf_io, "pagina_para_array", lambda _d, _i, dpi=0: ("abrir a folha", int(dpi)))
    _contando(P, "detectar_bordas", lambda img, *a, **k: ("medir o corte", f"{img.shape[1]}x{img.shape[0]}"))
    _contando(P, "detectar_angulo", lambda img, *a, **k: ("medir o angulo", f"{img.shape[1]}x{img.shape[0]}"))
    _contando(D, "detectar", lambda img, *a, **k: ("procurar a gravura", f"{img.shape[1]}x{img.shape[0]}"))
    R.detectar_bordas, E.detectar_angulo = P.detectar_bordas, P.detectar_angulo      # o Automatico mede por aqui
    P.aplicar_filtro_com_selecao = _contando(P, "aplicar_filtro_com_selecao", _qual_filtro)
    P.aplicar_filtro = _contando(P, "aplicar_filtro", _qual_filtro)


def lugar(fichas: list, nome: str, fazer) -> None:
    agora.clear()
    fazer()
    fichas.append({"lugar": nome, **{k: list(v) for k, v in agora.items()}})
    print(f"{nome}: " + "; ".join(f"{k} {len(v)} ({', '.join(map(str, v))})" for k, v in agora.items()), flush=True)


def livro_novo(nome):
    """O livro recem-aberto: nenhuma etapa do Automatico ligada, a pagina no Original."""
    projeto = comum.projeto_da(nome, "original")
    projeto.cortar_bordas = projeto.endireitar = projeto.limpar = projeto.detectar_regioes = False
    projeto.passou_pelo_automatico = False
    P._GEOMETRIAS.clear()
    F._KS_GUARDADOS.clear()
    return projeto


def escolher(pagina, filtro) -> None:
    pagina.filtro = filtro
    etapas.marcar_mexida_a_mao(pagina, etapas.FILTRO)


def main() -> None:
    nome, saida = sys.argv[1:3]
    instalar()
    projeto = livro_novo(nome)
    pagina = projeto.paginas[0]
    doc = abrir_pdf(projeto.caminho_entrada)
    grande = projeto.qualidade_dpi
    guardados = Guardados(0)
    hoje: list[dict] = []

    def pagina_grande():
        with usando(guardados):
            P.renderizar_pagina(doc, projeto, pagina, dpi=grande)

    def regua():
        pagina.clareza_melhorar = 60
        pagina_grande()

    def cartoes():
        base = P.preparar_metade(pdf_io.pagina_para_array(doc, 0, dpi=70), projeto.folhas[0], pagina, projeto)
        for filtro in comum.FILTROS:
            if filtro != pagina.filtro:
                P.filtro_com_as_caixinhas(base, pagina, filtro, 70, 50, 50, 50)

    def tela_cheia():
        for filtro in ("original", *comum.FILTROS):
            P.renderizar_com_filtro(doc, projeto, pagina, filtro, dpi=150)

    def comparar():
        base = P.preparar_metade(pdf_io.pagina_para_array(doc, 0, dpi=220), projeto.folhas[0], pagina, projeto)
        P.filtro_com_as_caixinhas(base, pagina, "preto_e_branco", 220, 50, 50, 50)

    def automatico(filtro):
        pedido = A.Pedido(etapas=[A.ENDIREITAR, A.CORTAR, A.LIMPAR, A.GRAVURAS], opcoes={"filtro_padrao": filtro},
                          pular_mexidas=False)
        copia = A.copia_para_a_previa(projeto)
        A.antes_da_pagina(doc, copy.deepcopy(copia), 0, 180)
        A.depois_da_pagina(doc, copia, pedido, 0, 180)

    def pdf():
        P._pagina_pronta(projeto, doc, projeto.folhas[0], pagina, P._FolhaDaVez(), 0)

    print(f"== {nome}: hoje, livro novo, pagina no Original", flush=True)
    lugar(hoje, "a pagina grande, no Original", pagina_grande)
    lugar(hoje, "os cartoes e figurinhas dos filtros", cartoes)
    lugar(hoje, "os filtros em tela cheia (os quatro)", tela_cheia)
    escolher(pagina, "melhorar")
    lugar(hoje, "escolher o Melhorar: a pagina grande", pagina_grande)
    lugar(hoje, "mexer na regua: a pagina grande", regua)
    lugar(hoje, "o Ver de perto", lambda: P.renderizar_pagina(doc, projeto, pagina, dpi=220))
    lugar(hoje, "o comparar do Ver de perto", comparar)
    lugar(hoje, "os filtros em tela cheia, com a pagina no Melhorar", tela_cheia)
    lugar(hoje, "o depois do Automatico (Preto e branco)", lambda: automatico("preto_e_branco"))
    lugar(hoje, "o depois do Automatico, outra opcao (Magico pro)", lambda: automatico("magico_pro"))
    lugar(hoje, "a miniatura da tira", lambda: pdf_io.pagina_para_array(doc, 0, dpi=20))
    lugar(hoje, "o quadro de Todas as paginas", lambda: pdf_io.pagina_para_array(doc, 0, dpi=72))
    lugar(hoje, "gerar o PDF", pdf)

    # o Automatico num livro recem-aberto, antes de qualquer filtro a mao: cada opcao clicada
    projeto = livro_novo(nome)
    pagina = projeto.paginas[0]
    print(f"== {nome}: o Automatico num livro recem-aberto", flush=True)
    for filtro in ("preto_e_branco", "melhorar", "magico_pro"):
        lugar(hoje, f"livro recem-aberto, o depois do Automatico, opcao {filtro}", lambda f=filtro: automatico(f))

    parte2: list[dict] = []
    for estado in ("no Original, gravura ainda nao procurada", "no Melhorar, gravura ja achada"):
        projeto = livro_novo(nome)
        pagina = projeto.paginas[0]
        guardados = Guardados(0)
        print(f"== {nome}: a segunda parte da previa, imitada, pagina {estado}", flush=True)
        if "Melhorar" in estado:
            escolher(pagina, "melhorar")
        pagina_grande()
        for filtro in comum.FILTROS:
            if filtro == pagina.filtro:
                continue

            def cartao(filtro=filtro):
                with usando(guardados):
                    P.renderizar_com_filtro(doc, projeto, pagina, filtro, dpi=grande)
            lugar(parte2, f"{estado}: o cartao {filtro}", cartao)
        escolher(pagina, "preto_e_branco")
        lugar(parte2, f"{estado}: escolher o Preto e branco, a pagina grande", pagina_grande)
    doc.close()
    Path(saida).write_text(json.dumps({"hoje": hoje, "segunda_parte_imitada": parte2}, ensure_ascii=False, indent=1),
                           encoding="utf-8")


if __name__ == "__main__":
    main()
