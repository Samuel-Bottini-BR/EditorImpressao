r"""As provas 1 a 7 da ordem da junção, por programa, direto do git (nunca pela cópia de trabalho, salvo a pasta do plano
do Samuel, que é a origem da prova 2).

Uso: python conferir_juncao.py [commit] [--partida <commit>]   (de dentro da cópia juncao; commit = HEAD)
     Rodar com o commit de partida (5cebbf39) mostra as provas 1 a 4 falhando; com a ponta da junção, passando.
     As provas 5 a 7 olham o que mudou DESDE a partida: no próprio commit de partida passam sem nada para olhar. Para
     ver que elas acusam, rodar com `--partida 66a91d44 5cebbf39` (o que a obra mudou desde o ponto comum, que inclui
     programa): a 5 e a 7 têm de FALHAR.

1. Os 1200 "trazer igual" e os 10 da triagem: cada um existe no commit com a mesma soma do git que no ramo de origem.
2. A cópia do plano: cada um dos 785 arquivos do disco existe em historico/plano-24-09-2026/ com a soma que
   `git hash-object --path=<caminho no repositório> <arquivo>` dá (mesmo filtro do git: fim de linha); nem um a mais,
   nem um a menos.
3. Os 3 "juntar à mão": toda linha da versão do `fase-1` e da obra existe no resultado (contando repetições), a não ser
   as que um lado apagou desde 66a91d44 (listadas); a marca "(trazido do fase-1 em 30/11)" é ignorada na comparação.
4. ferramentas/rodar_suite_por_arquivo.py existe, a raiz não tem rodar_suite_por_arquivo.py, e a única diferença para
   o original é o ajuste do caminho (mostrada por `git diff --no-index`).
5. Nenhum arquivo do programa mudou: `git diff --name-only <partida>..<commit> -- core ui tests regras_dos_agentes
   ganchos` vazio, e nenhum .py da raiz no diff.
6. Os 8 "não trazer" não entraram (nem com outro nome).
7. Nada fora do Dentro: todo arquivo do diff <partida>..<commit> está numa das listas.

Seguro mudar: o texto das mensagens. Arriscado: afrouxar qualquer conta (a prova deixa de provar).
"""
import collections
import os
import subprocess
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
LISTAS = os.path.join(AQUI, "listas")
BASE = "66a91d4495cc47c4274cdd284ed2069640249ebc"
FASE1 = "0c2ad7098d1de2f510f65fcc7024eba828e2417f"
TRIAGEM = "3fbea37c60cf0107be7b5bf803cad245fc890af4"
PARTIDA = "5cebbf3974b919a1bdce4d1f23f699fb4ccbb69f"
PLANO_DISCO = r"D:\programas\EditorImpressao-arquivos\plano-24-09-2026"
PLANO_REPO = "historico/plano-24-09-2026/"
FERRAMENTA = "ferramentas/rodar_suite_por_arquivo.py"
PASTA_JUNCAO = "relatorios/juncao-dos-ramos-2026-11-30/juncao/"
MARCA = "(trazido do fase-1 em 30/11)"
PROGRAMA = ("core", "ui", "tests", "regras_dos_agentes", "ganchos")


def git(*args, texto=True):
    r = subprocess.run(["git", "-c", "core.quotepath=false", *args], capture_output=True, check=True)
    return r.stdout.decode("utf-8") if texto else r.stdout


def arvore(commit):
    """{caminho: soma} de todos os arquivos do commit."""
    saida = {}
    for item in git("ls-tree", "-r", "-z", commit, texto=False).split(b"\0"):
        if item:
            meta, caminho = item.split(b"\t", 1)
            saida[caminho.decode("utf-8")] = meta.split()[2].decode()
    return saida


def lista(nome):
    return [p for p in open(os.path.join(LISTAS, nome), "rb").read().decode("utf-8").split("\0") if p]


def mudados(commit):
    saida = git("diff", "--name-only", "-z", f"{PARTIDA}..{commit}", texto=False)
    return [p.decode("utf-8") for p in saida.split(b"\0") if p]


