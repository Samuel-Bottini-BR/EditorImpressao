"""A página pronta guardada no disco: a peça ÚNICA que lê e grava as páginas prontas da tela no disco.

DECISÕES DO SAMUEL
    D-065 (02/11/2026, "concordo" a adiantar as vizinhas e guardar a página pronta no disco): "mas no caso ele vai fazer
    que nem no after effects que guarda caxe no disco para o programa rodar mais rapido?"
    D-1053 (12/12/2026): desfazer, refazer e o Histórico não jogam fora as páginas prontas.
    D-1048: o PDF não muda por causa da prévia - ele NUNCA é feito daqui (é feito do começo ao fim, core/pipeline.
    processar; tests/test_motor_da_previa_parte3.py::test_d1048_o_pdf_nunca_e_feito_da_pagina_guardada_no_disco).
    Ordem da terceira parte do motor da prévia (23/12/2026, D-1124 a D-1126): a página pronta fica guardada com a
    impressão digital dela e a versão do programa, numa pasta própria, com limite de 2 GB para o programa inteiro, as
    mais antigas saindo primeiro; nada aparece para o Kaique.

O QUE GUARDA
    A página pronta da tela (a mesma imagem do PDF: core/pipeline._desenhar_a_pagina na resolução do PDF, antes das
    margens e do mover) e o que o desenho anotou na página (core/motor_da_pagina.OQueODesenhoDeixou: a gravura achada,
    os avisos), para que a página tirada daqui seja, para a tela, igual a uma desenhada agora. Quem pede e grava é a fila
    da tela (ui/tarefas._TarefaPrevia), fora do fio da tela. Nada mais no programa lê ou grava esta pasta.

ONDE
    <pasta de dados>/paginas-prontas/<nome da pasta do projeto>/<marca>.pagina (pasta_do_livro). Fora da pasta do
    projeto: apagar `paginas-prontas` inteira não perde nada do projeto (a página é desenhada de novo).

A MARCA (o nome do arquivo)
    A impressão digital da página (core/pipeline.impressao_da_pagina: todos os campos da página, da folha e do livro, o
    arquivo do PDF de entrada com a data e o tamanho dele, o tamanho do livro) mais a marca do programa
    (marca_do_programa). Mudou qualquer um, o nome é outro e o guardado não é usado. O cabeçalho do arquivo repete as
    duas e a soma dos pontos, e a leitura confere tudo: arquivo de outra página, de outra versão, cortado ou estragado é
    como se não existisse (é apagado, e a página é desenhada de novo).

O QUE PODE FALHAR E O QUE ACONTECE (CLAUDE.md §11.12, regra 3; a lista inteira no ONDE-PAREI da ordem)
    Em TODA falha, a leitura devolve None (a página é desenhada, como se nada estivesse guardado) e a gravação devolve
    False (a página já está na tela; só não fica guardada). Nada levanta para fora, nada aparece na tela, e a falha vai
    para o erros.log uma vez por tipo (registrar_erro), para não encher o arquivo.
      - arquivo que não existe, de outra página ou de outra versão: None;
      - arquivo estragado ou cortado (cabeçalho, PNG, soma dos pontos ou o anotado que não confere): None, e o arquivo é
        apagado (se der);
      - pasta sem licença de gravar, disco cheio, outro programa segurando o arquivo: False; o arquivo pela metade (o
        .tmp) é apagado; o guardado de antes, se havia, fica inteiro (a troca é feita de uma vez, os.replace);
      - pasta sem licença de ler: None;
      - limite passado: as páginas mais antigas (a última vez usadas) saem primeiro, até caber (enxugar).

QUEM GRAVA: um fio só, do programa inteiro, por trás (gravar_por_tras). Quem desenha só deixa a página na fila e
segue: a gravação (o PNG de uma página do tamanho do PDF leva de um quarto de segundo a um segundo) não ocupa o lugar do
desenho seguinte. Achado na rodada do GitHub de 24/12 (51565186867): gravando no mesmo fio do desenho, as páginas
adiantadas chegavam mais tarde, e provas antigas que olham o projeto logo depois de abrir o livro passaram a pegar a
anotação delas no meio (tests/test_promessas.py). A fila tem um limite (MAXIMO_NA_FILA páginas, cada uma do tamanho do
PDF na memória): cheia, a página fica sem guardar (é desenhada de novo da próxima vez). Fechar o livro espera a fila
acabar (esperar_gravacoes), com um limite.

SEGURO MUDAR: LIMITE_DO_PROGRAMA (o número), NIVEL_DO_PNG (mais = arquivo menor e gravação mais lenta), MAXIMO_NA_FILA.
ARRISCADO: ler ou gravar a página pronta no disco fora daqui (duas peças conversando com a mesma pasta, CLAUDE.md
§11.12 regra 1); usar a página daqui no PDF (D-1048); tirar da marca a impressão digital ou a marca do programa (o
programa mostraria uma página velha); tirar a soma dos pontos (um arquivo estragado viraria uma página errada na tela).
"""

