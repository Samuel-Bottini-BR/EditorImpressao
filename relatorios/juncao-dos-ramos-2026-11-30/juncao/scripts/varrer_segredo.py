r"""Varredura de segredo na cópia do plano do Samuel, ANTES de trazê-la para o git (passo 3 da ordem da junção).

O que faz:
- Lê, só para leitura, todos os arquivos de D:\programas\EditorImpressao-arquivos\plano-24-09-2026 (nunca grava lá).
- Nos arquivos de texto (.md .html .json .js .txt e os de texto dentro do .zip) procura as palavras e formas da ordem:
  Authorization, Bearer, token, api_key/apikey, secret, password/senha, BEGIN ... PRIVATE KEY, ghp_, gho_,
  github_pat_, sk-, xox, AKIA.
- Nas imagens, só o nome. Lista os nomes de dentro do .zip. Acusa arquivo .env .pem .pfx .p12 .key (pelo nome).
- Grava o resultado em ../varredura-de-segredo.md (pasta juncao/), com arquivo, linha, o que bateu e só os 4
  primeiros caracteres do trecho que bateu, seguidos de "…". NUNCA grava o valor inteiro.

Cada achado sai em uma de duas classes:
- "forma de segredo": o trecho tem o formato de uma chave de verdade (ex.: ghp_ + 36 letras/números, sk- + 20 ou
  mais, AKIA + 16, "Bearer " + 20 ou mais, bloco PRIVATE KEY, palavra-chave seguida de = ou : e de um valor comprido
  sem espaço). Estes precisam de olho humano: se algum for de verdade, a pasta NÃO é trazida.
- "só a palavra": a palavra aparece num texto comum (ex.: "senha" numa explicação). O motivo do falso alarme é escrito
  pelo agente no relatório.

Blocos de imagem embutidos (data:...;base64,...) são trocados por um marcador antes da busca, porque letras ao acaso
dentro de uma imagem dariam alarme falso; a contagem desses blocos sai no relatório (ressalva).

Seguro mudar: a lista de padrões (acrescentar). Arriscado: tirar padrões, ou passar a gravar o trecho inteiro.
Uso: python varrer_segredo.py
"""
import collections
import os
import re
import sys
import zipfile

ORIGEM = r"D:\programas\EditorImpressao-arquivos\plano-24-09-2026"
AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(os.path.dirname(AQUI), "varredura-de-segredo.md")

TEXTO = {".md", ".html", ".htm", ".json", ".js", ".txt", ".css", ".csv", ".xml", ".py", ".ini", ".cfg", ".yml", ".yaml"}
IMAGEM = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".tif", ".tiff", ".svg", ".ico"}
NOME_PERIGOSO = {".env", ".pem", ".pfx", ".p12", ".key"}

# palavra simples (só a palavra) -> regex sem diferenciar maiúscula
PALAVRAS = [
    ("Authorization", r"authorization"),
    ("Bearer", r"bearer"),
    ("token", r"token"),
    ("api_key/apikey", r"api[_-]?key"),
    ("secret", r"secret"),
    ("password", r"password"),
    ("senha", r"senha"),
    ("PRIVATE KEY", r"private\s+key"),
    ("ghp_", r"ghp_"),
    ("gho_", r"gho_"),
    ("github_pat_", r"github_pat_"),
    ("sk-", r"sk-"),
    ("xox", r"xox"),
    ("AKIA", r"AKIA"),  # este diferencia maiúscula (forma da AWS)
]

