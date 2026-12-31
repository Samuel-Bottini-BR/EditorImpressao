# O que vi em cada pagina. Quem nao esta em N: certa. O lugar do texto linhas.py tira das medidas, conferidas de olho.
# ERRO_LADO / ERRO_ALTO: paginas em que o lugar do texto conta como erro. DIVIDIDA: folha dividida fora da dobra. IGNORA: a medida do lado ou da altura engana.
ERRO_LADO = set()
ERRO_ALTO = set()
DIVIDIDA = {}
IGNORA = {1, 2, 3, 4, 6, 10, 11, 12, 116, 117, 118}
N = {
 1: 'folha de rosto; o nome do autor não está no scan: a folha já foi fotografada com o título encostado na beirada; título e "2.ª EDIÇÃO" inteiros',
 2: 'verso do rosto; número de biblioteca escrito à mão no branco da esquerda, não cobre texto; ciscos do scan',
 3: 'índice; "250" ou "260" borrado na última linha ("A Estética e a Ética"), já no scan',
 4: 'em branco, como no livro',
 6: 'ERRO: página em branco mais baixa que as outras (17,8 cm; as outras têm 19,4)',
 10: 'ERRO: página em branco mais baixa que as outras (17,8 cm; as outras têm 19,4)',
 12: 'ERRO: página em branco mais baixa que as outras (17,8 cm; as outras têm 19,4)',
 7: 'cisco no alto; a pauta do texto acompanha',
 9: 'texto meio grau torto, como no scan (endireitado pela metade); não atrapalha',
 11: 'página de título; ciscos do scan',
 13: 'letra fraca no começo de algumas linhas ("meus", "rigorosamente", "incita-os"), já no scan',
 14: 'folha torta no scan, bem endireitada; letra fraca à direita, já no scan',
 15: 'risquinho sobre "teve, prèviamente", já no scan',
 19: 'o "i" de "isso" falhado, já no scan',
 20: 'letras falhadas em "filosofia", "Todo", "coisas" e "ficções", já no scan',
 23: 'mancha redonda no branco do pé e cisco sobre o "a" de "afectivas", já no scan',
 24: 'letra falhada em "faz", "Mesopotâmia" e "desinteressado", já no scan; pontinhos no pé',
 25: 'começo das linhas fraco, já no scan',
 28: 'cisco ao lado do texto e letras falhadas ("as", "universalidade"), já no scan',
 31: 'uma pinta solta no alto foi guardada como se fosse texto, e o texto desceu',
 34: 'fim das linhas fraco, já no scan',
 35: 'letra fraca, já no scan',
 36: '"quando é igual" e "têrmos" falhados, já no scan',
 38: 'letra fraca do meio para baixo, já no scan',
 39: '"Analisemos", "Como" e "viver" falhados, já no scan',
 40: 'ponto preto abaixo da última linha, já no scan',
 42: 'cisco sobre o "N" de "SANTOS", já no scan',
 45: 'cisco sobre "surgem", já no scan',
 47: '"aquêles", "têrmo" e "do" falhados, já no scan',
 48: '"verdadeiro", "caso" e "reduzem" falhados, já no scan',
}
