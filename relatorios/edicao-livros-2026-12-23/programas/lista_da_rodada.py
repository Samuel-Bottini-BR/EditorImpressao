"""A lista da rodada (item 1 da ordem): os 142 livros diferentes da planilha, com as cópias, o tipo e a obra, o
volume e o tomo lidos no próprio livro (D-1106).

Uso (da pasta da cópia de trabalho):
    python relatorios/edicao-livros-2026-12-23/programas/lista_da_rodada.py

Junta três fontes, todas já conferidas:
  - `saida_edicao3b/sha1.json` (impressao_digital.py): quais linhas da planilha são o mesmo arquivo, byte a byte;
  - `saida_edicao3b/tipos.json` (classificação da primeira rodada): o tipo de PDF de cada livro;
  - LEITURA, abaixo: o que eu li no próprio livro (folha de rosto, meia folha de rosto, lista das obras do autor,
    camada de texto), página por página, com a página onde li. O que não consegui ver fica escrito "não vista".
Grava `saida_edicao3b/lista.json` (um registro por livro diferente) e escreve a tabela em Markdown na saída padrão,
para o ONDE-PAREI.

Seguro mudar: o texto das observações. Arriscado: a chave de cada registro em LEITURA é o primeiro ID do grupo de
arquivos iguais (o menor); se a planilha mudar, o programa avisa o ID que não achou, nunca inventa.
"""

from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
SHA = RAIZ / "saida_edicao3b" / "sha1.json"
TIPOS = RAIZ / "saida_edicao3b" / "tipos.json"
SAIDA = RAIZ / "saida_edicao3b" / "lista.json"

# Os tipos da primeira rodada, com as duas correções desta: LUL-037/038 são do tipo C (a própria primeira rodada
# conferiu no LUL-037), e o MFS-087 é o mesmo xerox do MFS-083 com as folhas deitadas (visto a olho, p. 1 a 3).
CORRECAO_DE_TIPO = {"LUL-037": "C", "LUL-038": "C", "MFS-087": "D (folhas deitadas)"}

