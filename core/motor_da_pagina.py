"""O que fica guardado da página da vez, e como o programa sabe que envelheceu.

DECISÕES DO SAMUEL (12/12/2026, docs/plano/DECISOES.md)
    D-1045: a tela mostra sempre a página pronta (já com o filtro, no tamanho do PDF), de longe ou com zoom.
    D-1046: enquanto a nova não chega, a página fica como estava, com a bolinha.
    D-1048: o PDF não pode mudar por causa da prévia.
    D-1053: guardar a folha aberta, a página preparada e a página com o filtro pronto; desfazer, refazer e o
    Histórico não jogam fora as páginas prontas.

POR QUE ESTE ARQUIVO (e não core/pipeline.py)
    QUEM DESENHA a página é uma função só, em core/pipeline (_desenhar_a_pagina), para o PDF e para a tela. Aqui não
    se desenha nada: só o que está em volta do desenho e serve à tela.
      - a IMPRESSÃO DIGITAL: um texto curto feito de TODOS os campos da página, da folha e do livro. Mudou um campo,
        muda a impressão, e o que estava guardado com a outra não serve mais (impressao_digital);
      - a FOTOGRAFIA da página: o desenho trabalha numa cópia, e o que ele anota nela (a gravura achada, os avisos)
        volta para a página de verdade só onde a pessoa não mexeu no meio (Fotografia, OQueODesenhoDeixou);
      - os GUARDADOS do caminho da página da vez (Guardados): a folha aberta e a página preparada, para trocar o
        filtro ou arrastar a régua sem abrir nem cortar a folha de novo. O terceiro, a página com o filtro pronto, mora
        em ui/tarefas.GerenciadorPrevias, junto da imagem que a tela mostra;
      - a FALHA de uma ferramenta (D-1188, D-1193): o recado (falhou), a nova tentativa (tentar), o aviso na página
        (por_as_falhas) e nada guardado com erro (MemoriaDoDesenho). Ver "quando uma ferramenta falha".

A LISTA À MÃO QUE SAIU (vistoria CF-04)
    Até 12/12/2026 a tela tinha uma lista de uns 25 campos que faziam a prévia envelhecer; campo esquecido = imagem
    errada na tela. Agora é o contrário: todo campo conta, e a lista curta é a dos que NÃO mudam o desenho, cada um
    com o motivo. Campo novo entra sozinho: esquecer um custa tempo, nunca uma imagem errada.

SEGURO MUDAR: tirar um campo das listas NAO_MUDA_* (só custa desenhar a mais).
ARRISCADO: pôr um campo nelas sem provar que o desenho sai igual (tests/test_motor_da_previa.py muda cada um e compara
a página); dar os Guardados a quem faz o PDF (o PDF é sempre feito do começo ao fim); mexer na imagem guardada sem
copiar.

Só contas: não importa ui/ nem core/pipeline.
"""

from __future__ import annotations

import copy
import functools
import hashlib
import inspect
import re
import threading
import time
import traceback
from collections import OrderedDict
from dataclasses import dataclass
from typing import Any, Callable

import cv2
import numpy as np

from core import etapas

# --- os campos que não mudam o desenho (a lista curta, com o motivo de cada um) ---------------------------------

NAO_MUDA_NA_PAGINA = {
    "indice": "o número da página no livro: quem guarda a imagem já a guarda pelo número",
    "alertas": "avisos: o desenho os escreve, não os lê",
    "alertas_aceitos": "avisos em que a pessoa já disse que está certo",
    "revisada": "a página conferida",
    "apagada": "a página tirada do livro: desenhada, é a mesma",
    "tem_cor": "só decide o aviso de cor",
    "faixa_na_beirada": "medida que o desenho escreve, para o aviso do livro",
}
NAO_MUDA_NA_FOLHA = {
    "alertas": "avisos: o desenho os escreve, não os lê",
    "alertas_aceitos": "avisos em que a pessoa já disse que está certo",
    "revisada": "a folha conferida",
    "apagada": "a folha tirada do livro: desenhada, é a mesma",
    "confianca_corte": "a certeza da medida da lombada: só decide aviso",
    "confianca_angulo": "a certeza da medida do ângulo: só decide aviso",
    "metades_guardadas": "as páginas de antes de juntar a folha, para o desfazer",
    "linha_a_mao": "onde a pessoa deixou a linha, para o Dividir; a linha que vale é posicao_corte",
}
NAO_MUDA_NO_LIVRO = {
    "folhas": "só a folha desta página conta, e ela entra inteira",
    "paginas": "só esta página conta, e ela entra inteira (o tamanho do livro entra à parte)",
    "caminho_saida": "onde o PDF é gravado",
    "nome": "o nome do livro",
    "criado_em": "quando o projeto nasceu",
    "observacoes": "avisos do livro",
    "montar_cadernos": "a ordem das páginas prontas no PDF",
    "paginas_por_caderno": "a ordem das páginas prontas no PDF",
    "pdf_em_duas_camadas": "como o arquivo do PDF é gravado",
    "perguntou_fundo": "se a pergunta do fundo já foi feita",
    "guias": "as linhas de apoio da ferramenta Mover",
    "guias_automaticas": "as linhas de apoio da ferramenta Mover",
    "ordem_do_automatico": "a ordem das etapas no painel",
    "passou_pelo_automatico": "o aviso do livro novo",
    "receita_usada": "o nome da receita",
    "capa_aberta": "só vale na hora de dividir pelo Automático",
}
# O lugar da página pronta na folha: entra depois da imagem guardada, em core/pipeline.compor_como_no_pdf (mover a
# página ou mudar a margem não refaz o filtro). Entra na impressão da COMPOSIÇÃO (impressao_da_composicao).
SO_DA_COMPOSICAO_NA_PAGINA = ("conteudo_escala", "conteudo_deslocamento", "tamanho_folha_cm")
SO_DA_COMPOSICAO_NO_LIVRO = ("margens_iguais", "margens_mm", "margens_alinhamento")

