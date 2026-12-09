"""A tabela "arquivos que o trabalho mexe → etiquetas das regras" (D-784; veio do esboço da proposta das regras).

Palavras do Samuel (D-784, 18/11): "ok, mas como vai saber que regras enviar para o agente?" · "ok". A resposta é esta
tabela, montada por programa, não pela memória da gerente.

Regras:
  1. Um arquivo recebe as etiquetas de TODAS as linhas cujo padrão casa com ele (não só a primeira).
  2. Linha de reserva (`RESERVA`: `core/*`, `*.md`, `docs/plano/*`, `teste_*.py`, `relatorios/*`) só vale quando
     nenhuma linha mais própria casou: assim `core/windows.py` é só Windows, e `core/filtros.py` é imagem.
  3. Além do nome, o conteúdo: se o arquivo fala com o Windows (a lista do porteiro, `fala_com_o_windows`), ganha WIN,
     mesmo que a tabela não diga. Arquivo novo (sem conteúdo ainda) que só cai numa linha de reserva recebe todas.
  4. Arquivo que não casa com nenhuma linha recebe TODAS as etiquetas e a gerente é avisada (a tabela está atrasada).
     Um teste (`tests/test_conferencias_pacote.py`) cobra que todo arquivo do git tem linha.

Linhas novas do plano da parte do Windows (plano-v3, 19/11): o mostrador da troca (peça 11), os testes do publicar
(passo 2), as janelas de prova e o servidor das versões de prova (peça 10; o nome do arquivo ainda não existe, então o
padrão pega qualquer nome com "janela_de_prova" ou "servidor_das_versoes"), e os arquivos do próprio passo 0 (o pacote,
o gancho, as provas do porteiro e a lista de exceções), mais a pasta `.github/` que o teste do GitHub põe na cópia.

Seguro mexer: acrescentar linha. Arriscado: tirar linha ou etiqueta (o agente deixa de receber regra que precisa).
"""

import re
from fnmatch import fnmatch
from pathlib import Path

from . import conversa_com_o_git as git
from .porteiro import CONVERSA_COM_O_WINDOWS

