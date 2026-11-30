r"""Varredura de segredo refeita pelo conferente, em `historico/plano-24-09-2026/` (blobs do HEAD).

O que faz: le cada arquivo da pasta direto do git (o mesmo conteudo do disco, conferido em conferir.py),
procura as palavras da ORDEM-juncao.md, passo 3 (Authorization, Bearer, token, api_key/apikey, secret,
password/senha, BEGIN ... PRIVATE KEY, ghp_, gho_, github_pat_, sk-, xox, AKIA) e os arquivos .env .pem
.pfx .p12 .key; decodifica os trechos base64 embutidos (data:...;base64,) que nao sao imagem; le os nomes
e o texto de dentro do .zip. NUNCA imprime o valor achado: so arquivo, linha, a palavra e, nas "formas de
segredo", o tamanho do trecho que viria depois.

Uso: python varredura.py   (da copia `juncao`; imprime JSON)
Seguro mudar: as listas de palavras. Arriscado: imprimir qualquer pedaco do texto achado (proibido).
"""
import base64
import collections
import io
import json
import re
import subprocess
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]
PASTA = "historico/plano-24-09-2026/"
PALAVRAS = ["authorization", "bearer", "token", "api_key", "apikey", "secret", "password", "senha",
            "private key", "ghp_", "gho_", "github_pat_", "sk-", "xox", "akia"]
FORMAS = {
    "ghp_": r"ghp_[A-Za-z0-9]{30,}",
    "gho_": r"gho_[A-Za-z0-9]{30,}",
    "github_pat_": r"github_pat_[A-Za-z0-9_]{20,}",
    "sk-": r"\bsk-[A-Za-z0-9_\-]{20,}",
    "xox": r"\bxox[abprs]-[A-Za-z0-9\-]{10,}",
    "AKIA": r"\bAKIA[0-9A-Z]{16}\b",
    "PRIVATE KEY": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "Bearer + valor": r"\bBearer\s+[A-Za-z0-9._~+/\-]{20,}",
    "Authorization: valor": r"Authorization[\"']?\s*[:=]\s*[\"']?[A-Za-z0-9._~+/\-]{16,}",
    "palavra = valor": r"\b(token|api_?key|secret|password|senha)[\"']?\s*[:=]\s*[\"']?[A-Za-z0-9._~+/\-]{12,}",
}
PERIGOSOS = (".env", ".pem", ".pfx", ".p12", ".key")
IMAGEM = (b"\x89PNG", b"\xff\xd8\xff", b"GIF8", b"RIFF", b"<svg", b"\x00\x00\x01\x00")


def git(*a):
    return subprocess.run(["git", "-C", str(RAIZ), *a], capture_output=True, check=True).stdout


def varrer_texto(rotulo, texto, ach, origem):
    for i, ln in enumerate(texto.split("\n"), 1):
        baixo = ln.lower()
        for p in PALAVRAS:
            for m in re.finditer(re.escape(p), baixo):
                a, b = m.start(), m.end()
                inteira = not (a > 0 and baixo[a - 1].isalnum()) and not (b < len(baixo) and baixo[b].isalnum()
                                                                          and not p.endswith(("_", "-")))
                ach["palavra"][(p, "inteira" if inteira else "dentro de outra", origem)] += 1
                if inteira:
                    ach["inteira por arquivo"][(rotulo, p, origem)] += 1
                    # classifica secret/password sem guardar o texto: nome interno do React ou tipo de caixa
                    if p == "secret":
                        tipo = ("__SECRET_INTERNALS do React" if "__secret_internals_do_not_use"
                                in baixo[max(0, a - 2):b + 40] else "outro")
                        ach["secret/password"][(p, tipo)] += 1
                    elif p == "password":
                        viz = baixo[max(0, a - 1):b + 1]
                        if viz in ('"password"', "'password'"):
                            tipo = "\"password\" (tipo de caixa de texto)"
                        elif baixo[b:b + 4] == ":!0,":
                            tipo = "password:!0 (lista de tipos de caixa do React)"
                        else:
                            tipo = "outro"
                        ach["secret/password"][(p, tipo)] += 1
        for nome, rx in FORMAS.items():
            for m in re.finditer(rx, ln, re.I if nome == "palavra = valor" else 0):
                # so o tamanho do trecho, nunca o trecho
                ach["formas"].append({"arquivo": rotulo, "linha": i, "forma": nome, "origem": origem,
                                      "tamanho do trecho": len(m.group(0))})