# Só do filtro (o que vem depois de girar, dividir, endireitar e cortar): mudar um destes aproveita a página
# preparada. O que o filtro tem a ver com o preparo ("esta página sai sem o fundo?") entra à parte, já decidido
# (core/pipeline._impressao_da_preparada).
SO_DO_FILTRO_NA_PAGINA = (
    "filtro", "forca_preto", "clareza_melhorar", "intensidade_magico", "algoritmo_preto_branco", "claro_no_escuro",
    "letras_com_a_cor", "reduzir_cores", "respeitar_gravuras_achadas", "gravuras_em_tons_de_cinza",
    "gravura_achada_a_mao", "luz_igualar", "luz_suavizar", "luz_chuvisco", "limpar_pontinhos", "misto_so_as_letras",
    "misto_fora_do_texto", "misto_papel_da_gravura", "misto_letras_na_moldura", "selecao", "gravura_forma",
    "gravura_feita_com", "marcacao_provisoria", "geometria_das_zonas", "forca_antes_do_reforco", "reforco_desfeito")
SO_DO_FILTRO_NO_LIVRO = (
    "limpar", "filtro_padrao", "detectar_regioes", "gravura_forma", "gravura_sensibilidade", "gravura_mais_sensivel",
    "gravura_normalizar", "pb_decoracao_em_preto_e_branco", "misto_so_as_letras", "misto_fora_do_texto",
    "misto_papel_da_gravura", "misto_letras_na_moldura", "limpar_pontinhos", "reforcar_texto_falhado")
# Os dois campos que guardam listas de etapas (core/etapas), e as etapas que não são do preparo
_CAMPOS_DAS_MARCAS = ("mexida_a_mao", "automatico")
_ETAPAS_DO_FILTRO = (etapas.FILTRO, etapas.MARCAR, etapas.MOVER)

# --- a impressão digital --------------------------------------------------------------------------------------

# A marcação de uma página chega a centenas de KB, e a impressão é pedida muitas vezes por clique. Quem grava a
# marcação sempre põe uma lista NOVA (ConfigPagina.guardar_selecao), então a soma de cada lista fica guardada junto
# da própria lista. Arriscado: mudar uma marcação por dentro, sem trocar a lista (ninguém faz; garantir_selecao já
# contava com isso).
_SOMAS_DAS_LISTAS: dict[int, tuple[list, str]] = {}
_MAX_SOMAS = 64
_TRANCA = threading.Lock()


def _texto(valor: Any) -> str:
    """O valor como texto, do mesmo jeito venha ele da tela ou do arquivo: lista e tupla são a mesma coisa, e 1 e 1.0
    também (o desfazer devolve listas onde havia tuplas)."""
    if valor is None or isinstance(valor, (bool, str)):
        return repr(valor)
    if isinstance(valor, (int, float)):
        return repr(float(valor))
    if isinstance(valor, (list, tuple)):
        return "[" + ",".join(_texto(v) for v in valor) + "]"
    if isinstance(valor, dict):
        return "{" + ",".join(f"{k!r}:{_texto(v)}" for k, v in sorted(valor.items(), key=lambda p: str(p[0]))) + "}"
    if isinstance(valor, np.generic):
        return _texto(valor.item())
    return repr(valor)


def _soma(texto: str) -> str:
    return hashlib.blake2b(texto.encode("utf-8", "surrogatepass"), digest_size=12).hexdigest()


def _soma_da_lista(lista: list) -> str:
    """A soma de uma marcação (lista grande), feita uma vez por lista (ver _SOMAS_DAS_LISTAS)."""
    with _TRANCA:
        guardada = _SOMAS_DAS_LISTAS.get(id(lista))
        if guardada is not None and guardada[0] is lista:
            return guardada[1]
    soma = _soma(_texto(lista))
    with _TRANCA:
        _SOMAS_DAS_LISTAS[id(lista)] = (lista, soma)
        while len(_SOMAS_DAS_LISTAS) > _MAX_SOMAS:
            _SOMAS_DAS_LISTAS.pop(next(iter(_SOMAS_DAS_LISTAS)))
    return soma


def _campos(coisa: Any, fora) -> str:
    """Todos os campos de `coisa` como texto, menos os de `fora` e os soltos (nome com "_": marcas da sessão, que
    não vão para o projeto)."""
    partes = []
    for nome, valor in sorted(vars(coisa).items()):
        if nome.startswith("_") or nome in fora:
            continue
        partes.append(f"{nome}={_soma_da_lista(valor) if nome == 'selecao' and valor else _texto(valor)}")
    return ";".join(partes)


def _marcas(pagina: Any, menos: tuple) -> str:
    """As etapas "mexida a mão" e "automático só nesta página" (core/etapas), menos as que não contam aqui."""
    return _texto([[m for m in (getattr(pagina, campo, None) or []) if m not in menos] for campo in _CAMPOS_DAS_MARCAS])


def impressao_digital(projeto: Any, folha: Any, pagina: Any, *alem: Any) -> str:
    """A impressão digital da página PRONTA (com o filtro, antes de ir para o lugar dela na folha): muda quando muda
    qualquer campo da página, da folha ou do livro, menos os das listas do alto. `alem`: o que não é campo e também
    muda o desenho (o arquivo, o tamanho do livro; ver core/pipeline.impressao_da_pagina)."""
    return _soma("|".join((
        _campos(pagina, {*NAO_MUDA_NA_PAGINA, *SO_DA_COMPOSICAO_NA_PAGINA, *_CAMPOS_DAS_MARCAS}),
        _campos(folha, NAO_MUDA_NA_FOLHA),
        _campos(projeto, {*NAO_MUDA_NO_LIVRO, *SO_DA_COMPOSICAO_NO_LIVRO}),
        _marcas(pagina, (etapas.MOVER,)),             # a do Mover só diz onde a página pronta fica
        _texto(alem))))


def impressao_da_preparada(projeto: Any, folha: Any, pagina: Any, *alem: Any) -> str:
    """A impressão digital da página PREPARADA (girada, dividida, endireitada, cortada e desentortada, antes do
    filtro): a mesma de cima sem os campos que são só do filtro."""
    return _soma("|".join((
        _campos(pagina, {*NAO_MUDA_NA_PAGINA, *SO_DA_COMPOSICAO_NA_PAGINA, *SO_DO_FILTRO_NA_PAGINA,
                         *_CAMPOS_DAS_MARCAS}),
        _campos(folha, NAO_MUDA_NA_FOLHA),
        _campos(projeto, {*NAO_MUDA_NO_LIVRO, *SO_DA_COMPOSICAO_NO_LIVRO, *SO_DO_FILTRO_NO_LIVRO}),
        _marcas(pagina, _ETAPAS_DO_FILTRO), _texto(alem))))