# (padrão, etiquetas, por quê) — padrões no jeito do fnmatch, com "/" mesmo no Windows.
TABELA = [
    # --- Windows, instalador, atualizador, publicar, testes à distância ---
    ("core/windows.py", ["WIN"], "o porteiro do Windows (arquivo novo do plano da parte do Windows)"),
    ("core/_testes_a_distancia_windows.py", ["WIN"], "pede licença ao Windows"),
    ("core/testes_a_distancia.py", ["WIN"], "planos de comandos do ligar, desligar e desfazer"),
    ("atualizacao.py", ["WIN"], "atualizador, ajudante, tarefas do Windows, desinstalar"),
    ("publicar_versao_kaique.py", ["WIN"], "publicar no GitHub com o Velopack"),
    ("empacotar.py", ["WIN"], "monta o pacote do Velopack e o instalador"),
    ("empacotar_teste_velocidade.py", ["WIN", "TESTE"], "empacota a medida de velocidade"),
    ("instalador.iss", ["WIN"], "instalador antigo (Inno Setup)"),
    ("assinatura.py", ["WIN"], "assinatura da versão para o Kaique"),
    ("versao.py", ["WIN"], "número da versão e nome do pacote (lugar único)"),
    ("montar_motor_kraken.py", ["WIN", "IMG"], "monta o Python à parte do Kraken"),
    ("motor_kraken/*", ["WIN", "IMG"], "o motor do Kraken"),
    ("main.py", ["TELA", "WIN"], "o começo do programa: primeira abertura, troca antes de abrir"),
    ("ui/aviso_de_atualizacao.py", ["TELA", "WIN"], "aviso de versão nova"),
    ("ui/testes_a_distancia_ui.py", ["TELA", "WIN"], "janela da senha dos testes à distância"),
    ("ui/tela_configuracoes.py", ["TELA", "WIN"], "Configurações, inclusive os testes à distância"),
    ("ui/tela_de_carregamento.py", ["TELA", "WIN"], "abre processo à parte (o brasão)"),
    ("compilar_*.py", ["IMG", "WIN"], "compila DLL do ScanTailor (chama o compilador)"),
    ("core/nativo/*", ["IMG", "WIN"], "DLLs compiladas: peça de fora"),
    ("core/paginas_em_outro_processo.py", ["IMG", "WIN"], "lança processo à parte"),
    ("core/ocr_*.py", ["IMG", "WIN"], "chama programas de fora (Tesseract, Kraken)"),
    ("ui/mostrador_da_troca.py", ["TELA", "WIN"], "o mostrador da troca de versão (plano-v3, peça 11)"),
    ("*janela_de_prova*", ["WIN", "TESTE"], "as janelas de prova do plano da parte do Windows (plano-v3, peça 10a)"),
    ("*servidor_das_versoes*", ["WIN", "TESTE"], "o servidor das versões de prova (plano-v3, peça 10b)"),
    # --- tela ---
    ("ui/*", ["TELA"], "telas"),
    ("ui/widgets/*", ["TELA"], "peças de tela"),
    ("atalhos.py", ["TELA"], "registro único dos atalhos de teclado"),
    ("brasao.py", ["TELA"], "medidas do brasão"),
    ("gerar_brasao.py", ["TELA"], "desenha o ícone e o giro"),
    ("recursos/*", ["TELA"], "imagens do programa"),
    ("arte/*", ["TELA"], "arte do brasão"),
    # --- processamento e imagem ---
    ("core/*", ["IMG"], "processamento do livro (o que não estiver acima)"),
    ("modelos.py", ["IMG", "TELA"], "modelo de dados: ConfigFolha e ConfigPagina (mexer pede pergunta, §6)"),
    ("projetos.py", ["IMG", "WIN"], "projetos salvos em %LOCALAPPDATA%"),
    ("historico.py", ["IMG", "TELA"], "lista de projetos da tela de início"),
    ("historico_acoes.py", ["IMG", "TELA"], "desfazer e refazer (mexer pede pergunta, §6)"),
    ("configuracoes.py", ["TELA", "WIN"], "preferências; hoje também marcas do atualizador"),
    ("registro.py", ["TODO"], "arquivo de log"),
    ("avaliar.py", ["IMG", "TESTE"], "a régua dos filtros"),
    ("avaliar_selecao.py", ["IMG", "TESTE"], "a régua da seleção"),
    ("montar_misto.py", ["IMG"], "monta o Misto"),
    ("rodada_*.py", ["IMG", "TESTE", "PERG"], "rodadas de comparação para o Samuel"),
    ("conferir_gravura_scantailor.py", ["IMG", "TESTE"], "confere a gravura contra o ScanTailor"),
    ("gabarito/*", ["IMG", "TESTE"], "páginas fixas de conferência (fora do git; junções!)"),
    ("terceiros/*", ["IMG", "PESQ"], "código de fora (ScanTailor): ler a licença"),
    # --- conferência e relatórios para o Samuel ---
    ("conferencia.py", ["IMG", "PERG"], "página de antes/depois"),
    ("conferir.py", ["IMG", "PERG"], "conferir amostras falando"),
    ("montar_para_conferir.py", ["IMG", "PERG"], "relatorios/para-conferir.html"),
    ("gerar_prints.py", ["IMG", "PERG"], "prints para o Samuel"),
    ("relatorio.py", ["PERG"], "grava os três formatos"),
    ("docs/plano/central/*", ["PERG", "GER"], "fonte da Central (só a gerente grava)"),
    ("docs/plano/para_a_*.py", ["PERG", "GER"], "scripts que alimentam as páginas"),
    # --- testes ---
    ("tests/*", ["TESTE"], "testes de máquina"),
    ("tests/conftest.py", ["TESTE", "TODO"], "vale para todos os testes: avisar a gerente"),
    ("tests/test_decisoes*.py", ["TESTE"], "provas das decisões (D-605: teste antigo não muda)"),
    ("tests/*atualizacao*", ["TESTE", "WIN"], ""),
    ("tests/*ajudante*", ["TESTE", "WIN"], ""),
    ("tests/*desinstalar*", ["TESTE", "WIN"], ""),
    ("tests/*testes_a_distancia*", ["TESTE", "WIN"], ""),
    ("tests/*empacotar*", ["TESTE", "WIN"], ""),
    ("tests/*assinatura*", ["TESTE", "WIN"], ""),
    ("tests/*nome_do_pacote*", ["TESTE", "WIN"], ""),
    ("tests/*windows*", ["TESTE", "WIN"], ""),
    ("tests/*publicar*", ["TESTE", "WIN"], "testes do publicar (plano-v3, passo 2)"),
    ("tests/test_conferencias_*", ["TESTE", "GER"], "as provas do porteiro (D-791)"),
    ("tests/conferencias_excecoes.json", ["TESTE", "GER"],
     "a lista de exceções: só diminui; item novo só com o 'sim' do Samuel, pela gerente (D-791)"),
    ("tests/*na_tela*", ["TESTE", "TELA"], ""),
    ("tests/*tela*", ["TESTE", "TELA"], ""),
    ("tests/*botoes*", ["TESTE", "TELA"], ""),
    ("tests/*menu*", ["TESTE", "TELA"], ""),
    ("tests/*paineis*", ["TESTE", "TELA"], ""),
    ("tests/*janela*", ["TESTE", "TELA"], ""),
    ("tests/promessas/*", ["TESTE", "TELA"], "promessas dos botões (D-010)"),
    ("teste_botoes.py", ["TESTE", "TELA"], "clica em botões de verdade"),
    ("teste_interface.py", ["TESTE", "TELA"], "dirige a lógica da tela"),
    ("teste_velocidade.py", ["TESTE", "IMG"], "medida de velocidade"),
    ("teste_*.py", ["TESTE", "IMG"], "testes soltos da raiz (geram relatório e imagem)"),
    ("rodar_suite_por_arquivo.py", ["TESTE"], "roda a suíte um arquivo por vez"),
    ("pasta_de_dados_dos_scripts.py", ["TESTE"], "pasta de dados dos scripts de teste"),
    ("requirements.txt", ["TODO", "PESQ"], "trocar ou acrescentar biblioteca pede pergunta (§6)"),
    ("requirements-dev.txt", ["TESTE", "GER"], "bibliotecas só do desenvolvimento, nunca do programa (a Jedi, D-1015)"),
    # --- o pacote de regras, o porteiro e os testes no GitHub ---
    ("regras_dos_agentes/*", ["TESTE", "GER"], "o pacote de regras, o porteiro e o formulário (D-784, D-791, D-792)"),
    ("ganchos/*", ["TESTE", "GIT", "GER"], "a conferência antes do commit (a gerente liga, core.hooksPath)"),
    (".github/*", ["TESTE", "GIT"], "os testes no GitHub (a pasta vem do ramo dos testes e entra na cópia testada)"),
    # --- regras, plano, memória, git ---
    (".claude/agents/*", ["GER"], "regras dos agentes: só com o 'sim' do Samuel"),
    (".claude/skills/*", ["GER"], "skills do projeto"),
    (".claude/*", ["GER"], "outros arquivos do Claude Code (ex.: m.txt, settings)"),
    ("CLAUDE.md", ["GER"], "regras: só com o 'sim' do Samuel"),
    ("docs/plano/DECISOES.md", ["GER"], "o Livro: só a gerente escreve"),
    ("docs/plano/PLANO-DEFINITIVO.md", ["GER"], "o plano: só o Samuel muda"),
    ("docs/plano/*", ["GER", "PERG"], "plano e estado"),
    ("docs/pesquisa/*", ["PESQ"], "pesquisas"),
    ("memoria/*", ["GIT"], "memória do projeto (conferir_memoria.py depois)"),
    ("historico/*", ["GIT", "GER"], "handoff: só com pedido do Samuel"),
    ("velhos/*", ["GIT"], "histórico"),
    ("relatorios/*", ["PERG"], "relatórios (três formatos)"),
    ("ONDE-PAREI.md", ["GIT"], ""),
    ("PEDIDOS.md", ["GER"], "histórico desde 24/09"),
    ("PLANO-RETOMADA.md", ["GER"], "histórico"),
    ("LEIAME.md", ["GIT"], ""),
    (".gitignore", ["GIT", "GER"], "nunca desfazer sem avisar"),
    ("*.md", ["PERG"], "documento solto"),
]

