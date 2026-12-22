"""Conferencia da segunda parte da previa (verificador, 22/12/2026), item 2.

Poe de proposito um defeito numa COPIA do programa, fora da pasta do projeto (o
rascunho da conversa: as copias `novo` = dfdc6e19 e `velho` = 85fd74e6, tiradas com
`git archive`, com uma copia da pasta de modelos), roda os testes de UM arquivo de
teste nessa copia e volta o arquivo mexido como estava. Nada da pasta do projeto e
mexido: so a saida (um .txt) e gravada aqui.

Uso: python mutar.py <pasta_do_rascunho> <saida.txt> [id ...]
Sem ids: roda todos, na ordem da lista MUTACOES.

Cada mutacao: (id, copia, [(arquivo, trecho_de_antes, trecho_de_depois)], arquivo_de_teste,
               expressao -k, o defeito em uma frase). Sem trocas = a rodada sem defeito.
O trecho de antes tem de aparecer UMA vez so no arquivo; senao a mutacao nao roda e a saida
diz por que (nunca troca no lugar errado).
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
import time
from pathlib import Path

RASCUNHO = Path(sys.argv[1])
SAIDA = Path(sys.argv[2])
QUAIS = set(sys.argv[3:])
PY = r"D:\programas\EditorImpressao\.venv\Scripts\python.exe"

T_FTC = "tests/test_filtros_tela_cheia.py"
T_TF = "tests/test_tirar_fundo_no_programa.py"
T_VCF = "tests/test_decisoes_automatico_ver_como_fica.py"
T_MAR = "tests/test_decisoes_automatico_margens_no_depois.py"
T_MIS = "tests/test_misto_consertos.py"
T_DIV = "tests/test_decisoes_previa_dividida.py"
T_GRA = "tests/test_decisoes_gravura_a_mao.py"
T_QUA = "tests/test_decisoes_quadrados_brancos.py"

K_FTC = "test_a_pagina_da_tela_cheia_e_a_que_sai or test_ajuste_mexido_mostra_a_pagina_como_sai"
K_TF = "test_cartao_mostra_o_fundo_tirado_de_verdade or test_ampliada_tem_o_filtro_e_o_comparar_de_verdade"
K_VCF_A = ("test_d577_o_depois_bate_com_o_rodar_de_verdade or "
           "test_d577_comparar_na_tela_cheia_mostra_o_livro_e_o_depois_lado_a_lado")
K_VCF_D = ("test_d577_sem_etapa_marcada_o_depois_e_o_antes or "
           "test_d577_marcar_uma_opcao_muda_o_depois_e_desmarcar_volta or "
           "test_d577_resultado_velho_nunca_cobre_o_novo")
K_VCF = K_VCF_A + " or " + K_VCF_D
K_MAR = ("test_margens_iguais_marcadas_aparecem_no_depois_como_no_pdf or "
         "test_como_esta_no_livro_com_as_margens_ligadas_sai_com_elas")
K_MIS = ("test_cartao_pb_do_misto_chega_de_uma_tarefa_de_fundo or test_cartao_pb_com_so_as_letras_vem_do_programa or "
         "test_cartao_pb_sem_so_as_letras_continua_o_filtro_puro or "
         "test_cartao_pb_com_a_pagina_ja_no_preto_e_branco_e_a_previa")
K_DIV = ("test_d614_com_dividir_o_depois_e_uma_pagina_e_as_setas_andam_pelas_paginas or "
         "test_d614_tela_cheia_e_comparar_mostram_a_mesma_metade")
K_GRA = ("test_d659_a_so_nesta_com_respeitar_a_gravura_e_respeitada_e_so_ela_e_procurada or "
         "test_d659_d_aplicar_em_procura_so_nas_paginas_alcancadas")
K_QUA = "test_d668_aplicar_em_procura_so_nas_paginas_alcancadas"

# --- os trechos ---------------------------------------------------------------------------------
TC_IMAGEM = ("        if not self._mexido(filtro):\n"
             "            return conferir.previas.pegar_com_filtro(indice, DPI_DA_TELA_CHEIA, filtro)")
TC_IMAGEM_MUT = ("        if True:   # DEFEITO POSTO: o que foi mexido na tela cheia nao vale\n"
                 "            return conferir.previas.pegar_com_filtro(indice, DPI_DA_TELA_CHEIA, filtro)")
TC_OPCOES = "    campos = dict(opcoes)\n"
TC_OPCOES_MUT = "    campos = dict(opcoes)\n    campos.setdefault('reduzir_cores', False)   # DEFEITO POSTO\n"

N_CARTOES = "amostra = self.previas.pegar_com_filtro(self.indice_pagina, DPI_AMOSTRA_DOS_CARTOES, chave)"
N_CARTOES_SEM_FUNDO = ("amostra = self.previas.pegar_com_filtro(self.indice_pagina, DPI_AMOSTRA_DOS_CARTOES, "
                       "('original' if chave == 'tirar_fundo' else chave))   # DEFEITO POSTO")
N_CARTOES_VIZINHA = (N_CARTOES + "\n            self.previas.pegar_com_filtro(self.indice_pagina + 1, "
                     "DPI_AMOSTRA_DOS_CARTOES, chave)   # DEFEITO POSTO: pede tambem a vizinha")
V_CARTAO_SEM_FUNDO = "self.indice_pagina, DPI_CARTAO_SEM_FUNDO, TIRAR_FUNDO)\n        cartao.definir_amostra"
V_CARTAO_SEM_FUNDO_MUT = "self.indice_pagina, DPI_CARTAO_SEM_FUNDO, 'original')\n        cartao.definir_amostra"

N_AMPL = "        outro = self.combo_comparar.currentData()\n"
N_AMPL_MUT = N_AMPL + "        outro = 'original' if outro == 'tirar_fundo' else outro   # DEFEITO POSTO\n"
V_AMPL = "        if outro == TIRAR_FUNDO and self.projeto.limpar:"
V_AMPL_MUT = "        if False:   # DEFEITO POSTO"

N_DEPOIS = "        img, _ = P.desenhar_para_mostrar(doc, copia, nova, dpi)"
V_DEPOIS = "        img, _ = P.renderizar_pagina(doc, copia, nova, dpi=dpi)"


def _com_filtro(linha: str, filtro: str) -> str:
    return linha.replace("copia, nova,", f"copia, __import__('dataclasses').replace(nova, filtro='{filtro}'),")


CORTE = ("\n        _h, _w = img.shape[:2]; img = __import__('cv2').resize("
         "img[_h // 20:_h - _h // 20, _w // 20:_w - _w // 20], (_w, _h))   # DEFEITO POSTO: cortado 5%")
OUTRA = "copia.paginas[(copia.paginas.index(nova) - 1) % len(copia.paginas)]"
APENDE = "        imagens.append(como_sai_na_tela(img, copia, nova, dpi))\n    return imagens"
APENDE_SEM_MARGENS = "        imagens.append(img)   # DEFEITO POSTO: sem as margens\n    return imagens"
METADES_IGUAIS = ("        imagens.append(como_sai_na_tela(img, copia, nova, dpi))\n"
                  "    return [imagens[0]] * len(imagens)   # DEFEITO POSTO: as metades iguais")
N_COMO_ESTA = "    img, _ = desenhar_para_mostrar(doc, copia, pagina, dpi)\n    return como_sai_na_tela(img, copia, pagina, dpi)"
V_COMO_ESTA = "    img, _ = renderizar_pagina(doc, copia, pagina, dpi=dpi)\n    return como_sai_na_tela(img, copia, pagina, dpi)"
GUARDA = "        if chave == self._querida:"
GUARDA_MUT = "        if True:   # DEFEITO POSTO: resultado velho cobre o novo"

N_MOSTRAR = "    dpi = int(projeto.qualidade_dpi)\n    if filtro is None:"
N_MOSTRAR_PEQUENO = "    dpi = int(dpi_da_tela)   # DEFEITO POSTO: desenho pequeno\n    if filtro is None:"
N_FILA = ("img, _ = renderizar_com_filtro(doc, projeto, pagina, pedido.filtro, dpi=self.dpi_do_desenho)\n"
          "                return _Desenho(diminuir(img, self.dpi_do_desenho, self.dpi))")
N_FILA_PEQUENO = ("img, _ = renderizar_com_filtro(doc, projeto, pagina, pedido.filtro, dpi=self.dpi)\n"
                  "                return _Desenho(img)   # DEFEITO POSTO: desenho pequeno")
N_FILA_PB_OUTRO = N_FILA.replace("pedido.filtro, dpi", "('melhorar' if pedido.filtro == 'preto_e_branco' "
                                                       "else pedido.filtro), dpi")
N_FILA_INICIO = "                with usando(pedido.guardados, lambda: pedido.valendo):\n                    img, _ = renderizar_com_filtro("


def _misto(valor: bool) -> str:
    return ("                projeto = __import__('copy').copy(projeto); "
            f"projeto.misto_so_as_letras = {valor}   # DEFEITO POSTO\n" + N_FILA_INICIO)


N_FILA_MARCA = ("img, _ = renderizar_com_filtro(doc, projeto, pagina, pedido.filtro, dpi=self.dpi_do_desenho)\n"
                "                return _Desenho(diminuir(img, self.dpi_do_desenho, self.dpi))")
N_FILA_MARCA_MUT = (
    "from core.pipeline import pagina_com_o_filtro as _pcf, renderizar_pagina as _rp\n"
    "                    _c = _pcf(projeto, pagina, pedido.filtro)\n"
    "                    img, _ = _rp(doc, projeto, _c, dpi=self.dpi_do_desenho)\n"
    "                    if _c.selecao:   # DEFEITO POSTO: a marca achada no cartao vai para a pagina de verdade\n"
    "                        self.projeto.paginas[self.indice_pagina].selecao = _c.selecao\n"
    "                return _Desenho(diminuir(img, self.dpi_do_desenho, self.dpi))")
N_ATALHO = "            return self.pegar(indice, dpi)\n        prioridade = PRIORIDADE_DOS_CARTOES"
N_ATALHO_MUT = "            pass   # DEFEITO POSTO: desenha de novo\n        prioridade = PRIORIDADE_DOS_CARTOES"
V_PB_MISTO = "        return bool(PRETO_E_BRANCO in self.cartoes"
V_PB_MISTO_NUNCA = "        return False and bool(PRETO_E_BRANCO in self.cartoes   # DEFEITO POSTO"
V_PB_MISTO_SEMPRE = "        return True or bool(PRETO_E_BRANCO in self.cartoes   # DEFEITO POSTO"
V_PB_DA_PAGINA = "                    and pagina.filtro != PRETO_E_BRANCO\n"
V_PB_DA_PAGINA_MUT = "                    and True   # DEFEITO POSTO\n"
V_MISTO_OUTRO = "self.indice_pagina, DPI_CARTAO_DO_MISTO, PRETO_E_BRANCO)\n        cartao.definir_amostra"
V_MISTO_OUTRO_MUT = "self.indice_pagina, DPI_CARTAO_DO_MISTO, 'melhorar')\n        cartao.definir_amostra"
PEDIDO_LENTO = "        prioridade = PRIORIDADE_DOS_CARTOES if indice == self._pagina_da_vez"
PEDIDO_LENTO_MUT = ("        __import__('time').sleep(2.5 if filtro == 'preto_e_branco' else 0)   # DEFEITO POSTO: trava a tela\n"
                    + PEDIDO_LENTO)
D659 = "        return pagina is not None and procura_por_dentro(projeto, pagina)     # D-659"
D659_MUT = "        return pagina is not None     # DEFEITO POSTO: procura em toda pagina"

TC = "ui/widgets/filtros_tela_cheia.py"
CA = "core/automatico.py"
UA = "ui/automatico.py"
TCF = "ui/tela_conferir.py"
TAM = "ui/tela_ampliada.py"
TAR = "ui/tarefas.py"
PIP = "core/pipeline.py"
ETA = "core/etapas.py"

MUTACOES = [
    # rodadas sem defeito (a base: tudo passa nas duas copias)
    ("base-ftc-novo", "novo", [], T_FTC, K_FTC, "sem defeito"),
    ("base-ftc-velho", "velho", [], T_FTC, K_FTC, "sem defeito"),
    ("base-tf-novo", "novo", [], T_TF, K_TF, "sem defeito"),
    ("base-tf-velho", "velho", [], T_TF, K_TF, "sem defeito"),
    ("base-vcf-novo", "novo", [], T_VCF, K_VCF, "sem defeito"),
    ("base-vcf-velho", "velho", [], T_VCF, K_VCF, "sem defeito"),
    ("base-mar-novo", "novo", [], T_MAR, K_MAR, "sem defeito"),
    ("base-mar-velho", "velho", [], T_MAR, K_MAR, "sem defeito"),
    ("base-mis-novo", "novo", [], T_MIS, K_MIS, "sem defeito"),
    ("base-mis-velho", "velho", [], T_MIS, K_MIS, "sem defeito"),
    ("base-div-novo", "novo", [], T_DIV, K_DIV, "sem defeito"),
    ("base-div-velho", "velho", [], T_DIV, K_DIV, "sem defeito"),
    ("base-gra-novo", "novo", [], T_GRA, K_GRA, "sem defeito"),
    ("base-gra-velho", "velho", [], T_GRA, K_GRA, "sem defeito"),
    ("base-qua-novo", "novo", [], T_QUA, K_QUA, "sem defeito"),
    ("base-qua-velho", "velho", [], T_QUA, K_QUA, "sem defeito"),

    # testes 1 e 2: a tela cheia dos filtros
    ("TC1-novo", "novo", [(TC, TC_IMAGEM, TC_IMAGEM_MUT)], T_FTC, K_FTC,
     "a tela cheia ignora o que foi mexido nela (forca, jeito, limpeza, Reduzir cores, ajuste)"),
    ("TC1-velho", "velho", [(TC, TC_IMAGEM, TC_IMAGEM_MUT)], T_FTC, K_FTC, "idem, no codigo de antes"),
    ("TC2-novo", "novo", [(TC, TC_OPCOES, TC_OPCOES_MUT)], T_FTC, K_FTC,
     "a copia mexida perde o 'Reduzir cores' da pagina (o defeito de 21/10)"),
    ("TC2-velho", "velho", [(TC, TC_OPCOES, TC_OPCOES_MUT)], T_FTC, K_FTC, "idem, no codigo de antes"),
    ("PEQ-core-novo", "novo", [(PIP, N_MOSTRAR, N_MOSTRAR_PEQUENO)], T_FTC, K_FTC,
     "desenhar_para_mostrar desenha na resolucao da tela (o desenho pequeno)"),

    # testes 3 e 4: o cartao e o "comparar" do Tirar o fundo
    ("TF3-novo", "novo", [(TCF, N_CARTOES, N_CARTOES_SEM_FUNDO)], T_TF, K_TF,
     "o cartao Tirar o fundo pede o Original (um filtro comum) no lugar do fundo tirado"),
    ("TF3-velho", "velho", [(TCF, V_CARTAO_SEM_FUNDO, V_CARTAO_SEM_FUNDO_MUT)], T_TF, K_TF, "idem, no codigo de antes"),
    ("TF4-novo", "novo", [(TAM, N_AMPL, N_AMPL_MUT)], T_TF, K_TF,
     "o comparar do Ver de perto mostra o Original quando se escolhe Tirar o fundo"),
    ("TF4-velho", "velho", [(TAM, V_AMPL, V_AMPL_MUT)], T_TF, K_TF,
     "o comparar do Ver de perto nao pede o fundo tirado de verdade (codigo de antes)"),
    ("PEQ-fila-tf-novo", "novo", [(TAR, N_FILA, N_FILA_PEQUENO)], T_TF, K_TF,
     "a fila desenha a pagina com outro filtro na resolucao da tela (o desenho pequeno)"),

    # testes 5 e 6: o depois e o comparar do Automatico
    ("AF5-novo", "novo", [(CA, N_DEPOIS, _com_filtro(N_DEPOIS, "original"))], T_VCF, K_VCF_A,
     "o depois do Automatico sai sem o filtro escolhido (Original)"),
    ("AF5-velho", "velho", [(CA, V_DEPOIS, _com_filtro(V_DEPOIS, "original"))], T_VCF, K_VCF_A,
     "idem, no codigo de antes"),
    ("AE6-novo", "novo", [(CA, N_COMO_ESTA, N_COMO_ESTA.replace("copia, pagina, dpi)\n",
                                                                  "copia, __import__('dataclasses').replace(pagina, filtro='original'), dpi)\n", 1))],
     T_VCF, K_VCF_A, "a pagina como esta no livro (comparar) sai sem o filtro dela"),
    ("AE6-velho", "velho", [(CA, V_COMO_ESTA, V_COMO_ESTA.replace("copia, pagina, dpi=dpi)",
                                                                    "copia, __import__('dataclasses').replace(pagina, filtro='original'), dpi=dpi)", 1))],
     T_VCF, K_VCF_A, "idem, no codigo de antes"),
    ("PEQ-core-vcf-novo", "novo", [(PIP, N_MOSTRAR, N_MOSTRAR_PEQUENO)], T_VCF, K_VCF_A,
     "desenhar_para_mostrar desenha na resolucao da tela (o desenho pequeno)"),

    # testes 7 e 8: as margens iguais
    ("MG7-novo", "novo", [(CA, APENDE, APENDE_SEM_MARGENS)], T_MAR, K_MAR, "o depois sai sem as margens"),
    ("MG7-velho", "velho", [(CA, APENDE, APENDE_SEM_MARGENS)], T_MAR, K_MAR, "idem, no codigo de antes"),
    ("MG8-novo", "novo", [(CA, N_COMO_ESTA, N_COMO_ESTA.replace("    return como_sai_na_tela(img, copia, pagina, dpi)",
                                                                  "    return img   # DEFEITO POSTO: sem as margens"))],
     T_MAR, K_MAR, "a pagina como esta no livro sai sem as margens"),
    ("MG8-velho", "velho", [(CA, V_COMO_ESTA, V_COMO_ESTA.replace("    return como_sai_na_tela(img, copia, pagina, dpi)",
                                                                    "    return img   # DEFEITO POSTO: sem as margens"))],
     T_MAR, K_MAR, "idem, no codigo de antes"),
    ("PEQ-core-mar-novo", "novo", [(PIP, N_MOSTRAR, N_MOSTRAR_PEQUENO)], T_MAR, K_MAR,
     "desenhar_para_mostrar desenha na resolucao da tela (o desenho pequeno)"),

    # testes 9 a 12: os cartoes do Preto e branco com e sem o So as letras
    ("MS9a-novo", "novo", [(TAR, N_FILA, N_FILA_PB_OUTRO)], T_MIS, K_MIS,
     "o cartao do Preto e branco sai com outra conta (a do Melhorar)"),
    ("MS9a-velho", "velho", [(TCF, V_MISTO_OUTRO, V_MISTO_OUTRO_MUT)], T_MIS, K_MIS,
     "idem, no codigo de antes (o desvio do Misto pede o Melhorar)"),
    ("MS9b-novo", "novo", [(TAR, PEDIDO_LENTO, PEDIDO_LENTO_MUT)], T_MIS, K_MIS,
     "o pedido do cartao do Preto e branco trava a tela 2,5 s"),
    ("PEQ-fila-mis-novo", "novo", [(TAR, N_FILA, N_FILA_PEQUENO)], T_MIS, K_MIS,
     "a fila desenha a pagina com outro filtro na resolucao da tela (o desenho pequeno)"),
    ("MS10-novo", "novo", [(TAR, N_FILA_INICIO, _misto(False))], T_MIS, K_MIS,
     "o cartao do Preto e branco sai sem o So as letras"),
    ("MS10-velho", "velho", [(TCF, V_PB_MISTO, V_PB_MISTO_NUNCA)], T_MIS, K_MIS, "idem, no codigo de antes"),
    ("MS11-novo", "novo", [(TAR, N_FILA_INICIO, _misto(True))], T_MIS, K_MIS,
     "o cartao do Preto e branco passa pelo So as letras mesmo sem ele marcado"),
    ("MS11-velho", "velho", [(TCF, V_PB_MISTO, V_PB_MISTO_SEMPRE)], T_MIS, K_MIS, "idem, no codigo de antes"),
    ("MS12-novo", "novo", [(TAR, N_ATALHO, N_ATALHO_MUT)], T_MIS, K_MIS,
     "com a pagina ja no Preto e branco, o cartao dele e desenhado de novo"),
    ("MS12-velho", "velho", [(TCF, V_PB_DA_PAGINA, V_PB_DA_PAGINA_MUT)], T_MIS, K_MIS, "idem, no codigo de antes"),

    # testes 13 e 14: a folha dupla
    ("DV-novo", "novo", [(CA, APENDE, METADES_IGUAIS)], T_DIV, K_DIV,
     "com o Dividir, as duas metades do depois saem iguais (a da esquerda nas duas)"),
    ("DV-velho", "velho", [(CA, APENDE, METADES_IGUAIS)], T_DIV, K_DIV, "idem, no codigo de antes"),
    ("PEQ-core-div-novo", "novo", [(PIP, N_MOSTRAR, N_MOSTRAR_PEQUENO)], T_DIV, K_DIV,
     "desenhar_para_mostrar desenha na resolucao da tela (o desenho pequeno)"),

    # testes 15 a 17: o antes e o depois sem etapa
    ("D1-novo", "novo", [(CA, N_DEPOIS, _com_filtro(N_DEPOIS, "preto_e_branco"))], T_VCF, K_VCF_D,
     "o depois sai sempre no Preto e branco"),
    ("D1-velho", "velho", [(CA, V_DEPOIS, _com_filtro(V_DEPOIS, "preto_e_branco"))], T_VCF, K_VCF_D,
     "idem, no codigo de antes"),
    ("D2-novo", "novo", [(CA, N_DEPOIS, N_DEPOIS + CORTE)], T_VCF, K_VCF_D,
     "o depois sai cortado 5% de cada lado (e reposto no tamanho)"),
    ("D2-velho", "velho", [(CA, V_DEPOIS, V_DEPOIS + CORTE)], T_VCF, K_VCF_D, "idem, no codigo de antes"),
    ("D3-novo", "novo", [(CA, N_DEPOIS, N_DEPOIS.replace("copia, nova,", f"copia, {OUTRA},"))], T_VCF, K_VCF_D,
     "o depois e o de outra pagina (a anterior)"),
    ("D3-velho", "velho", [(CA, V_DEPOIS, V_DEPOIS.replace("copia, nova,", f"copia, {OUTRA},"))], T_VCF, K_VCF_D,
     "idem, no codigo de antes"),
    ("G17-novo", "novo", [(UA, GUARDA, GUARDA_MUT)], T_VCF, K_VCF_D, "um resultado velho cobre o novo"),
    ("G17-velho", "velho", [(UA, GUARDA, GUARDA_MUT)], T_VCF, K_VCF_D, "idem, no codigo de antes"),

    # testes 18 a 23 (24 variacoes): a procura da gravura
    ("E659-gra-novo", "novo", [(ETA, D659, D659_MUT)], T_GRA, K_GRA,
     "a gravura e procurada em toda pagina desenhada, mesmo sem a opcao escolhida nela (contra a D-659)"),
    ("E659-gra-velho", "velho", [(ETA, D659, D659_MUT)], T_GRA, K_GRA, "idem, no codigo de antes"),
    ("E659-qua-novo", "novo", [(ETA, D659, D659_MUT)], T_QUA, K_QUA, "idem"),
    ("E659-qua-velho", "velho", [(ETA, D659, D659_MUT)], T_QUA, K_QUA, "idem, no codigo de antes"),
    ("E1-gra-novo", "novo", [(TCF, N_CARTOES, N_CARTOES_VIZINHA)], T_GRA, K_GRA,
     "os cartoes pedem tambem a pagina seguinte (outra pagina e lida antes da escolha)"),
    ("E1-qua-novo", "novo", [(TCF, N_CARTOES, N_CARTOES_VIZINHA)], T_QUA, K_QUA, "idem"),
    ("E2-gra-novo", "novo", [(TAR, N_FILA_MARCA, N_FILA_MARCA_MUT)], T_GRA, K_GRA,
     "a marca achada no desenho do cartao vai para a pagina de verdade (marcada antes da escolha)"),
    ("E2-qua-novo", "novo", [(TAR, N_FILA_MARCA, N_FILA_MARCA_MUT)], T_QUA, K_QUA, "idem"),
]

# --- item 4: o que esta ao redor. Testes antigos que NAO mudaram, mas que usam pecas que o
# programa deixou de usar (TelaConferir._imagem_sem_filtro, GerenciadorPrevias.pedir_cartoes):
# o defeito vai no caminho que o programa USA hoje para os cartoes (a fila, _TarefaPrevia).
T_FUN = "tests/test_decisoes_fundo_tirado.py"
T_GIR = "tests/test_girar_cartoes_e_previas.py"
T_CSC = "tests/test_cartoes_seguem_as_caixinhas.py"
T_P2 = "tests/test_motor_da_previa_parte2.py"
N_FILA_DESENHO = "img, _ = renderizar_com_filtro(doc, projeto, pagina, pedido.filtro, dpi=self.dpi_do_desenho)"
SEM_FUNDO = N_FILA_DESENHO.replace(
    "projeto, pagina,", "projeto, __import__('dataclasses').replace(pagina, fundo_tirado=False),")
SEM_CLARO = N_FILA_DESENHO.replace(
    "projeto, pagina,", "projeto, __import__('dataclasses').replace(pagina, claro_no_escuro=False),")
SEM_GIRO = ("_p = __import__('copy').deepcopy(projeto); _p.folhas[pagina.folha].rotacao = 0   # DEFEITO POSTO\n"
            "                    img, _ = renderizar_com_filtro(doc, _p, _p.paginas[self.indice_pagina], "
            "pedido.filtro, dpi=self.dpi_do_desenho)")
AO_REDOR = [
    ("AR-fundo-fun", "novo", [(TAR, N_FILA_DESENHO, SEM_FUNDO)], T_FUN, "test_d699 or test_d646",
     "os cartoes, as figurinhas e o comparar ignoram o fundo tirado da pagina (contra a D-699)"),
    ("AR-fundo-tf", "novo", [(TAR, N_FILA_DESENHO, SEM_FUNDO)], T_TF, "cartao or ampliada or figurinha or comparar",
     "idem"),
    ("AR-fundo-p2", "novo", [(TAR, N_FILA_DESENHO, SEM_FUNDO)], T_P2, "lugar_6 or lugar_7 or lugar_10", "idem"),
    ("AR-giro-gir", "novo", [(TAR, N_FILA_DESENHO, SEM_GIRO)], T_GIR, "test_d1",
     "os cartoes e o comparar ignoram o giro da folha (contra o D1 de 06/10)"),
    ("AR-giro-p2", "novo", [(TAR, N_FILA_DESENHO, SEM_GIRO)], T_P2, "lugar_6 or lugar_7 or lugar_10", "idem"),
    ("AR-claro-csc", "novo", [(TAR, N_FILA_DESENHO, SEM_CLARO)], T_CSC, "test_",
     "os cartoes ignoram a 'Letra clara em fundo escuro' da pagina"),
    ("AR-claro-p2", "novo", [(TAR, N_FILA_DESENHO, SEM_CLARO)], T_P2, "lugar_6 or lugar_7", "idem"),
]
# rodada 2 do ao redor: o SEM_FUNDO de cima nao chega a aparecer (a pagina esta no "Tirar o fundo", e a
# regra do fundo olha tambem o filtro). Aqui o defeito de antes da D-699 inteiro: as figurinhas, os
# cartoes e o comparar partem da folha COMO VEIO (sem o fundo tirado e sem o filtro da pagina). A sonda
# (sonda_fundo.py) mostra que o cartao Original de verdade passa a mostrar o papel velho.
SEM_FUNDO2 = N_FILA_DESENHO.replace(
    "projeto, pagina,", "projeto, __import__('dataclasses').replace(pagina, fundo_tirado=False, filtro='original'),")
T_SNP = "tests/test_so_neste_pedaco_no_tirar_o_fundo.py"
T_D648 = "tests/test_graves_d648_cartoes_da_tela_cheia.py"
AO_REDOR2 = [(f"AR2-{n}", "novo", [(TAR, N_FILA_DESENHO, SEM_FUNDO2)], t, "test_",
              "as figurinhas, os cartoes e o comparar partem da folha como veio (contra a D-699)")
             for n, t in (("fun", T_FUN), ("tf", T_TF), ("snp", T_SNP), ("d648", T_D648), ("p2", T_P2))]
if "--ao-redor2" in QUAIS:
    QUAIS.discard("--ao-redor2")
    MUTACOES = AO_REDOR2
# --- item 2, a mais: nos testes 5 e 6 o defeito "sem o filtro" (Original) e pego pelo tamanho (a
# pagina sai em cor e o PDF em cinza). Aqui o mesmo filtro, com a forca do preto mexida: o mesmo
# tamanho, e o teste tem de acusar pela imagem.
FORCA = "__import__('dataclasses').replace(nova, forca_preto=95)"
EXTRA = [
    ("AF5b-novo", "novo", [(CA, N_DEPOIS, N_DEPOIS.replace("copia, nova,", f"copia, {FORCA},"))], T_VCF, K_VCF_A,
     "o depois do Automatico sai com outra forca do preto (95 no lugar da da pagina)"),
    ("AF5b-velho", "velho", [(CA, V_DEPOIS, V_DEPOIS.replace("copia, nova,", f"copia, {FORCA},"))], T_VCF, K_VCF_A,
     "idem, no codigo de antes"),
    ("AE6b-novo", "novo", [(CA, N_COMO_ESTA, N_COMO_ESTA.replace(
        "copia, pagina, dpi)\n", "copia, __import__('dataclasses').replace(pagina, forca_preto=95), dpi)\n", 1))],
     T_VCF, K_VCF_A, "a pagina como esta no livro sai com outra forca do preto"),
    ("AE6b-velho", "velho", [(CA, V_COMO_ESTA, V_COMO_ESTA.replace(
        "copia, pagina, dpi=dpi)", "copia, __import__('dataclasses').replace(pagina, forca_preto=95), dpi=dpi)", 1))],
     T_VCF, K_VCF_A, "idem, no codigo de antes"),
    # o teste 9 nao pegou, no codigo novo, o pedido do cartao do Preto e branco que trava a tela 2,5 s:
    # o mesmo defeito no codigo de antes, para ver se o teste de antes pegava
    ("MS9b-velho", "velho", [(TAR, PEDIDO_LENTO, PEDIDO_LENTO_MUT)], T_MIS, K_MIS,
     "o pedido do cartao do Preto e branco trava a tela 2,5 s (codigo de antes)"),
]
# o "Aplicar em" > "daqui em diante" procura tambem a pagina 1, fora do alcance (contra a D-659): o
# defeito que os testes 20 e 23 (as variacoes "daqui em diante") protegem desde antes
ALCANCE = "({len(indices)} páginas)\",\n        )\n\n    # --- gerais"
ALCANCE_MUT = ("({len(indices)} páginas)\",\n        )\n"
               "        self.previas.pegar_com_filtro(0, 70, pagina.filtro)   # DEFEITO POSTO: procura fora do alcance\n"
               "\n    # --- gerais")
for _copia in ("novo", "velho"):
    EXTRA += [(f"E3-gra-{_copia}", _copia, [(TCF, ALCANCE, ALCANCE_MUT)], T_GRA, K_GRA,
               "o 'daqui em diante' procura a gravura tambem na pagina 1 (fora do alcance)"),
              (f"E3-qua-{_copia}", _copia, [(TCF, ALCANCE, ALCANCE_MUT)], T_QUA, K_QUA, "idem")]
# rodada 3: o E3 de cima nao chegou a procurar (a pagina 1 fica no Original, e o pedido por tras dela
# nao procura); aqui o "daqui em diante" alcanca uma pagina a mais (a de antes), e a gravura dela e
# procurada; e, para medir ate onde o limite do grupo D enxerga, o depois cortado so 1%.
ALC2 = ("indices = [p.indice for p in self.projeto.paginas if p.indice >= self.indice_pagina]\n"
        "        nome = NOMES_AMIGAVEIS.get(pagina.filtro, pagina.filtro)")
ALC2_MUT = ("indices = [p.indice for p in self.projeto.paginas if p.indice >= self.indice_pagina - 1]   # DEFEITO POSTO\n"
            "        nome = NOMES_AMIGAVEIS.get(pagina.filtro, pagina.filtro)")
CORTE1 = CORTE.replace("// 20", "// 100").replace("5%", "1%")
EXTRA2 = []
for _copia in ("novo", "velho"):
    EXTRA2 += [(f"E3b-gra-{_copia}", _copia, [(TCF, ALC2, ALC2_MUT)], T_GRA, K_GRA,
                "o 'daqui em diante' alcanca tambem a pagina de antes"),
               (f"E3b-qua-{_copia}", _copia, [(TCF, ALC2, ALC2_MUT)], T_QUA, K_QUA, "idem")]
EXTRA2 += [("D2b-novo", "novo", [(CA, N_DEPOIS, N_DEPOIS + CORTE1)], T_VCF, K_VCF_D,
            "o depois sai cortado 1% de cada lado (e reposto no tamanho)"),
           ("D2b-velho", "velho", [(CA, V_DEPOIS, V_DEPOIS + CORTE1)], T_VCF, K_VCF_D, "idem, no codigo de antes")]
if "--extra2" in QUAIS:
    QUAIS.discard("--extra2")
    MUTACOES = EXTRA2
if "--extra" in QUAIS:
    QUAIS.discard("--extra")
    MUTACOES = EXTRA
if "--ao-redor" in QUAIS:
    QUAIS.discard("--ao-redor")
    MUTACOES = AO_REDOR


def resumo(saida: str) -> str:
    """A linha do resultado do pytest e, por teste que falhou, a primeira mensagem 'E   ...'."""
    linhas = saida.splitlines()
    fim = next((l for l in reversed(linhas) if re.search(r"\d+ (passed|failed|error)", l)), "(sem linha de resultado)")
    falhas = [l for l in linhas if l.startswith("FAILED") or l.startswith("ERROR")]
    erros = []
    for l in linhas:
        if l.startswith("E   ") and len(erros) < 12:
            erros.append(l[:300])
    return "\n".join([fim] + falhas + ["  " + e for e in erros])


def rodar(m) -> str:
    ident, copia, trocas, arquivo_teste, k, frase = m
    raiz = RASCUNHO / copia
    guardados = {}
    try:
        for arq, antes, depois in trocas:
            caminho = raiz / arq
            texto = guardados.get(arq) or caminho.read_text(encoding="utf-8")
            guardados.setdefault(arq, texto)
            atual = caminho.read_text(encoding="utf-8")
            n = atual.count(antes)
            if n != 1:
                return f"NAO RODOU: o trecho aparece {n} vezes em {arq}"
            caminho.write_text(atual.replace(antes, depois), encoding="utf-8")
        amb = dict(os.environ, QT_QPA_PLATFORM="offscreen", PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
        inicio = time.time()
        r = subprocess.run([PY, "-m", "pytest", arquivo_teste, "-q", "-p", "no:cacheprovider", "-k", k,
                            "-rfE", "--tb=short"],
                           cwd=raiz, env=amb, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=1800)
        return f"({time.time() - inicio:.0f} s)\n" + resumo(r.stdout + r.stderr)
    except subprocess.TimeoutExpired:
        return "NAO TERMINOU em 30 minutos"
    finally:
        for arq, texto in guardados.items():
            (raiz / arq).write_text(texto, encoding="utf-8")


if "--checar" in QUAIS:
    # so confere que cada trecho aparece uma vez so, sem rodar nada
    for ident, copia, trocas, *_ in MUTACOES:
        for arq, antes, _depois in trocas:
            n = (RASCUNHO / copia / arq).read_text(encoding="utf-8").count(antes)
            print(f"{'ok ' if n == 1 else 'ERRO'} {ident}: {arq} aparece {n}")
    sys.exit(0)

with SAIDA.open("a", encoding="utf-8") as f:
    for m in MUTACOES:
        if QUAIS and m[0] not in QUAIS:
            continue
        f.write(f"\n=== {m[0]} [{m[1]}] {m[3]}\n    defeito: {m[5]}\n")
        f.flush()
        f.write(rodar(m) + "\n")
        f.flush()