def impressao_da_composicao(projeto: Any, pagina: Any, *alem: Any) -> str:
    """A impressão digital do LUGAR da página pronta na folha (a ferramenta Mover, a folha escolhida e as margens):
    o que core/pipeline.compor_como_no_pdf usa além da imagem. `alem`: a conta das margens já feita."""
    return _soma("|".join((
        _texto([getattr(pagina, c, None) for c in SO_DA_COMPOSICAO_NA_PAGINA]),
        _texto([getattr(projeto, c, None) for c in SO_DA_COMPOSICAO_NO_LIVRO]),
        _texto(etapas.conteudo_mexido(projeto, pagina)), _texto(alem))))


# --- o que o desenho escreve na página ------------------------------------------------------------------------

_NAO_HAVIA = object()


def _copia_rasa(coisa: Any) -> Any:
    """Uma cópia em que as listas e os dicionários de cada campo são novos (os avisos são mudados por dentro). O que
    está DENTRO deles não é copiado: ninguém muda uma área da marcação por dentro (guardar_selecao troca a lista), e
    copiar tudo custaria um décimo de segundo nas páginas com muita marcação.

    A fotografia copia o livro inteiro no fio da tela, então isto tem de custar pouco: os campos são copiados de uma vez
    e só se confere o tipo exato (30/12/2026: 15 ms no lugar de 40 no Marial, 907 páginas). Arriscado: um campo de tipo
    derivado de lista ou de dicionário (OrderedDict) não seria copiado; modelos.py não tem nenhum."""
    nova = object.__new__(type(coisa))
    campos = vars(coisa).copy()
    for nome, valor in campos.items():
        tipo = type(valor)
        if tipo is list or tipo is dict:
            campos[nome] = valor.copy()
    nova.__dict__ = campos
    return nova


class _Mudancas:
    """O que um desenho mudou numa página (ou folha), entre `antes` (uma _copia_rasa) e `depois`."""

    def __init__(self, antes: Any, depois: Any) -> None:
        velhos, novos = vars(antes), vars(_copia_rasa(depois))
        self.campos = {nome: (velhos.get(nome, _NAO_HAVIA), valor) for nome, valor in novos.items()
                       if velhos.get(nome, _NAO_HAVIA) is _NAO_HAVIA or velhos[nome] != valor}
        eram, sao = list(velhos.get("alertas") or []), list(novos.get("alertas") or [])
        self.postos = [a for a in sao if a not in eram]
        self.tirados = [a for a in eram if a not in sao]

    def por_em(self, coisa: Any) -> None:
        """Põe as mudanças em `coisa`, campo por campo, SÓ onde ela continua como era antes do desenho: o que a pessoa
        mexeu no meio fica como ela deixou. Se os avisos mudaram no meio, vale a conta por aviso (repor_avisos)."""
        for nome, (antes, depois) in self.campos.items():
            if getattr(coisa, nome, _NAO_HAVIA) == antes:       # _NAO_HAVIA só é igual a ele mesmo
                setattr(coisa, nome, copy.copy(depois) if isinstance(depois, (list, dict)) else depois)
        self.repor_avisos(coisa)

    def repor_avisos(self, coisa: Any) -> None:
        """Os avisos que o desenho pôs e faltam entram (na frente, e a página volta a "não conferida", como todo aviso
        novo); os que ele tirou saem. Sem nada a acertar, não mexe."""
        avisos = list(getattr(coisa, "alertas", None) or [])
        faltam = [a for a in self.postos if a not in avisos]
        ficam = [a for a in avisos if a not in self.tirados]
        if not faltam and len(ficam) == len(avisos):
            return
        coisa.alertas = faltam + ficam          # lista nova (outro fio pode estar lendo)
        if faltam:
            coisa.revisada = False


class OQueODesenhoDeixou:
    """O que o desenho anotou na página e na folha (a gravura achada, a força do preto escurecida, os avisos), para
    pôr na página de verdade (por_em) ou de novo numa página que voltou a um estado já desenhado (repor_avisos: o
    desfazer devolve os avisos de antes da medida; sem isto o aviso sumiria)."""

    def __init__(self, pagina_antes: Any, folha_antes: Any, pagina: Any, folha: Any) -> None:
        self._pagina = _Mudancas(pagina_antes, pagina)
        self._folha = _Mudancas(folha_antes, folha)

    def por_em(self, pagina: Any, folha: Any) -> None:
        self._pagina.por_em(pagina)
        self._folha.por_em(folha)

    def repor_avisos(self, pagina: Any, folha: Any) -> None:
        self._pagina.repor_avisos(pagina)
        self._folha.repor_avisos(folha)

    def lembrar_dos_avisos(self, antes: "OQueODesenhoDeixou") -> None:
        """Esta página foi desenhada de novo no mesmo estado: os avisos que o outro desenho já tinha posto (e que este
        encontrou na página e deixou) continuam contando como postos pelo desenho."""
        for este, outro in ((self._pagina, antes._pagina), (self._folha, antes._folha)):
            este.postos += [a for a in outro.postos if a not in este.postos and a not in este.tirados]


class anotando:
    """`with anotando(pagina, folha) as a: ...` e depois `a.deixou` = OQueODesenhoDeixou do que foi feito dentro."""

    def __init__(self, pagina: Any, folha: Any) -> None:
        self._pagina, self._folha = pagina, folha
        self.deixou: OQueODesenhoDeixou | None = None

    def __enter__(self) -> "anotando":
        self._antes = _copia_rasa(self._pagina), _copia_rasa(self._folha)
        return self

    def __exit__(self, tipo, *_resto) -> bool:
        if tipo is None:
            self.deixou = OQueODesenhoDeixou(*self._antes, self._pagina, self._folha)
        return False