# Palavras que, no conteúdo do arquivo, mostram conversa com o Windows ou com programa de fora: a lista do porteiro
# (`porteiro.PALAVRAS_DO_WINDOWS`, a única; achado 13 de quem tentou quebrar) mais as de qualquer programa de fora
# (rodar processo, a rede, o Velopack), que dão a etiqueta mas não são erro do porteiro.
PROGRAMA_DE_FORA = re.compile(r"\bsubprocess\b|\bctypes\b|\burllib\b|\brequests\.|\bvelopack\b|CreateProcess", re.I)


def fala_com_o_windows(texto: str) -> bool:
    """O texto tem conversa com o Windows (a lista do porteiro) ou com programa de fora?"""
    return bool(CONVERSA_COM_O_WINDOWS.search(texto) or PROGRAMA_DE_FORA.search(texto))

# Linhas "de reserva": só valem se nenhuma linha mais própria casou.
RESERVA = {"core/*", "*.md", "docs/plano/*", "teste_*.py", "relatorios/*"}

TODAS = ["TODO", "TELA", "WIN", "IMG", "PERG", "TESTE", "GIT", "PESQ"]

# O prefixo que marca arquivo novo na lista de arquivos de um trabalho ("novo:core/x.py"). Escrito só aqui.
PREFIXO_NOVO = "novo:"