from __future__ import annotations

import atexit
import hashlib
import json
import os
import pickle
import queue
import sys
import threading
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import cv2
import numpy as np

# O limite de espaço das páginas guardadas, para o PROGRAMA INTEIRO (todos os livros juntos): 2 GB (ordem da terceira
# parte, item 4). Uma página A4 colorida a 300 DPI ocupa de 3 a 10 MB no disco (PNG): umas 200 a 600 páginas. Quando
# passa, saem as usadas há mais tempo (enxugar). Seguro mudar: o número.
LIMITE_DO_PROGRAMA = 2 * 1024 ** 3

PASTA = "paginas-prontas"
EXTENSAO = ".pagina"
_COMECO = b"EDITOR-DE-IMPRESSAO-PAGINA-PRONTA-1\n"
# O PNG sem perda (a página tirada daqui é a mesma, ponto por ponto). 1 = o mais rápido de gravar.
NIVEL_DO_PNG = 1

_TRANCA = threading.Lock()                 # o enxugar de dois fios ao mesmo tempo
_FALHAS_ANOTADAS: set[str] = set()         # o erros.log recebe cada tipo de falha uma vez


@dataclass
class Lida:
    """O que foi tirado do disco: a página pronta e o que o desenho tinha anotado nela."""

    imagem: np.ndarray
    deixou: Any


# --- a marca do programa ------------------------------------------------------------------------------------------

_MARCA_DO_PROGRAMA: str | None = None


def marca_do_programa() -> str:
    """A versão do programa que desenhou: o número publicado (versao.VERSAO) e, rodando pelo código (no PC de
    desenvolvimento e nos testes), também a soma dos arquivos que desenham (core/*.py e modelos.py). Por quê a soma: no
    código, o desenho muda sem o número mudar (um agente acerta um filtro), e a página guardada antes mostraria o filtro
    velho. Empacotado (o programa do Kaique), cada versão publicada tem um número só (publicar_versao_kaique recusa
    repetir): o número basta. Feita uma vez por vez que o programa abre."""
    global _MARCA_DO_PROGRAMA
    if _MARCA_DO_PROGRAMA is None:
        from versao import VERSAO

        marca = f"versao={VERSAO}"
        if not getattr(sys, "frozen", False):
            raiz = Path(__file__).resolve().parent.parent
            soma = hashlib.blake2b(digest_size=12)
            for arquivo in sorted(raiz.joinpath("core").glob("*.py")) + [raiz / "modelos.py"]:
                try:
                    soma.update(arquivo.name.encode("utf-8"))
                    soma.update(arquivo.read_bytes())
                except OSError:
                    soma.update(b"?")
            marca += f";codigo={soma.hexdigest()}"
        _MARCA_DO_PROGRAMA = marca
    return _MARCA_DO_PROGRAMA


# --- onde --------------------------------------------------------------------------------------------------------