class Fotografia:
    """A página como está AGORA, numa cópia, para o desenho que roda por trás.

    Antes a prévia lia a página viva: a pessoa mexia no meio do desenho e saía uma imagem com metade de cada estado
    (vistoria FL-02). Com a cópia, a imagem é sempre a de um estado só, e a régua pode andar enquanto o desenho roda.
    Tirar a fotografia no fio da tela (quem muda a página é ele).

    É o LIVRO INTEIRO daquele momento: as outras páginas e folhas também são cópias, porque o desenho de uma página lê
    as outras (o tamanho do livro, as margens iguais). Conserto de 30/12/2026 (defeito da figurinha com a margem errada
    depois de dois Ctrl+Z): até ali só a página fotografada era cópia. Custa uns 15 ms no Marial (907 páginas), a
    cada desenho que começa (relatorios/motor-da-previa-parte3-2026-12-23/conserto/item3-tempo-da-figurinha.txt).
    Arriscado: voltar a deixar as outras páginas vivas."""

    def __init__(self, projeto: Any, indice: int) -> None:
        self.indice = indice
        self._de_verdade = projeto.paginas[indice]
        self._projeto_de_verdade = projeto
        self.projeto = copy.copy(projeto)
        self.projeto.paginas = [_copia_rasa(p) for p in projeto.paginas]
        self.projeto.folhas = [_copia_rasa(f) for f in projeto.folhas]
        self.pagina = self.projeto.paginas[indice]
        self.folha = self.projeto.folhas[self.pagina.folha]

    def ainda_e_a_mesma(self) -> bool:
        """A página `indice` do livro ainda é esta? (dividir, juntar e mudar de lugar trocam as páginas de número)"""
        paginas = self._projeto_de_verdade.paginas
        return 0 <= self.indice < len(paginas) and paginas[self.indice] is self._de_verdade


# --- os guardados do caminho da página da vez --------------------------------------------------------------------

@dataclass
class Preparada:
    """A página antes do filtro, como core/pipeline._preparar_a_pagina a entrega."""

    imagem: np.ndarray
    desenho: dict                        # a geometria das zonas (core/zonas_na_folha)
    forma_da_folha: tuple                # (altura, largura) da folha de que ela saiu
    sem_o_fundo: bool                    # saiu da folha sem o fundo (core/camadas.py)?
    geometria: tuple | None = None       # (recorte, ângulo) medido na folha como veio, só sem o fundo
    deixou: OQueODesenhoDeixou | None = None

    def copia(self) -> "Preparada":
        """Uma cópia que o filtro pode estragar."""
        return Preparada(self.imagem.copy(), copy.deepcopy(self.desenho), self.forma_da_folha, self.sem_o_fundo,
                         self.geometria, self.deixou)


class Guardados:
    """A folha aberta e a página preparada de UMA página: a que está na tela. Cada coisa com a marca (impressão
    digital) do que veio antes dela; marca diferente, é como se não houvesse. Um desenho por página de cada vez
    (ui/tarefas.GerenciadorPrevias), então só um fio usa este objeto."""

    def __init__(self, indice: int) -> None:
        self.indice = indice
        self._folha: tuple[Any, Any] | None = None
        self._preparada: tuple[str, Preparada] | None = None

    def folha_aberta(self, marca: Any, nova: Callable[[], Any]) -> Any:
        """O que está guardado da folha com esta marca, ou `nova()`, que passa a ser o guardado."""
        if marca is None:
            return nova()
        if self._folha is None or self._folha[0] != marca:
            self._folha = (marca, nova())
        return self._folha[1]

    def preparada(self, marca: str) -> Preparada | None:
        """Uma cópia da página preparada com esta marca, ou None."""
        if self._preparada is None or self._preparada[0] != marca:
            return None
        return self._preparada[1].copia()

    def guardar_preparada(self, marca: str, preparada: Preparada) -> None:
        self._preparada = (marca, preparada.copia())

    def largar_a_preparada(self) -> None:
        """A página preparada sai da memória (o próximo desenho a faz de novo)."""
        self._preparada = None

    def bytes(self) -> int:
        """Quanto de memória isto ocupa."""
        total = self._preparada[1].imagem.nbytes if self._preparada is not None else 0
        if self._folha is not None:
            for valor in (getattr(self._folha[1], "img", None),
                          getattr(getattr(self._folha[1], "sem_fundo", None), "imagem", None)):
                total += valor.nbytes if valor is not None else 0
        return total


_NESTE_FIO = threading.local()


class Desistiu(Exception):
    """Ninguém quer mais este desenho (a pessoa já mudou a página, ou foi para longe dela). Não é erro."""

    nao_e_falha = True              # tentar() não repete


class Cancelou(Exception):
    """A pessoa apertou cancelar. Não é erro. É a de core/pipeline.Cancelou (mora aqui porque quem espera a vez na fila
    da falta de memória também a levanta)."""

    nao_e_falha = True              # tentar() não repete


class usando:
    """`with usando(guardados, ainda_vale): renderizar_pagina(...)`: o desenho deste fio aproveita e enche estes
    guardados, e desiste entre um passo e outro se `ainda_vale()` disser que não. Fora do `with` (o PDF, e todos os
    outros desenhos) não há nada disso: a página é feita do começo ao fim. O mesmo jeito de core/luz_scantailor.
    suavizar_nesta_pagina: um valor por fio."""

    def __init__(self, guardados: Guardados | None, ainda_vale: Callable[[], bool] | None = None) -> None:
        self._agora = (guardados, ainda_vale)

    def __enter__(self) -> None:
        self._antes = getattr(_NESTE_FIO, "agora", (None, None))
        _NESTE_FIO.agora = self._agora

    def __exit__(self, *_erro) -> bool:
        _NESTE_FIO.agora = self._antes
        return False


def guardados_deste_fio() -> Guardados | None:
    return getattr(_NESTE_FIO, "agora", (None, None))[0]


class podendo_cancelar:
    """`with podendo_cancelar(cancelado): ...`: o trabalho deste fio (o PDF, a medida do livro, o Automático) para entre
    um passo e outro, com Cancelou, quando `cancelado()` disser que sim. None: continua valendo o de fora."""

    def __init__(self, cancelado: Callable[[], bool] | None) -> None:
        self._cancelado = cancelado

    def __enter__(self) -> None:
        self._antes = getattr(_NESTE_FIO, "cancelado", None)
        if self._cancelado is not None:
            _NESTE_FIO.cancelado = self._cancelado

    def __exit__(self, *_erro) -> bool:
        _NESTE_FIO.cancelado = self._antes
        return False


def com_o_cancelar(funcao: Callable) -> Callable:
    """Para as funções que recebem `cancelado`: elas trabalham dentro de podendo_cancelar(cancelado)."""
    assinatura = inspect.signature(funcao)

    @functools.wraps(funcao)
    def nova(*args, **kwargs):
        with podendo_cancelar(assinatura.bind_partial(*args, **kwargs).arguments.get("cancelado")):
            return funcao(*args, **kwargs)
    return nova


