"""A linha de comando da trava: o gancho que o Claude Code chama e os comandos da gerente (pode, entregar, fechar, parar).
Pega o E10: toda falha vira recusa (saída 2), nunca "passou". Teste: tests/test_trava_linha_de_comando.py."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

from .. import conversa_com_o_git as git
from . import chamador
from .comum import agentes
from .comum import entrada_do_gancho as eg
from .comum.recusa import mensagem
from .pecas import c23_aviso_ao_abrir_a_conversa as c23


def gancho(entrada_json: str, pasta: Path | str) -> tuple[int, str, str]:
    """(código de saída, o que vai na saída padrão, o que vai na saída de erro). 0 = passa; 2 = barra."""
    try:
        ctx = chamador.contexto_do_gancho(entrada_json, pasta)
        if ctx.momento is None:
            return 0, "", ""
        if ctx.momento == eg.COMECO:
            if ctx.entrada and ctx.entrada.ferramenta == "SubagentStart" and ctx.entrada.agent_id:
                agentes.ligar_nascimento(ctx.raiz, ctx.entrada.agent_id, ctx.entrada.agent_type)
            texto = c23.linha(ctx)
            evento = ctx.entrada.ferramenta if ctx.entrada else "SessionStart"
            return 0, json.dumps({"systemMessage": texto, "hookSpecificOutput": {
                "hookEventName": evento, "additionalContext": texto}}, ensure_ascii=False), ""
        recusas = chamador.rodar(ctx)
        if recusas:
            return 2, "", mensagem(recusas)
        if ctx.momento == eg.LEITURA:                      # a imagem que o agente abriu (D-1003; a peça 31 confere)
            if ctx.entrada.agent_id:
                agentes.anotar_leitura(ctx.raiz, ctx.entrada.agent_id, ctx.entrada.arquivo)
            return 0, "", ""
        if ctx.momento == eg.ABRIR_AGENTE and ctx.ordem is not None:
            retomado = ctx.entrada.retomado
            if retomado:                                 # a volta 1 com o mesmo agente: ele passa à ordem nova (D-1001)
                antes = agentes.religar(ctx.raiz, retomado, ctx.ordem.caminho)
                desfazer = lambda: agentes.religar(ctx.raiz, retomado, antes)                   # noqa: E731
            else:
                agentes.anotar_abertura(ctx.raiz, ctx.ordem.caminho, ctx.entrada.papel)   # primeiro a anotação (M2)
                desfazer = lambda: agentes.desfazer_abertura(ctx.raiz, ctx.ordem.caminho, ctx.entrada.papel)  # noqa
            try:
                chamador.escrever_marca(ctx, "Aberta", datetime.now().strftime("%d/%m/%Y %H:%M"))
            except Exception:
                desfazer()
                raise
        return 0, "", ""
    except Exception as erro:                                       # noqa: BLE001 — nada passa sem conferir
        if "ctx" in locals() and ctx.momento == eg.COMECO:
            return 0, json.dumps({"systemMessage": f"TRAVA DESLIGADA: {type(erro).__name__}: {erro}"}), ""
        return 2, "", f"Trava: falha inesperada ({type(erro).__name__}: {erro}); nada passa sem conferir."


def gravar_ao_redor(ctx) -> str:
    """Na entrega, a lista dos testes afetados e do "ao redor" do ramo da ordem (D-1015: "Na entrega, a trava roda o
    comando, que grava a lista com o número da versão"): calculada na cópia da ordem, desde a partida, e gravada na
    pasta da ordem, na pasta principal (a gerente guarda, como as marcas, D-964). Devolve o arquivo gravado."""
    from ..testes_afetados import gravar
    cab = ctx.ordem.cabecalho()
    if not cab.copia or not Path(cab.copia).is_dir():
        raise OSError(f"a cópia de trabalho da ordem não existe: {cab.copia}")
    pasta = ctx.raiz / ctx.ordem.caminho.rsplit("/", 1)[0]
    return str(gravar(Path(cab.copia), git.commit_completo(ctx.raiz, cab.partida), pasta))


def comando(momento: str, ordem: str, marca: str | None, valores, antes_da_marca=None, **extra) -> int:
    """Roda as peças do momento sobre a ordem; só se nenhuma recusar, roda `antes_da_marca` (se dado) e escreve a marca.
    Se `antes_da_marca` falha, nada é marcado (saída 2). Diz o resultado."""
    ctx = chamador.contexto_do_comando(momento, ordem, **extra)
    recusas = chamador.rodar(ctx)
    if recusas:
        print(mensagem(recusas), file=sys.stderr)
        return 2
    if antes_da_marca:
        try:
            print(f"Gravada: {antes_da_marca(ctx)}")
        except Exception as erro:                                    # noqa: BLE001 — nada é marcado sem conferir
            print(f"Trava: não deu para conferir ({type(erro).__name__}: {erro}); nada foi marcado.", file=sys.stderr)
            return 2
    if marca:
        chamador.escrever_marca(ctx, marca, *valores(ctx))
        print(f"Passou: a marca \"{marca}\" foi escrita em {ctx.ordem.caminho}. Guarde a ordem no ramo único.")
    return 0


def main(argv: list[str] | None = None) -> int:
    """A linha de comando: o gancho (a entrada vem pela entrada padrão) e os comandos da gerente."""
    for fluxo in (sys.stdout, sys.stderr):              # o Windows escreveria no código da página; o Claude Code lê UTF-8
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8")
    if hasattr(sys.stdin, "reconfigure"):
        sys.stdin.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(prog="python -m regras_dos_agentes.trava")
    sub = p.add_subparsers(dest="qual", required=True)
    sub.add_parser("gancho", help="o que o Claude Code chama (a entrada vem pela entrada padrão)")
    a = sub.add_parser("pode", help="marca o \"pode\" do Samuel (D-nnn) na ordem")
    a.add_argument("ordem"), a.add_argument("numero")
    sub.add_parser("entregar", help="confere a entrega e escreve a marca Entregue").add_argument("ordem")
    sub.add_parser("fechar", help="fecha a ordem, se o git confirma").add_argument("ordem")
    sub.add_parser("montar", help="escreve as palavras das Decisões e a lista dos erros na ordem").add_argument("ordem")
    a = sub.add_parser("parar", help="a parada do Samuel (D-nnn, data da decisão)")
    a.add_argument("ordem"), a.add_argument("numero"), a.add_argument("data")
    args = p.parse_args(argv)
    hoje = datetime.now().strftime("%d/%m/%Y")
    if args.qual == "gancho":
        codigo, saida, erro = gancho(sys.stdin.read(), Path.cwd())
        if saida:
            print(saida)
        if erro:
            print(erro, file=sys.stderr)
        return codigo
    try:
        if args.qual == "montar":
            from .montar import montar
            Path(args.ordem).write_text(montar(args.ordem), encoding="utf-8", newline="\n")
            print(f"Montada: {args.ordem}. Confira e guarde a ordem; depois, o \"pode\" do Samuel.")
            return 0
        if args.qual == "pode":
            return comando(eg.PODE, args.ordem, "Pode", lambda c: (hoje, args.numero), numero=args.numero)
        if args.qual == "entregar":
            return comando(eg.ENTREGAR, args.ordem, "Entregue",
                           lambda c: (hoje, git.commit_completo(c.raiz, c.ordem.cabecalho().ramo)),
                           antes_da_marca=gravar_ao_redor)
        if args.qual == "fechar":
            return comando(eg.FECHAR_OU_PARAR, args.ordem, "Fechada",
                           lambda c: (hoje, git.commit_completo(c.raiz, c.ordem.cabecalho().ramo)), acao="fechar")
        return comando(eg.FECHAR_OU_PARAR, args.ordem, "Parada", lambda c: (args.data, args.numero), acao="parar",
                       numero=args.numero, data=args.data)
    except Exception as erro:                                       # noqa: BLE001
        print(f"Trava: falha inesperada ({type(erro).__name__}: {erro}); nada foi marcado.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
