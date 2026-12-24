"""Manda ao piloto (piloto.py) a sequência de pedidos de um passo da edição de um livro, um pedido por vez, como o
`pedir.py` faz à mão (continuação de 24/12; o agente anterior mandava cada pedido separado).

POR QUE EXISTE. São ~45 livros e cada um pede uns 30 pedidos (abrir, Automático, tirar páginas, três PDFs); mandar um
por um gasta a conversa. Aqui cada passo da ordem vira um comando, e cada pedido continua sendo o mesmo arquivo da
pasta `pedidos/` (os mesmos botões e caixas do programa que o Kaique usa). Os passos que pedem olho PARAM e dizem o que
abrir: `processar` para na janela "Antes de processar" depois de montar o mosaico das páginas da lista (q_ver_avisos);
só o `continuar` processa, e só se todas as páginas da lista já tiverem sido abertas (q_continuar).

Uso (da pasta da cópia de trabalho), com o piloto já aberto:
    python rodar.py abrir <arquivo.pdf em saida_edicao3b/livros> <nome> [fundo]
    python rodar.py auto <nome> <etapas separadas por vírgula> [--sem-conteudo] [--filtro=X] [--borda]
    python rodar.py avisos
    python rodar.py filtros <página> <x0> <y0> <x1> <y1>   (pedaço em frações)
    python rodar.py ver <rótulo> "<páginas>" [colunas]
    python rodar.py tirar "<páginas a tirar>" "<páginas em branco>"
    python rodar.py processar <nome> <variante>
    python rodar.py continuar <nome> <variante>
O PDF sai em `saida_edicao3b/pdfs/<nome>-<variante>.pdf` e o mapa em `saida_edicao3b/mapas/<nome>-<variante>.json`.

O que faz se algo falhar: cada pedido que não termina no limite é dito com "NÃO TERMINOU" (o `.andando` mostra o que
ele já escreveu: pode ser uma caixa esperando resposta) e o comando para ali; nada é respondido às cegas.
Seguro mudar: os limites de tempo. Arriscado: fazer o `processar` continuar sozinho.
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
PEDIDOS = RAIZ / "saida_edicao3b" / "piloto" / "pedidos"
P = AQUI / "pedidos"


def pedido(fonte: str | Path, limite: float = 600, nome: str | None = None) -> tuple[bool, str]:
    """Grava o pedido (arquivo da pasta `pedidos/` ou texto) e espera o `.saida` até `limite` segundos.
    Devolve (terminou, o que escreveu)."""
    if isinstance(fonte, Path):
        texto, nome = fonte.read_text(encoding="utf-8"), nome or fonte.stem
    else:
        texto, nome = fonte, nome or "inline"
    arq = PEDIDOS / f"{time.strftime('%H%M%S')}-{int(time.time() * 1000) % 1000:03d}-{nome}.py"
    arq.write_text(texto, encoding="utf-8")
    saida, andando = arq.with_suffix(".saida"), arq.with_suffix(".andando")
    fim = time.time() + limite
    while time.time() < fim:
        if saida.exists():
            time.sleep(0.1)
            return True, saida.read_text(encoding="utf-8")
        time.sleep(0.3)
    return False, (andando.read_text(encoding="utf-8") if andando.exists() else "")


def guarda(**kv) -> None:
    """Põe valores no GUARDA do piloto (o dicionário comum aos pedidos)."""
    linhas = "".join(f"GUARDA[{k!r}] = {v!r}\n" for k, v in kv.items())
    ok, s = pedido(linhas + "escreva('ok')\n", 30, "guarda")
    if not ok:
        raise SystemExit("o piloto não respondeu ao GUARDA")


def mostrar(titulo: str, r: tuple[bool, str]) -> None:
    ok, s = r
    print(f"--- {titulo}{'' if ok else ' (NÃO TERMINOU, ainda andando)'}")
    print(s.strip())


def cmd_abrir(arquivo: str, nome: str, fundo: str = "") -> int:
    guarda(livro=arquivo, nome=nome)
    mostrar("a01 (abre a janela de arquivo)", pedido(P / "a01_abrir.py", 4))
    mostrar("a02 (escolhe o livro)", pedido(P / "a02_arquivo.py", 450))
    mostrar("a03 (olhar)", pedido(P / "a03_olhar.py", 30))
    if fundo:
        mostrar("a04 (Sim, tirar o fundo)", pedido(P / "a04_sim_fundo.py", 60))
    return 0


def cmd_auto(nome: str, etapas: str, *opcoes: str) -> int:
    todas = ("dividir", "endireitar", "cortar", "limpar", "gravuras", "margens", "cadernos")
    quer = set(etapas.split(","))
    kv = {"nome": nome, "etapas": {e: e in quer for e in todas}, "conteudo": "--sem-conteudo" not in opcoes}
    for o in opcoes:
        if o.startswith("--filtro="):
            kv["filtro"] = o.split("=", 1)[1]
    guarda(**kv)
    mostrar("b01 (janela do Automático)", pedido(P / "b01_automatico.py", 120))
    if "--borda" in opcoes:
        guarda(borda_fazer="ortar")
        mostrar("b06 (borda preta, cortar fora)", pedido(P / "b06_borda_cortar.py", 60))
    r = pedido(P / "b02_rodar.py", 1800)
    mostrar("b02 (Rodar)", r)
    return 0 if r[0] else 2


def cmd_avisos() -> int:
    mostrar("b03 (avisos do Para revisar)", pedido(P / "b03_avisos.py", 60))
    return 0


def _nums(t: str) -> list[int]:
    out: list[int] = []
    for parte in [x for x in t.replace(" ", "").split(",") if x]:
        if "-" in parte:
            a, b = parte.split("-")
            out += list(range(int(a), int(b) + 1))
        else:
            out.append(int(parte))
    return out


def cmd_tirar(tirar: str, branco: str) -> int:
    guarda(tirar=_nums(tirar), branco=_nums(branco))
    mostrar("p27 (tirar e deixar em branco pelo painel)", pedido(P / "p27_tirar_pelo_painel.py", 900))
    return 0


def cmd_ver(rotulo: str, paginas: str, colunas: str = "6") -> int:
    """Mosaico das páginas pedidas, como vão sair (q_mosaico)."""
    guarda(ver=_nums(paginas), rotulo=rotulo, colunas=int(colunas))
    mostrar("q_mosaico", pedido(P / "q_mosaico.py", 900))
    return 0


def cmd_filtros(pagina: str, x0: str, y0: str, x1: str, y1: str) -> int:
    """Os filtros lado a lado, de perto, numa página (q_filtros)."""
    guarda(fpag=int(pagina), fzoom=[float(x0), float(y0), float(x1), float(y1)])
    mostrar("q_filtros", pedido(P / "q_filtros.py", 900))
    return 0


def cmd_voltar() -> int:
    """Da tela "Ficou pronto!" de volta ao livro: "fazer outro" e o cartão do livro na tela inicial (e01, e02)."""
    mostrar("e01 (fazer outro)", pedido(P / "e01_fazer_outro.py", 60))
    mostrar("q_voltar (cartão do livro e Continuar)", pedido(P / "q_voltar.py", 240))
    mostrar("qual livro", pedido("escreva(J.telas.currentIndex(), J.projeto.nome if J.projeto else None)\n", 30, "qual"))
    return 0


def _destino(nome: str, variante: str) -> Path:
    return RAIZ / "saida_edicao3b" / "pdfs" / f"{nome}-{variante}.pdf"


def cmd_processar(nome: str, variante: str) -> int:
    guarda(nome=nome, variante=variante)
    mostrar("p29 (Confirmar e processar)", pedido(P / "p29_processar.py", 6))
    ok, s = pedido("m = modal(); escreva(type(m).__name__ if m else None)\n", 30, "qual")
    qual = s.split("\n")[0].strip()
    if qual == "JanelaDosAvisos":
        mostrar("q_ver_avisos (lista e mosaico)", pedido(P / "q_ver_avisos.py", 1800))
        print("PAREI: abra os mosaicos acima; depois `continuar`.")
        return 0
    print("sem janela 'Antes de processar' (caixa:", qual, "); volto sem processar")
    mostrar("p37 (voltar da janela Confirmar)", pedido(P / "p37_cancelar_confirmar.py", 30))
    return 0


def cmd_continuar(nome: str, variante: str) -> int:
    destino = _destino(nome, variante)
    # Continuação 2 (24/12): com a pasta `pdfs` ainda não criada, a janela de pasta ficou em Documentos\Editor de
    # Impressao e dois PDFs de teste foram parar lá (fora do projeto). A pasta se cria antes, e o p31 confere o destino.
    destino.parent.mkdir(parents=True, exist_ok=True)
    (RAIZ / "saida_edicao3b" / "mapas").mkdir(parents=True, exist_ok=True)
    if destino.exists():
        print("PAREI: o PDF já existe:", destino)
        return 2
    guarda(nome=nome, variante=variante, arquivo=destino.name, destino=str(destino))
    mostrar("p29 (Confirmar e processar)", pedido(P / "p29_processar.py", 6))
    r = pedido(P / "q_continuar.py", 60)
    mostrar("q_continuar", r)
    if "NÃO continuei" in r[1]:
        # a lista cresceu (desenhar as páginas acerta avisos de outras): desenho só as novas e paro, para eu abrir
        r2 = pedido(P / "q_ver_avisos.py", 1800)
        print("\n".join(l for l in r2[1].splitlines() if "desenhar" in l or "mosaicos" in l))
        print("PAREI: abra o mosaico das páginas novas; depois `continuar` de novo.")
        return 2
    time.sleep(2)
    ok, s = pedido("m = modal(); escreva(type(m).__name__ if m else None)\n", 30, "qual")
    if "JanelaConfirmar" not in s:
        print("PAREI: esperava a janela Confirmar; está:", s.strip())
        return 2
    # O p31 abre a janela de pasta e fica parado nela; o p32 responde. Os pedidos que chegam enquanto o p31 está parado
    # rodam POR CIMA dele: um pedido longo ali (o p33) não deixa o p31 voltar (aprendido em 24/12: o p33 esperou 200 s
    # por cima do p31 e a janela Confirmar não andava). Por isso espero o p31 TERMINAR antes de mandar o p33.
    PEDIDOS_ANTES = set(PEDIDOS.glob("*-p31_confirmar.py"))
    mostrar("p31 (Confirmar: pasta, nome, Processar)", pedido(P / "p31_confirmar.py", 5))
    arq31 = sorted(set(PEDIDOS.glob("*-p31_confirmar.py")) - PEDIDOS_ANTES)[-1]
    mostrar("p32 (janela de pasta)", pedido(P / "p32_pasta.py", 60))
    fim = time.time() + 300
    while time.time() < fim and not arq31.with_suffix(".saida").exists():
        time.sleep(0.5)
    if not arq31.with_suffix(".saida").exists():
        print("PAREI: o p31 não terminou depois da janela de pasta")
        return 2
    s31 = arq31.with_suffix(".saida").read_text(encoding="utf-8")
    print("--- p31 terminou:", s31.strip())
    if "saida_edicao3b" not in s31:
        print("ATENÇÃO: o destino do PDF não é a pasta de rascunho (ver a linha 'destino:' acima)")
    r = pedido(P / "p33_esperar_pdf.py", 7200)
    mostrar("p33 (esperar o PDF)", r)
    mapa = (P / "m_mapa.py").read_text(encoding="utf-8").replace("GUARDA['nome']", "GUARDA['nome'] + '-' + GUARDA['variante']")
    mostrar("m_mapa", pedido(mapa, 120, "m_mapa"))
    return 0 if destino.exists() else 2


def main(argv: list[str]) -> int:
    cmds = {"abrir": cmd_abrir, "auto": cmd_auto, "avisos": cmd_avisos, "tirar": cmd_tirar, "ver": cmd_ver, "voltar": cmd_voltar, "filtros": cmd_filtros,
            "processar": cmd_processar, "continuar": cmd_continuar}
    return cmds[argv[0]](*argv[1:])


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