def levar_o_cancelar(fazer: Callable) -> Callable:
    """`fazer` para rodar em outros fios (core/nucleos), que param pelo cancelar do fio que chama esta função."""
    cancelado = getattr(_NESTE_FIO, "cancelado", None)

    def nova(*args, **kwargs):
        with podendo_cancelar(cancelado):
            return fazer(*args, **kwargs)
    return nova


def parar_se_ninguem_quer() -> None:
    """Entre um passo e outro do desenho, e enquanto se espera a vez na fila: levanta Desistiu se quem pediu já não o
    quer (usando), e Cancelou se a pessoa cancelou (podendo_cancelar)."""
    ainda_vale = getattr(_NESTE_FIO, "agora", (None, None))[1]
    if ainda_vale is not None and not ainda_vale():
        raise Desistiu
    cancelado = getattr(_NESTE_FIO, "cancelado", None)
    if cancelado is not None and cancelado():
        raise Cancelou


# --- quando uma ferramenta falha -------------------------------------------------------------------------------------
#
# D-1188 e D-1193 (Samuel, 30/12/2026: "ele devia continuar girando a bolinha até dar certo ou dar um aviso, porque se
# não o erro vai acontecer e ninguem vai ver" · "Sim, pode valer para todas as ferramentas"). A REGRA, num lugar só:
#   - quem falha chama falhou(ferramenta, causa, detalhe), e só isso. A reserva dela (D-1187) continua como sempre;
#   - quem desenha ou mede passa por tentar(): com falha, faz tudo de novo, até TENTATIVAS vezes; se não passar, devolve o
#     que deu para fazer e a lista das falhas;
#   - o que foi feito DEPOIS de uma falha não fica guardado (MemoriaDoDesenho, Guardados, o disco): vale só naquele desenho;
#   - faltou memória: a 2a e a 3a tentativas esperam a vez, uma página de cada vez (_VezNaFila). Várias páginas tentando
#     de novo ao mesmo tempo ficavam sem memória juntas outra vez, e às vezes o Windows fechava o programa, sem aviso;
#   - a página volta ao que era antes da falha e ganha o aviso (por_as_falhas). O aviso é um código em `alertas`:
#     "falhou:<ferramenta>:<motivo>", lido por core/analise.descrever.
# Arriscado: guardar alguma coisa feita depois da falha; repetir por conta própria dentro de uma ferramenta (somaria
# tentativas); chamar falhou() para o que é escolha, e não falha (o desentortar que não vale a pena).

TENTATIVAS = 3
ESPERA_NA_FILA_S = 120.0            # quanto uma página espera a vez, no total; passou disso, tenta assim mesmo

MEMORIA, PAROU, NAO_SERVE, FALTA_ARQUIVO = "memoria", "parou", "nao_serve", "falta_arquivo"
# motivo: (a frase da tela, vista pelo Samuel em 30/12/2026; adianta tentar de novo sozinho?)
MOTIVOS = {
    MEMORIA: ("Faltou memória no computador. Feche os programas que não estiver usando e tente de novo.", True),
    PAROU: ("A ferramenta parou no meio e não disse por quê. Tente de novo. Se repetir, avise o Samuel.", True),
    NAO_SERVE: ("Esta página tem um tamanho que a ferramenta não aceita. Ela sai sem essa mudança.", False),
    FALTA_ARQUIVO: ("Falta um arquivo do programa. Avise o Samuel.", False),
}
# o código da ferramenta: o nome dela na tela. O filtro inteiro usa o código e o nome dele (core/filtros).
FERRAMENTAS = {
    "letras_com_a_cor": "Letras com a cor delas",
    "reduzir_cores": "Reduzir cores",
    "igualar_luz": "Igualar a luz",
    "suavizar": "Suavizar as letras",
    "chuvisco": "Tirar o chuvisco",
    "pontinhos": "Limpar a sujeira",
    "jeito_do_preto": "Jeito do preto e branco",
    "desentortar": "Desentortar",
    "endireitar": "Endireitar",
    "dividir": "Dividir",
    "sobra": "Cortar a beirada da folha vizinha",
    "cortar_pelo_conteudo": "Cortar seguindo o conteúdo",
    "gravuras": "Achar gravuras e fotos",
    "so_as_letras": "Só as letras",
    "tirar_o_fundo": "Tirar o fundo",
    "automatico": "Automático",
}
PREFIXO_DA_FALHA = "falhou:"
# as que são da folha do livro, e não de uma página: o aviso delas fica em ConfigFolha.alertas
FALHAS_DA_FOLHA = ("dividir", "sobra", "automatico")

# Os códigos de volta das DLLs do ScanTailor (core/st_ferramentas: 1 parâmetro, 2 memória, 3 interno), que vêm escritos no
# detalhe técnico de todas as ferramentas.
_MOTIVO_DO_CODIGO = {"1": NAO_SERVE, "2": MEMORIA}
_CODIGO_DA_DLL = re.compile(r"c[óo]digo (\d+)")

# Pedaços do texto das falhas de memória que não chegam como MemoryError: o OpenCV ("Insufficient memory", "Failed to
# allocate", e "bad allocation", o texto do C++ no Windows, visto na medida de 31/12/2026) e o MuPDF ("out of memory",
# "malloc ... failed"). D-591, vindo de ui/tarefas em 30/12/2026.
# Seguro mudar: acrescentar outro texto de falta de memória. Arriscado: pôr um texto que apareça em erro de outro tipo
# (o aviso diria "faltou memória" sem ter faltado).
_SINAIS_DE_FALTA_DE_MEMORIA = ("insufficient memory", "failed to allocate", "out of memory",
                               "cannot allocate memory", "malloc", "bad allocation")


def _sinal_de_memoria(texto: str) -> bool:
    texto = texto.lower()
    return any(sinal in texto for sinal in _SINAIS_DE_FALTA_DE_MEMORIA)