def linhas(commit, caminho):
    return git("show", f"{commit}:{caminho}").split("\n")


def prova1(t, f1, tr):
    faltam, diferentes = [], []
    for caminho in lista("trazer_igual.nul"):
        if caminho not in t:
            faltam.append(caminho)
        elif t[caminho] != f1[caminho]:
            diferentes.append(caminho)
    for caminho in lista("triagem.nul"):
        if caminho not in t:
            faltam.append(caminho)
        elif t[caminho] != tr[caminho]:
            diferentes.append(caminho)
    n = len(lista("trazer_igual.nul")) + len(lista("triagem.nul"))
    ok = not faltam and not diferentes and n == 1210
    return ok, f"{n} conferidos (1200 + 10); faltam {len(faltam)}; soma diferente {len(diferentes)} {(faltam + diferentes)[:3]}"


def prova2(t):
    disco = []
    for raiz, _p, nomes in os.walk(PLANO_DISCO):
        for n in nomes:
            disco.append(os.path.relpath(os.path.join(raiz, n), PLANO_DISCO).replace("\\", "/"))
    no_repo = {p[len(PLANO_REPO):] for p in t if p.startswith(PLANO_REPO)}
    faltam = sorted(set(disco) - no_repo)
    a_mais = sorted(no_repo - set(disco))
    diferentes = []
    for rel in disco:
        if rel in no_repo:
            soma = git("hash-object", f"--path={PLANO_REPO}{rel}", os.path.join(PLANO_DISCO, rel)).strip()
            if soma != t[PLANO_REPO + rel]:
                diferentes.append(rel)
    ok = len(disco) == 785 and not faltam and not a_mais and not diferentes
    return ok, (f"{len(disco)} no disco, {len(no_repo)} no repositório; faltam {len(faltam)}, a mais {len(a_mais)}, "
                f"soma diferente {len(diferentes)} {(faltam + a_mais + diferentes)[:3]}")


def prova3(commit):
    textos = []
    ok_geral = True
    for caminho in ("CLAUDE.md", "docs/plano/PLANO-DEFINITIVO.md", "memoria/itens/2.1.md"):
        b = collections.Counter(linhas(BASE, caminho))
        f = collections.Counter(linhas(FASE1, caminho))
        o = collections.Counter(linhas(OBRA_DE_COMPARACAO, caminho))
        r = collections.Counter(l.replace(" " + MARCA, "").replace(MARCA + " ", "") for l in linhas(commit, caminho))
        apagadas = (b - f) + (b - o)          # linhas que um lado apagou desde o ponto comum
        exigidas = (f | o) - apagadas
        faltam = exigidas - r
        ok = not faltam
        ok_geral &= ok
        lista_apagadas = [f"{v}x '{k[:70]}'" for k, v in apagadas.items()]
        textos.append(f"{caminho}: exigidas {sum(exigidas.values())}, faltam {sum(faltam.values())} "
                      f"{[k[:60] for k in faltam][:3]}; apagadas por um lado (não exigidas): {lista_apagadas or 'nenhuma'}")
    return ok_geral, "\n     ".join(textos)


def prova4(commit, t):
    if FERRAMENTA not in t:
        return False, "ferramentas/rodar_suite_por_arquivo.py não existe", ""
    if "rodar_suite_por_arquivo.py" in t:
        return False, "a raiz tem rodar_suite_por_arquivo.py", ""
    original = git("show", f"{FASE1}:rodar_suite_por_arquivo.py", texto=False)
    novo = git("show", f"{commit}:{FERRAMENTA}", texto=False)
    with tempfile.TemporaryDirectory() as pasta:
        a, b = os.path.join(pasta, "original.py"), os.path.join(pasta, "ferramentas.py")
        open(a, "wb").write(original)
        open(b, "wb").write(novo)
        r = subprocess.run(["git", "diff", "--no-index", "--no-color", "-U0", a, b], capture_output=True)
        dif = r.stdout.decode("utf-8")
    mudancas = [l for l in dif.splitlines() if l[:1] in "+-" and not l.startswith(("+++", "---"))]
    esperado = [
        "-Uso: .venv\\Scripts\\python.exe rodar_suite_por_arquivo.py <raiz da cópia> <pasta de saída>",
        "+Movido da raiz para ferramentas/ em 30/11/2026 (resposta do Samuel).",
        "+",
        "+Uso: .venv\\Scripts\\python.exe ferramentas\\rodar_suite_por_arquivo.py <raiz da cópia> <pasta de saída>",
        '-PY = str(Path(__file__).resolve().parent / ".venv" / "Scripts" / "python.exe")',
        '+PY = str(Path(__file__).resolve().parent.parent / ".venv" / "Scripts" / "python.exe")',
    ]
    ok = [m.rstrip("\r") for m in mudancas] == esperado
    return ok, f"diferença = só as {len(esperado)} linhas esperadas" if ok else f"diferença inesperada: {mudancas}", dif