# ID: (obra = pasta do livro, volume, tomo, onde li, observação). Volume/tomo "-" = livro de um volume só.
LEITURA: dict[str, tuple[str, str, str, str, str]] = {
    # --- Raimundo Lúlio ---
    "LUL-001": ("Arbol de la ciencia", "-", "-", "camada de texto", "folha de rosto não vista (p. 3 a 5 são guardas)"),
    "LUL-002": ("Arbor scientiae", "-", "-", "p. 3", "Lyon, Pillehotte, 1636 (M.DC.XXXVI na folha de rosto); as primeiras 20 páginas aparecem duas vezes no arquivo; ver o grupo Arbor scientiae"),
    "LUL-003": ("Arbor scientiae", "-", "-", "p. 3", "começa na portada interna 'Anno Domini MDXV'; ver o grupo"),
    "LUL-004": ("Arbor scientiae (edição gótica)", "-", "-", "p. 1", "letra gótica; outra edição, mais antiga"),
    "LUL-005": ("Arbor scientiae", "-", "-", "p. 5", "começa na portada interna 'Anno Domini MDXV'; ver o grupo"),
    "LUL-006": ("Arbor scientiae", "-", "-", "p. 5", "Lyon, Pillehotte, 163[5] (a data sai cortada na folha de rosto); ver o grupo"),
    "LUL-009": ("Ars inventiva veritatis; Tabula generalis; Commentum", "-", "-", "p. 5", "letra gótica, título em vermelho; ver o par com LUL-010"),
    "LUL-010": ("Ars inventiva veritatis; Tabula generalis; Commentum", "-", "-", "p. 9", "a mesma edição do LUL-009, em cinza. AVISO: incompleto, faltam as últimas folhas (fim do índice, marca do impressor, privilégios) e as últimas estão rasgadas"),
    "LUL-011": ("Ars magna generalis et ultima", "-", "-", "p. 11", "edição de Bernardo de Lavinheta; título em vermelho e preto"),
    "LUL-013": ("Articuli fidei", "-", "-", "p. 1", "Paris, Gorbin, 1578"),
    "LUL-014": ("Artificium sive ars brevis", "-", "-", "p. 5", "1565"),
    "LUL-015": ("Codicillus seu Vade mecum (Rouen 1651)", "-", "-", "p. 1", "Rouen, Berthelin, 1651; outra edição"),
    "LUL-016": ("Codicillus seu Vade mecum (Colônia 1572)", "-", "-", "p. 7", "Colônia, Birckmann, 1572, 'secunda editio'"),
    "LUL-018": ("Contemplationes, primeiro volume; Libellus Blaquerne", "1", "-", "metadados e p. 5", "AVISO: 'primum volumen Contemplationum' — é o primeiro volume; os outros não estão na lista. Folha de rosto não vista (p. 1 a 3: guardas)"),
    "LUL-019": ("De alchimia opuscula", "-", "-", "p. 1 a 4", "folha de rosto não vista (p. 1 a 4: capa e guardas)"),
    "LUL-020": ("De laudibus B. Mariae Virginis; De natali pueri Jesu; Liber clericorum", "-", "-", "p. 1", "AVISO: começa no sumário, sem folha de rosto"),
    "LUL-022": ("De secretis naturae (Colônia 1567)", "-", "-", "p. 3", "Colônia, Birckmann, 1567; falta a figura em roda (está no LUL-023); ver o par"),
    "LUL-023": ("De secretis naturae (Colônia 1567)", "-", "-", "p. 3", "Colônia, Birckmann, 1567; falta a figura dobrável da folio 178 (está no LUL-022); ver o par"),
    "LUL-025": ("De secretis naturae, libri duo (1541)", "-", "-", "p. 1 a 4", "folha de rosto não vista (p. 1 a 4: capa, ex-libris)"),
    "LUL-026": ("Doutrina para crianças", "-", "-", "p. 4", "texto digitado"),
    "LUL-027": ("Félix, ou o Livro das Maravilhas", "-", "Parte I", "p. 3", "AVISO: 'Parte I'; a parte II não está na lista. Ver o par com LUL-028"),
    "LUL-028": ("Félix, ou o Livro das Maravilhas", "-", "Parte I", "camada de texto", "o mesmo texto do LUL-027 (arquivo diferente)"),
    "LUL-029": ("Generalis et admirabilis methodus", "-", "-", "p. 5", "Tarazona, 1619"),
    "LUL-030": ("Introductorium magne artis generalis", "-", "-", "metadados", "folha de rosto não vista (p. 2 a 4: ex-libris, guardas)"),
    "LUL-031": ("Libelli aliquot chemici", "-", "-", "p. 7", "Basileia, Perna, 1572"),
    "LUL-032": ("Codicillus seu Vade mecum (Colônia 1563)", "-", "-", "p. 3", "Colônia, Birckmann, 1563; ver o grupo Codicillus 1563"),
    "LUL-033": ("Codicillus seu Vade mecum (Colônia 1563)", "-", "-", "p. 5", "Colônia, Birckmann, 1563; ver o grupo"),
    "LUL-034": ("Codicillus seu Vade mecum (Colônia 1563)", "-", "-", "p. 5", "Colônia, Birckmann, 1563; com anotações à mão de um leitor; ver o grupo"),
    "LUL-035": ("Libro muy devoto: Benedicta tu in mulieribus", "-", "-", "p. 10", "Palma"),
    "LUL-036": ("Mercuriorum liber", "-", "-", "p. 1", "Colônia, Birckmann, 1567"),
    "LUL-037": ("Obras de Ramón Lull (Rosselló)", "1", "-", "p. 8", "Palma 1901: Libre del Gentil e los Tres Savis; Libre de la Primera e Segona Intenció; Libre de Mil Proverbis. AVISO: o volume 2 desta edição não está na lista"),
    "LUL-038": ("Obras de Ramón Lull (Rosselló)", "3-4", "-", "p. 6", "Palma 1903: Felix de les Maravelles del Mon"),
    "LUL-039": ("Obres de Ramon Lull", "01", "-", "p. 7 e 9", "Doctrina Pueril; Libre del Orde de Cavalleria; Libre de Clerecia; Art de Confessió. Par com LUL-080"),
    "LUL-061": ("Obres de Ramon Lull", "02", "Libre de Contemplació, tomo I", "p. 7 e 9", "par com LUL-085"),
    "LUL-067": ("Obres de Ramon Lull", "03", "Libre de Contemplació, tomo II", "p. 7 e 9", "par com LUL-087; já editado na primeira rodada"),
    "LUL-069": ("Obres de Ramon Lull", "04", "Libre de Contemplació, tomo III", "p. 7 e 9", "par com LUL-088; 8 páginas fora de ordem (impressas 337 a 352)"),
    "LUL-090": ("Obres de Ramon Lull", "05", "Libre de Contemplació, tomo IV", "p. 7 e 9", "só um arquivo"),
    "LUL-071": ("Obres de Ramon Lull", "06", "Libre de Contemplació, tomo V", "p. 9 e 11", "par com LUL-092"),
    "LUL-073": ("Obres de Ramon Lull", "07", "Libre de Contemplació, tomo VI", "p. 7 e 9", "par com LUL-093"),
    "LUL-075": ("Obres de Ramon Lull", "08", "Libre de Contemplació, tomo VII", "p. 7 e 9", "par com LUL-095"),
    "LUL-076": ("Obres de Ramon Lull", "09", "-", "p. 7 e 9", "Libre de Blanquerna. Par com LUL-096"),
    "LUL-040": ("Obres de Ramon Lull", "10", "-", "p. 7 e 9", "Libre de Sancta Maria; Hores de Sancta Maria; Libre de Benedicta tu in mulieribus. Par com LUL-042"),
    "LUL-043": ("Obres de Ramon Lull", "11", "Arbre de Sciencia, tomo I", "p. 7 e 9", "par com LUL-083"),
    "LUL-045": ("Obres de Ramon Lull", "12", "Arbre de Sciencia, tomo II", "p. 7 e 9", "só um arquivo"),
    "LUL-047": ("Obres de Ramon Lull", "13", "Arbre de Sciencia, tomo III", "p. 5 e 7", "só um arquivo"),
    "LUL-049": ("Obres de Ramon Lull", "14", "-", "p. 7 e 9", "Proverbis de Ramon; Mil proverbis; Proverbis d'ensenyament"),
    "LUL-051": ("Obres de Ramon Lull", "15", "-", "p. 7 e 9", "Libre de Demostracions"),
    "LUL-052": ("Obres de Ramon Lull", "16", "-", "p. 7 e 9", "Art demostrativa; Regles introductòries; Taula general"),
    "LUL-054": ("Obres de Ramon Lull", "17", "-", "p. 7 e 9", "Art amativa; Arbre de filosofia desiderat"),
    "LUL-056": ("Obres de Ramon Lull", "18", "-", "p. 7 e 9", "Libre d'Intenció; Arbre de Filosofia d'Amor; Oracions e Contemplacions; Flors"),
    "LUL-058": ("Obres de Ramon Lull", "19", "Rims, tomo I", "p. 7 e 9", "Lògica del Gatzel; Lo peccat d'Adam; Desconort; Cant de Ramon e outros"),
    "LUL-063": ("Obres de Ramon Lull", "20", "Rims, tomo II", "p. 7 e 9", "Medicina de peccat; Aplicació de l'Art general; Del Consili"),
    "LUL-065": ("Obres de Ramon Lull", "21", "-", "p. 7 e 9", "Libre de Home; Libre de Anima Racional; Libre dels Angels"),
    "LUL-080": ("Obres de Ramon Lull", "01", "-", "p. 7 e 9", "o mesmo livro do LUL-039 (outro arquivo)"),
    "LUL-042": ("Obres de Ramon Lull", "10", "-", "p. 7 e 9", "o mesmo livro do LUL-040 (outro arquivo)"),
    "LUL-083": ("Obres de Ramon Lull", "11", "Arbre de Sciencia, tomo I", "p. 7 e 9", "o mesmo livro do LUL-043"),
    "LUL-085": ("Obres de Ramon Lull", "02", "Libre de Contemplació, tomo I", "p. 7 e 9", "o mesmo livro do LUL-061"),
    "LUL-087": ("Obres de Ramon Lull", "03", "Libre de Contemplació, tomo II", "p. 7 e 9", "o mesmo livro do LUL-067"),
    "LUL-088": ("Obres de Ramon Lull", "04", "Libre de Contemplació, tomo III", "p. 7 e 9", "o mesmo livro do LUL-069"),
    "LUL-092": ("Obres de Ramon Lull", "06", "Libre de Contemplació, tomo V", "p. 7 e 9", "o mesmo livro do LUL-071; 8 páginas fora de ordem (impressas 321 a 336)"),
    "LUL-093": ("Obres de Ramon Lull", "07", "Libre de Contemplació, tomo VI", "p. 7 e 9", "o mesmo livro do LUL-073"),
    "LUL-095": ("Obres de Ramon Lull", "08", "Libre de Contemplació, tomo VII", "p. 7 e 9", "o mesmo livro do LUL-075"),
    "LUL-096": ("Obres de Ramon Lull", "09", "-", "p. 7 e 9", "o mesmo livro do LUL-076"),
    "LUL-097": ("Opera ea quae ad adinventam artem universalem (1598)", "-", "-", "p. 5", "Estrasburgo, Zetzner"),
    "LUL-098": ("Opera ea quae ad adinventam artem universalem (1617)", "-", "-", "p. 1", "Estrasburgo, herdeiros de Zetzner, 1617"),
    "LUL-099": ("Opera ea quae ad adinventam artem universalem (1609)", "-", "-", "p. 3", "Estrasburgo, Zetzner, 1609"),
    "LUL-100": ("Opera ea quae ad adinventam artem universalem (parte final)", "-", "-", "p. 1", "AVISO: começa na página 667 do livro impresso (Giordano Bruno, De Lulliano specierum scrutinio): é só a parte final de um volume"),
    "LUL-101": ("Opera parva", "-", "-", "p. 9", "Palma, Capó; quatro livros"),
    "LUL-103": ("Opera ea quae ad adinventam artem universalem (1651)", "-", "-", "p. 5", "Estrasburgo, herdeiros de Zetzner, 1651, 'editio postrema'"),
    "LUL-104": ("Opusculum de auditu kabbalistico (Paris 1578)", "-", "-", "p. 1", "Paris, Gorbin, 1578"),
    "LUL-105": ("Opusculum de auditu kabbalistico (1601)", "-", "-", "p. 1", "1601; outra edição"),
    "LUL-106": ("Poemas: Desconsolo, Canto de Ramon, O Concílio", "-", "-", "p. 1", "texto digitado"),
    "LUL-107": ("Rhetoricorum nova evulgatio", "-", "-", "p. 1", "Paris, Billaine, 1638 (folha de rosto na p. 1); 96 pontos por polegada (baixa). Ver o par com LUL-108"),
    "LUL-108": ("Rhetoricorum nova evulgatio", "-", "-", "p. 3", "Paris, Billaine, 1638. Ver o par com LUL-107"),
    "LUL-110": ("Secreta secretorum", "-", "-", "p. 1 e 2", "ARQUIVO ESTRAGADO: a página 2 não abre; precisa de outro arquivo"),
    "LUL-111": ("Testamentum (Colônia 1573)", "-", "-", "p. 3", "Colônia, Birckmann, 1573, 'secunda editio'; outra edição"),
    "LUL-112": ("Testamentum (Colônia 1566)", "-", "-", "p. 1", "Colônia, Birckmann, 1566; foto do livro aberto. Ver o par com LUL-113"),
    "LUL-113": ("Testamentum (Colônia 1566)", "-", "-", "p. 5", "Colônia, Birckmann, 1566. Ver o par com LUL-112"),
    "LUL-115": ("Tractat d'astronomia", "-", "-", "p. 1", "texto digitado, latim e catalão"),
    "LUL-116": ("Tractatus brevis de conservatione vitae", "-", "-", "p. 3", "Estrasburgo, Zetzner, 1616. AVISO: faltam 2 páginas do prefácio Ad lectorem (estão no LUL-117)"),
    "LUL-117": ("Tractatus brevis de conservatione vitae", "-", "-", "p. 1", "a mesma edição do LUL-116, outro exemplar"),
    # --- Mário Ferreira dos Santos ---
    "MFS-001": ("A sabedoria da unidade", "-", "-", "p. 1", "texto digitado"),
    "MFS-002": ("A sabedoria das leis eternas", "-", "-", "p. 7", "texto digitado; na própria folha de rosto: 'Enciclopédia, Série III, Mathesis Megiste, Parte II, Tomo IV' (numeração da enciclopédia, não do livro)"),
    "MFS-003": ("A sabedoria do ser e do nada", "I e II", "-", "p. 5", "os dois volumes no mesmo arquivo"),
    "MFS-005": ("A sabedoria dos princípios", "-", "-", "p. 1", "texto digitado"),
    "MFS-006": ("Análise dialéctica do marxismo", "-", "-", "p. 2", "São Paulo, Logos, 1953; capa em cores na p. 1"),
    "MFS-007": ("Análise de temas sociais", "II", "-", "p. 2", "AVISO: o volume I não está na lista (a obra tem 3 volumes, lista do MFS-043, p. 2)"),
    "MFS-008": ("Análise de temas sociais", "III", "-", "p. 2", "AVISO: o volume I não está na lista"),
    "MFS-009": ("Aristóteles e as mutações", "-", "-", "camada de texto", "folha de rosto não vista a olho"),
    "MFS-010": ("Comentário aos Versos Áureos de Pitágoras", "-", "-", "camada de texto", "texto digitado"),
    "MFS-011": ("Constrói tua vitória", "-", "-", "camada de texto", "texto digitado"),
    "MFS-012": ("Convite à filosofia e à história da filosofia", "-", "-", "camada de texto", "ver o par com MFS-013"),
    "MFS-013": ("Convite à filosofia e à história da filosofia", "-", "-", "camada de texto", "o mesmo livro do MFS-012 (outro arquivo)"),
    "MFS-014": ("Curso de integração pessoal", "-", "-", "metadados", "transcrito por Fernando Henriques do Nascimento"),
    "MFS-016": ("Curso de oratória e retórica", "-", "-", "camada de texto", "1962"),
    "MFS-017": ("Dialética concreta", "-", "-", "camada de texto", "texto digitado"),
    "MFS-018": ("Dicionário de pedagogia e puericultura", "I", "-", "p. 2", "AVISO: só o volume I está na lista; capa vermelha fotografada na p. 1"),
    "MFS-019": ("Dicionário de filosofia e ciências culturais", "-", "-", "p. 1", "texto digitado, 1.430 páginas num arquivo"),
    "MFS-021": ("Erros na filosofia da natureza", "-", "-", "p. 1", "texto digitado"),
    "MFS-023": ("Filosofia Concreta", "-", "tomo 1", "p. 1", "Enciclopédia vol. X, 3.ª edição; a obra tem 3 tomos e os 3 estão na lista"),
    "MFS-024": ("Filosofia Concreta", "-", "tomo 2", "planilha", "na p. 1 só a meia folha de rosto 'Filosofia Concreta'; o número do tomo não aparece nas p. 1 e 2"),
    "MFS-025": ("Filosofia concreta dos valores", "-", "-", "p. 1", "texto digitado de um livro impresso (Enciclopédia vol. XI, 1960)"),
    "MFS-029": ("Filosofia Concreta", "-", "tomo 3", "p. 1", "já editado na primeira rodada"),
    "MFS-031": ("Filosofia da crise", "-", "-", "p. 1", "3.ª edição, 1959"),
    "MFS-034": ("Filosofia e cosmovisão", "-", "-", "p. 2", "2.ª edição; AVISO: a folha 1 traz o índice antes da folha de rosto (ordem trocada no scan) e furos de espiral"),
    "MFS-035": ("Filosofia e história da cultura", "III", "-", "p. 2", "os 3 volumes estão na lista"),
    "MFS-038": ("Filosofia e história da cultura", "I", "-", "camada de texto", ""),
    "MFS-040": ("Filosofia e história da cultura", "II", "-", "p. 2", ""),
    "MFS-042": ("Filosofias da afirmação e da negação", "-", "-", "camada de texto", "texto digitado; ver o par com MFS-043 (o livro impresso escaneado)"),
    "MFS-043": ("Filosofias da afirmação e da negação", "-", "-", "p. 1", "2.ª edição, 1962; ver o par com MFS-042"),
    "MFS-044": ("Grandezas e misérias da logística", "-", "-", "camada de texto", "1966"),
    "MFS-045": ("Invasão vertical dos bárbaros", "-", "-", "p. 1", "texto digitado"),
    "MFS-047": ("Lógica e dialética", "-", "-", "metadados", "texto digitado"),
    "MFS-048": ("Métodos lógicos e dialécticos", "II", "-", "p. 2", "os 3 volumes estão na lista"),
    "MFS-049": ("Métodos lógicos e dialécticos", "I", "-", "p. 2", ""),
    "MFS-051": ("Métodos lógicos e dialécticos", "III", "-", "p. 2", ""),
    "MFS-052": ("Noologia geral", "-", "-", "p. 1", ""),
    "MFS-054": ("O Apocalipse de São João", "-", "-", "metadados", "texto digitado"),
    "MFS-055": ("O problema social", "-", "-", "p. 1", "'IX volume da Coleção Problemas Sociais' (numeração da coleção)"),
    "MFS-056": ("O um e o múltiplo em Platão", "-", "-", "p. 2", "capa amarela em cores na p. 1"),
    "MFS-057": ("O homem perante o infinito", "-", "-", "p. 1", "3.ª edição, 1960"),
    "MFS-058": ("O homem que nasceu póstumo", "-", "-", "p. 1", "texto digitado. AVISO a conferir: a lista das obras do autor (MFS-057, p. 2) diz '2 vols.'; este arquivo tem 111 páginas"),
    "MFS-062": ("Ontologia e cosmologia", "-", "-", "p. 1", "'Volume V' (numeração da enciclopédia)"),
    "MFS-063": ("Origem dos grandes erros filosóficos", "-", "-", "metadados", "texto digitado; ver o grupo com MFS-064 e MFS-066"),
    "MFS-064": ("Origem dos grandes erros filosóficos", "-", "-", "p. 1", "AVISO: começa na lista de obras e no índice, sem folha de rosto, e faltam as páginas impressas 14 a 19; ver o grupo"),
    "MFS-066": ("Origem dos grandes erros filosóficos", "-", "-", "p. 1", "idêntico ao MFS-064 página por página (mesmas faltas); a planilha diz '(incompleto)'"),
    "MFS-067": ("Pitágoras e o tema do número", "-", "-", "p. 1 e 2", "IBRASA; capa verde em cores na p. 1"),
    "MFS-068": ("Práticas de oratória", "-", "-", "camada de texto", ""),
    "MFS-069": ("Psicologia", "-", "-", "p. 2", "2.ª edição, 1956 (Enciclopédia vol. III)"),
    "MFS-071": ("Páginas várias", "-", "-", "camada de texto", "1966"),
    "MFS-072": ("Sobre Deus", "-", "-", "camada de texto", "texto digitado"),
    "MFS-074": ("Sociologia fundamental e ética fundamental", "-", "-", "p. 1", "2.ª edição, 1959"),
    "MFS-076": ("Teoria do conhecimento", "-", "-", "p. 1", "3.ª edição, 1958 (Enciclopédia vol. IV)"),
    "MFS-078": ("Teoria geral das tensões", "-", "-", "p. 1", "texto digitado das fichas do autor. AVISO a conferir: uma lista do autor (MFS-064, p. 1) anuncia 'I vol.' e 'II vol.'"),
    "MFS-080": ("Tratado de economia", "II", "-", "p. 1 e 2", "1962; os 2 volumes estão na lista"),
    "MFS-081": ("Tratado de economia", "I", "-", "p. 1", "1962"),
    "MFS-083": ("Tratado de simbólica", "-", "-", "p. 1", "2.ª edição, 1959; ver o par com MFS-087"),
    "MFS-085": ("Tratado de esquematologia", "-", "-", "p. 1", "texto digitado. AVISO: na folha de rosto, 'Manuscrito incompleto e sem revisão final'. Ver o par com MFS-086"),
    "MFS-086": ("Tratado de esquematologia", "-", "-", "camada de texto", "o mesmo texto do MFS-085 (outro arquivo)"),
    "MFS-087": ("Tratado de simbólica", "-", "-", "p. 1 a 3", "o mesmo xerox do MFS-083, com as folhas deitadas; ver o par"),
    "MFS-089": ("Técnica do discurso moderno (1953)", "-", "-", "p. 1 e 2", "1.ª edição, outubro de 1953: outra edição que o MFS-090"),
    "MFS-090": ("Técnica do discurso moderno", "-", "-", "camada de texto", "5.ª edição, novembro de 1960 (p. 2 e 3): outra edição que o MFS-089"),
}


