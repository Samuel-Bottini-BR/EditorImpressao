"""Os alertas: onde o programa avisa que pode ter errado.

E o coracao da ideia do aplicativo. O ScanTailor deixa tudo manual e cansa; o
CamScanner faz tudo sozinho e não avisa nada. Aqui o programa faz sozinho E diz
onde teve dúvida, para o usuario conferir 7 páginas em vez de 500.

Regra de calibragem: num livro bem escaneado, menos de 10% das páginas devem
ser marcadas. Se marcar tudo, o alerta vira ruido e o usuario para de olhar.
"""

from __future__ import annotations

from dataclasses import dataclass

import cv2
import numpy as np

from core import motor_da_pagina
from core.dividir import Lombada
from core.endireitar import ANGULO_SUSPEITO, Inclinacao
from core.filtros import MAGICO_PRO, MELHORAR, PRETO_E_BRANCO
from core.recortar import Recorte

# --- codigos dos alertas ----------------------------------------------------
COR = "cor"
LOMBADA_INCERTA = "lombada_incerta"
NAO_PARECE_DUPLA = "nao_parece_dupla"
MUITO_TORTA = "muito_torta"
ANGULO_SUSPEITO_ = "angulo_suspeito"
EM_BRANCO = "em_branco"
ESCURA_DEMAIS = "escura_demais"
APAGADA_DEMAIS = "apagada_demais"
CORTE_PEGOU_CONTEUDO = "corte_pegou_conteudo"
RESOLUCAO_BAIXA = "resolucao_baixa"
TAMANHO_DIFERENTE = "tamanho_diferente"
DESENHO_OU_ESCRITA = "desenho_ou_escrita"
FOLHA_MENOR_QUE_O_RECORTE = "folha_menor_que_o_recorte"
# Item 1.1 (29/09/2026): a pagina saiu com o fundo tirado (core/camadas.py),
# mas pode ter perdido escrita fraca ou traco fino que so existia no fundo.
# Nao e calculado na analise (tirar o fundo leva ~1 s por pagina): quem poe e
# tira e core.pipeline, quando a pagina e desenhada (previa ou PDF), como o
# DESENHO_OU_ESCRITA. Decisao do Samuel: "pagina duvidosa sai marcada
# 'conferir'."
CONFERIR_FUNDO_TIRADO = "conferir_fundo_tirado"
# Modo Misto, opcoes A e C (05/10/2026): sobrou muita tinta forte fora das
# linhas de texto que o leitor achou (musica, capitular, desenho, anotacao ou
# mancha escura). Conferencia 8 do Samuel, REVISAR: mandar para "Para revisar"
# sozinho? "Sim". Como o CONFERIR_FUNDO_TIRADO, quem poe e tira e
# core.pipeline (_anotar_tinta_forte_fora), quando a pagina e desenhada; o
# limite e core.pipeline.LIMITE_DA_TINTA_FORTE_FORA.
#
# TROCADO em 12/10/2026 pela regra ajustada do "Para revisar" (os codigos logo
# abaixo). Nenhuma pagina ganha mais este aviso; o codigo fica so para o
# projeto salvo antes (core.pipeline tira o aviso antigo ao abrir a
# conferencia) e para os scripts do estudo, que o leem.
TINTA_FORTE_FORA_DO_TEXTO = "tinta_forte_fora_do_texto"
# A regra ajustada do "Para revisar" no "So as letras" (Samuel, rodada 4,
# 08/10/2026, `rv4-resumo`: "Fica assim"; as contas e os limites moram em
# core/revisar.py). Como o aviso que ela troca, quem poe e tira e
# core.pipeline (_acertar_avisos_do_misto), quando a pagina e desenhada: o
# aviso some sozinho quando o problema e resolvido ("quando eu resolver aquele
# problema, o programa ja vai automaticamente ver que eu resolvi?", Samuel,
# rodada 4). Os valores vao para o projeto.json: mudar o TEXTO de um codigo
# faz o aviso salvo virar "Confira esta página." (descrever).
DESENHO_APAGADO = "desenho_apagado"                # sumiu parte de um desenho ou letra grande
FIGURA_ALEM_DA_GRAVURA = "figura_alem_da_gravura"  # a figura passa da gravura achada
FAIXA_NA_BEIRADA = "faixa_na_beirada"              # faixa escura na beirada do resultado
TEXTO_FALHADO = "texto_falhado"                    # o texto sai falhado nos dois jeitos
PAGINA_SEM_CONTEUDO = "pagina_sem_conteudo"        # em branco, ou so a mancha do verso
SO_O_TEXTO_APAGOU = "so_o_texto_apagou"            # o "Guardar só o texto" apagou tinta forte
# "Forca do preto sozinha": o programa escureceu a forca do preto so nesta
# pagina porque o texto saia falhado. Nao entra em AVISOS_DO_SO_AS_LETRAS: vale
# enquanto o reforco estiver valendo (core.pipeline.acertar_aviso_do_reforco).
FORCA_REFORCADA = "forca_reforcada"
# Os avisos que a regra ajustada poe e tira (os unicos em que core.pipeline
# mexe ao desenhar uma pagina no "So as letras").
AVISOS_DO_SO_AS_LETRAS = (DESENHO_APAGADO, SO_O_TEXTO_APAGOU, TEXTO_FALHADO, PAGINA_SEM_CONTEUDO,
                          FIGURA_ALEM_DA_GRAVURA, FAIXA_NA_BEIRADA)
