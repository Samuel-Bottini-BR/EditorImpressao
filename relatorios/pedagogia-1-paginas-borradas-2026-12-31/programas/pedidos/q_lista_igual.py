# Na janela "Antes de processar" (aberta pelo p29): lê a lista inteira (página e motivos), grava em conf/lista-<variante>.json e clica
# "ver" (volta sem processar). Põe em GUARDA["lista_avisos"] as páginas desta lista, para o q_continuar seguir.
# Pedagogia I, 31/12: o livro é o mesmo já conferido por quem editou; aqui só interessa se a lista MUDOU. Com GUARDA["lista_de_antes"]
# (o nome de outra variante), diz o que entrou e saiu, e as páginas novas NÃO vão para a lista das vistas: abrir antes de continuar.
import json
from core import avisos as AV
esperar(5, lambda: modal() is not None)
m = modal()
escreva("caixa:", type(m).__name__ if m else None)
if type(m).__name__ == "JanelaDosAvisos":
    p, linhas = J.projeto, {}
    for a in m.avisos:
        nums = [pg.indice + 1 for pg in p.paginas if pg.folha == a.indice and not pg.apagada] if a.alvo == AV.FOLHA else [a.indice + 1]
        for n in nums:
            linhas.setdefault(n, []).append(a.titulo)
    (CONF / f"lista-{GUARDA['variante']}.json").write_text(json.dumps(linhas, ensure_ascii=False), encoding="utf-8")
    escreva("frase:", m.rotulo.text(), "| linhas:", len(m.avisos), "páginas:", len(linhas))
    from collections import Counter
    escreva(Counter(t for v in linhas.values() for t in v))
    novas = []
    if GUARDA.get("lista_de_antes"):
        antes = {int(k): v for k, v in json.loads((CONF / f"lista-{GUARDA['lista_de_antes']}.json").read_text(encoding="utf-8")).items()}
        novas = sorted(n for n in linhas if set(linhas[n]) - set(antes.get(n, [])))
        escreva("entraram:", {n: linhas[n] for n in novas})
        escreva("saíram:", sorted(set(antes) - set(linhas)))
    GUARDA["lista_avisos"] = {n: v for n, v in linhas.items() if n not in novas}
    m.botao_ver.click(); esperar(5, lambda: modal() is None)
