"""Gera o banco da Central de decisões (https://claude.ai/artifact/XNFrsdVR7q4K8cBcxNftZy).

Junta quatro fontes:
  - docs/plano/central/fonte.json  os trabalhos, os agentes e a velocidade (a gerente mantém);
  - docs/plano/PLANO-DEFINITIVO.md  as fases (texto de cada uma, para abrir na aba Etapas);
  - memoria/bugs.md                 os defeitos abertos e os consertados a conferir;
  - o git                           confere se cada trabalho "no programa" está mesmo no ramo
                                    único do programa e se os outros ainda não estão (avisa se
                                    não bater). O nome do ramo vem de regras_dos_agentes/livro.py
                                    (VERSAO_DE_TESTE), escrito lá uma vez só (CLAUDE.md §11.12);
                                    o ramo antigo foi guardado em 30/11/2026 (D-901) e não conta mais.

Grava um JSON por documento em <pasta>/<coleção>/<id>.json e, em <pasta>/lotes/, os lotes
para a ferramenta ArtifactData (ação "batch", até 50 por lote, com file_path). As coleções que
a página escreve (ordens, testes, ideias, config) não são tocadas.

Uso:
    .venv\\Scripts\\python.exe docs\\plano\\para_a_central.py <pasta de saída>

Substitui o para_a_pagina_de_andamento.py (a página de andamento virou a Central em 21/10/2026).

Seguro mexer: os textos dos avisos. Arriscado: o nome dos campos gravados (a página da Central os lê; ex.: `noFase1`,
que guarda "está no programa?" e ficou com o nome antigo porque a página lê esse nome), e escrever de novo aqui o nome
do ramo (ele mora em `regras_dos_agentes/livro.py`). Toda pergunta ao git passa pela peça única
`regras_dos_agentes/conversa_com_o_git.py`. Provas em `tests/test_para_a_central.py`.
"""
import datetime
import json
import pathlib
import re
import sys

AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(RAIZ))
from para_a_pagina_de_andamento import partes  # noqa: E402
from regras_dos_agentes import conversa_com_o_git as git  # noqa: E402
from regras_dos_agentes import livro  # noqa: E402

NO_PROGRAMA = {"programa", "sem-aprovado"}
NOMES_FASE = {
    "0": "Arrumar a casa", "1": "Separar o escrito do fundo", "2": "Ferramentas do ScanTailor",
    "3": "Seleção manual", "4": "Layout", "5": "Desempenho", "6": "O resto do resultado final",
    "7": "Treinar os OCRs",
}


def onde_esta_o_programa(raiz: pathlib.Path | str = RAIZ) -> str | None:
    """A referência do git do ramo único do programa (nome em `livro.VERSAO_DE_TESTE`, lido na hora da chamada).

    Prefere o ramo local (`refs/heads/<ramo>`: na pasta principal, a gerente junta ali antes de enviar); sem ele (um
    clone novo), a cópia do GitHub já buscada (`refs/remotes/origin/<ramo>`). Não busca nada na internet. Nenhum dos
    dois, ou o git não respondeu: `None` (quem chama diz que não deu para conferir).
    """
    ramo = livro.VERSAO_DE_TESTE
    try:
        for ref in (f"refs/heads/{ramo}", f"refs/remotes/origin/{ramo}"):
            if git.existe_commit(raiz, ref):
                return ref
    except git.GitFalhou:
        return None
    return None


def no_programa(commit: str, raiz: pathlib.Path | str = RAIZ) -> bool | None:
    """O commit já está no ramo único do programa? `True` está; `False` não está; `None` não sei.

    `None` quando o git não conhece o commit, quando o ramo não existe nesta cópia ou quando o git falha: nunca vira
    "está" (§11.12, ponto 2). Na partida (até 01/12/2026) esta conferência era feita contra o ramo guardado em 30/11, e
    todo trabalho juntado depois aparecia como "não está".
    """
    ref = onde_esta_o_programa(raiz)
    if ref is None:
        return None
    try:
        return git.e_ancestral(raiz, commit, ref)
    except git.GitFalhou:
        return None  # commit desconhecido (ou o git não respondeu)


def defeitos() -> list[dict]:
    """Lê as tabelas das seções 1 (abertos) e 2 (consertados, a conferir) do memoria/bugs.md."""
    texto = (RAIZ / "memoria" / "bugs.md").read_text(encoding="utf-8")
    saida, secao, onde = [], None, ""
    for linha in texto.splitlines():
        if linha.startswith("## "):
            secao = "aberto" if linha.startswith("## 1.") else "conferir" if linha.startswith("## 2.") else None
            continue
        if linha.startswith("### "):
            onde = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", linha[4:]).replace("`", "").strip()
            continue
        if not secao or not linha.startswith("|") or linha.startswith("|---") or linha.startswith("| Linha"):
            continue
        cel = [c.strip() for c in linha.strip("|").split("|")]
        if len(cel) < 4:
            continue
        situacao = cel[3].replace("`", "")
        grav = "aceito" if re.search(r"aceit|movido|Fase 5|por enquanto", situacao, re.I) else "aberto"
        if secao == "conferir":
            grav = "conferir"
        saida.append({
            "onde": onde, "data": cel[1], "texto": re.sub(r"`", "", cel[2]),
            "situacao": situacao, "grupo": grav, "teste": cel[4] if len(cel) > 4 else "",
        })
    for n, d in enumerate(saida):
        d["ordem"] = n
    return saida


