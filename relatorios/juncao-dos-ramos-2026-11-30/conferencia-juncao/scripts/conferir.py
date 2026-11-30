r"""Conferencia da juncao dos ramos (passo 0, item 4) — programa proprio do conferente.

O que faz: confere, direto do git e do disco, se o ramo `juncao-2026-11-30` trouxe tudo o que foi
aprovado, igual, sem nada a mais e sem tocar no programa. Nao reusa nenhum script do inventario nem
da juncao (erro E14). Nao grava nada no repositorio: imprime o resultado (e um JSON com os detalhes
na pasta passada em --saida, fora do git ou dentro da pasta da conferencia).

Uso (da raiz da copia `juncao`):
    python relatorios/juncao-dos-ramos-2026-11-30/conferencia-juncao/scripts/conferir.py [--saida <pasta>]

So leitura do git: ls-tree, cat-file, diff, rev-parse, hash-object. Nenhum comando que muda o ramo.
A varredura de segredo esta em `varredura.py` (separada, para nunca imprimir valor).

Seguro mudar: as mensagens. Arriscado: as pontas fixas (PONTAS) e a leitura da tabela 1 do
inventario (`ler_tabela1`), que e a lista aprovada.
"""
import collections
import json
import os
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]
PASTA = "relatorios/juncao-dos-ramos-2026-11-30"
PONTAS = {
    "fase-1": "0c2ad7098d1de2f510f65fcc7024eba828e2417f",
    "triagem-regras-2026-11-27": "3fbea37c60cf0107be7b5bf803cad245fc890af4",
    "partida": "5cebbf3974b919a1bdce4d1f23f699fb4ccbb69f",
}
BASE = "66a91d4495cc47c4274cdd284ed2069640249ebc"  # ponto comum fase-1 x obra
BASE_TRIAGEM = "336d2a37bf953c9137571810cefcd3b9a7bb534e"
PLANO_DISCO = Path(r"D:\programas\EditorImpressao-arquivos\plano-24-09-2026")
DESTINO_PLANO = "historico/plano-24-09-2026/"
PROGRAMA = ("core/", "ui/", "tests/", "regras_dos_agentes/", "ganchos/")
JUNTAR = ["CLAUDE.md", "docs/plano/PLANO-DEFINITIVO.md", "memoria/itens/2.1.md"]
MARCA = "(trazido do fase-1 em 30/11)"


def git(*args, entrada=None):
    r = subprocess.run(["git", "-C", str(RAIZ), *args], input=entrada, capture_output=True)
    if r.returncode != 0:
        raise SystemExit(f"git {' '.join(args)} falhou: {r.stderr.decode('utf-8', 'replace')}")
    return r.stdout


def arvore(commit):
    """caminho -> blob, de todo o commit (lista com NUL, nomes com acento intactos)."""
    saida = git("ls-tree", "-r", "-z", "--full-tree", commit)
    mapa = {}
    for item in saida.split(b"\0"):
        if not item:
            continue
        meta, caminho = item.split(b"\t", 1)
        _modo, tipo, blob = meta.split(b" ")
        if tipo == b"blob":
            mapa[caminho.decode("utf-8")] = blob.decode()
    return mapa


def diff_nomes(a, b, *filtro):
    saida = git("diff", "--name-status", "-z", "--no-renames", a, b, "--", *filtro)
    partes = [p.decode("utf-8") for p in saida.split(b"\0") if p]
    return list(zip(partes[0::2], partes[1::2]))  # (status, caminho)


def blob_texto(commit, caminho):
    return git("show", f"{commit}:{caminho}").decode("utf-8")


def linhas(texto):
    """Linhas separadas so por \n (e \r\n), sem cortar nos caracteres de controle."""
    return texto.replace("\r\n", "\n").split("\n")