def separar_novo(entrada: str) -> tuple[bool, str]:
    """Lê o prefixo de arquivo novo de uma entrada da lista: (é novo?, o caminho sem o prefixo).

    A única leitura do prefixo (conferência do passo 3, volta 2, achado 3, 01/12/2026: havia duas, uma em `erros.py`
    sem ligar para maiúscula e esta, só minúscula). Aceita "novo:", "NOVO:", "Novo:"...; o caminho depois do prefixo
    fica como foi escrito, e espaço antes do prefixo não é tirado aqui (quem quer tirar, tira antes de chamar).
    Seguro: para entrada sem prefixo ou com "novo:" minúsculo, o resultado é o mesmo do `startswith("novo:")` antigo
    (o pacote de regras não muda; `tests/test_erros.py` confere). Arriscado: aceitar mais coisas como prefixo (ex.:
    "new:"), porque mudaria o pacote de entradas que hoje caem no lado seguro.
    Ainda leem o prefixo por conta própria, fora deste passo: `pedido.Pedido.bloco`, `pedido.coberto` e
    `montar_pacote` (lugares da lista de exceções); pendência dita no ONDE-PAREI do passo 3, volta 3.
    """
    if entrada[:len(PREFIXO_NOVO)].casefold() == PREFIXO_NOVO:
        return True, entrada[len(PREFIXO_NOVO):]
    return False, entrada


def etiquetas_do_arquivo(caminho: str, conteudo: str = "") -> tuple[set, list]:
    """As etiquetas de um arquivo e as linhas da tabela que casaram. Sem linha nenhuma: todas, e aviso."""
    caminho = caminho.replace("\\", "/")
    especificas = [(p, t) for p, t, _ in TABELA if p not in RESERVA and fnmatch(caminho, p)]
    reserva = [(p, t) for p, t, _ in TABELA if p in RESERVA and fnmatch(caminho, p)]
    # A linha de reserva (ex.: "core/*") só vale quando nenhuma linha própria casou: assim core/windows.py é só
    # Windows, e não Windows + imagem.
    casou = especificas or reserva
    tags = {t for _, ts in casou for t in ts}
    if fala_com_o_windows(conteudo):
        tags.add("WIN")
    if not casou:
        return set(TODAS), []
    return tags, [p for p, _ in casou]