def raiz() -> Path:
    """A pasta de todas as páginas guardadas, dentro da pasta de dados do programa (%LOCALAPPDATA%\\EditorImpressao;
    nos testes, a pasta deles)."""
    import historico

    return Path(historico.pasta_de_dados()) / PASTA


def pasta_do_livro(pasta_do_projeto: str | Path) -> Path:
    """A pasta das páginas guardadas de um projeto: o mesmo nome da pasta dele, dentro de raiz()."""
    return raiz() / Path(pasta_do_projeto).name


def _arquivo(pasta: Path, impressao: str) -> Path:
    nome = hashlib.blake2b(f"{impressao}|{marca_do_programa()}".encode("utf-8", "surrogatepass"),
                           digest_size=16).hexdigest()
    return Path(pasta) / (nome + EXTENSAO)


def _soma_dos_pontos(imagem: np.ndarray) -> str:
    return hashlib.blake2b(np.ascontiguousarray(imagem).tobytes(), digest_size=16).hexdigest()


def _anotar(tipo: str, detalhe: str) -> None:
    """A falha vai para o erros.log, uma vez por tipo enquanto o programa está aberto. Nunca levanta."""
    if tipo in _FALHAS_ANOTADAS:
        return
    _FALHAS_ANOTADAS.add(tipo)
    try:
        from registro import registrar_erro

        registrar_erro(f"paginas guardadas no disco ({tipo})", detalhe)
    except Exception:  # noqa: BLE001 - anotar nunca derruba nada
        pass


def _apagar(caminho: Path) -> None:
    try:
        caminho.unlink()
    except OSError:
        pass


# --- ler ---------------------------------------------------------------------------------------------------------

def ler(pasta: str | Path | None, impressao: str) -> Lida | None:
    """A página pronta guardada com esta impressão digital, desta versão do programa, conferida; ou None (não há, é de
    outra, está estragada, ou o disco não deixou ler: a página é desenhada). Arquivo estragado é apagado. A página lida
    passa a ser "usada agora" (sai por último no enxugar). Nunca levanta."""
    if pasta is None:
        return None
    caminho = _arquivo(Path(pasta), impressao)
    try:
        dados = caminho.read_bytes()
    except FileNotFoundError:
        return None
    except OSError as erro:
        _anotar("ler", f"{caminho}: {erro!r}")
        return None
    try:
        lida = _desmontar(dados, impressao)
    except Exception as erro:  # noqa: BLE001 - qualquer coisa errada no arquivo: como se não existisse
        _anotar("arquivo estragado", f"{caminho}: {erro!r}")
        _apagar(caminho)
        return None
    try:
        os.utime(caminho)                 # usada agora (o enxugar tira primeiro as usadas há mais tempo)
    except OSError:
        pass
    return lida


def _desmontar(dados: bytes, impressao: str) -> Lida:
    """O arquivo inteiro conferido: o começo, o cabeçalho (a mesma impressão e a mesma marca do programa), o PNG, a
    forma e a soma dos pontos, e o anotado. Levanta ValueError (ou o erro de quem desmonta) se algo não confere."""
    if not dados.startswith(_COMECO):
        raise ValueError("o começo do arquivo não é o de uma página guardada")
    resto = memoryview(dados)[len(_COMECO):]
    tamanho = int.from_bytes(resto[:4], "little")
    cabecalho = json.loads(bytes(resto[4:4 + tamanho]).decode("utf-8"))
    if cabecalho.get("impressao") != impressao or cabecalho.get("programa") != marca_do_programa():
        raise ValueError("o arquivo é de outra página ou de outra versão do programa")
    inicio = 4 + tamanho
    png = np.frombuffer(resto[inicio:inicio + cabecalho["png"]], np.uint8)
    deixou_bytes = bytes(resto[inicio + cabecalho["png"]:inicio + cabecalho["png"] + cabecalho["deixou"]])
    if len(png) != cabecalho["png"] or len(deixou_bytes) != cabecalho["deixou"]:
        raise ValueError("o arquivo está cortado")
    imagem = cv2.imdecode(png, cv2.IMREAD_UNCHANGED)
    if imagem is None:
        raise ValueError("o PNG não abre")
    if list(imagem.shape) != cabecalho["forma"] or _soma_dos_pontos(imagem) != cabecalho["soma"]:
        raise ValueError("os pontos não conferem com a soma guardada")
    if hashlib.blake2b(deixou_bytes, digest_size=16).hexdigest() != cabecalho["soma_do_anotado"]:
        raise ValueError("o anotado não confere com a soma guardada")
    # O anotado é de um arquivo que este programa gravou e cuja soma acabou de conferir (pickle só se abre do que se
    # confia: a pasta é a do próprio programa, na pasta de dados da pessoa).
    deixou = pickle.loads(deixou_bytes) if deixou_bytes else None
    return Lida(imagem, deixou)


