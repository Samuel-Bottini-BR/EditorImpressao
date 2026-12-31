"""As notas de cada pagina, tomadas ao olhar cada imagem do lado_a_lado.py. N[p] = texto; pagina que nao esta aqui = "certa"."""
LUZ = "letra perto da lombada quebrada, pior que na foto"
F = "já na foto"
N = {
 1: f"cortada à mão, inteira; o carimbo e o risco de caneta do exemplar saíram, e ficaram pontinhos",
 2: "em branco; no livro também (só a sombra do título do outro lado); folha de outro tamanho",
 3: f"folha de rosto, cortada à mão, inteira; a fita colada e as pontas de um rabisco de caneta estão {F}; ficaram pontas do rabisco e a beirada da fita",
 4: "cortada à mão, inteira; o risco fino embaixo de TODOS OS DIREITOS RESERVADOS saiu falhado (na foto está inteiro)",
 5: "em cinza; cortada à mão, inteira", 6: "em cinza; cortada à mão, inteira", 7: "alguns ee fracos, quase iguais à foto",
 8: "folha torta 6 graus na foto, bem endireitada", 9: "cortada à mão, inteira", 10: "o quadro com chaves está inteiro",
 11: f"{LUZ}: as duas primeiras linhas (Possuímos esquemas, de nossa consciência)", 12: f"pinta em cima de REFLEXOS, {F}",
 13: "em cinza", 14: "cortada à mão, inteira", 15: "em cinza", 16: "cortada à mão, inteira; os quadros estão inteiros", 17: "em cinza",
 19: f"{LUZ}: começo das últimas quatro linhas (imediata, ou, de, o ato) e das duas primeiras", 
 21: f"{LUZ}: quico, cluir, ao estudo", 22: "cortada à mão, inteira", 23: f"{LUZ}: ou de rebeldia, dono)",
 25: f"{LUZ}: começo das linhas da nota (leia, dono, berdade); a nota do pé está inteira", 26: "em branco; no livro também; folha de outro tamanho",
 27: "ERRO de altura: abertura da letra A mais alta que as vizinhas", 29: "em cinza", 31: "em cinza", 33: f"em cinza; 'tornando' riscado, {F}",
 32: f"'médicos' falhado, {F}", 34: f"tracinhos embaixo de 'preferí-', {F}", 35: "cortada à mão, inteira", 36: f"cortada à mão, inteira; letras falhadas (adoção, parte), {F}",
 37: f"{LUZ}, pouco: recimento, ninos, turnas", 40: f"letras falhadas (apoiam-se, sensibilidade), {F}", 41: f"letras falhadas (pudor, comum), {F}",
 42: f"algumas linhas com a letra comida em cima ou embaixo, {F}", 45: "em cinza", 47: f"{LUZ}: reciprocidade, amizade, saliente; tracinhos na margem, {F}",
 48: f"'infantil' falhado, {F}",
}
N.update({
 51: f"mancha pequena em cima de 'praxis', {F}, mais escura no PDF", 52: f"mancha entre 'não' e 'predeterminadas', {F}, mais escura no PDF; letras falhadas (confecção, compreendem), {F}",
 57: f"'determi-' falhado, {F}", 59: "cortada à mão, inteira",
 61: "fotografia (Pitágoras), cortada à mão: inteira, em tons de cinza; reta; a legenda se lê",
 62: "fotografia (Sócrates), cortada à mão: inteira, em tons de cinza; legenda quebrada, pior que na foto: juventude grega, pensamento humano",
 63: f"{LUZ}, pouco: ASCENDÊNCIA", 64: f"tracinho em cima de 'ser-', {F}", 65: f"pinta em cima do C de SOCIAL, {F}; {LUZ}, pouco (carácter, nistra)", 66: f"pinta em 'pode', {F}",
 75: f"cortada à mão, inteira; 'arquiteto' falhado, {F}", 77: f"cortada à mão, inteira; risquinho em 'várias', {F}", 78: "folha torta 4,6 graus na foto, bem endireitada",
 79: "fotografia (Sêneca): inteira, em tons de cinza; torta 5,4 graus na foto e reta no PDF; a legenda se lê",
 80: f"duas fotografias (Siracusa e Cerâmico), cortada à mão: inteiras, em tons de cinza; as legendas se leem; 'Burgo' fraco, {F}",
 81: f"{LUZ}, pouco: porcionar", 85: f"{LUZ}, pouco: pendência, linguagem", 86: f"pontinhos no começo das últimas linhas, {F}", 87: f"em cinza; 'uma' falhado, {F}",
 89: f"{LUZ}, pouco: 'que não'", 90: "em branco; no livro também; folha mais larga que as outras",
 91: f"ERRO de altura: abertura da letra B mais alta que as vizinhas; pontinhos entre duas linhas, {F}",
 95: f"'rodas' e 'quando' falhados, {F}",
})
N.update({101: "cortada à mão, inteira; o número 101 está lá", 102: "em branco; no livro também (só a sombra do texto do outro lado); folha de outro tamanho",
 103: "ERRO de altura: abertura da letra C mais alta que as vizinhas", 105: f"'CAPRICHO' com o C parecendo G, {F}", 107: f"pinta no fim do terceiro parágrafo, {F}"})