# formas de segredo de verdade (diferencia maiúscula quando a forma real diferencia)
FORMAS = [
    ("ghp_ + 36", re.compile(r"ghp_[A-Za-z0-9]{30,}")),
    ("gho_ + 36", re.compile(r"gho_[A-Za-z0-9]{30,}")),
    ("github_pat_", re.compile(r"github_pat_[A-Za-z0-9_]{20,}")),
    ("sk- + 20", re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}")),
    ("xox?- (Slack)", re.compile(r"xox[abposr]-[A-Za-z0-9\-]{10,}")),
    ("AKIA + 16", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Bearer + 20", re.compile(r"[Bb]earer\s+[A-Za-z0-9._\-]{20,}")),
    ("BEGIN PRIVATE KEY", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("palavra-chave = valor", re.compile(
        r"(?i)(authorization|token|api[_-]?key|secret|password|senha)[\"']?\s*[:=]\s*[\"']?([A-Za-z0-9+/_.\-]{16,})")),
]

BASE64 = re.compile(r"data:[a-z/+.\-]+;base64,[A-Za-z0-9+/=]+")


def mascara(trecho):
    """Devolve só os 4 primeiros caracteres e '…' (regra da ordem: nunca copiar o valor)."""
    trecho = trecho.strip()
    return trecho[:4].replace("|", "/").replace("`", "'") + "…"


B64_SOLTO = re.compile(r"[A-Za-z0-9+/]{40,}={0,2}")


def texto_escondido_em_base64(texto):
    """Acha trechos em base64 (embutidos em páginas .html, como os protótipos) que, decodificados, são TEXTO.

    Os protótipos do layout guardam o próprio código em base64 dentro de um atob("..."); um segredo ali dentro não
    apareceria na busca comum. Devolve a lista de textos decodificados (imagens decodificadas não são texto e ficam
    de fora). Seguro mudar o limite de 40 caracteres; arriscado tirar esta função (a busca fica cega para o embutido).
    """
    import base64
    saida = []
    for m in B64_SOLTO.finditer(texto):
        s = m.group(0)
        try:
            dados = base64.b64decode(s + "=" * (-len(s) % 4), validate=False)
        except Exception:
            continue
        if not dados:
            continue
        try:
            dec = dados.decode("utf-8")
        except UnicodeDecodeError:
            continue
        imprimiveis = sum(1 for ch in dec if ch.isprintable() or ch in "\r\n\t")
        if imprimiveis / max(1, len(dec)) > 0.95:
            saida.append(dec)
    return saida


def varrer_texto(rotulo, texto, achados, contagem, nivel=0):
    """Procura palavras e formas linha a linha num texto já decodificado (e no texto escondido em base64)."""
    # data: de TEXTO (não imagem) é decodificado e varrido; o resto (imagens) vira marcador
    for m in BASE64.finditer(texto):
        if not m.group(0).startswith("data:image"):
            for dec in texto_escondido_em_base64(m.group(0).split(",", 1)[1]):
                contagem["texto em base64"] += 1
                varrer_texto(rotulo + " (base64 de data:)", dec, achados, contagem, nivel + 1)
    blocos = len(BASE64.findall(texto))
    contagem["base64"] += blocos
    texto = BASE64.sub("data:IMAGEM_EMBUTIDA", texto)
    if nivel < 3:
        for dec in texto_escondido_em_base64(texto):
            contagem["texto em base64"] += 1
            varrer_texto(rotulo + " (base64 embutido)", dec, achados, contagem, nivel + 1)
    for n, linha in enumerate(texto.splitlines(), 1):
        for nome, rx in FORMAS:
            for m in rx.finditer(linha):
                achados.append((rotulo, n, "forma de segredo", nome, mascara(m.group(0))))
        for nome, padrao in PALAVRAS:
            flags = 0 if nome == "AKIA" else re.IGNORECASE
            for m in re.finditer(padrao, linha, flags):
                ini = m.start()
                # "dentro de outra palavra": letra colada antes (ex.: "desenha" contém "senha")
                antes = linha[ini - 1:ini] if ini > 0 else ""
                tipo = ("só a palavra (dentro de outra palavra)" if antes.isalpha()
                        else "só a palavra (palavra inteira)")
                depois = linha[m.end():m.end() + 12]
                achados.append((rotulo, n, tipo, nome, mascara(depois) if depois.strip() else "(nada)"))


def decodificar(dados):
    for cod in ("utf-8", "cp1252", "latin-1"):
        try:
            return dados.decode(cod)
        except UnicodeDecodeError:
            continue
    return dados.decode("latin-1", errors="replace")


def main():
    achados = []
    contagem = {"arquivos": 0, "texto": 0, "imagem": 0, "zip": 0, "outros": 0, "base64": 0, "texto em base64": 0}
    nomes_perigosos = []
    nomes_suspeitos = []
    zip_listas = {}
    outros = []
    for raiz, _pastas, arquivos in os.walk(ORIGEM):
        for nome in sorted(arquivos):
            caminho = os.path.join(raiz, nome)
            rel = os.path.relpath(caminho, ORIGEM).replace("\\", "/")
            contagem["arquivos"] += 1
            ext = os.path.splitext(nome)[1].lower()
            if ext in NOME_PERIGOSO or nome.lower() in NOME_PERIGOSO:
                nomes_perigosos.append(rel)
            if re.search(r"(?i)secret|senha|password|token|credential|chave|apikey|api_key", nome):
                nomes_suspeitos.append(rel)
            if ext in TEXTO:
                contagem["texto"] += 1
                with open(caminho, "rb") as f:
                    varrer_texto(rel, decodificar(f.read()), achados, contagem)
            elif ext in IMAGEM:
                contagem["imagem"] += 1
            elif ext == ".zip":
                contagem["zip"] += 1
                with zipfile.ZipFile(caminho) as z:
                    lista = z.namelist()
                    zip_listas[rel] = lista
                    for dentro in lista:
                        e2 = os.path.splitext(dentro)[1].lower()
                        if e2 in NOME_PERIGOSO or os.path.basename(dentro).lower() in NOME_PERIGOSO:
                            nomes_perigosos.append(rel + " -> " + dentro)
                        if re.search(r"(?i)secret|senha|password|token|credential|chave|apikey|api_key", dentro):
                            nomes_suspeitos.append(rel + " -> " + dentro)
                        if e2 in TEXTO:
                            varrer_texto(rel + " -> " + dentro, decodificar(z.read(dentro)), achados, contagem)
            else:
                contagem["outros"] += 1
                outros.append(rel)

    fortes = [a for a in achados if a[2] == "forma de segredo"]
    fracos = [a for a in achados if a[2].startswith("só a palavra")]
    inteiras = [a for a in fracos if a[2].endswith("(palavra inteira)")]
    dentro = [a for a in fracos if a[2].endswith("(dentro de outra palavra)")]
    linhas = []
    linhas.append("# Varredura de segredo — cópia do plano do Samuel (`plano-24-09-2026`), antes de trazer\n")
    linhas.append("Programa: `scripts/varrer_segredo.py` (só leitura da pasta do Samuel). Nunca se copia o valor: só os 4 "
                  "primeiros caracteres do trecho e \"…\".\n")
    linhas.append("## Contagens do programa\n")
    for k, v in contagem.items():
        linhas.append(f"- {k}: {v}")
    linhas.append(f"- achados \"forma de segredo\": {len(fortes)}")
    linhas.append(f"- achados \"só a palavra\": {len(fracos)} (palavra inteira: {len(inteiras)}; "
                  f"dentro de outra palavra: {len(dentro)})")
    linhas.append(f"- nomes de arquivo perigosos (.env .pem .pfx .p12 .key): {len(nomes_perigosos)}")
    linhas.append(f"- nomes de arquivo com palavra suspeita: {len(nomes_suspeitos)}")
    linhas.append(f"- arquivos de tipo não lido (nem texto, nem imagem, nem zip): {len(outros)} {outros}\n")
    linhas.append("## Nomes de dentro do .zip\n")
    for z, lista in zip_listas.items():
        linhas.append(f"- `{z}` ({len(lista)} nomes):")
        for d in lista:
            linhas.append(f"  - `{d}`")
    linhas.append("\n## Nomes perigosos e suspeitos\n")
    linhas.append("- perigosos: " + (", ".join(f"`{n}`" for n in nomes_perigosos) or "nenhum"))
    linhas.append("- suspeitos: " + (", ".join(f"`{n}`" for n in nomes_suspeitos) or "nenhum"))
    linhas.append("\n## Achados \"forma de segredo\" (precisam de olho)\n")
    linhas.append("| Arquivo | Linha | O que bateu | Começo do trecho |\n|---|---|---|---|")
    for a in fortes:
        linhas.append(f"| `{a[0]}` | {a[1]} | {a[3]} | `{a[4]}` |")
    linhas.append("\n## Achados \"só a palavra\", palavra inteira (cada um lido pelo agente)\n")
    linhas.append("Começo do trecho = os 4 primeiros caracteres do que vem logo depois da palavra.\n")
    linhas.append("| Arquivo | Linha | Palavra | Começo do trecho |\n|---|---|---|---|")
    for a in inteiras:
        linhas.append(f"| `{a[0]}` | {a[1]} | {a[3]} | `{a[4]}` |")
    linhas.append("\n## Achados \"só a palavra\", dentro de outra palavra (contagem por arquivo e palavra)\n")
    linhas.append("Ex.: \"senha\" dentro de \"desenha\"/\"desenhar\". A palavra-chave nem está sozinha.\n")
    linhas.append("| Arquivo | Palavra | Vezes |\n|---|---|---|")
    por = collections.Counter((a[0], a[3]) for a in dentro)
    for (arq, pal), v in sorted(por.items()):
        linhas.append(f"| `{arq}` | {pal} | {v} |")
    with open(SAIDA, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(linhas) + "\n")
    print(contagem, "fortes", len(fortes), "fracos", len(fracos), "perigosos", len(nomes_perigosos),
          "suspeitos", len(nomes_suspeitos))
    return 0


if __name__ == "__main__":
    sys.exit(main())