# Item 2.2 (decisoes G4 (b) e C1 do Samuel, 05/10/2026): a conta do endireitar
# do ScanTailor e a do programa discordam mais de 0,3 grau nesta pagina
# (core/endireitar_scantailor.discordam). Quem poe: a analise (na imagem de
# 150 DPI, para a pagina ja abrir em "Para revisar") e core.pipeline quando a
# pagina e desenhada na resolucao do PDF (a medida que vale: poe ou tira,
# como o TINTA_FORTE_FORA_DO_TEXTO). So em livro cuja conta e a do
# ScanTailor, e so com o angulo automatico (o a mao ja foi conferido).
CONTAS_DO_ENDIREITAR_DISCORDAM = "contas_do_endireitar_discordam"
# Item 2.15 (20/10/2026, igual ao ScanTailor: core/paginas_diferentes.py): o
# angulo de endireitar desta pagina se afasta muito do das outras paginas do
# livro (DeviationProvider, coeficiente 1,5 e 1% de fabrica). Quem poe: a
# analise, depois de medir todas as paginas (core.pipeline.analisar). Por
# pagina: nunca vira caracteristica do livro.
ANGULO_DIFERENTE_DAS_OUTRAS = "angulo_diferente_das_outras"
# Item 2.5 (decisao g8-moldura-tinta-fora do Samuel, 13/10/2026: "Só avisa" +
# "ele avisa e da opção e de mudar o corte e mostrar ele alargado com o que foi
# tirado."): no livro com "cortar seguindo o conteudo"
# (Projeto.cortar_pelo_conteudo), o corte do ScanTailor deixou de fora um
# pedaco impresso (moldura atravessada, numero da pagina sozinho no pe).
# Quem poe e tira: core.pipeline, quando a pagina e desenhada
# (_corte_do_livro), como o CONTAS_DO_ENDIREITAR_DISCORDAM.
CORTE_DEIXOU_TINTA_FORA = "corte_deixou_tinta_fora"
# Item 2.5 (decisao g9-pagina-muito-maior, 13/10/2026: "O programa deixa essa
# folha de fora sozinho, e avisa"): a pagina e muito maior que as outras e
# ficou fora da conta do tamanho do livro (sai no tamanho dela). Quem poe e
# tira: core.pipeline (_corte_do_livro e medir_conteudo_do_livro).
PAGINA_MUITO_MAIOR = "pagina_muito_maior"
# Item 2.12 (respostas P1 e P2 do Samuel, 22/10/2026: "B — Proteção" e "B — A
# mesma proteção da pergunta anterior"): o desentortar ligado nesta pagina
# empurrava tinta para fora do corte (Righetti 96: o comeco das linhas sumia)
# ou trazia para dentro o que estava fora do corte (fundo do scanner, sombra,
# pagina vizinha: "pelas margens" no Cursus 176 e na Matematica 65); a pagina
# saiu SEM desentortar. Quem poe e tira: core.pipeline, quando a pagina e
# desenhada (como o CONFERIR_FUNDO_TIRADO). O botao e a opcao C so nesta
# pagina (ConfigPagina.desentortar_aumentar).
DESENTORTAR_SAIU_SEM = "desentortar_saiu_sem"
# Item 2.12, resposta P5 do Samuel (23/10/2026): "C — Aparece sempre, mas
# depois do clique o programa confere de novo...", com o ajuste "Mas o programa
# vai saber sempre que estiver deformada, o aviso deve perguntar e não fazer
# automaticamente." Depois do botao "Desentortar aumentando a página", a pagina
# aumentada ainda saiu deformada pelas medidas da protecao
# (core.desentortar_scantailor.ainda_deformada). A pagina NAO volta sozinha: o
# aviso pergunta. Quem poe e tira: core.pipeline, como o DESENTORTAR_SAIU_SEM.
DESENTORTAR_AINDA_DEFORMADA = "desentortar_ainda_deformada"
# Item 2.4 (g9-pagina-muito-maior, Samuel 14/10/2026: "O programa deixa essa
# folha de fora sozinho, e avisa"): com as margens iguais ligadas, a pagina
# muito maior que as outras (tabela dobravel) ficou fora da conta do tamanho
# do livro. Quem poe e tira: core.pipeline.medir_o_livro_para_as_margens.
FOLHA_MAIOR_FORA_DAS_MARGENS = "folha_maior_fora_das_margens"
# Etapa 5 da obra de 26/10/2026, D-017 (escolha da gerente sobre o G10 do
# Samuel, 05/10/2026: "(b) Avisar e não reduzir - avisar para eu reduzir
# manualmente"): o conteúdo movido ou aumentado na ferramenta "Mover e
# redimensionar" passou da beirada da área branca e PARTE DO QUE ESTÁ
# IMPRESSO fica de fora (o papel em branco da margem não conta). Nada é
# diminuído sozinho. Quem poe e tira: a tela (ferramenta Mover, ao mexer e ao
# chegar a prévia), a conferência por trás do "usar em todas" e o PDF
# (core.pipeline.anotar_o_impresso_de_fora, com core.folha.parte_impressa_de_fora).
IMPRESSO_DE_FORA = "impresso_de_fora"


@dataclass(frozen=True)
class Alerta:
    """O texto que o usuario le e o atalho de correcao que oferecemos."""

    codigo: str
    titulo: str          # nome curto, para agrupar no painel
    mensagem: str        # frase completa, na faixa da pagina
    acao: str | None     # rotulo do botao de sugestao
    correcao: str | None # o que o botao faz (lido pela interface)
    # O SEGUNDO botao do aviso (12/10/2026). Samuel, rodada 4 do "Para
    # revisar": "(a) Botão no aviso" (o conserto rapido vira um botao no
    # proprio aviso) e "Tem que ter um tipo de aviso para cada coisa, e um
    # botão de apagar folha e outro realmente de só mudar para um folha
    # branca." None = o aviso so tem um botao, como sempre.
    outra_acao: str | None = None
    outra_correcao: str | None = None
    # O TERCEIRO botao (13/10/2026): o "está bom assim" dos avisos que ja tem
    # dois botoes de conserto. O verificador achou que "Parece em branco" e
    # "Página sem conteúdo" so ofereciam "Deixar em branco" e "Tirar do livro",
    # os dois destrutivos - e o "Parece em branco" erra (Gladstone 18, que tem
    # titulo). O Samuel pediu "está bom" em todo aviso ("com um motivo
    # individual de uma pagina").
    terceira_acao: str | None = None
    terceira_correcao: str | None = None
    # O motivo de uma ferramenta não ter funcionado, na frase que o Samuel escolheu (D-1193). None = não é aviso de falha
    frase: str | None = None

    @property
    def botoes(self) -> list[tuple[str, str]]:
        """Os botoes do aviso, na ordem: (rotulo, o que faz). O que cada
        "o que faz" quer dizer e lido por ui/tela_conferir.py
        (_aplicar_correcao): "revisar" (esta bom assim: aceita SO este
        motivo), "em_branco" (deixar a pagina em branco), "apagar" (tirar do
        livro), "misto_fora:<jeito>" (trocar o jeito do "So as letras" nesta
        pagina), "desfazer_reforco", "desentortar_aumentando" e
        "desentortar_desfazer_aumento" (item 2.12), e os de sempre ("filtro:",
        "forca:", "nao_dividir", "angulo_zero", "sem_recorte")."""
        pares = [(self.acao, self.correcao), (self.outra_acao, self.outra_correcao),
                 (self.terceira_acao, self.terceira_correcao)]
        return [(rotulo, correcao or "revisar") for rotulo, correcao in pares if rotulo]