# --- gravar ------------------------------------------------------------------------------------------------------

def gravar(pasta: str | Path | None, impressao: str, imagem: np.ndarray, deixou: Any = None) -> bool:
    """Guarda a página pronta (e o que o desenho anotou nela) com esta impressão digital. Grava num arquivo à parte e
    troca de uma vez (os.replace): nunca fica um arquivo pela metade com o nome de verdade. Depois, se o programa passou
    do limite, as mais antigas saem (enxugar). Devolve True se ficou guardada. Nunca levanta."""
    if pasta is None or imagem is None or imagem.dtype != np.uint8 or imagem.ndim not in (2, 3):
        return False
    pasta = Path(pasta)
    caminho = _arquivo(pasta, impressao)
    temporario = caminho.with_name(f"{caminho.stem}.{os.getpid()}.{threading.get_ident()}.tmp")
    try:
        dados = _montar(impressao, imagem, deixou)
    except Exception as erro:  # noqa: BLE001 - o anotado não se guarda (ou o PNG não sai): fica sem guardar
        _anotar("montar", repr(erro))
        return False
    try:
        pasta.mkdir(parents=True, exist_ok=True)
        with open(temporario, "xb") as arquivo:
            arquivo.write(dados)
        os.replace(temporario, caminho)
    except OSError as erro:
        _anotar("gravar", f"{caminho}: {erro!r}")
        _apagar(temporario)
        return False
    enxugar()
    return True



# --- o gravador por trás (um fio só) -----------------------------------------------------------------------------

# Quantas páginas podem esperar a gravação ao mesmo tempo (cada uma é uma página do tamanho do PDF na memória, 10 a 26 MB).
MAXIMO_NA_FILA = 4
_FILA: "queue.Queue[tuple]" = queue.Queue(maxsize=MAXIMO_NA_FILA)
_GRAVADOR: threading.Thread | None = None
_TRANCA_DO_GRAVADOR = threading.Lock()


def _gravar_da_fila() -> None:
    """O fio do gravador: grava uma por uma, para sempre (é um fio de fundo: morre com o programa)."""
    while True:
        pasta, impressao, imagem, deixou = _FILA.get()
        try:
            gravar(pasta, impressao, imagem, deixou)
        except Exception as erro:  # noqa: BLE001 - gravar já não levanta; isto é só para o fio nunca morrer
            _anotar("gravador", repr(erro))
        finally:
            _FILA.task_done()


def gravar_por_tras(pasta: str | Path | None, impressao: str, imagem: np.ndarray, deixou: Any = None) -> bool:
    """Deixa a página na fila do gravador e volta na hora. Devolve False se não entrou (sem pasta, ou a fila cheia: a
    página fica sem guardar). Quem chama não espera a gravação nem sabe se ela deu certo: a leitura confere tudo (ler)."""
    global _GRAVADOR
    if pasta is None or imagem is None:
        return False
    with _TRANCA_DO_GRAVADOR:
        if _GRAVADOR is None or not _GRAVADOR.is_alive():
            _GRAVADOR = threading.Thread(target=_gravar_da_fila, daemon=True, name="paginas guardadas no disco")
            _GRAVADOR.start()
    try:
        _FILA.put_nowait((pasta, impressao, imagem, deixou))
        return True
    except queue.Full:
        return False