def main() -> int:
    sha = json.loads(SHA.read_text(encoding="utf-8"))
    tipos = {r["ID"]: r for r in json.loads(TIPOS.read_text(encoding="utf-8"))}
    grupos: dict[str, list[str]] = collections.defaultdict(list)
    for ident, v in sha.items():
        grupos[v["sha1"]].append(ident)
    livros = []
    faltam = []
    for ids in sorted((sorted(g) for g in grupos.values()), key=lambda g: g[0]):
        rep = ids[0]
        r = tipos[rep]
        tipo = CORRECAO_DE_TIPO.get(rep, r["tipo"])
        leitura = LEITURA.get(rep)
        if leitura is None:
            faltam.append(rep)
            leitura = ("?", "?", "?", "não lido", "FALTA LER")
        obra, vol, tomo, onde, obs = leitura
        livros.append({"id": rep, "copias": ids, "caminhos": [tipos[i]["caminho"] for i in ids],
                       "autor": r["autor"], "titulo_planilha": r["titulo"], "tipo": tipo,
                       "paginas": r.get("paginas_pdf"), "obra": obra, "volume": vol, "tomo": tomo,
                       "onde_li": onde, "observacao": obs})
    SAIDA.write_text(json.dumps(livros, ensure_ascii=False, indent=1), encoding="utf-8")
    print("| Livro (cópias) | Tipo | Págs. | Obra | Vol. | Tomo/parte | Onde li | Observação |")
    print("|---|---|---|---|---|---|---|---|")
    for l in livros:
        print(f"| {' = '.join(l['copias'])} | {l['tipo']} | {l['paginas']} | {l['obra']} | {l['volume']} | "
              f"{l['tomo']} | {l['onde_li']} | {l['observacao']} |")
    print(f"\n{len(livros)} livros diferentes; {sum(len(l['copias']) for l in livros)} linhas da planilha.",
          file=sys.stderr)
    if faltam:
        print("SEM LEITURA:", faltam, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