# Textos sem "aba" (20/10/2026, junção com o layout aprovado de 14/10, que
# não tem abas; verificador: os avisos ainda diziam "aba Marcar" e "aba
# Bordas"). Onde o aviso mandava à aba Marcar, a frase diz onde fica o que
# usar - decisão do Samuel na `r14-aviso-marcar` (rodada 14 do layout, 20/10:
# "C — Diz onde fica o “letra e traço”"), e as outras frases de marcar no
# mesmo espírito (pedido da gerente, 21/10); o Cortar ganhou o nome da trilha ("Cortar as bordas"), como o
# Endireitar já tinha ("a ferramenta Endireitar"). Teste:
# tests/test_reversao_para_revisar.py.
ALERTAS: dict[str, Alerta] = {
    COR: Alerta(
        COR, "Tem cor",
        "Esta página tem cor - o preto e branco vai perder a ilustração.",
        "usar Mágico pro nesta", "filtro:" + MAGICO_PRO,
    ),
    DESENHO_OU_ESCRITA: Alerta(
        DESENHO_OU_ESCRITA, "Desenho ou escrita?",
        "Não tenho certeza se esta página é desenho ou escrita. Confira: se for "
        "escrita, marque a área e escolha “letra e traço” no painel Propriedades.",
        None, None,
    ),
    # Item 1.1. "está bom assim" so marca a pagina como conferida (o mesmo
    # botao de RESOLUCAO_BAIXA): nao ha conserto automatico a oferecer.
    CONFERIR_FUNDO_TIRADO: Alerta(
        CONFERIR_FUNDO_TIRADO, "Conferir o fundo tirado",
        "Tirei o fundo desta página, e pode ter sumido escrita fraca ou "
        "traço fino junto: confira.",
        "está bom assim", "revisar",
    ),
    # Modo Misto (05/10/2026). "esta bom assim" so marca a pagina como
    # conferida: o conserto e escolher outra opcao do "So as letras" (os tres
    # botoes da aba Filtro) ou marcar a area na aba Marcar.
    TINTA_FORTE_FORA_DO_TEXTO: Alerta(
        TINTA_FORTE_FORA_DO_TEXTO, "Tinta forte fora do texto",
        "Sobrou bastante tinta forte fora do texto que eu achei (pode ser "
        "música, letra grande, desenho ou mancha escura). Confira se ficou certo.",
        "está bom assim", "revisar",
    ),
    # A regra ajustada do "Para revisar" (12/10/2026; ver os codigos no topo).
    # Os nomes curtos sao os motivos da rodada 4 ("desenho apagado", "figura
    # além da gravura achada", "faixa escura na beirada", "texto falhado nos
    # dois jeitos", "página sem conteúdo"). Seguro mudar: os textos (a
    # aparencia e do agente de layout).
    # Os botoes de conserto (Samuel, rodadas 4 e 5): "Trazer de volta nesta
    # página" troca o jeito do "So as letras" SO nesta pagina - para "Guardar
    # tudo" quando o jeito de fabrica apagou um desenho (`rv5-erro-1-desenho`:
    # "eu acho que pode ser a opção 1, mas onde sumiu, tem que aparecer
    # selecionado automaticamente"), para "Guardar a tinta forte" quando foi o
    # "Guardar só o texto" que apagou (`rv5-erro-6-so-texto`: "opção 1, mas
    # aparece marcado"). O lugar marcado vem de core.pipeline.marcas_do_aviso.
    # Os valores depois de "misto_fora:" sao os de core/misto.FORAS_DO_TEXTO.
    DESENHO_APAGADO: Alerta(
        DESENHO_APAGADO, "Desenho apagado",
        "Pode ter sumido parte de um desenho ou de uma letra grande nesta página "
        "(o lugar está marcado em laranja). Confira se ficou certo.",
        "Trazer de volta nesta página", "misto_fora:tudo",
        "está bom assim", "revisar",
    ),
    SO_O_TEXTO_APAGOU: Alerta(
        SO_O_TEXTO_APAGOU, "Sumiu algo no \"Guardar só o texto\"",
        "O \"Guardar só o texto\" apagou bastante tinta forte desta página (pode ser "
        "música, letra grande ou desenho; o lugar está marcado em laranja). "
        "Confira se ficou certo.",
        "Trazer de volta nesta página", "misto_fora:rede",
        "está bom assim", "revisar",
    ),
    # Sem a "forca sozinha" (desligada no livro, ou desfeita na pagina), o
    # conserto rapido e o mesmo, a mao: a forca do preto mais escura.
    TEXTO_FALHADO: Alerta(
        TEXTO_FALHADO, "Texto falhado",
        "O texto desta página sai falhado no preto e branco (letra clara, gasta "
        "ou colorida). Tente a força do preto mais escura, ou marque a linha e "
        "escolha Melhorar ou Mágico pro em “só neste pedaço”, no painel Filtro da página.",
        "usar mais escuro", "forca:mais_escuro",
        "está bom assim", "revisar",
    ),
    # "Forca do preto sozinha" (Samuel, rodada 4, `rv4-erro-4-texto-falhado`:
    # "Força sozinha"): o programa escureceu a forca so nesta pagina; o aviso
    # diz o que foi feito e tem o "Desfazer".
    FORCA_REFORCADA: Alerta(
        FORCA_REFORCADA, "Força do preto escurecida",
        "O texto desta página saía falhado: escureci a força do preto só nela. "
        "Confira se ficou bom.",
        "Desfazer", "desfazer_reforco",
        "está bom assim", "revisar",
    ),
    # (desde 13/10/2026 os dois tem tambem o "está bom assim", como os outros)
    # Um aviso para cada coisa, cada um com os dois botoes (Samuel, rodada 5,
    # `rv5-erro-5-sem-conteudo` e `rv5-em-branco`: "Fica assim"): "Deixar em
    # branco" poe uma folha branca no lugar (a encadernacao nao muda); "Tirar
    # do livro" tira a pagina de vez (as seguintes andam uma casa).
    PAGINA_SEM_CONTEUDO: Alerta(
        PAGINA_SEM_CONTEUDO, "Página sem conteúdo",
        "Esta página parece não ter nada do livro (só a mancha da página de "
        "trás, ou quase nada). Quer deixar em branco ou tirar do livro?",
        "Deixar em branco", "em_branco",
        "Tirar do livro", "apagar",
        "está bom assim", "revisar",
    ),
    FIGURA_ALEM_DA_GRAVURA: Alerta(
        FIGURA_ALEM_DA_GRAVURA, "Figura além da gravura achada",
        "Uma figura parece passar da área que eu achei como gravura, ou a área "
        "pegou uma mancha. Confira as áreas marcadas desta página; o tipo de cada "
        "área (gravura, letra e traço, papel) se escolhe no painel Propriedades.",
        "está bom assim", "revisar",
    ),
    FAIXA_NA_BEIRADA: Alerta(
        FAIXA_NA_BEIRADA, "Faixa escura na beirada",
        "Sobrou uma faixa escura na beirada desta página (fundo do scanner ou "
        "sombra). Confira o corte com a ferramenta Cortar as bordas.",
        "está bom assim", "revisar",
    ),
    # Item 2.2, C1. "está bom assim" so marca a pagina como conferida; a
    # escolha da conta (a do ScanTailor ou a do programa) fica na aba
    # Endireitar, com os dois angulos escritos. Seguro mudar: os textos.
    CONTAS_DO_ENDIREITAR_DISCORDAM: Alerta(
        CONTAS_DO_ENDIREITAR_DISCORDAM, "Endireitar: as contas discordam",
        "A conta do ScanTailor e a do Editor acharam inclinações diferentes "
        "nesta página. Confira com a ferramenta Endireitar e escolha a conta que deixou "
        "o texto reto.",
        "está bom assim", "revisar",
    ),
    # Item 2.5, g8. O botao troca o corte desta pagina pelo corte alargado
    # (core.pipeline.corte_alargado), que passa a valer como corte a mao; da
    # para desfazer. "Mudar o corte" e a ferramenta Cortar, como sempre.
    # Seguro mudar: os textos.
    CORTE_DEIXOU_TINTA_FORA: Alerta(
        CORTE_DEIXOU_TINTA_FORA, "Corte deixou algo de fora",
        "O corte que segue o conteúdo deixou de fora um pedaço impresso desta "
        "página (moldura, título, número da página ou carimbo). Confira: dá para "
        "usar o corte alargado, que pega o que ficou de fora, ou mudar o corte.",
        "usar o corte alargado", "corte_alargado",
    ),
    # Item 2.5, g9. O botao poe a pagina de volta na conta do tamanho do livro
    # (ConfigPagina.alinhar_com_as_outras = True). Como ela sai na impressao
    # ainda e pergunta aberta (g9-folha-maior-impressao). Seguro mudar: os textos.
    PAGINA_MUITO_MAIOR: Alerta(
        PAGINA_MUITO_MAIOR, "Página muito maior",
        "Esta página é bem maior que as outras do livro (uma tabela dobrável, por "
        "exemplo). Ela ficou fora da conta do tamanho do livro e sai no tamanho dela, "
        "para não deixar todas as outras grandes demais.",
        "deixar do tamanho das outras", "alinhar_com_as_outras",
    ),
    # Etapa 5 da obra (D-017). "ver no Mover" leva à ferramenta, onde a parte
    # de fora aparece marcada; o programa nunca diminui sozinho ("avisar para eu
    # reduzir manualmente"). Seguro mudar: os textos. Arriscado: o codigo da
    # correcao (lido por ui/tela_conferir._aplicar_correcao).
    IMPRESSO_DE_FORA: Alerta(
        IMPRESSO_DE_FORA, "Parte do impresso fica de fora",
        "Parte do que está impresso vai ficar de fora da folha. O programa não diminui "
        "sozinho: diminua ou mova no Mover.",
        "ver no Mover", "ver_no_mover",
        outra_acao="está bom assim", outra_correcao="revisar",
    ),
    # Item 2.4. Seguro mudar: os textos.
    FOLHA_MAIOR_FORA_DAS_MARGENS: Alerta(
        FOLHA_MAIOR_FORA_DAS_MARGENS, "Página bem maior que as outras",
        "Esta página é bem maior que as outras (uma tabela dobrável, por exemplo) e "
        "ficou fora da conta das margens iguais: sai do tamanho dela.",
        "está bom assim", "revisar",
    ),
    LOMBADA_INCERTA: Alerta(
        LOMBADA_INCERTA, "Lombada incerta",
        "Não tenho certeza de onde cortar. Confira a linha.",
        "aceitar o corte", "revisar",
    ),
    NAO_PARECE_DUPLA: Alerta(
        NAO_PARECE_DUPLA, "Não parece dupla",
        "Esta folha parece ter uma página só. Confirme se devo dividir.",
        "não dividir esta", "nao_dividir",
    ),
    MUITO_TORTA: Alerta(
        MUITO_TORTA, "Muito torta",
        "Esta página estava bem torta. Veja se ficou certa.",
        "está bom assim", "revisar",
    ),
    ANGULO_SUSPEITO_: Alerta(
        ANGULO_SUSPEITO_, "Alinhamento duvidoso",
        "Não consegui achar o alinhamento do texto direito.",
        "deixar como veio", "angulo_zero",
    ),
    # 12/10/2026: o botao era so "apagar esta página", e apagar tira a pagina
    # da fila e troca frente e verso das seguintes na encadernacao. Agora os
    # dois botoes separados (Samuel, rodada 4, `rv4-em-branco`: "um botão de
    # apagar folha e outro realmente de só mudar para um folha branca").
    EM_BRANCO: Alerta(
        EM_BRANCO, "Parece em branco",
        "Esta página parece estar em branco. Quer deixar em branco ou tirar do livro?",
        "Deixar em branco", "em_branco",
        "Tirar do livro", "apagar",
        "está bom assim", "revisar",
    ),
    ESCURA_DEMAIS: Alerta(
        ESCURA_DEMAIS, "Ficou escura",
        "Ficou muito escura. Tente mais fraco na força do preto.",
        "usar mais fraco", "forca:mais_fraco",
    ),
    APAGADA_DEMAIS: Alerta(
        APAGADA_DEMAIS, "Texto quase sumiu",
        "O texto quase sumiu. Tente mais escuro.",
        "usar mais escuro", "forca:mais_escuro",
    ),
    CORTE_PEGOU_CONTEUDO: Alerta(
        CORTE_PEGOU_CONTEUDO, "Corte encostou no texto",
        "O corte da borda pode ter pegado parte do texto.",
        "não cortar esta", "sem_recorte",
    ),
    RESOLUCAO_BAIXA: Alerta(
        RESOLUCAO_BAIXA, "Qualidade baixa",
        "Esta página foi escaneada em qualidade baixa. O resultado pode não ficar bom.",
        "está bom assim", "revisar",
    ),
    ANGULO_DIFERENTE_DAS_OUTRAS: Alerta(
        ANGULO_DIFERENTE_DAS_OUTRAS, "Inclinação diferente das outras",
        "Esta página foi endireitada num ângulo bem diferente do das outras. Veja se ficou certa.",
        "está bom assim", "revisar",
    ),
    # Item 2.12 (22/10/2026). O botao faz a opcao C so nesta pagina: o mesmo
    # desentortar, com a pagina maior para caber o que ele esticou (le
    # ui/tela_conferir._aplicar_sugestao: "desentortar_aumentando"). Seguro
    # mudar: os textos. Arriscado: o codigo da correcao (a tela le).
    DESENTORTAR_SAIU_SEM: Alerta(
        DESENTORTAR_SAIU_SEM, "Desentortar não usado",
        "O desentortar empurrava o texto para fora da página, ou trazia o fundo "
        "de fora para dentro dela. Por isso a página saiu sem desentortar. Se "
        "quiser, desentorte aumentando a página até caber o texto.",
        "Desentortar aumentando a página", "desentortar_aumentando",
        # juncao de 23/10/2026 (ONDE-PAREI do fase2-itens): o segundo botao,
        # "está bom assim", como os outros avisos do "Para revisar"
        outra_acao="está bom assim", outra_correcao="revisar",
    ),
    # Item 2.12, resposta P5 (23/10/2026). Rotulos provisorios (a gerente
    # passou "A página ainda saiu deformada", "Desfazer" e "Manter assim").
    # "Desfazer" volta a pagina sem desentortar, como antes do clique (le
    # ui/tela_conferir._aplicar_correcao: "desentortar_desfazer_aumento");
    # "Manter assim" e o segundo botao do aviso, no jeito do "Para revisar"
    # (juncao de 23/10/2026): "revisar" = esta bom assim, aceita SO este
    # motivo e a pagina fica aumentada (no ramo dos itens era o "está certo"
    # da faixa com outro nome, campo Alerta.confirmar, que saiu na juncao).
    # Seguro mudar: os textos. Arriscado: o codigo da correcao.
    DESENTORTAR_AINDA_DEFORMADA: Alerta(
        DESENTORTAR_AINDA_DEFORMADA, "A página ainda saiu deformada",
        "Mesmo aumentando a página, o desentortar deixou esta página "
        "deformada. Quer desfazer e voltar a página sem desentortar, como "
        "estava antes, ou manter assim?",
        "Desfazer", "desentortar_desfazer_aumento",
        outra_acao="Manter assim", outra_correcao="revisar",
    ),
    TAMANHO_DIFERENTE: Alerta(
        TAMANHO_DIFERENTE, "Tamanho diferente",
        "Esta folha tem tamanho diferente das outras.",
        "está bom assim", "revisar",
    ),
    # Item 2/4 do teste do Boecio (secao 3a do plano): decisoes 1 e 2 - a
    # folha nunca trava um tamanho pequeno demais, so avisa (aqui, e tambem
    # ao vivo no dialogo "tamanho..." - ver ui/dialogo_tamanho_da_folha.py).
    # Dispara quando ha um `tamanho_folha_cm` escolhido que nao cabe mais o
    # `recorte` atual (por exemplo: o recorte cresceu depois da escolha).
    # Na exportacao o pipeline nunca corta escondido - se nao couber de
    # verdade, o tamanho do recorte prevalece (core/folha.py::compor_na_folha).
    FOLHA_MENOR_QUE_O_RECORTE: Alerta(
        FOLHA_MENOR_QUE_O_RECORTE, "Folha menor que o corte",
        "A folha escolhida é menor que o corte desta página - ele não vai "
        "caber inteiro nela. Ajuste o tamanho da folha ou o corte.",
        "está bom assim", "revisar",
    ),
}


