"""A lista da terceira rodada (item 1 da ordem): os livros dos tipos A (fundo separado) e D (duas páginas por folha)
que se editam agora, com o arquivo escolhido, o grupo e as cópias de origem.

Uso (da pasta da cópia de trabalho):
    python relatorios/edicao-livros-2026-12-23/programas/lista3.py

De onde vem cada dado (nada inventado aqui):
  - os grupos de arquivos iguais (o mesmo arquivo em várias linhas da planilha) e o tipo de cada livro: a tabela dos
    142 livros da segunda rodada (`relatorios/edicao-livros-2026-12-22/ONDE-PAREI.md`, ramo `edicao-livros-2026-12-22`),
    conferida ali pela impressão digital (SHA-1) do arquivo inteiro. Ao copiar cada livro, eu confiro de novo a
    impressão digital de cada cópia de origem (`copiar_livro.py`).
  - o arquivo escolhido nos livros que estão em mais de um arquivo: D-1129 a D-1132 (escolhas do Samuel, 23/12);
  - o que fica de fora desta rodada: o "Não pode mexer" 7 da ordem;
  - o caminho de entrada, o título e as páginas: a planilha do Samuel (só lida).
Grava `saida_edicao3b/lista3.json` e escreve a tabela em Markdown (para o ONDE-PAREI).

Seguro mudar: os textos. Arriscado: tirar um livro de FORA sem a ordem mandar.
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
PLANILHA = Path(r"D:\programas\Biblioteca Digital\Listas para impressao\Entrada do Editor - Lulio e Mario Ferreira.csv")
SAIDA = RAIZ / "saida_edicao3b" / "lista3.json"

# Cada livro desta rodada: (cópias de origem, a primeira é a que se edita; tipo; grupo; autor; obra (pasta); volume;
# tomo; o que fica de fora e por quê; observação). Grupos: "A comum" (volumes das Obres, letra moderna), "A latim
# LuraDocument" (impresso antigo em latim, grupo novo), "D comum", "D 150 pontos" (grupo novo); "D com figura" é decidido
# ao olhar o livro inteiro (passo a do item 3), porque a medida de figura da primeira rodada não serve livro a livro.
LUL = "Raimundo Lúlio"
MFS = "Mário Ferreira dos Santos"
OBRES = "Obres de Ramon Lull"
LIVROS = [
    # --- Tipo A, volumes das Obres de Ramon Lull (letra moderna) ---
    (["LUL-039", "LUL-060"], "A", "A comum", LUL, OBRES, "01", "-", "fora: LUL-080/081 (duas páginas do prólogo repetidas e fora de ordem; D-1129, 1)", ""),
    (["LUL-085", "LUL-086"], "A", "A comum", LUL, OBRES, "02", "Libre de Contemplació, tomo I", "fora: LUL-061/062 (menos nítido; D-1129, 2)", ""),
    (["LUL-087"], "A", "A comum", LUL, OBRES, "03", "Libre de Contemplació, tomo II", "fora: LUL-067/068 (menos nítido; D-1131, 3); refaz o de 21/12 (item 2)", "item 2"),
    (["LUL-088", "LUL-089"], "A", "A comum", LUL, OBRES, "04", "Libre de Contemplació, tomo III", "fora: LUL-069/070 (8 páginas fora de ordem; D-1129, 4)", ""),
    (["LUL-090", "LUL-091"], "A", "A comum", LUL, OBRES, "05", "Libre de Contemplació, tomo IV", "só um arquivo", ""),
    (["LUL-071", "LUL-072"], "A", "A comum", LUL, OBRES, "06", "Libre de Contemplació, tomo V", "fora: LUL-092 (8 páginas fora de ordem; D-1129, 5; D-1131, 5)", ""),
    (["LUL-093", "LUL-094"], "A", "A comum", LUL, OBRES, "07", "Libre de Contemplació, tomo VI", "fora: LUL-073/074 (D-1131, 6)", ""),
    (["LUL-096"], "A", "A comum", LUL, OBRES, "09", "-", "fora: LUL-076/077 (D-1129, 8)", "Libre de Blanquerna"),
    (["LUL-042", "LUL-082"], "A", "A comum", LUL, OBRES, "10", "-", "fora: LUL-040/041 (D-1129, 9)", ""),
    (["LUL-083", "LUL-084"], "A", "A comum", LUL, OBRES, "11", "Arbre de Sciencia, tomo I", "fora: LUL-043/044 (D-1129, 10)", ""),
    (["LUL-045", "LUL-046"], "A", "A comum", LUL, OBRES, "12", "Arbre de Sciencia, tomo II", "só um arquivo", ""),
    (["LUL-047", "LUL-048"], "A", "A comum", LUL, OBRES, "13", "Arbre de Sciencia, tomo III", "só um arquivo", ""),
    (["LUL-049", "LUL-050"], "A", "A comum", LUL, OBRES, "14", "-", "só um arquivo", ""),
    (["LUL-051", "LUL-079"], "A", "A comum", LUL, OBRES, "15", "-", "só um arquivo", ""),
    (["LUL-052", "LUL-053"], "A", "A comum", LUL, OBRES, "16", "-", "só um arquivo", ""),
    (["LUL-054", "LUL-055"], "A", "A comum", LUL, OBRES, "17", "-", "só um arquivo", ""),
    (["LUL-056", "LUL-057"], "A", "A comum", LUL, OBRES, "18", "-", "só um arquivo", ""),
    (["LUL-058", "LUL-059"], "A", "A comum", LUL, OBRES, "19", "Rims, tomo I", "só um arquivo", ""),
    (["LUL-063", "LUL-064"], "A", "A comum", LUL, OBRES, "20", "Rims, tomo II", "só um arquivo", ""),
    (["LUL-065", "LUL-066"], "A", "A comum", LUL, OBRES, "21", "-", "só um arquivo", ""),
    # --- Tipo A, impressos antigos em latim do LuraDocument (grupo novo) ---
    (["LUL-011", "LUL-012"], "A", "A latim LuraDocument", LUL, "Ars magna generalis et ultima", "-", "-", "só um arquivo", ""),
    (["LUL-018"], "A", "A latim LuraDocument", LUL, "Contemplationes, primeiro volume; Libellus Blaquerne", "1", "-", "só um arquivo", "AVISO: primeiro volume; os outros não estão na lista"),
    (["LUL-020", "LUL-021"], "A", "A latim LuraDocument", LUL, "De laudibus B. Mariae Virginis", "-", "-", "só um arquivo", "AVISO: começa no sumário, sem folha de rosto"),
    (["LUL-101", "LUL-102"], "A", "A latim LuraDocument", LUL, "Opera parva", "-", "-", "só um arquivo", ""),
    # --- Tipo D (Mário Ferreira dos Santos) ---
    (["MFS-003", "MFS-004"], "D", "D comum", MFS, "A sabedoria do ser e do nada", "I e II", "-", "só um arquivo", "os dois volumes no mesmo arquivo"),
    (["MFS-007"], "D", "D comum", MFS, "Análise de temas sociais", "II", "-", "só um arquivo", "AVISO: o volume I não está na lista"),
    (["MFS-008"], "D", "D comum", MFS, "Análise de temas sociais", "III", "-", "só um arquivo", "AVISO: o volume I não está na lista"),
    (["MFS-009"], "D", "D 150 pontos", MFS, "Aristóteles e as mutações", "-", "-", "só um arquivo", ""),
    (["MFS-012"], "D", "D 150 pontos", MFS, "Convite à filosofia e à história da filosofia", "-", "-", "fora: MFS-013 (faixas pretas; D-1130, 19); tirar as folhas repetidas depois de conferir", ""),
    (["MFS-016"], "D", "D comum", MFS, "Curso de oratória e retórica", "-", "-", "só um arquivo", ""),
    (["MFS-018"], "D", "D comum", MFS, "Dicionário de pedagogia e puericultura", "I", "-", "só um arquivo", "AVISO: só o volume I está na lista"),
    (["MFS-023", "MFS-026"], "D", "D comum", MFS, "Filosofia Concreta", "-", "tomo 1", "só um arquivo", ""),
    (["MFS-024", "MFS-027", "MFS-028"], "D", "D comum", MFS, "Filosofia Concreta", "-", "tomo 2", "só um arquivo", ""),
    (["MFS-029", "MFS-030"], "D", "D comum", MFS, "Filosofia Concreta", "-", "tomo 3", "só um arquivo", "item 2 (editado em 21/12)"),
    (["MFS-031", "MFS-032", "MFS-033"], "D", "D comum", MFS, "Filosofia da crise", "-", "-", "só um arquivo", ""),
    (["MFS-034", "MFS-036", "MFS-037"], "D", "D comum", MFS, "Filosofia e cosmovisão", "-", "-", "só um arquivo", "AVISO: a folha 1 traz o índice antes da folha de rosto"),
    (["MFS-038", "MFS-039"], "D", "D 150 pontos", MFS, "Filosofia e história da cultura", "I", "-", "só um arquivo", ""),
    (["MFS-040"], "D", "D 150 pontos", MFS, "Filosofia e história da cultura", "II", "-", "só um arquivo", ""),
    (["MFS-035", "MFS-041"], "D", "D 150 pontos", MFS, "Filosofia e história da cultura", "III", "-", "só um arquivo", ""),
    (["MFS-049"], "D", "D comum", MFS, "Métodos lógicos e dialécticos", "I", "-", "só um arquivo", ""),
    (["MFS-048", "MFS-050"], "D", "D comum", MFS, "Métodos lógicos e dialécticos", "II", "-", "só um arquivo", ""),
    (["MFS-051"], "D", "D comum", MFS, "Métodos lógicos e dialécticos", "III", "-", "só um arquivo", ""),
    (["MFS-052", "MFS-053"], "D", "D comum", MFS, "Noologia geral", "-", "-", "só um arquivo", ""),
    (["MFS-055", "MFS-060"], "D", "D comum", MFS, "O problema social", "-", "-", "só um arquivo", ""),
    (["MFS-057"], "D", "D comum", MFS, "O homem perante o infinito", "-", "-", "só um arquivo", ""),
    (["MFS-062"], "D", "D 150 pontos", MFS, "Ontologia e cosmologia", "-", "-", "só um arquivo", ""),
    (["MFS-067"], "D", "D 150 pontos", MFS, "Pitágoras e o tema do número", "-", "-", "só um arquivo", "100 pontos por polegada; capa verde em cores"),
    (["MFS-068"], "D", "D comum", MFS, "Práticas de oratória", "-", "-", "só um arquivo", ""),
    (["MFS-069", "MFS-070"], "D", "D comum", MFS, "Psicologia", "-", "-", "só um arquivo", ""),
    (["MFS-071"], "D", "D comum", MFS, "Páginas várias", "-", "-", "só um arquivo", ""),
    (["MFS-074", "MFS-075"], "D", "D comum", MFS, "Sociologia fundamental e ética fundamental", "-", "-", "só um arquivo", ""),
    (["MFS-076", "MFS-077"], "D", "D comum", MFS, "Teoria do conhecimento", "-", "-", "só um arquivo", ""),
    (["MFS-081", "MFS-084"], "D", "D comum", MFS, "Tratado de economia", "I", "-", "só um arquivo", ""),
    (["MFS-080", "MFS-082"], "D", "D comum", MFS, "Tratado de economia", "II", "-", "só um arquivo", ""),
    (["MFS-083", "MFS-088"], "D", "D comum", MFS, "Tratado de simbólica", "-", "-", "fora: MFS-087 (folhas deitadas; D-1130, 20)", ""),
]

# Os livros dos tipos A e D que NÃO entram nesta rodada, com o porquê (o "Não pode mexer" 7 da ordem e as escolhas).
FORA = [
    ("LUL-075/078, LUL-095", "Obres vol. 8: espera a escolha do arquivo (Não pode mexer 7)"),
    ("LUL-023/024", "De secretis naturae 1567: espera (Não pode mexer 7; D-1128)"),
    ("LUL-016/017", "Codicillus 1572: uma das edições do Codicillus, que esperam a escolha da edição (D-1128)"),
    ("LUL-113/114", "Testamentum 1566: uma das edições do Testamentum, que esperam a escolha da edição (D-1128)"),
    ("LUL-005/008, LUL-006/007", "Arbor scientiae em cor: o Samuel escolheu o LUL-002, que é do tipo C (D-1129, 11); e o Arbor espera a escolha da edição (D-1128)"),
    ("LUL-010", "Ars inventiva veritatis: o Samuel escolheu o LUL-009, que é do tipo C (D-1132, 17)"),
    ("LUL-107/109", "Rhetoricorum: o Samuel escolheu o LUL-108, que é do tipo C (D-1129, 14)"),
    ("LUL-040/041, 043/044, 061/062, 067/068, 069/070, 073/074, 076/077, 080/081, 092", "o outro arquivo do mesmo volume das Obres: ficou de fora pela escolha do Samuel (D-1129, D-1131)"),
    ("MFS-013", "Convite à filosofia: o Samuel escolheu o MFS-012 (D-1130, 19)"),
    ("MFS-087", "Tratado de simbólica: o Samuel escolheu o MFS-083 (D-1130, 20)"),
    ("MFS-043", "Filosofias da afirmação e da negação: espera a conferência do texto digitado (D-1133)"),
    ("MFS-064/066", "Origem dos grandes erros filosóficos: sai do texto digitado (D-1134)"),
    ("MFS-089, MFS-090", "Técnica do discurso moderno 1953 e 1960: espera a escolha da edição (D-1128)"),
]


def main() -> int:
    planilha = {l["ID"]: l for l in csv.DictReader(PLANILHA.open(encoding="utf-8-sig"))}
    saida = []
    for ids, tipo, grupo, autor, obra, vol, tomo, fora, obs in LIVROS:
        faltam = [i for i in ids if i not in planilha]
        if faltam:
            print("ID que não está na planilha:", faltam, file=sys.stderr)
            return 2
        p = planilha[ids[0]]
        saida.append({"ids": ids, "tipo": tipo, "grupo": grupo, "autor": autor, "obra": obra, "volume": vol,
                      "tomo": tomo, "fora": fora, "obs": obs, "caminho": p["Caminho de entrada"],
                      "caminhos": {i: planilha[i]["Caminho de entrada"] for i in ids},
                      "paginas": int(p["Páginas"]), "mb": float(p["Tamanho MB"]), "titulo": p["Título"]})
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")
    print("| # | Arquivo editado (cópias de origem) | Tipo | Grupo | Obra | Vol. | Tomo | Págs. | O que fica de fora | Obs. |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for n, r in enumerate(saida, 1):
        print(f"| {n} | {' = '.join(r['ids'])} | {r['tipo']} | {r['grupo']} | {r['obra']} | {r['volume']} | {r['tomo']} | "
              f"{r['paginas']} | {r['fora']} | {r['obs']} |")
    print()
    print("Fora desta rodada (tipos A e D):")
    for ids, porque in FORA:
        print(f"- {ids}: {porque}")
    from collections import Counter
    print()
    print("Por grupo:", dict(Counter(r["grupo"] for r in saida)), "total:", len(saida))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
