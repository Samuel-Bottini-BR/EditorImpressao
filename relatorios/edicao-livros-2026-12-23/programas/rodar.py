"""Manda ao piloto (piloto.py) a sequência de pedidos de um passo da edição de um livro, um pedido por vez, como o
`pedir.py` faz à mão (continuação de 24/12; o agente anterior mandava cada pedido separado).

POR QUE EXISTE. São ~45 livros e cada um pede uns 30 pedidos (abrir, Automático, tirar páginas, três PDFs); mandar um
por um gasta a conversa. Aqui cada passo da ordem vira um comando, e cada pedido continua sendo o mesmo arquivo da
pasta `pedidos/` (os mesmos botões e caixas do programa que o Kaique usa). Os passos que pedem olho PARAM e dizem o que
abrir: `processar` para na janela "Antes de processar" depois de montar o mosaico das páginas da lista (q_ver_avisos);
só o `continuar` processa, e só se todas as páginas da lista já tiverem sido abertas (q_continuar).

Uso (da pasta da cópia de trabalho), com o piloto já aberto:
    python rodar.py abrir <arquivo.pdf em livros/ da pasta fixa> <nome> [fundo]
    python rodar.py auto <nome> <etapas separadas por vírgula> [--sem-conteudo] [--filtro=X] [--borda]
    python rodar.py avisos
    python rodar.py filtros <página> <x0> <y0> <x1> <y1>   (pedaço em frações)
    python rodar.py ver <rótulo> "<páginas>" [colunas]
    python rodar.py tirar "<páginas a tirar>" "<páginas em branco>"
    python rodar.py inserir <página>   (uma página em branco antes dela)
    python rodar.py dividir <folha> <posição 0 a 1>   (arrasta a linha de dividir da folha)
    python rodar.py mover <página> <antes de>   (arrasta a miniatura da tira)
    python rodar.py naodividir <folha>   (a folha traz uma página só)
    python rodar.py justo <livro> <nome> <variante> "<pág do PDF=pág do programa,...>"   (corte à mão: mosaico dos alvos)
    python rodar.py arrastar <nome>   (arrasta as alças até os alvos, depois de eu olhar)
    python rodar.py soltar <páginas do programa>   (desfaz o corte à mão: "usar o corte do programa")
    python rodar.py processar <nome> <variante>
    python rodar.py continuar <nome> <variante>
    python rodar.py comecar <arquivo.pdf> <nome> [opções do Automático]   (abre, Automático com o corte de sempre, avisos)
    python rodar.py variantes <nome> <etapas> [opções]   (termina o de sempre, faz o sem corte, prepara o do conteúdo)
O PDF sai em `pdfs/ da pasta fixa/<nome>-<variante>.pdf` e o mapa em `rascunho/mapas/<nome>-<variante>.json`.

O que faz se algo falhar: cada pedido que não termina no limite é dito com "NÃO TERMINOU" (o `.andando` mostra o que
ele já escreveu: pode ser uma caixa esperando resposta) e o comando para ali; nada é respondido às cegas.
Seguro mudar: os limites de tempo. Arriscado: fazer o `processar` continuar sozinho.
"""

from __future__ import annotations

import ctypes
import json
import subprocess
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
from lugares import DADOS, LIVROS, MAPAS, PDFS, PEDIDOS, RASCUNHO  # noqa: E402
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


