"""Peça 31: na entrega, toda imagem (.png, .jpg) que o ramo gravou na pasta da ordem, ou que o antes e depois gerou na
cópia depois da partida (`relatorios/conferir/`), foi aberta por um agente da ordem com a ferramenta de ler (D-1003).
Pega o E14. Teste: tests/test_trava_c31_imagens_abertas.py.

Quais imagens de `relatorios/conferir/` contam (conserto de 15/12/2026, D-1065 e D-1070): as que NÃO estavam guardadas
no git no commit de partida e nasceram no disco depois dele. As guardadas no git na partida nunca contam: numa cópia
nova o git as cria com a data do dia, e a data sozinha as tomava por desta entrega (as 269 imagens de 05 e 06/10 que
recusaram a entrega da prévia). A data continua valendo para as de fora do git: as que sobraram na cópia de um trabalho
anterior, criadas antes da partida, não são cobradas (teste da volta 4).

Seguro mexer: as frases das recusas. Arriscado: tirar a data (as sobras de outro trabalho voltam a ser cobradas; D-1070
escolheu mantê-la) ou trocar `arquivos_do_commit` por `arquivos_da_pasta_no_commit` (esta não desce nas subpastas, onde
as imagens ficam, e devolveria nada)."""

from __future__ import annotations

import posixpath
from pathlib import Path

from ... import conversa_com_o_git as git
from ..comum import agentes
from ..comum import entrada_do_gancho as eg
from ..comum.recusa import Recusa

NUMERO = 31
MOMENTOS = (eg.ENTREGAR,)


# Onde a ferramenta de antes e depois grava (`conferencia.py`: `PASTA_CONFERIR`, "relatorios\\conferir\\<item>-<data>\\";
# D-1030: o antes e depois é ela, como sempre foi). As imagens que ela gera agora ficam fora do git (`.gitignore`), então
# a peça as conta no disco da cópia da ordem (conferência da volta 3, achado 4). Mas a pasta tem também imagens antigas
# guardadas no git desde 05 e 06/10 (269 no commit `cd0f696f`): essas a peça tira da conta pelo git
# (D-1065, D-1070). Se o `conferencia.py` mudar de pasta, muda aqui.
PASTA_DO_ANTES_E_DEPOIS = "relatorios/conferir"


def _hora_em_que_nasceu(arquivo: Path) -> float:
    """A hora em que o arquivo foi criado no disco (no Windows, `st_birthtime`; sem ela, `st_ctime`)."""
    st = arquivo.stat()
    return getattr(st, "st_birthtime", None) or st.st_ctime


def imagens_do_antes_e_depois(copia: Path, desde: float, guardadas: set[str]) -> list[str]:
    """As imagens de `relatorios/conferir/` da cópia que o antes e depois desta entrega gerou: fora de `guardadas` (os
    arquivos da pasta guardados no git no commit de partida, caminhos a partir da cópia, com "/") e criadas depois de
    `desde` (a hora do commit de partida). Caminhos a partir da cópia, com "/". `OSError` sobe (a peça recusa)."""
    base = copia / PASTA_DO_ANTES_E_DEPOIS
    if not base.is_dir():
        return []
    caminhos = (a for a in base.rglob("*") if a.is_file() and agentes.e_imagem(a.name))
    return sorted(c for a in caminhos if (c := a.relative_to(copia).as_posix()) not in guardadas
                  and _hora_em_que_nasceu(a) > desde)


def imagens_gravadas(ctx, o) -> list[str]:
    """As imagens que o ramo da ordem gravou (e não apagou) na pasta da ordem, desde a partida."""
    cab = o.cabecalho()
    partida, ponta = git.commit_completo(ctx.raiz, cab.partida), git.commit_completo(ctx.raiz, cab.ramo)
    pasta = posixpath.dirname(o.caminho) + "/"
    return [m for m in git.mudados_entre(ctx.raiz, partida, ponta)
            if m.startswith(pasta) and agentes.e_imagem(m) and git.existe_no_commit(ctx.raiz, ponta, m)]


def conferir(ctx) -> list[Recusa]:
    """A recusa da entrega com imagem gravada que nenhum agente da ordem abriu."""
    o = ctx.ordem
    if o is None:
        return []
    cab = o.cabecalho()
    copia = Path(cab.copia or "")
    if not cab.copia or not copia.is_dir():
        return [Recusa(NUMERO, f"não deu para contar as imagens do antes e depois: a cópia da ordem não existe "
                               f"({cab.copia})")]
    copia = copia.resolve()
    try:
        guardadas = set(git.arquivos_do_commit(ctx.raiz, cab.partida, PASTA_DO_ANTES_E_DEPOIS))   # D-1065, D-1070
        imagens = imagens_gravadas(ctx, o) + imagens_do_antes_e_depois(
            copia, git.hora_do_commit(ctx.raiz, cab.partida), guardadas)
    except OSError as erro:
        return [Recusa(NUMERO, f"não deu para contar as imagens do antes e depois ({erro})")]
    if not imagens:
        return []
    lidas = agentes.imagens_lidas(ctx.raiz, o.caminho)
    faltam = [m for m in dict.fromkeys(imagens) if (copia / m).resolve().as_posix() not in lidas]
    if faltam:
        return [Recusa(NUMERO, f"o agente não abriu {len(faltam)} de {len(set(imagens))} imagens que gravou ou que o "
                               f"antes e depois gerou: {', '.join(faltam[:5])}" + (" e outras" if len(faltam) > 5 else ""),
                       "abrir cada imagem, uma por uma, com a ferramenta de ler arquivo (D-1003)")]
    return []