@atexit.register
def _esperar_ao_sair() -> None:
    """O programa (ou o teste) está terminando: espera a fila do gravador antes de o Python desmontar os módulos.
    Sem isto, o fio de fundo podia estar no meio de um PNG (o OpenCV trabalha fora do Python) enquanto o programa
    termina, e uma página gravada pela metade se perdia (no pior caso, o processo caía ao sair). Nunca levanta."""
    try:
        esperar_gravacoes(30.0)
    except Exception:  # noqa: BLE001 - ao sair, nada pode quebrar
        pass


def esperar_gravacoes(limite_s: float = 10.0) -> bool:
    """Espera a fila do gravador esvaziar (fechar o livro; os testes), até `limite_s` segundos. Devolve True se
    esvaziou; False se o limite venceu (o que faltava fica sem guardar, ou é gravado depois: nada se perde do
    projeto). Espera o fim de verdade (a contagem da fila), não um tempo fixo."""
    import time

    fim = time.monotonic() + limite_s
    while _FILA.unfinished_tasks:
        if time.monotonic() > fim:
            return False
        time.sleep(0.01)
    return True

def _montar(impressao: str, imagem: np.ndarray, deixou: Any) -> bytes:
    ok, png = cv2.imencode(".png", np.ascontiguousarray(imagem), [cv2.IMWRITE_PNG_COMPRESSION, NIVEL_DO_PNG])
    if not ok:
        raise ValueError("o PNG não saiu")
    deixou_bytes = pickle.dumps(deixou, protocol=pickle.HIGHEST_PROTOCOL) if deixou is not None else b""
    cabecalho = json.dumps({
        "impressao": impressao, "programa": marca_do_programa(), "forma": list(imagem.shape),
        "soma": _soma_dos_pontos(imagem), "png": len(png), "deixou": len(deixou_bytes),
        "soma_do_anotado": hashlib.blake2b(deixou_bytes, digest_size=16).hexdigest(),
    }).encode("utf-8")
    return b"".join((_COMECO, len(cabecalho).to_bytes(4, "little"), cabecalho, png.tobytes(), deixou_bytes))


# --- o limite ----------------------------------------------------------------------------------------------------

def enxugar(limite: int | None = None) -> int:
    """Se as páginas guardadas de todos os livros passam do limite, apaga as usadas há mais tempo (a data do arquivo:
    a gravação, ou a última leitura) até caber. Devolve quantos bytes sobraram. Os arquivos pela metade (.tmp) não
    contam nem saem aqui: um outro fio pode estar gravando. Nunca levanta."""
    limite = LIMITE_DO_PROGRAMA if limite is None else limite
    with _TRANCA:
        arquivos = []
        try:
            for livro in os.scandir(raiz()):
                if not livro.is_dir():
                    continue
                for entrada in os.scandir(livro.path):
                    if entrada.name.endswith(EXTENSAO):
                        try:
                            info = entrada.stat()
                        except OSError:
                            continue
                        arquivos.append((info.st_mtime_ns, info.st_size, entrada.path))
        except OSError:
            return 0
        total = sum(tamanho for _quando, tamanho, _onde in arquivos)
        for _quando, tamanho, onde in sorted(arquivos):
            if total <= limite:
                break
            try:
                os.remove(onde)
                total -= tamanho
            except OSError as erro:
                _anotar("enxugar", f"{onde}: {erro!r}")
        return total


def tirar_os_pela_metade(pasta: str | Path | None) -> None:
    """Apaga os arquivos pela metade (.tmp) que um programa fechado no meio da gravação deixou na pasta do livro.
    Chamado quando o livro abre (ui/janela_principal). Nunca levanta."""
    if pasta is None:
        return
    try:
        for entrada in os.scandir(pasta):
            if entrada.name.endswith(".tmp"):
                _apagar(Path(entrada.path))
    except OSError:
        pass
