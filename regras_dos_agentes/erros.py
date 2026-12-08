"""A tabela de erros etiquetada: quais erros podem acontecer num serviço (passo 3 da construção, plano 2.10 / D-898).

Palavras do plano (D-898): "cada erro da tabela ganha etiqueta (arquivos / tipo de serviço) que nasce da investigação;
erro sem etiqueta não entra; na hora do plano, um programa lista pelas etiquetas só os erros possíveis daquele serviço;
na entrega conferem-se só esses; a lista inteira roda no GitHub."

Onde está cada coisa (um lugar só para cada uma; CLAUDE.md §11.12):
  - os erros e as etiquetas deles: `erros.json`, ao lado (dados; a gerente acrescenta pelo comando `acrescentar`, que
    confere antes de gravar). O catálogo `memoria/catalogo-de-erros.md` e a tabela da triagem só apontam para os
    códigos daqui (um teste confere que batem);
  - a lista fechada dos tipos de serviço: `TIPOS_DE_SERVICO`, aqui (regra do programa, não dado). A trava da ordem
    (passo 2) importa esta constante e `normalizar_tipo`, sem copiar;
  - o vocabulário das etiquetas de arquivo: `catalogo.ETIQUETAS`, importado (`VOCABULARIO`);
  - "arquivos → etiquetas": `tabela_arquivos.etiquetas_do_trabalho`, chamada (a mesma conta do pacote e do formulário),
    com `pular_pasta_do_relatorio=False`: aqui a pasta do relatório conta (ela é muitas vezes o serviço inteiro);
  - o texto de cada etiqueta para o Samuel: `ONDE_EM_PALAVRAS`, com as mesmas chaves do vocabulário (a conferência
    recusa se não tiver: uma etiqueta nova sem texto nunca chega à proposta);
  - o prefixo "novo:" (com ou sem maiúscula): `tabela_arquivos.separar_novo`, chamada (a única leitura);
  - "o caminho escrito de vários jeitos": `normalizar_caminho`, antes da tabela;

**Quem acrescenta uma etiqueta ao vocabulário (`catalogo.ETIQUETAS`, em outro passo) precisa pôr o texto dela em
`ONDE_EM_PALAVRAS`, no mesmo commit.** Sem o texto, a tabela de erros INTEIRA recusa até ele chegar: `listar`,
`conferir`, `acrescentar`, `proposta` e quem chama `erros_possiveis` (a trava das ordens, quando o passo 2 a ligar)
param todos, com o motivo "etiqueta X sem texto para o Samuel em ONDE_EM_PALAVRAS". Por quê: é o lado seguro, escolhido
na volta 2 (01/12/2026) — nunca uma proposta ao Samuel com uma linha sem texto, nunca uma lista calculada com dados
que não passaram na conferência. O teste das chaves iguais acusa no GitHub (`tests/test_erros.py`, achado 2 e volta 3,
achado 4). Arriscado: "consertar" isso ignorando a etiqueta sem texto (a lista sairia pela metade, calada).
  - "os dados valem?": `conferir`, chamada ao carregar, no `acrescentar`, na linha de comando e no teste da lista toda;
  - "quais erros neste serviço": `erros_possiveis`;
  - as trapaças de propósito (D-925, acréscimo de 08/12/2026): a lista `trapacas` do mesmo `erros.json`, conferida por
    `conferir` e lida por `trapacas()`. Ficam fora de `erros_possiveis`: a trava confere os erros; a trapaça é do
    conferente, que lê a entrega (palavras dele na D-925).

A regra da escolha: um erro entra na lista de um serviço quando (1) o tipo do serviço está em `servicos` do erro **e**
(2) alguma etiqueta de `arquivos` do erro está nas etiquetas dos arquivos do serviço, ou o erro tem TODO (pode
acontecer em qualquer arquivo), ou um arquivo do serviço tem TODO (ex.: `tests/conftest.py`, que vale para tudo).
Tipo desconhecido é recusado: nunca vira "todos" (E14).

Linha de comando (não mexe no `__main__.py` do pacote, que é dos passos 1 e 2):
  python -m regras_dos_agentes.erros tipos
  python -m regras_dos_agentes.erros listar --tipo windows core/windows.py atualizacao.py
  python -m regras_dos_agentes.erros conferir [--dados arquivo.json]
  python -m regras_dos_agentes.erros acrescentar '{"codigo": ..., ...}' [--dados arquivo.json]
  python -m regras_dos_agentes.erros proposta            (o texto da proposta das etiquetas para o Samuel)

Seguro mexer: acrescentar erro pelo comando; os textos de `ONDE_EM_PALAVRAS`. Arriscado: a regra da escolha em
`erros_possiveis` (as três listas da prova 1 em `tests/test_erros.py` acusam), tirar um tipo de `TIPOS_DE_SERVICO`
(erros que o usam passam a ser recusados) e `normalizar_caminho` (o mesmo caminho escrito de outro jeito daria outra
lista; os testes do E15 acusam).
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import unicodedata
from pathlib import Path

from . import catalogo, tabela_arquivos

RAIZ = Path(__file__).resolve().parent.parent
ARQUIVO_DOS_DADOS = Path(__file__).with_name("erros.json")

# O vocabulário das etiquetas de arquivo: o mesmo objeto do catálogo das regras (nunca uma cópia; E05). Etiqueta nova
# lá sem texto em `ONDE_EM_PALAVRAS`, aqui, trava a tabela inteira até ganhar texto (ver o cabeçalho deste arquivo).
VOCABULARIO = catalogo.ETIQUETAS

# A lista fechada dos tipos de serviço (conferida pela gerente em 01/12/2026). O nome é a forma simples (sem acento,
# minúsculas); o texto é o que vai para o Samuel. A trava da ordem (passo 2) importa esta constante.
TIPOS_DE_SERVICO = {
    "conserto de ferramenta": "consertar uma ferramenta do programa",
    "funcao nova": "fazer uma função nova no programa",
    "windows": "atualizador, instalador, publicar e testes à distância",
    "regras dos agentes": "as conferências que vigiam os agentes",
    "documentos": "plano, Livro de decisões, memória e relatórios",
    "pergunta ao samuel": "prints e perguntas para você na Central",
    "investigacao": "investigar a causa de um defeito",
    "juntar ramos": "juntar as cópias do projeto",
}

# As etiquetas de arquivo em palavras, para a proposta ao Samuel (§11.13: sem palavra de dentro). O texto do
# vocabulário (`catalogo.ETIQUETAS`) é para os agentes ("tela (ui/)"), por isso o texto para o Samuel mora aqui; as
# chaves têm de ser as mesmas do vocabulário, e `conferir` recusa se não forem (achado 2 da conferência, 01/12). Essa
# recusa para a tabela inteira (listar, conferir, acrescentar, proposta), não só a proposta: ver o cabeçalho.
ONDE_EM_PALAVRAS = {
    "TODO": "em qualquer parte",
    "TELA": "nas telas",
    "IMG": "no tratamento das páginas",
    "WIN": "no que conversa com o Windows",
    "PERG": "nas perguntas e relatórios para você",
    "TESTE": "nos testes e conferências",
    "GIT": "ao guardar e juntar o trabalho",
    "PESQ": "na pesquisa de programas de fora",
    "GER": "no trabalho da gerente",
}

SITUACOES = ("proposta", "confirmada")
CAMPOS = ("codigo", "nome", "exemplo", "arquivos", "servicos", "etiquetas", "fonte")
CAMPOS_DO_TOPO = ("explicacao", "familias_do_catalogo", "erros", "trapacas")

# As trapaças de propósito (D-925, Samuel 02/12/2026: "A trava confere os erros da tabela de erros. Trapaça de propósito é
# trabalho do conferente, que lê a entrega."). Moram no mesmo `erros.json`, numa lista própria (`trapacas`), e nunca
# entram em `erros_possiveis` (a lista que a trava usa): quem as lê é o conferente, por `trapacas()`. Não têm marcas de
# arquivo nem de serviço; a etiqueta é sempre o texto exato abaixo, que é o que ele mandou escrever. Arriscado: pôr
# trapaça dentro de `erros` (a trava passaria a cobrá-la) ou aceitar outra etiqueta (deixaria de ser separável).
ETIQUETA_DA_TRAPACA = "trapaça: confere o conferente"
CAMPOS_DA_TRAPACA = ("codigo", "nome", "exemplo", "etiqueta", "fonte")


class Recusado(ValueError):
    """O pedido foi recusado; a mensagem diz por quê, em português."""


class DadosInvalidos(Recusado):
    """Os dados dos erros não passam na conferência. `motivos` tem um motivo por linha."""

    def __init__(self, motivos: list[str]):
        self.motivos = motivos
        super().__init__("os dados dos erros foram recusados:\n- " + "\n- ".join(motivos))


def _simples(texto: str) -> str:
    """Sem acento, minúsculas, espaços juntados: a forma em que os tipos são comparados."""
    sem_acento = unicodedata.normalize("NFKD", texto)
    sem_acento = "".join(c for c in sem_acento if not unicodedata.combining(c))
    return " ".join(sem_acento.casefold().split())


def normalizar_tipo(texto) -> str:
    """O tipo de serviço na forma da lista fechada; recusa o que não está nela (nunca vira "todos")."""
    simples = _simples(texto) if isinstance(texto, str) else ""
    if simples not in TIPOS_DE_SERVICO:
        raise Recusado(f"tipo de serviço desconhecido: {texto!r}. Os tipos que existem: "
                       + "; ".join(TIPOS_DE_SERVICO))
    return simples


def conferir(dados) -> list[str]:
    """Os motivos para recusar os dados (lista vazia = tudo certo). Confere todos os erros, sem filtro.

    Recusa: campo que falta ou sobra; texto vazio; erro sem etiqueta de arquivo ou de serviço; etiqueta fora do
    vocabulário; vocabulário e `ONDE_EM_PALAVRAS` com chaves diferentes; tipo fora da lista fechada; situação diferente de "proposta"/"confirmada"; código repetido; família
    apontando para código que não existe; e trapaça mal escrita (`_conferir_trapacas`).
    """
    motivos = [f"etiqueta {t!r} sem texto para o Samuel em ONDE_EM_PALAVRAS" for t in VOCABULARIO
               if t not in ONDE_EM_PALAVRAS]
    motivos += [f"ONDE_EM_PALAVRAS tem {t!r}, que não está no vocabulário" for t in ONDE_EM_PALAVRAS
                if t not in VOCABULARIO]
    if not isinstance(dados, dict):
        return motivos + ["o arquivo não tem o formato esperado (um objeto com 'erros')"]
    motivos += [f"campo desconhecido no topo: {k!r}" for k in dados if k not in CAMPOS_DO_TOPO]
    lista = dados.get("erros")
    if not isinstance(lista, list) or not lista:
        return motivos + ["falta a lista 'erros'"]
    vistos: set[str] = set()
    for i, erro in enumerate(lista, 1):
        if not isinstance(erro, dict):
            motivos.append(f"o item {i} da lista não é um erro")
            continue
        codigo = erro.get("codigo")
        nome = codigo if isinstance(codigo, str) and codigo.strip() else f"(item {i}, sem código)"
        motivos += [f"{nome}: campo desconhecido {k!r}" for k in erro if k not in CAMPOS]
        for campo in ("codigo", "nome", "exemplo", "fonte"):
            if not isinstance(erro.get(campo), str) or not erro[campo].strip():
                motivos.append(f"{nome}: falta o campo {campo!r}")
        if isinstance(codigo, str) and codigo.strip():
            if codigo in vistos:
                motivos.append(f"{nome}: código repetido")
            vistos.add(codigo)
        for campo, validos, o_que in (("arquivos", VOCABULARIO, "etiqueta de arquivo"),
                                      ("servicos", TIPOS_DE_SERVICO, "tipo de serviço")):
            valor = erro.get(campo)
            if not isinstance(valor, list) or not valor:
                motivos.append(f"{nome}: sem etiqueta em {campo!r} (erro sem etiqueta não entra)")
                continue
            for v in valor:
                if v not in validos:
                    motivos.append(f"{nome}: {o_que} {v!r} não existe (as que existem: {', '.join(validos)})")
            if len(set(map(str, valor))) != len(valor):
                motivos.append(f"{nome}: etiqueta repetida em {campo!r}")
        if erro.get("etiquetas") not in SITUACOES:
            motivos.append(f"{nome}: 'etiquetas' tem de ser 'proposta' ou 'confirmada', não {erro.get('etiquetas')!r}")
    familias = dados.get("familias_do_catalogo", {})
    if not isinstance(familias, dict):
        motivos.append("'familias_do_catalogo' não tem o formato esperado")
    else:
        motivos += [f"família {f}: aponta para {c!r}, que não existe" for f, c in familias.items() if c not in vistos]
    motivos += _conferir_trapacas(dados.get("trapacas", []), vistos)
    return motivos


def _conferir_trapacas(lista, codigos_dos_erros: set[str]) -> list[str]:
    """Os motivos para recusar a lista das trapaças (D-925). Lista ausente vale como vazia (a tabela antes de 08/12).

    Recusa: campo que falta ou sobra (trapaça não tem marcas de arquivo nem de serviço: não é a trava que a confere);
    texto vazio; etiqueta diferente do texto exato `ETIQUETA_DA_TRAPACA`; código repetido, entre elas ou com um erro.
    """
    if not isinstance(lista, list):
        return ["'trapacas' não tem o formato esperado (uma lista)"]
    motivos: list[str] = []
    vistos = set(codigos_dos_erros)
    for i, trapaca in enumerate(lista, 1):
        if not isinstance(trapaca, dict):
            motivos.append(f"o item {i} das trapaças não é uma trapaça")
            continue
        codigo = trapaca.get("codigo")
        nome = codigo if isinstance(codigo, str) and codigo.strip() else f"(trapaça {i}, sem código)"
        motivos += [f"{nome}: campo desconhecido numa trapaça {k!r}" for k in trapaca if k not in CAMPOS_DA_TRAPACA]
        for campo in CAMPOS_DA_TRAPACA:
            if not isinstance(trapaca.get(campo), str) or not trapaca[campo].strip():
                motivos.append(f"{nome}: falta o campo {campo!r}")
        if trapaca.get("etiqueta") != ETIQUETA_DA_TRAPACA:
            motivos.append(f"{nome}: a etiqueta de trapaça tem de ser {ETIQUETA_DA_TRAPACA!r}, "
                           f"não {trapaca.get('etiqueta')!r}")
        if isinstance(codigo, str) and codigo.strip():
            if codigo in vistos:
                motivos.append(f"{nome}: código repetido")
            vistos.add(codigo)
    return motivos


def trapacas(dados: dict | None = None) -> list[dict]:
    """As trapaças de propósito da tabela (D-925), na ordem dos dados: o que o conferente lê, separado dos erros.

    Só sai de dados conferidos (recusa os outros, como `erros_possiveis`). A trava não chama esta função.
    """
    if dados is None:
        dados = carregar()
    else:
        motivos = conferir(dados)
        if motivos:
            raise DadosInvalidos(motivos)
    return list(dados.get("trapacas", []))


def carregar(arquivo: Path | str = ARQUIVO_DOS_DADOS) -> dict:
    """Lê e confere os dados. Dados que não passam são recusados inteiros (nunca uma lista pela metade)."""
    try:
        dados = json.loads(Path(arquivo).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as erro:
        raise DadosInvalidos([f"não foi possível ler {arquivo}: {erro}"]) from erro
    motivos = conferir(dados)
    if motivos:
        raise DadosInvalidos(motivos)
    return dados


def normalizar_caminho(caminho: str, raiz: Path | str = RAIZ) -> str:
    """O caminho de um arquivo do serviço, relativo à cópia, com "/" e com o nome real do disco.

    Aceita barra invertida, maiúscula diferente, "./", aspas em volta, barras dobradas e caminho absoluto dentro da
    cópia: tudo vira o mesmo texto, para a tabela dos arquivos dar a mesma resposta no Windows e fora dele (o
    `fnmatch` da tabela ignora maiúscula só no Windows). A parte que ainda não existe no disco fica como foi escrita.
    Pasta (termina em "/") continua terminando em "/". Recusa caminho vazio, com "..", ou fora da cópia.
    """
    texto = caminho.strip().strip("'\"").strip() if isinstance(caminho, str) else ""
    if not texto:
        raise Recusado("caminho vazio")
    pasta = texto.endswith(("/", "\\"))
    raiz = Path(os.path.abspath(raiz))
    p = Path(texto.replace("\\", "/"))
    if p.is_absolute():
        absoluto = Path(os.path.abspath(p))
        base = [x.casefold() for x in raiz.parts]
        if [x.casefold() for x in absoluto.parts[:len(base)]] != base:
            raise Recusado(f"caminho fora da cópia de trabalho: {caminho!r}")
        partes = list(absoluto.parts[len(base):])
    elif p.anchor:          # "/d/x.py" (jeito do Git Bash) ou "C:x.py": sem raiz completa, não dá para saber onde é
        raise Recusado(f"caminho sem a letra do disco ou incompleto: {caminho!r}")
    else:
        partes = [x for x in p.parts if x not in ("", ".")]
    if not partes or ".." in partes:
        raise Recusado(f"caminho fora da cópia de trabalho: {caminho!r}")
    reais, atual = [], raiz
    for parte in partes:
        nome = parte
        try:
            achados = [n for n in os.listdir(atual) if n.casefold() == parte.casefold()] if atual.is_dir() else []
        except OSError:
            achados = []
        if parte in achados:
            nome = parte
        elif len(achados) == 1:
            nome = achados[0]
        reais.append(nome)
        atual = atual / nome
    return "/".join(reais) + ("/" if pasta else "")


def erros_possiveis(arquivos: list[str], tipo: str, raiz: Path | str = RAIZ,
                    dados: dict | None = None) -> tuple[list[dict], list[str]]:
    """Os erros que podem acontecer num serviço (os arquivos do "Dentro" e o tipo), na ordem dos dados, e os avisos
    da tabela dos arquivos (arquivo fora da tabela recebe todas as etiquetas, e a gerente é avisada).

    Arquivo novo pode vir com "novo:" na frente (maiúscula ou minúscula; lido por `tabela_arquivos.separar_novo`,
    a mesma leitura do pacote). A pasta do
    relatório (`relatorios/<serviço>/`) conta como qualquer pasta. Recusa tipo desconhecido, serviço sem arquivo,
    caminho fora da cópia e dados que não passam na conferência.
    """
    tipo = normalizar_tipo(tipo)
    if not arquivos:
        raise Recusado("o serviço não tem arquivos: diga os arquivos do 'Dentro'")
    if dados is None:
        dados = carregar()
    else:
        motivos = conferir(dados)
        if motivos:
            raise DadosInvalidos(motivos)
    normalizados = []
    for a in arquivos:
        # O prefixo de arquivo novo é lido pela tabela dos arquivos (`separar_novo`, a única leitura; volta 3, 01/12);
        # aqui só se tira o espaço em volta antes e se escreve o caminho do jeito único (`normalizar_caminho`).
        novo, caminho = tabela_arquivos.separar_novo(a.strip()) if isinstance(a, str) else (False, "")
        normalizados.append((tabela_arquivos.PREFIXO_NOVO if novo else "") + normalizar_caminho(caminho, raiz))
    tags, avisos = tabela_arquivos.etiquetas_do_trabalho(normalizados, raiz, pular_pasta_do_relatorio=False)
    lista = [e for e in dados["erros"]
             if tipo in e["servicos"] and ("TODO" in tags or "TODO" in e["arquivos"] or tags & set(e["arquivos"]))]
    return lista, avisos


def acrescentar(erro: dict, arquivo: Path | str = ARQUIVO_DOS_DADOS) -> None:
    """Acrescenta um erro aos dados, só se a lista inteira continuar passando na conferência.

    Grava num arquivo ao lado e troca de uma vez (`os.replace`): se parar no meio, o arquivo antigo fica inteiro.
    """
    arquivo = Path(arquivo)
    dados = carregar(arquivo)
    dados["erros"].append(erro)
    motivos = conferir(dados)
    if motivos:
        raise DadosInvalidos(motivos)
    temporario = arquivo.with_name(arquivo.name + ".gravando")
    temporario.write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(temporario, arquivo)


def texto_da_proposta(dados: dict) -> str:
    """A proposta das etiquetas para o Samuel (CLAUDE.md §11.13), contada e montada a partir dos dados.

    Só roda sobre dados conferidos (recusa os outros): assim uma etiqueta sem texto nunca vira KeyError aqui.
    """
    motivos = conferir(dados)
    if motivos:
        raise DadosInvalidos(motivos)
    lista = dados["erros"]
    propostas = sum(e["etiquetas"] == "proposta" for e in lista)
    todos_os_tipos = set(TIPOS_DE_SERVICO)
    linhas = [
        "# Onde cada tipo de erro costuma acontecer: proposta para você confirmar",
        "",
        "**Do que se trata.** Esta é a lista dos erros que os agentes e a gerente já cometeram. Ela vem da revisão de "
        "27/11 e dos erros anotados depois, com a data de cada um na fonte.",
        "",
        "- **De onde veio:** o plano da construção, de 30/11, pede que cada erro diga onde costuma "
        "acontecer, e que você confirme essas marcas de uma vez.",
        "- **Para que serve:** antes de cada serviço, um programa vai separar só os erros que podem acontecer naquele "
        "tipo de serviço. Um erro só é cobrado do agente quando o serviço é de um tipo marcado na linha dele e mexe "
        "numa das partes marcadas (ou a linha diz \"em qualquer parte\").",
        "- **Quando passa a valer:** a gerente já pode usar a lista ao escrever cada ordem. A conferência da entrega "
        "vai olhar só esses erros quando a trava das ordens estiver pronta.",
        "- **Você continua no controle:** dá para mudar a marca de um erro depois, a qualquer hora. No programa do "
        "Kaique nada muda.",
        "",
        f"**Situação de agora.** São {len(lista)} tipos de erro; {propostas} estão como proposta, esperando você.",
        "",
        "**O que você escolhe.** (1) Confirmar todas como estão; (2) confirmar e pedir troca em alguma linha "
        "(escreva o número da linha e o que muda); (3) só comentário. Sugestão da gerente: (1).",
        "",
        "| nº | o erro | um exemplo que aconteceu | onde costuma acontecer | em que serviço |",
        "|---|---|---|---|---|",
    ]
    for n, e in enumerate(lista, 1):
        onde = ", ".join(ONDE_EM_PALAVRAS[t] for t in e["arquivos"])
        if set(e["servicos"]) == todos_os_tipos:
            servicos = "em qualquer serviço"
        else:
            servicos = "; ".join(TIPOS_DE_SERVICO[s] for s in e["servicos"])
        linhas.append(f"| {n} | {e['nome']} | {e['exemplo']} | {onde} | {servicos} |")
    linhas += ["", f"Para consulta: a linha N corresponde ao erro de código "
               + ", ".join(f"{n} = {e['codigo']}" for n, e in enumerate(lista, 1)) + "."]
    return "\n".join(linhas) + "\n"


def main(argv: list[str] | None = None) -> int:
    """A linha de comando. Devolve 0 quando deu certo; 1 quando recusou (o motivo vai para a saída de erro)."""
    for fluxo in (sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            try:
                fluxo.reconfigure(encoding="utf-8")
            except (ValueError, OSError):
                pass
    leitor = argparse.ArgumentParser(prog="python -m regras_dos_agentes.erros",
                                     description="A tabela de erros etiquetada (passo 3 da construção).")
    sub = leitor.add_subparsers(dest="comando", required=True)
    sub.add_parser("tipos", help="a lista fechada dos tipos de serviço")
    p_listar = sub.add_parser("listar", help="os erros possíveis de um serviço")
    p_listar.add_argument("--tipo", required=True)
    p_listar.add_argument("--raiz", default=str(RAIZ))
    p_listar.add_argument("arquivos", nargs="*")
    for nome in ("conferir", "proposta"):
        p = sub.add_parser(nome)
        p.add_argument("--dados", default=str(ARQUIVO_DOS_DADOS))
    p_acr = sub.add_parser("acrescentar", help="acrescenta um erro (JSON de um erro), se a conferência passar")
    p_acr.add_argument("erro")
    p_acr.add_argument("--dados", default=str(ARQUIVO_DOS_DADOS))
    args = leitor.parse_args(argv)
    try:
        if args.comando == "tipos":
            for nome, texto in TIPOS_DE_SERVICO.items():
                print(f"{nome}: {texto}")
        elif args.comando == "listar":
            lista, avisos = erros_possiveis(args.arquivos, args.tipo, args.raiz)
            for e in lista:
                print(f"{e['codigo']} — {e['nome']} ({e['etiquetas']})")
            for a in avisos:
                print(f"aviso: {a}")
            print(f"{len(lista)} erros possíveis")
        elif args.comando == "conferir":
            dados = carregar(args.dados)
            print(f"Tudo certo: {len(dados['erros'])} erros, todos com etiqueta; "
                  f"{len(dados.get('trapacas', []))} trapaças, com a etiqueta \"{ETIQUETA_DA_TRAPACA}\".")
        elif args.comando == "proposta":
            print(texto_da_proposta(carregar(args.dados)), end="")
        elif args.comando == "acrescentar":
            try:
                erro = json.loads(args.erro)
            except json.JSONDecodeError as falha:
                raise Recusado(f"o erro não é um JSON válido: {falha}") from falha
            acrescentar(erro, args.dados)
            print(f"Acrescentado: {erro.get('codigo')}")
    except Recusado as recusa:
        print(f"Recusado: {recusa}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
