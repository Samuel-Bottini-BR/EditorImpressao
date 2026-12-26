"""Os pedidos dos prints do relatório: python pedidos_dos_prints.py [nome...]  (sem nome: todos)"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from montar_print import main
B = Path(__file__).resolve().parents[1]
T = Path(__file__).resolve().parents[3] / "_tmp"
LAT = "D:/Livros para editar/Latim/"
PPP_SEM = 301
PRO = "D:/Livros para imprimir/"
LAU = LAT + "De_laudibus_B_Mariae_Virginis_De_natali_pueri_Jesu_Liber_clericorum.pdf"
ART = LAT + "Artificium_siue_ars_breuis_D_Raymundi_Lullii_ad_absolendam_omnium.pdf"
OBR = LAT + "Obres doctrinalis - 3, 1906.pdf"


MFS = "D:/Livros para editar/Mario Ferreira dos Santos - Obras Completas/"
PMF = PRO + "Mário Ferreira dos Santos/"
COD = LAT + "Liber qui Codicillus seu Vademecum inscribitur.pdf"
RHE = str(next(Path("D:/programas/EditorImpressao-arquivos/TESTES EDITOR DE IMPRESSAO/LIVROS PARA TESTE").glob("Rhetorica*.pdf")))
SAB = MFS + "Mario Ferreira dos Santos - A Sabedoria do Ser e do Nada - Volumes I, II.pdf"
VER = MFS + "Mário Ferreira dos Santos - Comentário aos Versos Áureos de Pitágoras.pdf"
FC2 = MFS + "3) Filosofia Superior/1) Mário Ferreira dos Santos - Filosofia Concreta, vol. 2.pdf"


def faixa(rotulo, cor, legenda, pdf, pagina, **k):
    return {"rotulo": rotulo, "cor": cor, "legenda": legenda, "pdf": str(pdf), "pagina": pagina, **k}


P = {
 "01-tamanho-minusculo-de-laudibus": {
  "titulo": "De laudibus: o PDF diz que a página tem 4,8 × 6,8 cm",
  "linha": "De laudibus B. Mariae Virginis, de Raimundo Lúlio, página 39. Caminho: Tirar o fundo, Endireitar, corte seguindo o conteúdo, Margens iguais. Livro ainda não editado: página feita numa cópia.",
  "altura_do_livro_cm": 21, "supondo": True, "ref": {"pdf": LAU, "pagina": 39}, "perto": [0.18, 0.288, 0.50, 0.345], "papel": [0.10, 0.28, 0.90, 0.40],
  "marcas": [[0.294, 0.298, 0.397, 0.317]],
  "faixas": [faixa("O QUE ENTROU", "azul", "A foto do livro: este pedaço tem {L} pontos de largura.", LAU, 39),
             faixa("COMO SAI HOJE", "laranja", "O mesmo pedaço sai com {L} pontos, a metade. Os traços finos viram cinza e as letras se juntam.", T / "laud300/saida.pdf", 1),
             faixa("SIMULAÇÃO: com todos os pontos da foto", "verde", "O mesmo programa, só com a página feita com os pontos da foto: {L} pontos.", T / "laud600/saida.pdf", 1)]},
 "02-uma-cor-600-artificium": {
  "titulo": "Artificium sive ars brevis: livro já editado",
  "linha": "Artificium sive ars brevis, de Raimundo Lúlio, página 43 do original e 39 do PDF pronto. Caminho: Original (sem filtro), Endireitar, corte, Margens iguais.",
  "altura_do_livro_cm": 16.2, "ref": {"pdf": ART, "pagina": 43}, "perto": [0.10, 0.555, 0.36, 0.60], "papel": [0.08, 0.53, 0.98, 0.66],
  "marcas": [],
  "faixas": [faixa("O QUE ENTROU", "azul", "A foto do livro: {L} pontos de largura, só preto e branco.", ART, 43),
             faixa("O PDF PRONTO (como sai hoje)", "laranja", "{L} pontos: a metade. O contorno da letra vira cinza.", PRO + "Raimundo Lúlio/Artificium sive ars brevis/Artificium sive ars brevis.pdf", 39),
             faixa("SIMULAÇÃO: com todos os pontos da foto", "verde", "{L} pontos.", T / "arti600/saida.pdf", 2)]},
 "03-camadas-500-obres-vol-3": {
  "titulo": "Obres de Ramon Lull, vol. 3: livro já editado",
  "linha": "Obres de Ramon Lull, volume 3, nota de rodapé da página 89 do original e 83 do PDF pronto. Caminho: Tirar o fundo, Endireitar, sem corte, Margens iguais.",
  "altura_do_livro_cm": 21.9, "ref": {"pdf": OBR, "pagina": 89}, "perto": [0.10, 0.790, 0.36, 0.828], "papel": [0.05, 0.71, 0.75, 0.83],
  "marcas": [],
  "faixas": [faixa("O QUE ENTROU", "azul", "A foto do livro: {L} pontos de largura.", OBR, 89),
             faixa("O PDF PRONTO (como sai hoje)", "laranja", "{L} pontos: 6 de cada 10.", PRO + "Raimundo Lúlio/Obres de Ramon Lull/Volume 03/Obres de Ramon Lull, vol. 3 - Libre de Contemplació, tomo II.pdf", 83),
             faixa("SIMULAÇÃO: com todos os pontos da foto", "verde", "{L} pontos.", T / "obres500/saida.pdf", 2)]},
 "04-tons-342-sabedoria": {
  "titulo": "A sabedoria do ser e do nada, volume I: livro já editado",
  "linha": "A sabedoria do ser e do nada, de Mário Ferreira dos Santos, folha 59 do original (página 119) e página 115 do PDF pronto. Caminho: Dividir, Endireitar, corte, Preto e branco, Margens iguais.",
  "altura_do_livro_cm": 17.9, "ref": {"pdf": SAB, "pagina": 59}, "perto": [0.495, 0.300, 0.655, 0.345], "papel": [0.48, 0.285, 0.82, 0.41],
  "marcas": [],
  "faixas": [faixa("O QUE ENTROU", "azul", "A foto do livro: {L} pontos de largura, em tons de cinza.", SAB, 59),
             faixa("O PDF PRONTO (como sai hoje)", "laranja", "{L} pontos, só preto e branco. O contorno fica em degraus.", PMF + "A sabedoria do ser e do nada/Volume I/A sabedoria do ser e do nada - volume I.pdf", 115),
             faixa("SIMULAÇÃO: Preto e branco feito com 600", "verde", "{L} pontos: contorno liso, mas a letra sai mais grossa (15% mais tinta; hoje, 4%).", T / "sab600/saida.pdf", 2)]},
 "05-texto-digitado-versos-aureos": {
  "titulo": "Comentário aos Versos Áureos de Pitágoras: livro já editado",
  "linha": "Comentário aos Versos Áureos de Pitágoras, de Mário Ferreira dos Santos, página 34. O original é texto digitado, não é foto. Caminho: Endireitar, corte, Margens iguais.",
  "altura_do_livro_cm": 29.7, "ref": {"pdf": VER, "pagina": 34}, "perto": [0.09, 0.063, 0.33, 0.103], "papel": [0.08, 0.06, 0.62, 0.15],
  "marcas": [],
  "faixas": [faixa("O QUE ENTROU", "azul", "Texto digitado: é desenho de letra, não tem pontos. Sai liso em qualquer tamanho (aqui, desenhado com 1200 pontos por polegada).", VER, 34, ppp=1200),
             faixa("O PDF PRONTO (como sai hoje)", "laranja", "Virou imagem de {L} pontos. O texto não se seleciona mais.", PMF + "Comentário aos Versos Áureos de Pitágoras/Comentário aos Versos Áureos de Pitágoras.pdf", 34)]},
 "06-gravura-em-cor-rhetorica": {
  "titulo": "Rhetorica Christiana: gravura fina, em cor",
  "linha": "Rhetorica Christiana, de Diego Valadés (livro de teste), página 249. Caminho: Endireitar, sem corte, Mágico pro, Margens iguais. Página feita numa cópia.",
  "altura_do_livro_cm": 22.4, "ref": {"pdf": RHE, "pagina": 249}, "perto": [0.55, 0.225, 0.74, 0.262], "papel": [0.45, 0.20, 0.84, 0.36],
  "marcas": [],
  "faixas": [faixa("O QUE ENTROU", "azul", "A foto do livro: {L} pontos de largura.", RHE, 249),
             faixa("COMO SAI HOJE", "laranja", "{L} pontos: três quartos.", T / "rhet300/saida.pdf", 1),
             faixa("SIMULAÇÃO: com todos os pontos da foto", "verde", "{L} pontos.", T / "rhet400/saida.pdf", 1)]},
 "07-ate-300-filosofia-concreta": {
  "titulo": "Filosofia Concreta, tomo 2: livro já editado",
  "linha": "Filosofia Concreta, tomo 2, de Mário Ferreira dos Santos, folha 54 do original e página 107 do PDF pronto. Caminho: Dividir, Endireitar, corte, Preto e branco, Margens iguais.",
  "altura_do_livro_cm": 21.6, "ref": {"pdf": FC2, "pagina": 54}, "perto": [0.60, 0.30, 0.76, 0.35], "papel": [0.54, 0.28, 0.92, 0.40],
  "marcas": [],
  "faixas": [faixa("O QUE ENTROU", "azul", "A foto do livro: {L} pontos de largura, só preto e branco.", FC2, 54, vezes=4),
             faixa("O PDF PRONTO (como sai hoje)", "laranja", "{L} pontos: nenhum se perde. Mas o Preto e branco engrossa a letra: 28% mais tinta.", PMF + "Filosofia Concreta/Filosofia Concreta - tomo 2.pdf", 107),
             faixa("SIMULAÇÃO: Preto e branco feito com 600", "verde", "{L} pontos. A letra fica com a grossura do original (1% a mais de tinta).", T / "fc2600/saida.pdf", 2)]},
 "08-tamanho-gigante-codicillus": {
  "titulo": "Codicillus: o PDF diz que a página tem 34 × 62 cm",
  "linha": "Liber qui Codicillus seu Vademecum inscribitur, de Raimundo Lúlio, página 41 (37 do livro). Caminho: Endireitar, corte seguindo o conteúdo, Preto e branco, Margens iguais. Livro ainda não editado: página feita numa cópia.",
  "altura_do_livro_cm": 15.5, "supondo": True, "ref": {"pdf": COD, "pagina": 41}, "perto": [0.03, 0.09, 0.42, 0.15], "papel": [0.02, 0.02, 0.86, 0.25],
  "marcas": [],
  "faixas": [faixa("O QUE ENTROU", "azul", "A foto do livro: {L} pontos de largura.", COD, 41),
             faixa("COMO SAI HOJE", "laranja", "{L} pontos: quatro vezes mais. Não perde, mas a página sai com 32 × 62 cm.", T / "codi300/saida.pdf", 2),
             faixa("SIMULAÇÃO: com o tamanho de um livro", "verde", "{L} pontos, numa página de 10 × 15 cm.", T / "codix025/saida.pdf", 2)]},
 "09-montar-para-imprimir": {
  "titulo": "Montar para imprimir: a página pronta é desenhada de novo",
  "linha": "Filosofia Concreta, tomo 2, página 107 do PDF pronto. Caminho: Arquivo > Montar para imprimir, livreto em A4, tudo como vem de fábrica.",
  "altura_do_livro_cm": 17.9, "ref": {"pdf": PMF + "Filosofia Concreta/Filosofia Concreta - tomo 2.pdf", "pagina": 107}, "perto": [0.20, 0.30, 0.52, 0.355], "papel": [0.08, 0.27, 0.92, 0.42],
  "marcas": [],
  "faixas": [faixa("O PDF PRONTO DO LIVRO", "azul", "{L} pontos, só preto e branco.", PMF + "Filosofia Concreta/Filosofia Concreta - tomo 2.pdf", 107),
             faixa("COMO SAI HOJE: \"Imprimir como imagem\" ligado", "laranja", "{L} pontos, desenhados de novo: o contorno da letra vira cinza.", T / "mont/como_imagem.pdf", 1),
             faixa("COM \"Imprimir como imagem\" desligado (já existe)", "verde", "{L} pontos: a página entra na folha sem ser desenhada de novo.", T / "mont/sem_imagem.pdf", 1, ppp=PPP_SEM, vezes=4)]},
 "11-as-solucoes-de-laudibus": {
  "titulo": "De laudibus: as soluções na mesma linha (simulação)",
  "linha": "De laudibus B. Mariae Virginis, de Raimundo Lúlio, página 39. Caminho: Tirar o fundo, Endireitar, corte seguindo o conteúdo, Margens iguais. Páginas feitas numa cópia.",
  "altura_do_livro_cm": 21, "supondo": True, "ref": {"pdf": LAU, "pagina": 39}, "perto": [0.18, 0.288, 0.50, 0.345], "papel": [0.10, 0.28, 0.90, 0.40],
  "marcas": [],
  "faixas": [faixa("O QUE ENTROU", "azul", "A foto do livro: {L} pontos de largura.", LAU, 39),
             faixa("COMO SAI HOJE", "laranja", "{L} pontos. A página sai com 6,1 × 6,5 cm.", T / "laud300/saida.pdf", 1),
             faixa("SIMULAÇÃO: nunca menos pontos que a foto", "verde", "{L} pontos: a letra volta. A página continua saindo com 6,1 × 6,5 cm.", T / "laud600/saida.pdf", 1),
             faixa("SIMULAÇÃO: com o tamanho de um livro", "verde", "{L} pontos: a letra volta, e a página sai com 18,6 × 23,5 cm.", T / "laudx4/saida.pdf", 1)]},
}

def curto(nome, base, faixas, perto, papel=None, **k):
    """A versão curta de um print, para caber na página do relatório: só as faixas pedidas, com menos linhas."""
    b = dict(P[base]); b.update(perto=perto, papel=papel, marcas=[], faixas=[b["faixas"][i] for i in faixas], **k); P[nome] = b


curto("12-resumo-de-laudibus", "01-tamanho-minusculo-de-laudibus", [0, 1], [0.18, 0.297, 0.50, 0.331], [0.10, 0.282, 0.90, 0.353])
curto("13-resumo-artificium", "02-uma-cor-600-artificium", [0, 1, 2], [0.23, 0.558, 0.47, 0.578], [0.08, 0.53, 0.98, 0.604])
curto("14-resumo-filosofia-concreta", "07-ate-300-filosofia-concreta", [0, 1], [0.60, 0.30, 0.76, 0.325], [0.54, 0.28, 0.92, 0.36])
curto("15-resumo-opcoes", "11-as-solucoes-de-laudibus", [0, 1, 2, 3], [0.18, 0.297, 0.50, 0.331])
if __name__ == "__main__":
    for n in sys.argv[1:] or P:
        main({**P[n], "saida": str(B / "prints" / (n + ".png"))})