def varrer_base64(rel, texto, ach, cont, prefixo=""):
    """Decodifica os trechos base64 do texto (data: e soltos entre aspas) e varre os que sao texto."""
    for m in re.finditer(r"data:([\w/+.\-]*)(;[\w=\-]+)*;base64,([A-Za-z0-9+/=]+)", texto):
        cont[prefixo + "base64 embutido"] += 1
        try:
            bruto = base64.b64decode(m.group(3) + "=" * (-len(m.group(3)) % 4))
        except Exception:  # noqa: BLE001
            cont[prefixo + "base64 que nao decodifica"] += 1
            continue
        if m.group(1).startswith("image/") or bruto[:4].startswith(IMAGEM):
            cont[prefixo + "base64 imagem (nao varrido)"] += 1
            continue
        try:
            varrer_texto(rel, bruto.decode("utf-8"), ach, prefixo + "base64")
            cont[prefixo + "base64 texto (varrido)"] += 1
        except UnicodeDecodeError:
            cont[prefixo + "base64 outro (nao texto)"] += 1
    # base64 solto entre aspas (ex.: atob("...") dos prototipos), fora de data:
    for m in re.finditer(r"[\"'`]([A-Za-z0-9+/]{200,}={0,2})[\"'`]", texto):
        cont[prefixo + "base64 solto entre aspas"] += 1
        try:
            bruto = base64.b64decode(m.group(1) + "=" * (-len(m.group(1)) % 4))
        except Exception:  # noqa: BLE001
            cont[prefixo + "base64 solto que nao decodifica"] += 1
            continue
        if bruto[:4].startswith(IMAGEM):
            cont[prefixo + "base64 solto imagem (nao varrido)"] += 1
            continue
        try:
            varrer_texto(rel, bruto.decode("utf-8"), ach, prefixo + "base64 solto")
            cont[prefixo + "base64 solto texto (varrido)"] += 1
        except UnicodeDecodeError:
            cont[prefixo + "base64 solto outro (nao texto)"] += 1


def main():
    arvore = git("ls-tree", "-r", "-z", "HEAD", "--", PASTA)
    itens = []
    for it in arvore.split(b"\0"):
        if it:
            meta, cam = it.split(b"\t", 1)
            itens.append((cam.decode("utf-8"), meta.split(b" ")[2].decode()))
    ach = {"palavra": collections.Counter(), "inteira por arquivo": collections.Counter(), "formas": [],
           "secret/password": collections.Counter()}
    cont = collections.Counter()
    nomes_suspeitos, perigosos, zips = [], [], {}
    for cam, blob in itens:
        rel = cam[len(PASTA):]
        nome = rel.lower()
        if nome.endswith(PERIGOSOS) or Path(nome).name.startswith(".env"):
            perigosos.append(rel)
        if any(p in Path(nome).name for p in ("senha", "password", "secret", "token", "chave", "key")):
            nomes_suspeitos.append(rel)
        dados = git("cat-file", "blob", blob)
        if nome.endswith((".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico")):
            cont["imagem"] += 1
            continue
        if nome.endswith(".zip"):
            cont["zip"] += 1
            z = zipfile.ZipFile(io.BytesIO(dados))
            zips[rel] = z.namelist()
            for n in z.namelist():
                if n.lower().endswith(PERIGOSOS):
                    perigosos.append(f"{rel}::{n}")
                if n.endswith("/") or n.lower().endswith((".png", ".jpg", ".jpeg", ".gif")):
                    continue
                try:
                    tz = z.read(n).decode("utf-8")
                    varrer_texto(f"{rel}::{n}", tz, ach, "dentro do zip")
                    varrer_base64(f"{rel}::{n}", tz, ach, cont, "zip: ")
                    cont["texto dentro do zip"] += 1
                except UnicodeDecodeError:
                    cont["nao-texto dentro do zip"] += 1
            continue
        try:
            texto = dados.decode("utf-8")
        except UnicodeDecodeError:
            cont["nao lido (nem texto, nem imagem, nem zip)"] += 1
            continue
        cont["texto"] += 1
        varrer_texto(rel, texto, ach, "texto")
        varrer_base64(rel, texto, ach, cont)
    total_inteira = sum(v for (p, t, o), v in ach["palavra"].items() if t == "inteira")
    total_dentro = sum(v for (p, t, o), v in ach["palavra"].items() if t != "inteira")
    por_palavra = collections.defaultdict(dict)
    for (p, t, o), v in sorted(ach["palavra"].items()):
        por_palavra[p][f"{t} / {o}"] = v
    senha_inteira_texto = collections.Counter()
    for (rot, p, o), v in ach["inteira por arquivo"].items():
        if p == "senha" and o == "texto":
            senha_inteira_texto[rot] += v
    R = {
        "arquivos": len(itens), "contagens": dict(cont),
        "arquivos perigosos (.env .pem .pfx .p12 .key)": perigosos,
        "nomes com palavra suspeita": nomes_suspeitos,
        "zip: nomes": {k: len(v) for k, v in zips.items()},
        "formas de segredo (so arquivo, linha, tamanho)": ach["formas"],
        "palavra inteira (todas as origens)": total_inteira,
        "dentro de outra palavra (todas as origens)": total_dentro,
        "por palavra": por_palavra,
        "secret e password inteiras, por tipo": {f"{p} | {t}": v for (p, t), v in ach["secret/password"].items()},
        "'senha' inteira no texto, por arquivo": dict(senha_inteira_texto),
    }
    print(json.dumps(R, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