def faltou_memoria(erro: BaseException | None) -> bool:
    """O erro é falta de memória? MemoryError (o numpy usa uma filha dele) ou o texto de falta de memória do OpenCV e do
    MuPDF, olhando também o erro que causou este (`raise ... from`). D-591; em ui/tarefas até 30/12/2026."""
    vistos = 0
    while erro is not None and vistos < 5:
        if isinstance(erro, MemoryError) or _sinal_de_memoria(str(erro)):
            return True
        erro = erro.__cause__ or erro.__context__
        vistos += 1
    return False


class MotivoComTipo(str):
    """O motivo técnico em português de uma ferramenta, com o tipo dele (MOTIVOS) junto. É um texto como outro qualquer
    para quem já o lia; qual_motivo lê o tipo. Arriscado: pôr num f-string ou somar (vira texto comum, sem o tipo)."""

    def __new__(cls, texto: str, tipo: str) -> "MotivoComTipo":
        novo = super().__new__(cls, texto)
        novo.tipo = tipo
        return novo


def qual_motivo(causa: Any, detalhe: str | None = None) -> str:
    """O motivo (chave de MOTIVOS) de uma falha: o tipo que já veio junto; a exceção; ou o código da DLL e os sinais de
    falta de memória no detalhe técnico. Sem nada disso, PAROU."""
    tipo = getattr(causa, "tipo", None)
    if tipo in MOTIVOS:
        return tipo
    if isinstance(causa, BaseException):
        if faltou_memoria(causa):
            return MEMORIA
        if isinstance(causa, (FileNotFoundError, ImportError)):
            return FALTA_ARQUIVO
    codigo = _CODIGO_DA_DLL.search(detalhe or "")
    if codigo is not None:
        return _MOTIVO_DO_CODIGO.get(codigo.group(1), PAROU)
    # muitas ferramentas escrevem o detalhe como "MemoryError: ..."
    return MEMORIA if "MemoryError" in (detalhe or "") or _sinal_de_memoria(detalhe or "") else PAROU


def ferramentas_que_falharam(coisa: Any) -> set[str]:
    """As ferramentas com aviso de falha nesta página (ou folha)."""
    return {_ferramenta(codigo) for codigo in falhas_de(coisa)}


def _ferramenta(codigo: str) -> str:
    return codigo[len(PREFIXO_DA_FALHA):].rpartition(":")[0]


def codigo_da_falha(ferramenta: str, motivo: str) -> str:
    return f"{PREFIXO_DA_FALHA}{ferramenta}:{motivo}"


def ler_a_falha(codigo: str) -> tuple[str, str] | None:
    """(o nome da ferramenta na tela, a frase do motivo) de um código de aviso, ou None se não é de falha."""
    if not codigo.startswith(PREFIXO_DA_FALHA):
        return None
    motivo = codigo.rpartition(":")[2]
    return nome_da_ferramenta(_ferramenta(codigo)), MOTIVOS.get(motivo, MOTIVOS[PAROU])[0]


def nome_da_ferramenta(ferramenta: str) -> str:
    if ferramenta in FERRAMENTAS:
        return FERRAMENTAS[ferramenta]
    from core.filtros import NOMES_AMIGAVEIS      # tarde: core/filtros usa as ferramentas, que usam este módulo

    return NOMES_AMIGAVEIS.get(ferramenta, ferramenta)


def falhas_de(coisa: Any) -> list[str]:
    """Os códigos de falha nos avisos de uma página ou folha."""
    return [a for a in (getattr(coisa, "alertas", None) or []) if a.startswith(PREFIXO_DA_FALHA)]


class _Recolha:
    """As falhas de UMA tentativa, o que as coisas eram na primeira delas, e o que foi calculado depois dela."""

    def __init__(self, coisas: tuple) -> None:
        self.coisas = coisas
        self.falhas: dict[str, str] = {}             # ferramenta: motivo (o primeiro)
        self.em_nome_de: str | None = None
        self.filtro: str | None = None               # o filtro que está sendo aplicado (dizer_o_filtro)
        self.na_falha: list | None = None            # _Estado de cada coisa na primeira falha
        self.por_fora: dict[int, dict] = {}          # id da memória: o que só vale nesta tentativa

    def anotar(self, ferramenta: str, motivo: str) -> None:
        if self.na_falha is None:
            self.na_falha = [_Estado(c) for c in self.coisas]
        self.falhas.setdefault(ferramenta, motivo)


class _Estado:
    """Uma página ou folha como estava, para voltar a ela. Guarda também as próprias listas: a que não mudou volta a ser
    a MESMA (há quem compare a marcação por `is`)."""

    def __init__(self, coisa: Any) -> None:
        self._campos = dict(vars(coisa))
        self._copias = vars(_copia_rasa(coisa))

    def voltar(self, coisa: Any) -> None:
        campos = {}
        for nome, valor in self._campos.items():
            copia = self._copias[nome]
            campos[nome] = valor if valor is copia or valor == copia else copia
        agora = vars(coisa)
        agora.update(campos)                        # nunca vazia: a tela pode estar lendo a página
        for nome in [n for n in agora if n not in campos]:
            del agora[nome]


def _recolha() -> _Recolha | None:
    return getattr(_NESTE_FIO, "recolha", None)


class _com_a_recolha:
    """Põe `recolha` neste fio enquanto dura."""

    def __init__(self, recolha: _Recolha | None) -> None:
        self._nova = recolha

    def __enter__(self) -> _Recolha | None:
        self._antes = _recolha()
        _NESTE_FIO.recolha = self._nova
        return self._nova

    def __exit__(self, *_erro) -> bool:
        _NESTE_FIO.recolha = self._antes
        return False


def continuar_neste_fio() -> Callable[[], _com_a_recolha]:
    """Para a ferramenta que trabalha num fio dela (a procura da gravura): chamada no fio do desenho, devolve o `with` que
    leva as falhas do outro fio para o desenho de quem pediu."""
    recolha = _recolha()
    return lambda: _com_a_recolha(recolha)


class em_nome_de:
    """`with em_nome_de("tirar_o_fundo"): ...`: a falha de uma peça usada por dentro sai com o nome da ferramenta que a
    pessoa conhece. O de fora vence."""

    def __init__(self, ferramenta: str) -> None:
        self._ferramenta = ferramenta

    def __enter__(self) -> None:
        self._recolha = _recolha()
        self._antes = getattr(self._recolha, "em_nome_de", None)
        if self._recolha is not None and self._antes is None:
            self._recolha.em_nome_de = self._ferramenta

    def __exit__(self, *_erro) -> bool:
        if self._recolha is not None:
            self._recolha.em_nome_de = self._antes
        return False


