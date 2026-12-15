"""Monta o relatório conferencia-parte1 (.md, .html, .pdf) com relatorio.gravar: o texto abaixo + a tabela função por
função tirada do registro das capturas (capturas.json, copiado para a pasta do relatório)."""
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent
RAIZ = PASTA.parents[2]
sys.path.insert(0, str(RAIZ))
import relatorio  # noqa: E402

REG = json.loads((PASTA / "capturas.json").read_text(encoding="utf-8"))


def img(chave, legenda):
    c = REG[chave]["comparacao"]
    return f"![{legenda}](conferencia-parte1/{c['lado_a_lado'].replace(chr(92), '/')})"


def linha(chave, funcao, resultado=None, nota=""):
    c = REG[chave]
    r = c["comparacao"]
    res = resultado or ("igual" if r["resultado"] == "igual" else "diferente")
    medida = f"{r['pct']:.3f}%"
    return (f"| {funcao} | {c['livro']}, p. {c['pagina']} | {c['opcoes']} | **{res}** | {medida} | {nota} | "
            f"`{r['lado_a_lado'].replace(chr(92), '/')}` |")


TEXTO = (PASTA / "texto.md").read_text(encoding="utf-8")
LINHAS = json.loads((PASTA / "linhas.json").read_text(encoding="utf-8"))
tabela = ["| função | livro e página | opções (o que o painel mostrava) | tela x PDF | parte que difere | o que se vê | os dois prints |",
          "|---|---|---|---|---|---|---|"]
for l in LINHAS:
    tabela.append(linha(l["chave"], l["funcao"], l.get("resultado"), l.get("nota", "")))
texto = TEXTO.replace("{{TABELA}}", "\n".join(tabela))
import re  # noqa: E402
texto = re.sub(r"\{\{IMG:([^|]+)\|([^}]+)\}\}", lambda m: img(m.group(1), m.group(2)), texto)
saida = relatorio.gravar(texto, PASTA.parent / "conferencia-parte1",
                         titulo="Conferência da primeira parte da prévia")
print(saida)
