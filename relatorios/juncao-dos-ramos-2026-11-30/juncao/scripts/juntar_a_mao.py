r"""Junta à mão os 3 arquivos que mudaram nos dois ramos (passo 8 da ordem da junção), sem tirar linha de nenhum lado.

Lê as três versões direto do git (ponto comum 66a91d44, `fase-1` 0c2ad709, obra = ponta do `obra-2026-10-26`
5cebbf39) e grava o resultado na cópia juncao. Antes de gravar, mede o que cada lado fez desde o ponto comum
(acrescentou, mudou ou apagou, por linha) e PARA se aparecer um caso que não foi visto e decidido aqui (as contas
abaixo estão escritas no código de propósito: se o git mostrar outra coisa, nada é gravado).

O que se viu e o que se faz em cada arquivo (anotado também no ONDE-PAREI):

1. `CLAUDE.md` — regra do plano: a versão da obra é a base; cada pedaço que só existe no `fase-1` entra no lugar dele,
   com a marca "(trazido do fase-1 em 30/11)" na primeira linha; nada da obra sai; nada é reescrito.
   - Os três acréscimos do `fase-1` (5, 5 e 166 linhas) são idênticos aos da obra: já estão na base.
   - O único pedaço só do `fase-1`: ele trocou 2 linhas da Central (§10, item 10, "O que mostra: ... Fonte:") por 42
     linhas (as abas Conferência e Respostas, "Responder de novo", o modelo de print, o jeito de ver no celular). A obra
     ficou com as 2 linhas antigas. Resultado: as 2 linhas da obra ficam como estão; as 42 do `fase-1` entram logo
     depois do parágrafo da obra, com a marca, seguidas das 3 linhas que fecham a frase "Fonte: ..." (as mesmas 3 que
     fecham a da obra), para o pedaço trazido não terminar no meio da frase. O passo 4 escolhe uma das duas versões.
2. `docs/plano/PLANO-DEFINITIVO.md` — a obra acrescentou 1 linha (Lista de espera, 01/11/2026, "Arrumar o layout do
   'comparar' do Automático"); o `fase-1` acrescentou a mesma linha, no mesmo lugar, dentro de um bloco de 47. Entra uma
   vez só. O `fase-1` mudou 1 linha (Registro, 06/10/2026, "Item 2.1 Dividir pronto"): na versão do ponto comum (e da
   obra, que não mexeu nela) o caminho tinha caracteres de controle no lugar das barras (`\f` e `\b` viraram
   "avanço de página" e "apagar"); o `fase-1` consertou para `\ferramentas\build-...`. Só um lado mudou: vale a mudança
   dele. Resultado: igual à versão do `fase-1`.
3. `memoria/itens/2.1.md` — só acréscimos, em lugares diferentes: `fase-1` 2 linhas (depois da linha 6 e da 26 do
   ponto comum), obra 9 linhas (depois da 22). Entram todas, cada uma no seu lugar.

Seguro mudar: nada sem refazer a análise. Arriscado: afrouxar as conferências (o programa gravaria um caso não visto).
Uso: python juntar_a_mao.py   (de dentro da cópia juncao)
"""
import difflib
import os
import subprocess
import sys

BASE = "66a91d4495cc47c4274cdd284ed2069640249ebc"
FASE1 = "0c2ad7098d1de2f510f65fcc7024eba828e2417f"
OBRA = "5cebbf3974b919a1bdce4d1f23f699fb4ccbb69f"
MARCA = "(trazido do fase-1 em 30/11)"
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))


def versao(commit, caminho):
    """O texto do arquivo no commit, como lista de linhas (sem o fim de linha). Lê do git, nunca da pasta."""
    dados = subprocess.run(["git", "show", f"{commit}:{caminho}"], capture_output=True, check=True, cwd=RAIZ).stdout
    texto = dados.decode("utf-8")
    return texto.split("\n")


def edicoes(base, lado):
    """As edições de um lado desde o ponto comum: lista de (tipo, i1, i2, j1, j2), sem as partes iguais."""
    sm = difflib.SequenceMatcher(None, base, lado, autojunk=False)
    return [op for op in sm.get_opcodes() if op[0] != "equal"]


def gravar(caminho, linhas):
    with open(os.path.join(RAIZ, caminho), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(linhas))