def main() -> None:
    destino = pathlib.Path(sys.argv[1])
    fonte = json.loads((AQUI / "central" / "fonte.json").read_text(encoding="utf-8"))
    agora = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    docs: dict[tuple[str, str], dict] = {}
    avisos = []
    ramo = livro.VERSAO_DE_TESTE
    if onde_esta_o_programa() is None:
        avisos.append(f"o ramo {ramo} não foi achado neste git (nem local, nem do GitHub): não deu para conferir "
                      f"se os trabalhos estão no programa; rode na pasta principal ou busque o ramo (git fetch)")

    for n, t in enumerate(fonte["trabalhos"]):
        t = dict(t)
        t["ordem"] = n
        t["atualizado"] = agora
        if t.get("commit"):
            dentro = no_programa(t["commit"])
            t["noFase1"] = dentro  # nome antigo do campo: a página da Central lê "noFase1" (não mudar só aqui)
            esperado = t["coluna"] in NO_PROGRAMA
            if dentro is None:
                avisos.append(f"{t['id']}: commit {t['commit']} não achado no git")
            elif dentro != esperado:
                avisos.append(f"{t['id']}: coluna '{t['coluna']}' mas commit {'está' if dentro else 'não está'} "
                              f"no ramo do programa ({ramo})")
        docs[("trabalhos", t.pop("id"))] = t

    textos = {}
    for p in partes((AQUI / "PLANO-DEFINITIVO.md").read_text(encoding="utf-8")):
        m = re.match(r"FASE (\d+)", p["titulo"])
        if p["grupo"] == "fase" and m:
            textos[m.group(1)] = p["md"]
    for num, nome in NOMES_FASE.items():
        conta = {}
        for t in fonte["trabalhos"]:
            if t["fase"] == num:
                conta[t["coluna"]] = conta.get(t["coluna"], 0) + 1
        docs[("fases", f"fase-{num}")] = {
            "num": int(num), "nome": nome, "atual": num == fonte["geral"]["faseAtual"],
            "contagem": conta, "md": textos.get(num, ""), "atualizado": agora,
        }

    for n, a in enumerate(fonte["agentes"]):
        a = dict(a, ordem=n)
        docs[("agentes", a.pop("id"))] = a

    docs[("defeitos", "lista")] = {"itens": defeitos(), "atualizado": agora}

    # relatórios de conferência (gerados por central/extrair_conferencia.py), um documento por aba
    rel_do_trabalho = {}
    # O id de um relatório é o nome do arquivo (o extrator grava "<id>.json"). Conserto de 01/12/2026: quatro relatórios
    # gravados à mão não têm o campo "id", e o script parava com KeyError (prova em tests/test_para_a_central.py).
    for arq in sorted((AQUI / "central" / "conferencias").glob("*.json")):
        r = json.loads(arq.read_text(encoding="utf-8"))
        cid = arq.stem
        if r.get("id", cid) != cid:
            avisos.append(f"relatório {arq.name}: o campo id ({r['id']}) não é o nome do arquivo; vale o nome do arquivo")
        rel_do_trabalho[r["trabalho"]] = cid
        docs[("conferencias", cid)] = dict(r, id=cid, atualizado=agora)
    for (col, i), d in docs.items():
        if col == "trabalhos" and i in rel_do_trabalho:
            d["relatorio"] = rel_do_trabalho[i]

    docs[("velocidade", "dados")] = dict(fonte["velocidade"], atualizado=agora)
    docs[("geral", "resumo")] = dict(fonte["geral"], atualizado=agora, avisos=avisos)

    for (col, i), d in docs.items():
        arq = destino / col / f"{i}.json"
        arq.parent.mkdir(parents=True, exist_ok=True)
        arq.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")

    lotes = destino / "lotes"
    lotes.mkdir(parents=True, exist_ok=True)
    chaves = sorted(docs)
    for k in range(0, len(chaves), 50):
        lote = [{"op": "set", "collection": c, "doc_id": i, "file_path": str((destino / c / f"{i}.json").resolve())}
                for c, i in chaves[k:k + 50]]
        (lotes / f"lote-{k // 50 + 1}.json").write_text(json.dumps(lote, ensure_ascii=False, indent=1), encoding="utf-8")

    por_col = {}
    for c, _ in chaves:
        por_col[c] = por_col.get(c, 0) + 1
    print("documentos:", por_col)
    print("lotes:", (len(chaves) + 49) // 50)
    for a in avisos:
        print("AVISO:", a)


if __name__ == "__main__":
    main()
