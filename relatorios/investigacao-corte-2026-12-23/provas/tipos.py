"""Os outros jeitos de cortar e os outros tipos de livro (item 3).

Cada nome abaixo é um projeto montado numa cópia (rascunho_corte/livros/), com
as funções do programa, para livro_inteiro.py medir:

Os outros jeitos de cortar, nos dois livros do defeito (as mesmas folhas,
giradas e deixadas em branco como na edição):
  versos-comum       só "Cortar as bordas" (sem "seguindo o conteúdo")
  marxismo-comum     só "Cortar as bordas" (sem "seguindo o conteúdo", sem a borda preta)
  marxismo-cortar    "seguindo o conteúdo" + borda preta "até a moldura", CORTANDO fora em vez de pintar
  marxismo-so-conteudo  "seguindo o conteúdo" sem a borda preta
  marxismo-moldura   só a borda preta "até a moldura", pintando (sem "seguindo o conteúdo")
  marxismo-so-preto  só a borda preta "só o preto", pintando (sem "seguindo o conteúdo")

Os outros tipos da planilha (a receita da edição de cada tipo: as notas da
primeira rodada e o diário de 22/12), com "seguindo o conteúdo":
  tipo-a   LUL-067 (Obres de Ramon Lull, vol. 3; fundo separado): endireitar, seguindo o conteúdo
  tipo-c   LUL-014 (Artificium, já em preto e branco): endireitar, seguindo o conteúdo
  tipo-d   MFS-029 (Filosofia Concreta, tomo 3; duas páginas por folha): dividir, endireitar, seguindo o conteúdo
  (tipo B = marxismo; tipo E = versos)
O filtro não entra: o corte e a pintura são medidos na folha como veio
(pipeline._geometria_da_folha_como_veio), antes de qualquer filtro, então o
filtro não muda o que fica de fora. O tipo D é analisado pelo programa
(analisar_projeto) para achar onde dividir.
"""

from __future__ import annotations

import comum


def _copia(nome):
    return str(comum.LIVROS / nome)


def _simples(caminho, nome, **campos):
    from modelos import ConfigFolha, ConfigPagina, Projeto
    import fitz
    n = fitz.open(caminho).page_count
    base = dict(caminho_entrada=caminho, nome=nome, dividir_folhas=False, cortar_pelo_conteudo=True,
                borda_preta=False, limpar=False, filtro_padrao="original", endireitar=True,
                endireitar_como="scantailor", ordem_do_preparo="endireitar_antes", cortar_bordas=True,
                montar_cadernos=False, qualidade_dpi=300, detectar_regioes=False, margens_iguais=True,
                margens_mm=[10.0, 5.0, 10.0, 5.0])
    base.update(campos)
    p = Projeto(**base)
    p.folhas = [ConfigFolha(indice=i, dividir=False) for i in range(n)]
    p.paginas = [ConfigPagina(indice=i, folha=i, filtro="original") for i in range(n)]
    return p


def projeto(nome: str):
    """(projeto, caminho) do nome pedido."""
    if nome == "versos-comum":
        c = _copia("MFS-010.pdf")
        p = comum.projeto_versos(c)
        p.cortar_pelo_conteudo = False
        return p, c
    if nome.startswith("marxismo-"):
        c = _copia("MFS-006.pdf")
        p = comum.projeto_marxismo(c)
        jeito = nome.split("-", 1)[1]
        if jeito == "comum":
            p.cortar_pelo_conteudo, p.borda_preta = False, False
        elif jeito == "cortar":
            p.borda_preta_fazer = "cortar"
        elif jeito == "so-conteudo":
            p.borda_preta = False
        elif jeito == "moldura":
            p.cortar_pelo_conteudo = False
        elif jeito == "so-preto":
            p.cortar_pelo_conteudo, p.borda_preta_ate = False, "so_o_preto"
        else:
            raise SystemExit(f"jeito desconhecido: {jeito}")
        return p, c
    if nome == "tipo-a":
        c = _copia("LUL-067.pdf")
        return _simples(c, "LUL-067"), c
    if nome == "tipo-c":
        c = _copia("LUL-014.pdf")
        return _simples(c, "LUL-014"), c
    if nome == "tipo-d":
        from core import pipeline
        c = _copia("MFS-029.pdf")
        p = _simples(c, "MFS-029", dividir_folhas=True, dividir_como="scantailor")
        p.folhas, p.paginas = [], []
        pipeline.analisar_projeto(p)
        for pg in p.paginas:
            pg.filtro = "original"
        return p, c
    raise SystemExit(f"nome desconhecido: {nome}")