N.update({112: f"pinta no meio do branco, {F}", 114: f"risquinhos embaixo da última linha, {F}", 116: f"pontinhos na margem e 'CIÚMES' borrado, {F}",
 117: f"fim de duas linhas falhado (de, indiví-), {F}", 119: f"'em' e 'conseguir' falhados no começo da linha, {F}", 121: f"algumas letras falhadas (respondem, interdependência), {F}",
 122: f"pinta depois de 'mãe', {F}", 124: f"o tracinho de 'con-' (con-tinua) sumiu: na foto está fraco; 'embrionária' falhado, {F}",
 126: f"{LUZ}: imprescindíveis, liderança, inteligência", 127: f"pinta em cima de 'aquilatá-las', {F}", 128: "o começo do quadro das duas colunas está inteiro",
 129: "três fotografias (Aristóteles, Rousseau, aula): inteiras, em tons de cinza, retas; as legendas se leem",
 130: f"duas fotografias (Cos e Tolstoi), cortada à mão: inteiras, em tons de cinza; retas (a de cima inclinada 0,8 grau, {F}); ficou uma faixa de papel cinza claro em volta da primeira; as legendas se leem",
 131: "o fim do quadro das duas colunas está inteiro", 132: f"tracinho em cima de 'decurso', {F}"})
N.update({134: f"'um', 'dilatado' e 'restringidos' falhados e pontinhos embaixo, {F}", 135: f"pontinhos na margem, {F}", 136: f"pontinhos na margem, {F}", 138: f"pinta à direita do texto, {F}",
 140: "cortada à mão, inteira; folha torta 2,5 graus na foto, bem endireitada", 141: "folha torta 2,4 graus na foto, bem endireitada; 2,5 mm mais alta que a 140, como no livro",
 142: f"{LUZ}: fim de sete linhas (do seu crescimen-, pela criança, devidas à herança, diferente)",
 143: f"'CRIANÇA' com um risquinho, {F}", 144: f"{LUZ}: fim de dez linhas (esperança, agravar, não obtêm, deficien-, atenção, especializadas)"})
N.update({145: f"'almofadas' e 'esquecer' falhados, {F}", 146: "em cinza", 147: f"fotografia (baixo-relevo medieval): inteira, em tons de cinza, reta; a legenda se lê, com letras falhadas {F}; pontinhos em volta",
 148: "fotografia (Freud): inteira, em tons de cinza, reta; a legenda se lê", 152: f"traço embaixo do travessão do 148, {F}; 'CRNANÇA' é erro de impressão do livro",
 153: f"fim de 'CRIPTOESTESIA' falhado, {F}", 156: "o número fica mais longe do texto, como no livro"})
N.update({157: "abertura da letra D, cortada à mão, inteira e na altura certa", 158: "em cinza", 160: f"em cinza; 'auto-suficiência' e 'formação' falhados, {F}", 161: f"'de valôres' falhado, {F}",
 162: f"em cinza; pinta depois de 'instru-', {F}", 164: f"{LUZ}: fim de cinco linhas (saber assim, dar-lhes as regras para serem, natureza, poderão, Naturalmente)",
 165: f"risquinhos em cima de 'sante, de uma', {F}", 168: f"tracinho ao lado do número, {F}"})
N.update({169: f"pinta ao lado do número, {F}", 172: "em cinza", 173: f"a lista pula o 3.º: é erro de impressão do livro; pinta na margem, {F}", 174: f"em cinza; pinta depois de 'deve', {F}",
 175: f"risquinhos em 'maioria das dificuldades', {F}", 176: "em cinza", 178: "em cinza", 179: f"'governamentais' falhado, {F}",
 180: f"{LUZ}: fim de cinco linhas (educada na me-, independentemente de tôda, econômica ou social, alguns mais que a); é a pior das que ficaram em preto e branco"})
N.update({183: f"risco de lápis em cima de 'dietética' e de 'um', {F}, onde é cinza claro; no PDF ficou preto (cortada à mão, nada faltou)", 185: f"pontinhos na margem, {F}", 186: f"'ração' falhado, {F}; cortada à mão, nada faltou",
 187: f"pinta depois de 'definido', {F}", 188: "cortada à mão, nada faltou", 190: f"{LUZ}, pouco: 'Divórcio', 'as', 'dentes', 'dar,' com a letra roída", 192: "em cinza"})