def juntar_claude():
    c = "CLAUDE.md"
    b, f, o = versao(BASE, c), versao(FASE1, c), versao(OBRA, c)
    ef, eo = edicoes(b, f), edicoes(b, o)
    # o que se viu (se o git mostrar outra coisa, para)
    assert [(t, i1, i2) for t, i1, i2, _, _ in ef] == [("insert", 69, 69), ("replace", 556, 558), ("insert", 578, 578),
                                                        ("insert", 637, 637)], ef
    assert [(t, i1, i2) for t, i1, i2, _, _ in eo] == [("insert", 69, 69), ("insert", 578, 578),
                                                        ("insert", 637, 637)], eo
    for (_, _, _, fj1, fj2), (_, _, _, oj1, oj2) in zip([ef[0], ef[2], ef[3]], eo):
        assert f[fj1:fj2] == o[oj1:oj2], "acréscimo diferente nos dois lados"
    _, _, _, rj1, rj2 = ef[1]                       # as 42 linhas do fase-1 no lugar das 2
    assert rj2 - rj1 == 42
    pedaco = f[rj1:rj2]
    # as linhas que fecham a frase "Fonte: ... +" no fase-1 (iguais às que fecham a da obra)
    fecho = f[rj2:rj2 + 3]
    # onde fica na obra: as 2 linhas antigas, as mesmas 3 de fecho, e então "- **Atualizar sempre**"
    i_antigas = o.index(b[556])
    assert o[i_antigas + 1] == b[557] and o[i_antigas + 2:i_antigas + 5] == fecho, "o parágrafo da obra mudou"
    assert o[i_antigas + 5].lstrip().startswith("- **Atualizar sempre**")
    marcado = list(pedaco)
    recuo = len(marcado[0]) - len(marcado[0].lstrip())
    assert marcado[0].lstrip().startswith("- ")
    marcado[0] = marcado[0][:recuo] + "- " + MARCA + " " + marcado[0][recuo + 2:]
    resultado = o[:i_antigas + 5] + marcado + fecho + o[i_antigas + 5:]
    gravar(c, resultado)
    return f"CLAUDE.md: obra ({len(o) - 1} linhas) + 42 do fase-1 marcadas + 3 de fecho = {len(resultado) - 1} linhas"


def juntar_plano():
    c = "docs/plano/PLANO-DEFINITIVO.md"
    b, f, o = versao(BASE, c), versao(FASE1, c), versao(OBRA, c)
    ef, eo = edicoes(b, f), edicoes(b, o)
    assert [(t, i1, i2) for t, i1, i2, _, _ in eo] == [("insert", 483, 483)], eo
    linha_obra = o[eo[0][3]:eo[0][4]]
    assert len(linha_obra) == 1
    tipos = [(t, i1, i2) for t, i1, i2, _, _ in ef]
    assert tipos == [("insert", 418, 418), ("insert", 483, 483), ("replace", 589, 590), ("insert", 682, 682)], tipos
    bloco = f[ef[1][3]:ef[1][4]]
    assert bloco[0] == linha_obra[0], "a linha da obra não é a primeira do bloco do fase-1 no mesmo lugar"
    antes, depois = b[589], f[ef[2][3]]
    assert antes.replace("\x0c", "\\f").replace("\x08", "\\b") == depois, "a mudança do fase-1 não é só o conserto"
    gravar(c, f)
    return f"PLANO-DEFINITIVO.md: igual ao fase-1 ({len(f) - 1} linhas), que já tem a linha da obra"


def juntar_21():
    c = "memoria/itens/2.1.md"
    b, f, o = versao(BASE, c), versao(FASE1, c), versao(OBRA, c)
    ef, eo = edicoes(b, f), edicoes(b, o)
    assert [(t, i1, i2) for t, i1, i2, _, _ in ef] == [("insert", 6, 6), ("insert", 26, 26)], ef
    # o diff de linha diz "depois da 22"; o difflib alinha uma linha antes (a última acrescentada é vazia, igual à 22):
    # dá o mesmo texto
    assert [(t, i1, i2) for t, i1, i2, _, _ in eo] == [("insert", 21, 21)], eo
    acrescimos = sorted([(i1, f[j1:j2]) for _, i1, _, j1, j2 in ef] + [(i1, o[j1:j2]) for _, i1, _, j1, j2 in eo],
                        key=lambda x: x[0])
    resultado, ultimo = [], 0
    for ponto, linhas in acrescimos:
        resultado += b[ultimo:ponto] + linhas
        ultimo = ponto
    resultado += b[ultimo:]
    gravar(c, resultado)
    return f"2.1.md: base ({len(b) - 1}) + 2 do fase-1 + 9 da obra = {len(resultado) - 1} linhas"


def main():
    if not RAIZ.lower().endswith(r"worktrees\juncao"):
        print("PARADO: raiz inesperada", RAIZ)
        return 1
    for passo in (juntar_claude, juntar_plano, juntar_21):
        print(passo())
    return 0


if __name__ == "__main__":
    sys.exit(main())