def ler_tabela1():
    """Le a tabela 1 do inventario aprovado (no commit de partida, nao na copia de trabalho)."""
    texto = blob_texto(PONTAS["partida"], f"{PASTA}/inventario.md")
    dentro = False
    linhas = []
    for ln in texto.splitlines():
        if ln.startswith("## Tabela 1"):
            dentro = True
            continue
        if dentro and ln.startswith("## "):
            break
        if dentro and ln.startswith("| `"):
            m = re.match(r"^\| `(.+?)` \| (\S+) \| (.+?) \| (.+?) \| (.*) \|$", ln)
            if not m:
                raise SystemExit(f"linha da tabela 1 nao lida: {ln[:120]}")
            linhas.append({"caminho": m.group(1), "fase1": m.group(2), "obra": m.group(3),
                           "classe": m.group(4).strip(), "nota": m.group(5)})
    return linhas


def main():
    saida_dir = None
    if "--saida" in sys.argv:
        saida_dir = Path(sys.argv[sys.argv.index("--saida") + 1])
    R = collections.OrderedDict()

    # ---------- 1. pontas ----------
    reais = {n: git("rev-parse", n).decode().strip() for n in ("fase-1", "triagem-regras-2026-11-27")}
    head = git("rev-parse", "HEAD").decode().strip()
    ramo = git("rev-parse", "--abbrev-ref", "HEAD").decode().strip()
    # a propria pasta desta conferencia fica de fora (e o unico lugar onde o conferente grava)
    sujo = git("status", "--porcelain", "-z", "--", ".",
               f":(exclude){PASTA}/conferencia-juncao").decode("utf-8")
    R["pontas"] = {
        "fase-1": reais["fase-1"], "fase-1 bate": reais["fase-1"] == PONTAS["fase-1"],
        "triagem": reais["triagem-regras-2026-11-27"],
        "triagem bate": reais["triagem-regras-2026-11-27"] == PONTAS["triagem-regras-2026-11-27"],
        "partida e ancestral de HEAD": subprocess.run(
            ["git", "-C", str(RAIZ), "merge-base", "--is-ancestor", PONTAS["partida"], "HEAD"]).returncode == 0,
        "HEAD": head, "ramo": ramo, "copia limpa": sujo == "",
        "ponto comum fase-1 x partida": git("merge-base", PONTAS["fase-1"], PONTAS["partida"]).decode().strip(),
    }

    T_head = arvore("HEAD")
    T_part = arvore(PONTAS["partida"])
    T_f1 = arvore(PONTAS["fase-1"])
    T_base = arvore(BASE)
    T_tri = arvore(PONTAS["triagem-regras-2026-11-27"])
    T_obra = arvore("obra-2026-10-26")

    # ---------- 2. (a) Livro ----------
    livro = blob_texto("HEAD", "docs/plano/DECISOES.md")
    nums = collections.Counter()
    resumo = collections.Counter()  # linhas "| D-nnn |" das tabelas de resumo (sem data na 2a coluna)
    sem_palavras = []
    sem_aspas = []
    tipo_sem_aspas = collections.Counter()
    for ln in linhas(livro):
        m = re.match(r"^\|\s*D-(\d{3,4})\s*\|", ln)
        if not m:
            continue
        n = int(m.group(1))
        cols = [c.strip() for c in ln.split("|")]
        # linha de decisao: cols[1]=numero cols[2]=data cols[3]=palavras do Samuel
        if not re.search(r"\d{1,2}/\d{2}/20\d\d", cols[2]):  # aceita "17-23/09/2026"
            resumo[n] += 1
            continue
        nums[n] += 1
        if len(cols) < 5 or not cols[3]:
            sem_palavras.append(n)
        elif not re.search(r"[\"“”«»]", cols[3]):
            sem_aspas.append(n)
            t = ("escolha da gerente" if "escolha da gerente" in cols[3] else
                 "paráfrase da fonte" if "paráfrase" in cols[3] else "outro")
            tipo_sem_aspas[t] += 1
    maior = max(nums)
    buracos = [n for n in range(1, maior + 1) if nums[n] == 0]
    repetidos = {n: c for n, c in nums.items() if c > 1}
    # outras mencoes de D-nnn no inicio de linha que nao sao linha de decisao (para explicar a contagem)
    linhas_tabela_d = sum(1 for ln in linhas(livro) if re.match(r"^\|\s*D-\d", ln))
    R["livro"] = {
        "linhas de decisao": sum(nums.values()), "numeros distintos": len(nums),
        "primeira": min(nums), "ultima": maior, "buracos": buracos, "repetidos": repetidos,
        "linhas que comecam com '| D-'": linhas_tabela_d,
        "linhas '| D-nnn |' de tabelas de resumo (sem data; nao contam)": sum(resumo.values()),
        "numeros nas tabelas de resumo que nao tem linha de decisao": sorted(set(resumo) - set(nums)),
        "sem a coluna das palavras": sem_palavras,
        "coluna das palavras sem aspas": len(sem_aspas),
        "coluna das palavras sem aspas, por tipo": dict(tipo_sem_aspas),
        "coluna das palavras sem aspas (lista)": sem_aspas,
        "buracos: commits (todos os ramos) que puseram ou tiraram uma linha com esses numeros": (
            git("log", "--all", "--format=%h", "-E", "-G",
                r"^\| D-(" + "|".join(f"{n:03d}" for n in buracos) + r") \|",
                "--", "docs/plano/DECISOES.md").decode().split() if buracos else []),
        "soma HEAD": T_head["docs/plano/DECISOES.md"],
        "soma partida (obra)": T_part["docs/plano/DECISOES.md"],
        "soma obra-2026-10-26 hoje": T_obra["docs/plano/DECISOES.md"],
        "soma fase-1": T_f1["docs/plano/DECISOES.md"],
        "igual a obra": T_head["docs/plano/DECISOES.md"] == T_part["docs/plano/DECISOES.md"]
                        == T_obra["docs/plano/DECISOES.md"],
    }

    # ---------- 3. (b) cada arquivo no destino ----------
    tab = ler_tabela1()
    classes = collections.Counter(l["classe"] for l in tab)
    diff_f1 = diff_nomes(BASE, PONTAS["fase-1"])
    nomes_f1 = {c for _s, c in diff_f1}
    nomes_tab = [l["caminho"] for l in tab]
    trazer = [l["caminho"] for l in tab if l["classe"] == "trazer igual"]
    nao_trazer = [l["caminho"] for l in tab if l["classe"] == "não trazer"]
    juntar_tab = [l["caminho"] for l in tab if l["classe"] == "juntar à mão"]
    duvida = [l["caminho"] for l in tab if l["classe"].startswith("dúvida")]
    b = {
        "tabela 1: linhas": len(tab), "classes": dict(classes),
        "tabela 1 repetidos": len(nomes_tab) - len(set(nomes_tab)),
        "diff git base..fase-1": len(nomes_f1),
        "diff git sem linha na tabela": sorted(nomes_f1 - set(nomes_tab)),
        "tabela sem estar no diff": sorted(set(nomes_tab) - nomes_f1),
        "status no diff do fase-1": dict(collections.Counter(s for s, _ in diff_f1)),
        "juntar a mao na tabela": juntar_tab, "duvida na tabela": duvida,
    }
    falta, difere, apagado_no_f1 = [], [], []
    por_cima = []  # trazidos que ja existiam na obra
    obra_mexeu = []
    for c in trazer:
        if c not in T_f1:
            apagado_no_f1.append(c)
            if c in T_head:
                difere.append(c)
            continue
        if c not in T_head:
            falta.append(c)
        elif T_head[c] != T_f1[c]:
            difere.append(c)
        if c in T_part:
            por_cima.append(c)
            if T_part[c] != T_base.get(c):
                obra_mexeu.append(c)
    b["trazer igual: conferidos"] = len(trazer)
    b["trazer igual: faltando"] = falta
    b["trazer igual: soma diferente"] = difere
    b["trazer igual: apagados no fase-1"] = apagado_no_f1
    b["trazer igual: ja existiam na obra (por cima)"] = len(por_cima)
    b["...desses, a obra tinha mudado desde o ponto comum (perderia)"] = obra_mexeu

    # 47 scripts de documentos: .py do diff do fase-1 fora do programa e fora da raiz
    scripts = sorted(c for c in nomes_f1 if c.endswith(".py") and "/" in c and not c.startswith(PROGRAMA))
    raiz_py = sorted(c for c in nomes_f1 if c.endswith(".py") and "/" not in c)
    b["scripts de documentos (por programa)"] = len(scripts)
    b["scripts: soma igual ao fase-1 no HEAD"] = sum(1 for c in scripts if T_head.get(c) == T_f1.get(c))
    b["scripts: diferentes ou faltando"] = [c for c in scripts if T_head.get(c) != T_f1.get(c)]
    b["scripts: todos dentro dos 'trazer igual'"] = all(c in set(trazer) for c in scripts)
    b[".py da raiz no diff do fase-1"] = raiz_py

    # triagem
    diff_tri = diff_nomes(BASE_TRIAGEM, PONTAS["triagem-regras-2026-11-27"])
    tri = [c for _s, c in diff_tri]
    b["triagem: arquivos no diff 336d2a37..3fbea37c"] = len(tri)
    b["triagem: fora da pasta da triagem"] = [c for c in tri if not c.startswith("relatorios/triagem-das-regras-2026-11-27/")]
    b["triagem: faltando ou soma diferente no HEAD"] = [c for c in tri if T_head.get(c) != T_tri.get(c)]

    # nao trazer (8): os que existem na obra devem continuar com a soma da obra (nao foram mexidos)
    nt = {}
    for c in nao_trazer:
        nt[c] = {
            "no HEAD": c in T_head, "na partida": c in T_part,
            "HEAD == partida": T_head.get(c) == T_part.get(c),
            "fase-1 == partida": T_f1.get(c) == T_part.get(c),
        }
        if c not in T_part:
            blob = T_f1[c]
            nt[c]["soma do fase-1 achada em algum caminho do HEAD"] = sorted(p for p, bl in T_head.items() if bl == blob)
    b["nao trazer"] = nt
    b["relatorios/disco-c/ no HEAD"] = sorted(p for p in T_head if p.startswith("relatorios/disco-c/"))

    # rodar_suite_por_arquivo.py: ausente da raiz e de ferramentas/, procurado tambem pela soma
    rs = "rodar_suite_por_arquivo.py"
    blobs_rs = {T_f1[rs]}
    try:
        blobs_rs.add(arvore("ffdaf9da")["ferramentas/rodar_suite_por_arquivo.py"])
    except Exception:
        pass
    b["rodar_suite: na raiz do HEAD"] = rs in T_head
    b["rodar_suite: arquivos em ferramentas/ no HEAD"] = sorted(p for p in T_head if p.startswith("ferramentas/"))
    b["rodar_suite: qualquer caminho com esse nome"] = sorted(p for p in T_head if p.endswith(rs))
    b["rodar_suite: caminhos com a soma (original ou movido)"] = sorted(p for p, bl in T_head.items() if bl in blobs_rs)

    # copia do plano: disco x HEAD
    disco = []
    for d, subdirs, arqs in os.walk(PLANO_DISCO):
        for a in arqs:
            disco.append(Path(d, a))
    juncoes = [d for d, subdirs, arqs in os.walk(PLANO_DISCO) for s in subdirs
               if os.path.islink(os.path.join(d, s)) or (os.path.isdir(os.path.join(d, s)) and
                                                         os.stat(os.path.join(d, s), follow_symlinks=False).st_file_attributes & 0x400)]
    no_head = {p[len(DESTINO_PLANO):]: bl for p, bl in T_head.items() if p.startswith(DESTINO_PLANO)}
    rel_disco = {}
    for f in disco:
        rel = f.relative_to(PLANO_DISCO).as_posix()
        caminho_repo = DESTINO_PLANO + rel
        soma = git("hash-object", f"--path={caminho_repo}", str(f)).decode().strip()
        rel_disco[rel] = soma
    b["plano: no disco"] = len(rel_disco)
    b["plano: no HEAD"] = len(no_head)
    b["plano: faltando no HEAD"] = sorted(set(rel_disco) - set(no_head))
    b["plano: a mais no HEAD"] = sorted(set(no_head) - set(rel_disco))
    b["plano: soma diferente"] = sorted(r for r in rel_disco if r in no_head and rel_disco[r] != no_head[r])
    b["plano: juncoes/atalhos de pasta na origem"] = juncoes
    ext = collections.Counter(Path(r).suffix.lower() for r in rel_disco)
    b["plano: por extensao"] = dict(ext.most_common())
    R["b"] = b

    # ---------- 4. os 3 juntados a mao ----------
    J = {}
    for c in JUNTAR:
        # so "\n" separa linha: splitlines() cortaria nos caracteres de controle (\f, \v) que ha no plano
        vb = linhas(blob_texto(BASE, c)) if c in T_base else []
        vf = linhas(blob_texto(PONTAS["fase-1"], c))
        vo = linhas(blob_texto(PONTAS["partida"], c))
        vr = linhas(blob_texto("HEAD", c))
        Cb, Cf, Co, Cr = map(collections.Counter, (vb, vf, vo, vr))
        info = {"linhas base": len(vb), "linhas fase-1": len(vf), "linhas obra": len(vo), "linhas resultado": len(vr)}
        for nome, C, outro in (("fase-1", Cf, Co), ("obra", Co, Cf)):
            faltam = C - Cr
            explicadas, sem_explicacao = [], []
            for ln, k in faltam.items():
                # o outro lado apagou essa linha desde o ponto comum?
                if Cb[ln] > outro[ln]:
                    explicadas.append((ln[:100], k))
                else:
                    sem_explicacao.append((ln[:100], k))
            info[f"linhas do {nome} que faltam no resultado"] = sum(faltam.values())
            info[f"  ... apagadas pelo outro lado (listadas)"
                 if nome == "fase-1" else "  ... (obra) apagadas pelo outro lado"] = explicadas
            info[f"  ... SEM explicacao ({nome})"] = sem_explicacao
        # a obra inteira, na ordem, dentro do resultado (subsequencia)?
        it = iter(vr)
        info["obra e subsequencia do resultado (nada da obra saiu, ordem mantida)"] = all(ln in it for ln in vo)
        it = iter(vr)
        info["fase-1 e subsequencia do resultado"] = all(ln in it for ln in vf)
        info["linhas do resultado que nao estao em nenhum lado"] = [l[:100] for l in (Cr - (Cf | Co)).elements()]
        info["repetidas no resultado alem do maximo dos dois lados"] = [
            (l[:80], Cr[l], max(Cf[l], Co[l])) for l in Cr if Cr[l] > max(Cf[l], Co[l]) and l.strip()]
        info["marca '(trazido do fase-1 em 30/11)'"] = sum(l.count(MARCA) for l in vr)
        J[c] = info
    R["juntados"] = J

    # ---------- 5. (c) nenhum arquivo do programa mudou ----------
    dif = diff_nomes(PONTAS["partida"], "HEAD")
    nomes = [c for _s, c in dif]
    prog = diff_nomes(PONTAS["partida"], "HEAD", *[p.rstrip("/") for p in PROGRAMA])
    raiz_py_dif = [c for c in nomes if "/" not in c and c.endswith(".py")]
    aprovados = set(trazer) | set(JUNTAR) | set(tri) | {DESTINO_PLANO + r for r in rel_disco}
    pasta_juncao = f"{PASTA}/"
    fora = [c for c in nomes if c not in aprovados and not c.startswith(pasta_juncao)]
    na_pasta = sorted(c for c in nomes if c.startswith(pasta_juncao))
    R["c"] = {
        "arquivos no diff partida..HEAD": len(nomes),
        "status": dict(collections.Counter(s for s, _ in dif)),
        "apagados": [c for s, c in dif if s == "D"],
        "programa no diff (core ui tests regras_dos_agentes ganchos)": [c for _s, c in prog],
        ".py da raiz no diff": raiz_py_dif,
        "fora das listas aprovadas e fora da pasta da juncao": fora,
        "na pasta da juncao (relatorio do agente e anotacoes da gerente)": na_pasta,
        "aprovados que entraram no diff": len([c for c in nomes if c in aprovados]),
        "por pasta de cima": dict(collections.Counter(c.split("/")[0] for c in nomes)),
        "stat fora de docs (git diff --stat, so programa)": git(
            "diff", "--stat", PONTAS["partida"], "HEAD", "--", *[p.rstrip("/") for p in PROGRAMA]).decode().strip(),
    }
    # aprovados que NAO entraram no diff (deviam ter entrado, salvo os que ja eram iguais na obra)
    nao_entraram = sorted(c for c in aprovados if c not in set(nomes) and T_head.get(c) != T_part.get(c))
    R["c"]["aprovados com conteudo novo que nao aparecem no diff"] = nao_entraram
    R["c"]["aprovados que nao aparecem no diff por ja serem iguais na partida"] = sorted(
        c for c in aprovados if c not in set(nomes))

    # ---------- 6. (d) abrem ----------
    d = {}
    hist = "historico/Editor de Impressao - resumo para o Claude.md"
    try:
        th = blob_texto("HEAD", hist)
        d["historico: lido (utf-8 estrito)"] = True
        d["historico: linhas"] = len(th.splitlines())
        d["historico: 'PARTE -47' aparece"] = [i + 1 for i, l in enumerate(th.splitlines()) if "PARTE -47" in l][:5]
        d["historico: soma HEAD == fase-1"] = T_head[hist] == T_f1[hist]
        d["historico: disco == HEAD"] = git("hash-object", f"--path={hist}", str(RAIZ / hist)).decode().strip() == T_head[hist]
    except Exception as e:  # noqa: BLE001
        d["historico: erro"] = str(e)
    for rotulo, pasta in (("vistoria", "relatorios/vistoria-gambiarras-2026-11-26/"),
                          ("triagem", "relatorios/triagem-das-regras-2026-11-27/")):
        arqs = sorted(p for p in T_head if p.startswith(pasta) and p.endswith((".md", ".html")))
        erros = []
        for p in arqs:
            try:
                git("show", f"HEAD:{p}").decode("utf-8")
                if not (RAIZ / p).is_file():
                    erros.append((p, "nao esta no disco"))
                else:
                    (RAIZ / p).read_text(encoding="utf-8")
            except Exception as e:  # noqa: BLE001
                erros.append((p, str(e)[:80]))
        d[f"{rotulo}: .md e .html"] = len(arqs)
        d[f"{rotulo}: com .md"] = sum(p.endswith(".md") for p in arqs)
        d[f"{rotulo}: com .html"] = sum(p.endswith(".html") for p in arqs)
        d[f"{rotulo}: erros ao ler"] = erros
        d[f"{rotulo}: lista"] = arqs
    R["d"] = d

    # ---------- 8. os 16 pares ----------
    lista = blob_texto("HEAD", f"{PASTA}/juncao/copias-repetidas.md")
    pares = re.findall(r"^\| (\d+) \| `(.+?)` \| `(.+?)` \| `([0-9a-f]+)` \|$", lista, re.M)
    conf = []
    for n, a, bb, soma in pares:
        conf.append({"n": int(n), "trazido == outro (HEAD)": T_head.get(a) == T_head.get(bb) and a in T_head,
                     "outro existia na partida": bb in T_part and T_part[bb] == T_head.get(a),
                     "soma comeca igual": T_head.get(a, "").startswith(soma)})
    # independente: para cada trazido (1200 + 10), outro caminho da partida com a mesma soma
    trazidos = set(trazer) | set(tri)
    por_blob = collections.defaultdict(list)
    for p, bl in T_part.items():
        por_blob[bl].append(p)
    meus = sorted((a, o) for a in trazidos if a in T_head for o in por_blob.get(T_head[a], []) if o != a)
    lista_deles = sorted((a, bb) for _n, a, bb, _s in pares)
    R["pares"] = {
        "pares na lista": len(pares), "arquivos distintos na lista": len({a for _n, a, _b, _s in pares}),
        "todos batem pela soma": all(x["trazido == outro (HEAD)"] and x["outro existia na partida"] and x["soma comeca igual"] for x in conf),
        "detalhe": conf,
        "pares achados pelo meu programa": len(meus),
        "arquivos distintos (meu)": len({a for a, _ in meus}),
        "lista deles == a minha": meus == lista_deles,
        "so na minha": sorted(set(meus) - set(lista_deles)), "so na deles": sorted(set(lista_deles) - set(meus)),
    }

    texto = json.dumps(R, ensure_ascii=False, indent=1)
    if saida_dir:
        saida_dir.mkdir(parents=True, exist_ok=True)
        (saida_dir / "resultado.json").write_text(texto, encoding="utf-8")
    print(texto)


if __name__ == "__main__":
    main()