DO_FILTRO = "filtro"                 # a conta é do próprio filtro, e ela não sabe de qual: quem o aplica diz


def dizer_o_filtro(filtro: str) -> None:
    """core/pipeline diz qual filtro vai aplicar: a falha DO_FILTRO sai com o nome dele."""
    recolha = _recolha()
    if recolha is not None:
        recolha.filtro = filtro


_FALHAS_NO_LOG: set[tuple] = set()


def falhou(ferramenta: str, causa: Any = None, detalhe: str | None = None, ja_anotado: bool = False) -> None:
    """O RECADO, o único do programa: `ferramenta` (chave de FERRAMENTAS, o código do filtro ou DO_FILTRO) não trabalhou.
    causa: a exceção ou o motivo técnico; detalhe: o texto técnico, com o código da DLL. Vai para o erros.log uma vez por
    sessão, com o nome da tela (ja_anotado=True: a ferramenta já anotou). Fora de tentar() só anota."""
    recolha = _recolha()
    if recolha is not None and recolha.em_nome_de is not None:
        ferramenta = recolha.em_nome_de
    elif recolha is not None and recolha.filtro is not None and ferramenta == DO_FILTRO:
        ferramenta = recolha.filtro
    motivo = qual_motivo(causa, detalhe)
    if recolha is not None:
        recolha.anotar(ferramenta, motivo)
    if not ja_anotado:
        _anotar_a_falha(ferramenta, motivo, causa, detalhe)


def _anotar_a_falha(ferramenta: str, motivo: str, causa: Any, detalhe: str | None) -> None:
    texto = str(causa if causa is not None else "") + (f"\ndetalhe: {detalhe}" if detalhe else "")
    chave = (ferramenta, motivo, type(causa).__name__, texto)
    with _TRANCA:
        if chave in _FALHAS_NO_LOG:
            return
        _FALHAS_NO_LOG.add(chave)
    if isinstance(causa, BaseException):
        texto = "".join(traceback.format_exception(type(causa), causa, causa.__traceback__))
    try:
        from registro import registrar_erro

        registrar_erro(f"a ferramenta “{nome_da_ferramenta(ferramenta)}” não funcionou ({motivo})", texto)
    except Exception:  # noqa: BLE001 - anotar não pode derrubar a página
        pass


def dentro_de_uma_tentativa() -> bool:
    """Há um tentar() em volta? Então a falha vira o aviso da página, e quem falhou não avisa de outro jeito."""
    return _recolha() is not None


def houve_falha() -> bool:
    """Alguma ferramenta já falhou nesta tentativa? (o que se fizer agora não pode ficar guardado)"""
    recolha = _recolha()
    return recolha is not None and bool(recolha.falhas)


_FILA_DA_MEMORIA = threading.Lock()     # quem a tem faz de novo; os outros a que faltou memória esperam


class _VezNaFila:
    """A vez de UMA página na fila da falta de memória (só tentar() usa). Quem espera não segura nada de que a página da
    vez precise: larga antes as imagens (`largar`), não está dentro de nenhuma tranca (tentar() de fora é chamado sem
    elas, e o de dentro não espera) e sai na hora se ninguém mais quer a página. O fio da tela nunca espera: tenta na
    hora, como antes. Arriscado: chamar tentar() segurando uma tranca; esperar aqui sem olhar parar_se_ninguem_quer."""

    def __init__(self, largar: Callable[[], None] | None) -> None:
        self._largar = largar
        self._tenho = self._cansei = False

    def esperar(self) -> None:
        if self._tenho or self._cansei:
            return
        self._tenho = _FILA_DA_MEMORIA.acquire(blocking=False)
        if self._tenho or threading.current_thread() is threading.main_thread():
            return
        if self._largar is not None:
            self._largar()
        ate = time.monotonic() + ESPERA_NA_FILA_S
        while not self._tenho and not self._cansei:
            self._tenho = _FILA_DA_MEMORIA.acquire(timeout=0.1)
            if not self._tenho:
                parar_se_ninguem_quer()
                self._cansei = time.monotonic() >= ate

    def soltar(self) -> None:
        if self._tenho:
            self._tenho = False
            _FILA_DA_MEMORIA.release()


def tentar(fazer: Callable[[], Any], coisas: tuple = (), ao_falhar: Callable[[], None] | None = None,
           voltar: bool = True, ao_esperar: Callable[[], None] | None = None) -> tuple[Any, dict[str, str] | None]:
    """Faz `fazer()`; se alguma ferramenta falhar dentro (falhou()) ou se levantar um erro, faz de novo, até TENTATIVAS
    vezes. Faltou memória: as outras tentativas esperam a vez, uma página de cada vez (_VezNaFila; as medidas estão em
    relatorios/motor-da-previa-parte3-2026-12-23/conserto/cai_ou_nao.txt); outro motivo: seguidas, sem esperar. Devolve
    (resultado, falhas): {} deu tudo certo; {ferramenta: motivo} o que não passou. O erro da última vez
    sobe, com o que mais falhou em `.falhas`. Só repete quando adianta (MOTIVOS): ErroPDF que não é falta de memória sobe na hora.

    coisas: a página e a folha que o desenho muda. Antes de repetir, voltam ao começo; na falha que não passa, voltam ao
    que eram na primeira falha (o que uma ferramenta deixou depois dela não fica: D-1187). voltar=False: não mexe nelas
    (quem mede o livro aberto na tela, onde a pessoa pode estar clicando).
    ao_falhar: chamado depois de cada tentativa com falha (largar o que ficou na mão de quem chama).
    ao_esperar: chamado antes de esperar a vez: quem chama larga as imagens que `fazer` sabe fazer de novo.
    Dentro de outro tentar(), só faz: quem repete é o de fora, e falhas vem None."""
    if _recolha() is not None:
        return fazer(), None
    na_fila = _VezNaFila(ao_esperar)
    try:
        return _as_tentativas(fazer, coisas, ao_falhar, voltar, na_fila)
    finally:
        na_fila.soltar()