def sem_linha(caminhos) -> list[str]:
    """Os arquivos que nenhuma linha da tabela pega (a tabela está atrasada para eles)."""
    return [c for c in caminhos if not etiquetas_do_arquivo(c)[1]]


def etiquetas_do_trabalho(arquivos: list[str], raiz: Path | str,
                          pular_pasta_do_relatorio: bool = True) -> tuple[set, list[str]]:
    """As etiquetas de um trabalho (a lista de arquivos do pedido) e os avisos de arquivo fora da tabela.

    Arquivo novo vem com "novo:" na frente, com ou sem maiúscula (`separar_novo`; não há conteúdo para ler ainda).
    Uma pasta (termina em "/") vale por todos os arquivos que o git conhece nela; pasta nova vale pelo próprio nome. A pasta de relatório do próprio trabalho
    (`relatorios/<trabalho>/`) não dá etiqueta: todo trabalho tem uma. O lugar único dessa conta: o montador do
    pacote, o formulário da entrega e a tabela de erros (`erros.py`) chamam esta função.

    `pular_pasta_do_relatorio` (padrão True, o jeito do pacote de regras): com False, a pasta do relatório conta como
    qualquer pasta. A tabela de erros usa False, porque nela a pasta do relatório é muitas vezes o serviço inteiro
    (pergunta, investigação) e pular apagava os erros de pergunta (conferência do passo 3, 01/12/2026). Arriscado:
    mudar o padrão (o pacote de regras passaria a receber as regras de pergunta em todo trabalho).

    Arquivo que ainda não existe não tem conteúdo para ler, então vale só o nome, pela tabela (achado N8 da segunda
    volta de quem quebrou: pelo título do pedido, "desinstalar limpo" ou "publicar" não davam a etiqueta). Se o
    arquivo novo só cai numa linha de reserva (ex.: `core/*`), ele recebe TODAS as regras e a gerente é avisada para
    pôr a linha dele na tabela (o lado seguro: pacote grande, nunca pequeno demais).
    """
    raiz = Path(raiz)
    tags: set = set()
    avisos: list[str] = []
    conhecidos: list[str] | None = None
    for a in arquivos:
        novo, caminho = separar_novo(a)       # a única leitura do prefixo (com ou sem maiúscula)
        caminho = caminho.replace("\\", "/")
        if pular_pasta_do_relatorio and caminho.endswith("/") and caminho.startswith("relatorios/"):
            continue      # a pasta do relatório do próprio trabalho não conta (todo trabalho tem uma; proposta §3)
        alvos = [caminho]
        if caminho.endswith("/"):
            if conhecidos is None:
                conhecidos = git.arquivos_do_git(raiz)
            # Pasta que o git ainda não conhece (nova): vale como um arquivo qualquer dentro dela.
            alvos = [c for c in conhecidos if c.startswith(caminho)] or [caminho + "arquivo_novo"]
        for alvo in alvos:
            arquivo = raiz / alvo
            existe = not novo and arquivo.is_file()
            conteudo = arquivo.read_text(encoding="utf-8", errors="replace") if existe else ""
            t, casou = etiquetas_do_arquivo(alvo, conteudo)
            if not existe and casou and all(p in RESERVA for p in casou):
                t = set(TODAS)
                avisos.append(f"{alvo} é novo e só cai na linha de reserva ({', '.join(casou)}): recebe todas as regras; "
                              "a gerente põe a linha dele na tabela")
            if not casou:
                avisos.append(f"{alvo} não está na tabela: recebe todas as regras e a gerente é avisada")
            tags |= t
    tags.add("GIT")      # todo trabalho faz commit no seu ramo
    return tags, sorted(set(avisos))