def descrever(codigo: str) -> Alerta:
    """O Alerta completo para um codigo. Codigo desconhecido vira um alerta
    generico ("Confira esta página") em vez de quebrar a interface. O codigo de
    uma ferramenta que falhou (core/motor_da_pagina, "quando uma ferramenta
    falha"; D-1188) leva o nome dela e o motivo."""
    falha = motor_da_pagina.ler_a_falha(codigo)
    if falha is not None:
        nome, frase = falha
        return Alerta(codigo, f"“{nome}” não funcionou", frase, None, None, frase=frase)
    return ALERTAS.get(
        codigo, Alerta(codigo, codigo, "Confira esta página.", None, None)
    )


# --- Problema 5 do plano: "esta página pode não ter processado bem" --------
#
# ESCURA_DEMAIS e APAGADA_DEMAIS já existiam em ALERTAS (texto e botão de
# correção prontos) mas nunca eram disparados por ninguém - achado ao
# procurar onde eles seriam calculados. Esta função é o que faltava: uma
# versão leve, para rodar ao vivo na tela (não é a régua completa do
# avaliar.py, que é um script de desenvolvedor e mede o acervo inteiro
# offline) do mesmo princípio - comparar a fração de tinta do resultado
# contra uma estimativa do original, e avisar se destoou muito.
FRACAO_PRETA_MINIMA = 0.003   # abaixo disso, pouca tinta sobrou - texto sumindo
FRACAO_PRETA_MAXIMA = 0.40    # acima disso, sobrou fundo demais - mancha virou preto
RAZAO_MINIMA_OK = 0.3         # resultado com menos de 30% da tinta esperada
RAZAO_MAXIMA_OK = 3.0         # ou mais de 300% - já é caso pra avisar