def prova5(commit):
    prog = git("diff", "--name-only", f"{PARTIDA}..{commit}", "--", *PROGRAMA).split()
    raiz = [p for p in mudados(commit) if "/" not in p and p.endswith((".py", ".pyw"))]
    return not prog and not raiz, f"programa no diff: {len(prog)} {prog[:3]}; .py da raiz no diff: {raiz}"


def prova6(commit, t, f1):
    nao = lista("nao_trazer.nul")
    diff = set(mudados(commit))
    tocados = [p for p in nao if p in diff]
    somas_m = {f1[".claude/m.txt"]}
    m_txt = [p for p, s in t.items() if s in somas_m]
    disco_c = [p for p in t if p.startswith("relatorios/disco-c/")]
    # os 7 iguais: com outro nome? (mesma soma num caminho novo do diff)
    somas7 = {f1[p] for p in nao if p != ".claude/m.txt"}
    outro_nome = [p for p in diff if t.get(p) in somas7 and p not in nao]
    ok = len(nao) == 8 and not tocados and not m_txt and not disco_c and not outro_nome
    return ok, (f"{len(nao)} da lista; mexidos no diff: {tocados}; m.txt (pela soma) em: {m_txt}; disco-c: {disco_c}; "
                f"com outro nome: {outro_nome}")


def prova7(commit):
    dentro = set(lista("trazer_igual.nul")) | set(lista("juntar_a_mao.nul")) | set(lista("triagem.nul")) | {FERRAMENTA}
    fora = [p for p in mudados(commit)
            if p not in dentro and not p.startswith(PLANO_REPO) and not p.startswith(PASTA_JUNCAO)]
    return not fora, f"{len(mudados(commit))} arquivos no diff; fora do Dentro: {len(fora)} {fora[:5]}"


OBRA_DE_COMPARACAO = PARTIDA   # a versão da obra dos 3 juntados = a do commit de partida (a obra não os mudou depois)


def main():
    global PARTIDA
    sys.stdout.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    if "--partida" in args:
        i = args.index("--partida")
        PARTIDA = git("rev-parse", args[i + 1]).strip()
        del args[i:i + 2]
    commit = args[0] if args else "HEAD"
    commit = git("rev-parse", commit).strip()
    t, f1, tr = arvore(commit), arvore(FASE1), arvore(TRIAGEM)
    resultados = [
        ("1", *prova1(t, f1, tr)),
        ("2", *prova2(t)),
        ("3", *prova3(commit)),
    ]
    ok4, txt4, dif4 = prova4(commit, t)
    resultados += [("4", ok4, txt4), ("5", *prova5(commit)), ("6", *prova6(commit, t, f1)), ("7", *prova7(commit))]
    print(f"Provas da junção no commit {commit[:8]} (partida {PARTIDA[:8]}):")
    for n, ok, txt in resultados:
        print(f"- Prova {n}: {'PASSA' if ok else 'FALHA'} — {txt}")
    if dif4:
        print("\n`git diff --no-index` do rodar_suite_por_arquivo.py (original do fase-1 → ferramentas/):\n")
        print("\n".join(l for l in dif4.splitlines() if not l.startswith(("diff --git", "index "))))
    return 0 if all(ok for _, ok, _ in resultados) else 1


if __name__ == "__main__":
    sys.exit(main())