def _as_tentativas(fazer: Callable[[], Any], coisas: tuple, ao_falhar: Callable[[], None] | None, voltar: bool,
                   na_fila: _VezNaFila) -> tuple[Any, dict[str, str]]:
    """O laço de tentar()."""
    from core.pdf_io import ErroPDF                 # tarde: só para saber o que não se repete

    comeco = [_Estado(c) for c in coisas] if voltar else []
    for vez in range(1, TENTATIVAS + 1):
        recolha, erro, resultado = _Recolha(coisas if voltar else ()), None, None
        with _com_a_recolha(recolha):
            try:
                resultado = fazer()
            except Exception as quebrou:  # noqa: BLE001 - conferido logo abaixo
                if getattr(quebrou, "nao_e_falha", False):
                    raise
                erro = quebrou
        if erro is None and not recolha.falhas:
            return resultado, {}
        if ao_falhar is not None:
            ao_falhar()
        motivos = list(recolha.falhas.values())
        if erro is not None:
            motivos.append(qual_motivo(erro))
        sem_volta = isinstance(erro, ErroPDF) and motivos[-1] != MEMORIA and not getattr(erro, "repetir", False)
        if vez == TENTATIVAS or sem_volta or not any(MOTIVOS[m][1] for m in motivos):
            for estado, coisa in zip(comeco if erro is not None else recolha.na_falha or [], coisas):
                estado.voltar(coisa)
            if erro is not None:
                erro.falhas = dict(recolha.falhas)      # o que mais falhou antes dele
                try:
                    raise erro
                finally:
                    # o erro aponta para esta função e ela para ele: sem soltar, as imagens da página ficavam na memória
                    # até a limpeza do Python passar (31/12/2026)
                    del erro
            return resultado, dict(recolha.falhas)
        resultado = None                            # a imagem da vez sai da memória antes da próxima
        for estado, coisa in zip(comeco, coisas):
            estado.voltar(coisa)
        del recolha, erro
        parar_se_ninguem_quer()
        if MEMORIA in motivos:
            na_fila.esperar()
    raise AssertionError("não chega aqui")


def por_as_falhas(coisa: Any, falhas: dict[str, str], so_de: tuple | None = None) -> bool:
    """Os avisos de falha de uma página (ou folha) passam a ser exatamente os de `falhas`: o que falta entra na frente e
    ela volta a "não conferida", como todo aviso novo; o que passou sai, também dos que a pessoa disse "está certo" (se
    voltar, é notícia de novo). so_de: só mexe nos avisos destas ferramentas. Devolve True se mudou."""
    novos = [codigo_da_falha(f, m) for f, m in falhas.items()]
    velhos = [c for c in falhas_de(coisa) if so_de is None or _ferramenta(c) in so_de]
    saem, faltam = [c for c in velhos if c not in novos], [c for c in novos if c not in velhos]
    aceitos = getattr(coisa, "alertas_aceitos", None) or []
    if any(c in saem for c in aceitos):
        coisa.alertas_aceitos = [c for c in aceitos if c not in saem]
    if not saem and not faltam:
        return False
    coisa.alertas = faltam + [a for a in coisa.alertas if a not in saem]        # lista nova (outro fio pode estar lendo)
    if faltam:
        coisa.revisada = False
    return True


class ouvindo:
    """`with ouvindo() as o: desenhar(...)` e depois `o.falhas` = as do desenho feito dentro ({} = nenhuma). Para quem
    mostra a página e precisa saber se ela saiu inteira, mesmo quando o desenho foi numa cópia (outro filtro)."""

    def __init__(self) -> None:
        self.falhas: dict[str, str] = {}

    def __enter__(self) -> "ouvindo":
        self._antes = getattr(_NESTE_FIO, "ouvindo", None)
        _NESTE_FIO.ouvindo = self
        return self

    def __exit__(self, *_erro) -> bool:
        _NESTE_FIO.ouvindo = self._antes
        if self._antes is not None:                 # quem ouvia por fora ouve também
            self._antes.falhas.update(self.falhas)
        return False


def contar_as_falhas(falhas: dict[str, str]) -> None:
    """Quem desenhou a página diz a quem está ouvindo (ouvindo) o que falhou."""
    ouvinte = getattr(_NESTE_FIO, "ouvindo", None)
    if ouvinte is not None:
        ouvinte.falhas = {**ouvinte.falhas, **falhas}


class MemoriaDoDesenho(OrderedDict):
    """Um dicionário do que o desenho já calculou nesta sessão (o corte, o ângulo, o tamanho do livro...). Depois de uma
    falha na tentativa deste fio, o que se grava vale só nela: sem isto, a medida feita com a reserva ficava para o resto
    da sessão, e o PDF saía com ela mesmo depois de a ferramenta voltar. Quem usa não precisa saber: é ler e gravar como
    num dicionário. Arriscado: usar um método que não passe pelos daqui (setdefault, update) para gravar."""

    def _so_desta_vez(self) -> dict | None:
        recolha = _recolha()
        return recolha.por_fora.setdefault(id(self), {}) if recolha is not None and recolha.falhas else None

    def __setitem__(self, chave, valor) -> None:
        por_fora = self._so_desta_vez()
        if por_fora is None:
            super().__setitem__(chave, valor)
        else:
            por_fora[chave] = valor

    def __getitem__(self, chave):
        por_fora = self._so_desta_vez()
        return por_fora[chave] if por_fora and chave in por_fora else super().__getitem__(chave)

    def __contains__(self, chave) -> bool:
        por_fora = self._so_desta_vez()
        return bool(por_fora) and chave in por_fora or super().__contains__(chave)

    def get(self, chave, padrao=None):
        return self[chave] if chave in self else padrao

    def move_to_end(self, chave, last: bool = True) -> None:
        if super().__contains__(chave):
            super().move_to_end(chave, last)


# --- diminuir, o último passo ------------------------------------------------------------------------------------

def diminuir(img: np.ndarray, dpi_da_imagem: float, dpi_da_tela: float) -> np.ndarray:
    """A página pronta diminuída para mostrar (média de área, como o ScanTailor mostra a saída dele). É o único lugar
    em que a imagem da tela difere da do PDF. Nunca aumenta."""
    escala = float(dpi_da_tela) / float(max(1.0, dpi_da_imagem))
    if escala >= 1.0:
        return img
    altura, largura = img.shape[:2]
    tamanho = (max(1, int(round(largura * escala))), max(1, int(round(altura * escala))))
    return cv2.resize(img, tamanho, interpolation=cv2.INTER_AREA)