def avaliar_preto_e_branco(original: np.ndarray, resultado: np.ndarray) -> str | None:
    """Compara o Preto e branco com o original e devolve um alerta se
    destoou muito, ou None se parece razoável.

    `original` é a página antes do filtro (colorida ou cinza); `resultado`
    é a saída do filtro Preto e branco (0/255, um canal ou três iguais).
    """
    if original is None or resultado is None or resultado.size == 0:
        return None

    cinza_resultado = resultado if resultado.ndim == 2 else resultado[:, :, 0]
    fracao_preta = float((cinza_resultado < 128).mean())

    cinza_original = original if original.ndim == 2 else cv2.cvtColor(
        original, cv2.COLOR_BGR2GRAY)
    _limiar, tinta_esperada = cv2.threshold(
        cinza_original, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    fracao_esperada = float((tinta_esperada > 0).mean())

    if fracao_preta >= FRACAO_PRETA_MAXIMA:
        return ESCURA_DEMAIS
    if fracao_preta <= FRACAO_PRETA_MINIMA and fracao_esperada > FRACAO_PRETA_MINIMA:
        return APAGADA_DEMAIS

    if fracao_esperada > 0.001:
        razao = fracao_preta / fracao_esperada
        if razao >= RAZAO_MAXIMA_OK:
            return ESCURA_DEMAIS
        if razao <= RAZAO_MINIMA_OK:
            return APAGADA_DEMAIS

    return None


# --- limiares (calibrados no livro de teste) --------------------------------

# Cor - todos os valores abaixo saem de medição nos nove livros do acervo,
# não de chute. Ver detectar_cor.
PERCENTIL_DO_PAPEL = 85     # a partir de que brilho um pixel conta como papel
CORRECAO_MAXIMA = 2.5       # teto do desconto da dominante, por canal
SATURACAO_DE_TINTA = 90     # acima disso o pixel e tinta colorida, não mancha
# 2% dos pixels fortemente coloridos. Era 5%, e 5% caia DENTRO da faixa das
# paginas coloridas, nao entre elas: medido no acervo, a estampa colorida da
# pagina 199 do Catecismo da 0,0499 na analise a 150 DPI e 0,0500 medida a
# 300 - decisao na navalha, e ela caiu do lado errado. Numa estampa de pagina
# inteira o aviso nao acendia.
#
# O vao de verdade esta mais abaixo. Medidas nas paginas do acervo:
#
#   texto puro do Boecio        0,009 a 0,017
#   pranchas do Siebmacher      0,006 a 0,015
#   -------- o vao --------
#   folha parda do Pesel        0,026
#   capa de couro do Horas      0,044
#   estampa do Catecismo        0,050
#   rubricacao do Graduale      0,056 a 0,059
#
# 0,02 fica no vao, com folga dos dois lados. E o erro para o lado certo: o
# aviso a mais custa um olhar, e a cor perdida numa miniatura estraga a
# pagina.
FRACAO_COLORIDA_MIN = 0.02
SATURACAO_MEDIA_MIN = 28.0  # rede de segurança para página colorida por inteiro

CONFIANCA_LOMBADA_MIN = 0.5
CONFIANCA_ANGULO_MIN = 0.35

# Pagina em branco: quase nada de tinta depois de binarizar.
FRACAO_TINTA_BRANCA = 0.002

FRACAO_PRETO_ESCURA = 0.40
FRACAO_PRETO_APAGADA = 0.01

DPI_BAIXO = 150
TAMANHO_DIFERENTE_TOLERANCIA = 0.10


def _neutralizar_o_papel(img: np.ndarray) -> np.ndarray:
    """Tira do quadro a cor do PROPRIO papel, antes de procurar cor de tinta.

    Papel envelhecido e amarelo, e amarelo tem saturação alta. Sem tirar isso,
    qualquer livro velho de texto preto e lido como colorido - foi o que
    aconteceu com os nove livros do acervo, inclusive os de texto puro.

    A dominante e medida nos pixels claros (o papel) e descontada dos tres
    canais. O que sobrar de cor depois disso e tinta de verdade.
    """
    from core.filtros import percentil_rapido   # = np.percentile, ate o ultimo bit

    cinza = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    papel = cinza >= percentil_rapido(cinza, PERCENTIL_DO_PAPEL)
    if papel.sum() < 100:
        return img

    medias = [float(img[:, :, c][papel].mean()) for c in range(3)]
    geral = sum(medias) / 3.0
    if geral < 1:
        return img

    if img.dtype == np.uint8 and img.ndim == 3 and img.shape[2] == 3:
        # Regra 6 (30/09/2026): a mesma conta por tabela. Cada canal sai so do
        # valor do proprio ponto (0 a 255) vezes o fator, em float32, cortado e
        # truncado - entao a tabela dos 256 valores, feita com as MESMAS
        # operacoes, da o mesmo resultado ponto por ponto, sem levar a pagina
        # inteira para float.
        canais = []
        for canal in range(3):
            valores = np.arange(256, dtype=np.float32)
            if medias[canal] >= 1:
                fator = geral / medias[canal]
                valores *= min(max(fator, 1 / CORRECAO_MAXIMA), CORRECAO_MAXIMA)
            tabela = np.clip(valores, 0, 255).astype(np.uint8)
            canais.append(cv2.LUT(np.ascontiguousarray(img[:, :, canal]), tabela))
        return cv2.merge(canais)
    saida = img.astype(np.float32)
    for canal in range(3):
        if medias[canal] >= 1:
            fator = geral / medias[canal]
            saida[:, :, canal] *= min(max(fator, 1 / CORRECAO_MAXIMA), CORRECAO_MAXIMA)
    return np.clip(saida, 0, 255).astype(np.uint8)


def detectar_cor(img: np.ndarray) -> tuple[bool, float]:
    """Diz se a página tem TINTA colorida e devolve a saturação corrigida.

    Duas decisões, as duas tiradas de medição no acervo do instituto:

    1. medir depois de neutralizar o papel (ver acima);
    2. contar a FRAÇÃO de pixels fortemente coloridos, não a média. Uma
       iluminura e cor concentrada numa mancha; papel manchado e cor fraca
       espalhada pela folha inteira. A média confunde as duas, a fração não.

    Nos livros medidos: texto puro fica em ~1% de pixels coloridos, xilogravura
    em papel manchado 2-4%, página com rubrica vermelha 3-7%, iluminura 25-36%.
    O limiar fica baixo de proposito: perder a cor de uma miniatura estraga a
    página, enquanto um alerta a mais só custa um olhar.
    """
    if img.ndim == 2:
        return False, 0.0

    limpa = _neutralizar_o_papel(img)
    saturacao = cv2.cvtColor(limpa, cv2.COLOR_BGR2HSV)[:, :, 1]

    media = float(saturacao.mean())
    fracao_forte = float((saturacao > SATURACAO_DE_TINTA).mean())

    tem_cor = fracao_forte >= FRACAO_COLORIDA_MIN or media >= SATURACAO_MEDIA_MIN
    return tem_cor, media


def fracao_de_tinta(img: np.ndarray) -> float:
    """Fracao de pixels escuros. Serve para 'em branco' e 'escura demais'."""
    cinza = img if img.ndim == 2 else cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, binaria = cv2.threshold(cinza, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    return float((binaria > 0).mean())


# "Parece em branco" (conserto de 21/10/2026, bug da Lista de bugs de 08/10:
# o aviso "aparece na Gladstone 18, que tem título, e não aparece no Egenloff
# 12 nem na Rariora 8"). Antes: fração de pontos escuros pelo Otsu abaixo de
# FRACAO_TINTA_BRANCA. Numa página branca com um título pequeno essa fração é
# 0,1% (Gladstone 18: em branco, errado); num verso creme só com o carimbo, o
# Otsu conta o próprio papel (Egenloff 12: 8%, não avisava). Agora: a fração
# de tinta FORTE (mais escura que EM_BRANCO_TOM do tom do papel) no miolo da
# página (sem a faixa EM_BRANCO_BEIRADA de cada lado, onde ficam a borda do
# scanner e a sombra da lombada). Medido nas 87 folhas do estudo do "Para
# revisar" (relatorios/consertos-2026-10-21/dados/em-branco.json): Egenloff
# 12 = 0,012%; Gladstone 18 (título) = 0,13%; toda página com conteúdo, 0,99%
# ou mais. RESSALVA: a Rariora 8 (verso só com o texto da frente aparecendo
# por transparência, espelhado) tem 0,21% e continua sem o aviso: separar a
# transparência do verso da tinta da página é a "mancha do verso", problema
# aberto (CLAUDE.md §9). Seguro mudar: o limite, entre ~0,03% e ~0,1%.
EM_BRANCO_TINTA_FORTE = 0.0005
EM_BRANCO_TOM = 0.5
EM_BRANCO_BEIRADA = 0.08


# A BEIRADA DO LIVRO NÃO É CONTEÚDO (etapa 9c da obra, 26/10/2026; teste do
# Kaique no "La vida eterna"): no livro escaneado aberto, a beirada das folhas
# aparece como linha escura comprida embaixo e do lado da página (o verso em
# branco da folha 5 tem 0,59% de tinta forte, toda nessas duas linhas, e não
# ganhava o aviso). Linha reta comprida - mais de EM_BRANCO_LINHA_COMPRIDA da
# altura ou da largura do miolo, um pouco torta (até EM_BRANCO_LINHA_TORTA da
# menor medida, ~7 pontos a 150 DPI) - sai da conta. Só é procurada quando a
# tinta forte está abaixo de EM_BRANCO_SO_LINHAS_ATE (as páginas com conteúdo
# do estudo têm 0,99% ou mais; acima disso nem se procura: nenhuma conta a
# mais na análise das páginas escritas). Seguro mudar: os três números, para
# mais estreito. Arriscado: EM_BRANCO_LINHA_COMPRIDA pequeno (traço de letra
# grande ou de desenho de traço sairia da conta).
EM_BRANCO_SO_LINHAS_ATE = 0.01
EM_BRANCO_LINHA_COMPRIDA = 0.15
EM_BRANCO_LINHA_TORTA = 0.008


def _sem_as_linhas_compridas(forte: np.ndarray) -> np.ndarray:
    """A máscara da tinta forte sem as linhas retas compridas, deitadas ou em
    pé (a beirada do livro). Cada linha é achada numa cópia engrossada na
    outra direção (para aguentar a linha um pouco torta) e aberta com um
    traço comprido; o que sobra da abertura, um pouco alargado, sai da
    máscara."""
    mascara = forte.astype(np.uint8)
    altura, largura = mascara.shape[:2]
    torta = max(3, int(round(min(altura, largura) * EM_BRANCO_LINHA_TORTA)))
    deitada = cv2.dilate(mascara, np.ones((torta, 1), np.uint8))
    deitada = cv2.morphologyEx(deitada, cv2.MORPH_OPEN, np.ones(
        (1, max(3, int(largura * EM_BRANCO_LINHA_COMPRIDA))), np.uint8))
    em_pe = cv2.dilate(mascara, np.ones((1, torta), np.uint8))
    em_pe = cv2.morphologyEx(em_pe, cv2.MORPH_OPEN, np.ones(
        (max(3, int(altura * EM_BRANCO_LINHA_COMPRIDA)), 1), np.uint8))
    linhas = cv2.dilate(deitada | em_pe, np.ones((3, 3), np.uint8))
    return (mascara > 0) & (linhas == 0)


def parece_em_branco(img: np.ndarray) -> bool:
    """A página quase não tem tinta forte no miolo (ver EM_BRANCO_TINTA_FORTE),
    sem contar a beirada do livro (ver EM_BRANCO_SO_LINHAS_ATE)."""
    cinza = img if img.ndim == 2 else cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    a, l = cinza.shape[:2]
    b = EM_BRANCO_BEIRADA
    miolo = cinza[int(a * b):int(a * (1 - b)), int(l * b):int(l * (1 - b))]
    if miolo.size == 0:
        return False
    papel = float(np.percentile(miolo, 90))
    forte = miolo < EM_BRANCO_TOM * papel
    fracao = float(forte.mean())
    if fracao < EM_BRANCO_TINTA_FORTE:
        return True
    if fracao >= EM_BRANCO_SO_LINHAS_ATE:
        return False
    return float(_sem_as_linhas_compridas(forte).mean()) < EM_BRANCO_TINTA_FORTE


def dpi_estimado(largura_px: int, largura_pt: float) -> float:
    """Quantos pontos por polegada essa página realmente tem."""
    if largura_pt <= 0:
        return 0.0
    return largura_px / (largura_pt / 72.0)


def analisar_folha(
    img: np.ndarray,
    lombada: Lombada,
    inclinacao: Inclinacao,
    recorte: Recorte,
    vai_dividir: bool,
    vai_endireitar: bool,
    vai_cortar: bool,
    dpi_real: float | None = None,
    tamanho_fora_do_padrao: bool = False,
) -> list[str]:
    """Alertas da FOLHA de entrada: corte, ângulo, recorte, tamanho."""
    alertas: list[str] = []

    if vai_dividir:
        if not lombada.e_paisagem:
            alertas.append(NAO_PARECE_DUPLA)
        elif lombada.confianca < CONFIANCA_LOMBADA_MIN or not lombada.centralizada:
            alertas.append(LOMBADA_INCERTA)

    if vai_endireitar:
        if inclinacao.muito_torta:
            alertas.append(MUITO_TORTA)
        elif inclinacao.vale_a_pena and inclinacao.confianca < CONFIANCA_ANGULO_MIN:
            alertas.append(ANGULO_SUSPEITO_)

    if vai_cortar and recorte.encostou_no_conteudo:
        alertas.append(CORTE_PEGOU_CONTEUDO)

    if dpi_real is not None and 0 < dpi_real < DPI_BAIXO:
        alertas.append(RESOLUCAO_BAIXA)

    if tamanho_fora_do_padrao:
        alertas.append(TAMANHO_DIFERENTE)

    return alertas


def analisar_pagina(img: np.ndarray, filtro: str) -> tuple[list[str], bool]:
    """Alertas da PAGINA de saida: cor, em branco, escura ou apagada demais.

    Devolve (alertas, tem_cor).
    """
    alertas: list[str] = []
    tem_cor, _ = detectar_cor(img)

    if parece_em_branco(img):
        alertas.append(EM_BRANCO)
        return alertas, tem_cor  # numa pagina em branco os outros nao fazem sentido

    if tem_cor and filtro == PRETO_E_BRANCO:
        alertas.append(COR)

    return alertas, tem_cor


def analisar_resultado(img_filtrada: np.ndarray, filtro: str) -> list[str]:
    """Alertas que só aparecem DEPOIS de aplicar o filtro.

    Só valem para o preto e branco: e o único filtro em que o texto pode
    literalmente sumir ou a página virar uma mancha preta.
    """
    if filtro != PRETO_E_BRANCO:
        return []

    cinza = img_filtrada if img_filtrada.ndim == 2 else cv2.cvtColor(
        img_filtrada, cv2.COLOR_BGR2GRAY
    )
    fracao_preta = float((cinza < 128).mean())

    if fracao_preta > FRACAO_PRETO_ESCURA:
        return [ESCURA_DEMAIS]
    if fracao_preta < FRACAO_PRETO_APAGADA:
        return [APAGADA_DEMAIS]
    return []


def sugerir_filtro(tem_cor: bool, filtro_padrao: str) -> str:
    """Qual filtro faz sentido para esta página, dado o padrão escolhido."""
    if tem_cor and filtro_padrao == PRETO_E_BRANCO:
        return MAGICO_PRO
    return filtro_padrao


def tamanhos_fora_do_padrao(tamanhos: list[tuple[float, float]]) -> list[bool]:
    """Marca as folhas cujo tamanho destoa das demais.

    Compara com a mediana, não com a média: uma única folha gigante não pode
    arrastar a referência e fazer todo o resto parecer diferente.
    """
    if len(tamanhos) < 3:
        return [False] * len(tamanhos)

    larguras = np.array([t[0] for t in tamanhos], dtype=np.float32)
    alturas = np.array([t[1] for t in tamanhos], dtype=np.float32)
    ref_l, ref_a = float(np.median(larguras)), float(np.median(alturas))
    if ref_l <= 0 or ref_a <= 0:
        return [False] * len(tamanhos)

    fora = (np.abs(larguras - ref_l) / ref_l > TAMANHO_DIFERENTE_TOLERANCIA) | (
        np.abs(alturas - ref_a) / ref_a > TAMANHO_DIFERENTE_TOLERANCIA
    )
    return [bool(v) for v in fora]


# A partir de que fração de páginas um alerta deixa de ser exceção e vira
# característica do livro. Acima disso ele sai das páginas e vira observação.
FRACAO_VIRA_OBSERVACAO = 0.7

# Como cada alerta se lê quando vale para o livro todo, e não para uma página.
OBSERVACOES = {
    NAO_PARECE_DUPLA: "este livro tem uma página por folha, não duas",
    RESOLUCAO_BAIXA: "o livro inteiro foi escaneado em qualidade baixa",
    COR: "o livro inteiro é colorido",
    TAMANHO_DIFERENTE: "as folhas deste livro têm tamanhos variados",
    LOMBADA_INCERTA: "a lombada é difícil de achar neste livro",
    # D-522: com a conta dos 40% ligada (LIMIAR_DO_LIVRO_LIGADO), "quase
    # todas" deixa de ser verdade; a frase e o lugar dela sao da etapa 7
    # (D-521) e de uma decisao do Samuel. Desligada (de fabrica), nada muda.
    EM_BRANCO: "quase todas as páginas parecem estar em branco",
    # Regra ajustada do "Para revisar" (12/10/2026): a faixa em 70% ou mais
    # das paginas vira um aviso so, do livro (Samuel, rodada 4, Camoes 66:
    # "São as linhas pretas: aviso no livro basta"). Esta nao passa por
    # separar_observacoes (a faixa so e medida quando a pagina e desenhada):
    # quem poe e tira e core.pipeline.acertar_faixa_do_livro.
    FAIXA_NA_BEIRADA: "as páginas deste livro têm uma faixa escura na beirada: confira o corte",
}


# D-522 (Central, `pd-versos-em-branco`, 27/10/2026: "Juntar num aviso só do
# livro quando forem muitas"; o NUMERO "muitas" = 40% e escolha da gerente,
# D-014, ainda nao do Samuel): o livro de versos em branco (Egenloff, 49%)
# ganharia UM aviso do livro, e nao um "Parece em branco" por pagina. Os
# outros alertas seguem FRACAO_VIRA_OBSERVACAO. Vale so com o limiar de fabrica
# (quem chama com outro limiar o usa para todos).
# DESLIGADA DE FABRICA (LIMIAR_DO_LIVRO_LIGADO = False; ordem do Samuel de
# 27/10/2026, pela gerente: "os agentes estão mudando coisas que eu já tinha
# definido, é só para fazer o que eu já tinha mandado" - a conta fica pronta,
# sem mudar o que sai hoje, e o numero vai como pergunta para ele). Desligada,
# o "Parece em branco" continua virando aviso do livro so com 70%, como antes.
# Seguro mudar: o numero. Arriscado: ligar sem o "sim" dele; baixar muito (um
# livro com poucas paginas brancas perderia os avisos por pagina, e os botoes
# "Deixar em branco" / "Tirar do livro" de cada uma).
LIMIAR_DO_LIVRO = {EM_BRANCO: 0.40}
LIMIAR_DO_LIVRO_LIGADO = False


def e_observacao_do_livro(observacoes, codigo: str) -> bool:
    """O alerta `codigo` ja e aviso do livro inteiro (a frase dele esta em
    `observacoes`, as Projeto.observacoes)? Barato."""
    return OBSERVACOES.get(codigo) in list(observacoes or [])


def separar_observacoes(
    listas_de_alertas: list[list[str]], limiar: float = FRACAO_VIRA_OBSERVACAO
) -> tuple[list[str], set[str]]:
    """Tira das páginas os alertas que valem para o livro inteiro.

    Marcar 500 páginas porque TODAS são coloridas não ajuda ninguém: o usuário
    não vai conferir uma a uma, e o contador perde o sentido justamente onde
    deveria servir. Um fato do livro inteiro se diz uma vez só.

    Com o limiar de fábrica e LIMIAR_DO_LIVRO_LIGADO, cada código pode ter o
    seu (LIMIAR_DO_LIVRO; o "Parece em branco" a partir de 40%, D-522;
    desligado de fábrica).

    Devolve (observações em português, códigos que devem sair das páginas).
    """
    total = len(listas_de_alertas)
    if total < 4:      # livro curto demais para tirar conclusão
        return [], set()

    contagem: dict[str, int] = {}
    for alertas in listas_de_alertas:
        for codigo in set(alertas):
            contagem[codigo] = contagem.get(codigo, 0) + 1

    observacoes: list[str] = []
    para_remover: set[str] = set()
    for codigo, quantas in sorted(contagem.items(), key=lambda kv: -kv[1]):
        do_codigo = (LIMIAR_DO_LIVRO.get(codigo, limiar)
                     if LIMIAR_DO_LIVRO_LIGADO and limiar == FRACAO_VIRA_OBSERVACAO
                     else limiar)
        if quantas / total < do_codigo or codigo not in OBSERVACOES:
            continue
        para_remover.add(codigo)
        observacoes.append(OBSERVACOES[codigo])

    return observacoes, para_remover


def agrupar_por_tipo(
    itens: list[tuple[int, list[str]]]
) -> dict[str, list[int]]:
    """Monta o painel 'Páginas para revisar', agrupado por tipo de alerta.

    itens e uma lista de (numero_da_pagina, codigos_de_alerta).
    """
    grupos: dict[str, list[int]] = {}
    for numero, codigos in itens:
        for codigo in codigos:
            grupos.setdefault(codigo, []).append(numero)
    return grupos