def memoria_livre() -> int:
    """Memória livre do computador, em MB (GlobalMemoryStatusEx do Windows, o mesmo número do Gerenciador de Tarefas)."""
    class Estado(ctypes.Structure):
        _fields_ = [("tamanho", ctypes.c_ulong), ("uso", ctypes.c_ulong)] + [
            (n, ctypes.c_ulonglong) for n in ("total", "livre", "tf", "lf", "tv", "lv", "x")]
    e = Estado()
    e.tamanho = ctypes.sizeof(e)
    if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(e)):
        raise ctypes.WinError()
    return int(e.livre // 2**20)


def comecar_rodada(minimo: int = 3072, limite: float = 1500) -> tuple[int, int]:
    """Antes do Automático ou de um livro inteiro (recado da gerente, 30/12): espera haver 3 GB livres, porque uma
    ferramenta que falha por falta de memória deixa a página sair sem ela, sem aviso na tela. Para se não houver em
    `limite` segundos; não fecha nada de ninguém. Devolve o tamanho do erros.log e a memória, para o `acabar_rodada`."""
    fim = time.time() + limite
    while memoria_livre() < minimo:
        if time.time() > fim:
            raise SystemExit(f"PAREI: só {memoria_livre()} MB livres depois de {limite:.0f} s; não comecei a rodada")
        time.sleep(10)
    log = DADOS / "EditorImpressao" / "erros.log"
    print(f"--- memória livre ao começar: {memoria_livre()} MB")
    return (log.stat().st_size if log.exists() else 0), memoria_livre()


def acabar_rodada(antes: tuple[int, int]) -> bool:
    """Depois da rodada: mostra o que apareceu de novo no erros.log da minha pasta de dados. Com falha, a rodada se refaz."""
    log = DADOS / "EditorImpressao" / "erros.log"
    texto = log.read_bytes() if log.exists() else b""
    novo = texto[antes[0]:] if len(texto) >= antes[0] else texto      # o programa recomeça o arquivo depois de 1 MB
    print(f"--- memória livre ao acabar: {memoria_livre()} MB; erros.log:", "nada novo" if not novo.strip() else
          "FALHA NA RODADA (refazer)\n" + novo.decode("utf-8", "replace")[-3000:])
    return not novo.strip()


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
    guarda(livro=arquivo, nome=nome, livro_nome=nome)      # livro_nome: o cartão que o voltar abre
    mostrar("a01 (abre a janela de arquivo)", pedido(P / "a01_abrir.py", 2))
    mostrar("a02 (escolhe o livro)", pedido(P / "a02_arquivo.py", 60))
    r = pedido(P / "a05_esperar_livro.py", 1000)
    mostrar("a05 (o livro abriu?)", r)
    if "abriu: True" not in r[1]:
        print("PAREI: o livro não abriu")
        return 2
    if fundo:
        mostrar("a04 (Sim, tirar o fundo)", pedido(P / "a04_sim_fundo.py", 60))
    return 0


def cmd_auto(nome: str, etapas: str, *opcoes: str) -> int:
    todas = ("dividir", "endireitar", "cortar", "limpar", "gravuras", "margens", "cadernos")
    quer = set(etapas.split(","))
    kv = {"nome": nome, "etapas": {e: e in quer for e in todas}, "conteudo": "--sem-conteudo" not in opcoes, "capa_aberta": "--capa-aberta" in opcoes}
    for o in opcoes:
        if o.startswith("--filtro="):
            kv["filtro"] = o.split("=", 1)[1]
    guarda(**kv)
    mostrar("b01 (janela do Automático)", pedido(P / "b01_automatico.py", 120))
    if "--borda" in opcoes:
        guarda(borda_fazer="ortar", borda_desligar=False)
        mostrar("b06 (borda preta, cortar fora)", pedido(P / "b06_borda_cortar.py", 60))
    if "--borda-nao" in opcoes:             # desliga a caixa (b06)
        guarda(borda_desligar=True)
        mostrar("b06 (borda preta desligada)", pedido(P / "b06_borda_cortar.py", 60))
    for o in opcoes:                     # --luz=80: "Igualar a luz da página" + a "Força do preto" (livro com mancha de umidade)
        if o.startswith("--luz="):
            guarda(luz=True, forca_livro=int(o.split("=", 1)[1]), jeito_pb=None)
            mostrar("b07 (igualar a luz e a força)", pedido(P / "b07_luz.py", 60))
        if o.startswith("--jeito="):          # --jeito=st_sauvola:60 (o código do jeito e a força; precisa da marcação de letra)
            cod, f = o.split("=", 1)[1].split(":")
            guarda(luz=False, forca_livro=int(f), jeito_pb=cod)
            mostrar("b07 (jeito do preto e branco e a força)", pedido(P / "b07_luz.py", 60))
    antes = comecar_rodada()
    r = pedido(P / "b02_rodar.py", 1800)
    mostrar("b02 (Rodar)", r)
    return 0 if acabar_rodada(antes) and r[0] else 2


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


def cmd_inserir(antes_de: str) -> int:
    """Uma página em branco antes da página dada (q_inserir)."""
    guarda(inserir_antes=int(antes_de))
    mostrar("q_inserir", pedido(P / "q_inserir.py", 60))
    return 0


def cmd_dividir(folha: str, posicao: str) -> int:
    """Arrasta a linha de dividir de uma folha (q_dividir)."""
    guarda(folha=int(folha), posicao=float(posicao))
    mostrar("q_dividir", pedido(P / "q_dividir.py", 90))
    return 0


def cmd_mover(pagina: str, antes_de: str) -> int:
    """Muda uma página de lugar arrastando a miniatura (q_mover)."""
    guarda(mover=int(pagina), antes_de=int(antes_de))
    mostrar("q_mover", pedido(P / "q_mover.py", 120))
    return 0


def cmd_naodividir(folha: str) -> int:
    """Clica "não dividir esta" numa folha (q_nao_dividir)."""
    guarda(folha=int(folha))
    mostrar("q_nao_dividir", pedido(P / "q_nao_dividir.py", 120))
    return 0


def cmd_justo(arquivo: str, nome: str, variante: str, paginas: str) -> int:
    """Corte à mão, primeira metade: fotografa a ferramenta Cortar em cada página (p43), calcula para onde arrastar as alças
    (calc_justo.py) e desenha tudo num mosaico (ver_alvos.py) para eu olhar. `paginas`: "PDF=programa,..." . As fotos do
    livro anterior vão para uma subpasta (nada se apaga)."""
    pares = [p.split("=") if "=" in p else (p, p) for p in paginas.split(",")]
    pasta = RASCUNHO / "justo"
    pasta.mkdir(exist_ok=True)
    velhas = [a for a in pasta.iterdir() if a.is_file()]
    if velhas:
        guardada = pasta / f"antes-{time.strftime('%d-%H%M%S')}"
        guardada.mkdir()
        for a in velhas:
            a.rename(guardada / a.name)
    guarda(justo=[int(b) for _, b in pares])
    (pasta / "livro.txt").write_text(nome, encoding="utf-8")      # de quem são estes alvos (o arrastar confere)
    mostrar("p43 (fotos da ferramenta Cortar)", pedido(P / "p43_fotos_cortar.py", 1800))
    arq = arquivo if arquivo.endswith(".pdf") else arquivo + ".pdf"
    subprocess.run([sys.executable, str(AQUI / "calc_justo.py"), str(LIVROS / arq), str(_destino(nome, variante)),
                    ",".join(f"{a}={b}" for a, b in pares)], check=True, stdout=subprocess.DEVNULL)
    # a página curta estica até a altura da de frente, se o PDF já foi medido (senão sai 1 cm mais baixa; nivelar_alvos.py)
    if (RASCUNHO / f"conf/{nome}-{variante}/medidas.json").exists():
        mostrar("q_tamanhos", pedido(P / "q_tamanhos.py", 300))
        subprocess.run([sys.executable, str(AQUI / "nivelar_alvos.py"), str(LIVROS / arq), nome, variante], check=True)
    else:
        print("SEM MEDIDAS dessa variante: as páginas curtas ficaram justas (rode o conferir_livro.py antes)")
    subprocess.run([sys.executable, str(AQUI / "ver_alvos.py"), str(RASCUNHO / f"conf/{nome}-alvos.png")], check=True)
    return 0


def cmd_alvos(nome: str) -> int:
    """Traz de volta os alvos guardados de um livro que se reabriu, para acertar uma página e arrastar de novo."""
    (RASCUNHO / "justo/alvos.json").write_text((RASCUNHO / f"alvos-guardados/{nome}.json").read_text(encoding="utf-8"), encoding="utf-8")
    (RASCUNHO / "justo/livro.txt").write_text(nome, encoding="utf-8")
    return 0


def cmd_arrastar(nome: str) -> int:
    """Corte à mão, segunda metade, depois de eu olhar os alvos: arrasta as quatro alças (p44) e monta o mosaico de depois.
    Para se os alvos forem de outro livro (26/12: arrastei na p. 10 das Práticas o corte da p. 10 do Psicologia). Os alvos
    usados ficam em alvos-guardados/<nome>.json, somados aos de antes, para o `alvos` trazer de volta."""
    dono = RASCUNHO / "justo/livro.txt"
    if not dono.exists() or dono.read_text(encoding="utf-8") != nome:
        print("NÃO arrastei: os alvos em justo/ são de outro livro; use `rodar.py alvos", nome + "`")
        return 2
    guardados = RASCUNHO / f"alvos-guardados/{nome}.json"
    guardados.parent.mkdir(exist_ok=True)
    antes = json.loads(guardados.read_text(encoding="utf-8")) if guardados.exists() else {}
    antes.update(json.loads((RASCUNHO / "justo/alvos.json").read_text(encoding="utf-8")))
    guardados.write_text(json.dumps(antes, indent=0), encoding="utf-8")
    ok, s = pedido(P / "p44_arrastar_alvos.py", 3600)
    print("confere:", s.count(" CONFERE") - s.count("NÃO CONFERE"), "páginas")
    print("\n".join(l for l in s.splitlines() if "NÃO" in l or "Traceback" in l or "Error" in l))
    subprocess.run([sys.executable, str(AQUI / "ver_alvos.py"), str(RASCUNHO / f"conf/{nome}-cortadas.png"), "depois"], check=True)
    return 0


def cmd_soltar(paginas: str) -> int:
    """Desfaz o corte à mão das páginas (do programa) pedidas (p46)."""
    guarda(soltar=_nums(paginas))
    mostrar("p46 (usar o corte do programa)", pedido(P / "p46_soltar_corte.py", 1800))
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
    # 31/12 (Ontologia): o livro_nome tinha ficado na História III, o voltar abriu a História e o Automático rodou nela
    # (desfeito). Agora o livro aberto tem de ser o da vez, senão tudo para aqui.
    r = pedido("escreva(J.telas.currentIndex(), J.projeto.nome if J.projeto else None, 'CERTO' if J.projeto and J.projeto.nome == GUARDA.get('livro_nome') else 'LIVRO ERRADO: pedi ' + str(GUARDA.get('livro_nome')))\n", 30, "qual")
    mostrar("qual livro", r)
    if "CERTO" not in r[1]:
        raise SystemExit("PAREI: o livro aberto não é o da vez")
    return 0


def _destino(nome: str, variante: str) -> Path:
    return PDFS / f"{nome}-{variante}.pdf"


def cmd_processar(nome: str, variante: str) -> int:
    guarda(nome=nome, variante=variante)
    if variante.startswith("conteudo"):
        mostrar("q_visitar (passa por todas as páginas, para a lista já vir inteira)", pedido(P / "q_visitar.py", 1800))
    mostrar("p29 (Confirmar e processar)", pedido(P / "p29_processar.py", 6))
    ok, s = pedido("m = modal(); escreva(type(m).__name__ if m else None)\n", 30, "qual")
    qual = s.split("\n")[0].strip()
    if qual == "JanelaDosAvisos":
        # Desenhar as páginas acerta avisos de outras, e a lista cresce (O problema social: 59, 70, 72 páginas). Repito até
        # não entrar página nova, para eu abrir todos os mosaicos de uma vez.
        for _ in range(8):
            r = pedido(P / "q_ver_avisos.py", 1800)
            mostrar("q_ver_avisos (lista e mosaico)", r)
            if "a desenhar (ainda não abertas): []" in r[1] or not variante.startswith("conteudo"):
                break
            pedido(P / "p29_processar.py", 6)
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
    MAPAS.mkdir(parents=True, exist_ok=True)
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
    antes = comecar_rodada()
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
    if "clicado: Processar" not in s31:
        print("PAREI: o p31 não processou (ver acima)")
        return 2
    r = pedido(P / "p33_esperar_pdf.py", 7200)
    mostrar("p33 (esperar o PDF)", r)
    limpo = acabar_rodada(antes)
    mapa = (P / "m_mapa.py").read_text(encoding="utf-8").replace("GUARDA['nome']", "GUARDA['nome'] + '-' + GUARDA['variante']")
    mostrar("m_mapa", pedido(mapa, 120, "m_mapa"))
    return 0 if destino.exists() and limpo else 2


def cmd_comecar(arquivo: str, nome: str, *opcoes: str) -> int:
    """O começo de um livro de duas páginas por folha: abre, roda o Automático com a receita do tipo D e o corte de
    sempre (a primeira variante) e resume os avisos do "Para revisar" (era comecar.sh e comecar2.sh)."""
    if cmd_abrir(arquivo if arquivo.endswith(".pdf") else arquivo + ".pdf", nome):
        return 2
    r = cmd_auto(nome, "dividir,endireitar,cortar,limpar,margens", "--sem-conteudo", "--filtro=preto_e_branco", *opcoes)
    if r:
        return r
    pedido(P / "b03_avisos.py", 60)
    s = subprocess.run([sys.executable, str(AQUI / "resumo_avisos.py")], check=True, capture_output=True, text=True, encoding="utf-8").stdout
    print(s)
    cmd_ver("decidir", s.split("DECIDIR ")[1].strip(), "8")
    return 0


def cmd_variantes(nome: str, etapas: str, *opcoes: str) -> int:
    """As variantes de teste, em sequência (era variantes.sh): faz o PDF do corte de sempre, faz o sem corte e prepara o "seguindo o conteúdo", parando na lista dele
    para eu abrir as páginas. Nas variantes de teste, página nova na lista é desenhada e o comando insiste (o PDF é só
    para medir); no do conteúdo, nunca: ali quem continua sou eu, depois de abrir."""
    cmd_processar(nome, "sempre")
    for variante in ("sempre", "semcorte"):
        if variante == "semcorte":
            cmd_voltar()
            mostrar("b05 (desligar o corte)", pedido(P / "b05_desligar_corte.py", 60))
            time.sleep(3)
            cmd_processar(nome, variante)
        for _ in range(5):
            if cmd_continuar(nome, variante) == 0:
                break
        else:
            print("PAREI: a variante", variante, "não saiu")
            return 2
    cmd_voltar()
    if cmd_auto(nome, etapas, "--filtro=preto_e_branco", *opcoes):
        return 2
    cmd_processar(nome, "conteudo")
    print("VARIANTES PRONTAS")
    return 0


def main(argv: list[str]) -> int:
    cmds = {"abrir": cmd_abrir, "auto": cmd_auto, "avisos": cmd_avisos, "tirar": cmd_tirar, "ver": cmd_ver, "voltar": cmd_voltar, "filtros": cmd_filtros,
            "processar": cmd_processar, "continuar": cmd_continuar, "comecar": cmd_comecar, "inserir": cmd_inserir, "dividir": cmd_dividir, "mover": cmd_mover, "naodividir": cmd_naodividir, "justo": cmd_justo, "alvos": cmd_alvos, "arrastar": cmd_arrastar, "soltar": cmd_soltar, "variantes": cmd_variantes}
    return cmds[argv[0]](*argv[1:])


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
