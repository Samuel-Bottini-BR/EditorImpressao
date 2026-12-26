import json,sys
def c(pg,t,f,i,oi,d,od,**k): return dict(pg=pg,titulo=t,frase=f,imp=i,olhar_imp=oi,dig=d,olhar_dig=od,**k)
G=[("01-resumo-o-que-falta.png","Resumo: o que está no livro e não está no digitado",[
 c(16,"1. Falta uma frase inteira: “Cairá fatalmente.”","No digitado, depois de “fadada ao malogro.” já vem “Porque só a síntese”.","cairá fatalmente",[0,1],"malogro porque só",[0,1]),
 c(19,"2. Falta um “não”, e a frase diz o contrário","O livro: “os que não sentem o sono”. O digitado: “os que sentem o sono”.","não sentem",[0],"os que sentem o sono",[1,2]),
 c(99,"3. Outro “não” que se perdeu","O livro: “João podia não estar andando”. O digitado: “João podia 11:10 estar andando”.","estar andando neste",[0],"podia 1110 estar andando",[1],rel=[-125,-15]),
 c(92,"4. Falta a nota do autor, no pé da página","O digitado tem a chamada “(1)” no texto, mas a nota não está em lugar nenhum.","realizamos em",[0,1],"que as concrecione *",[3],folga=130)]),
("02-palavras-pequenas-que-faltam.png","Palavras pequenas que faltam no digitado",[
 c(19,"1. Falta “os”","O livro: “os que buscam estrelas”. O digitado: “que buscam estrelas”.","* que buscam estrêlas",[0],"que buscam estrelas",[0]),
 c(20,"2. Falta “ele”","O livro: “e êle deixa”. O digitado: “e deixa”.","e êle deixa",[1],"e deixa",[0,1])]),
("03-palavras-trocadas.png","Palavras trocadas que mudam a frase (1 de 6)",[
 c(26,"1. “vontade” virou “verdade”","","com a vontade",[2],"com a verdade nalguma",[2]),
 c(17,"2. “une” virou “uno”","","os homens não é o físico",[0],"uno os homens",[0],rel=[-125,-24]),
 c(19,"3. “penetram” virou “peneiram”","","penetram",[0],"peneiram além",[0]),
 c(19,"4. “a exteriorização” virou “na exteriorização”","","exteriorização",[0],"na exteriorização",[0],rel=[-68,-26])]),
("04-palavras-trocadas.png","Palavras trocadas que mudam a frase (2 de 6)",[
 c(47,"1. “devém” virou “devem”","","devém",[0],"devem",[0],pd=47),
 c(53,"2. “retornar aos pontos” virou “retomar aos pontos”","","retornar aos",[0],"retomar aos",[0]),
 c(61,"3. “e a disputa revela” virou “e na disputa, revela”","","disputa revela",[0],"na disputa revela",[0],rel=[-62,-14])]),
("05-palavras-trocadas.png","Palavras trocadas que mudam a frase (3 de 6)",[
 c(85,"1. “dois termos” virou “dois termas”","","dois têrmos",[1],"dois termas",[1]),
 c(104,"2. “Descoberto o do qual” virou “Descoberto o rio qual”","","descoberto o do qual",[2],"descoberto o rio qual",[2]),
 c(105,"3. “termo” virou “formo”","","têrmo",[0],"formo",[0]),
 c(109,"4. “neste caso” virou “neste raso”","","neste caso",[1],"neste raso",[1])]),
("06-palavras-trocadas.png","Palavras trocadas que mudam a frase (4 de 6)",[
 c(132,"1. “penetrar neles” virou “penei neles” (a palavra está apagada no impresso)","","do que penet",[2],"penei neles",[0]),
 c(178,"2. “matéria” virou “mijaria” (trecho apagado no impresso)","","onde ela é",[2],"é mijaria",[1],rel=[60,215]),
 c(185,"3. “prometo cumpri-las” virou “prometo cumpridas”","","prometo *",[1],"prometo cumpridas",[1]),
 c(189,"4. “posso fundamentá-la” virou “posso fundamentada”","","mas posso *",[2],"posso fundamentada",[1])]),
("07-palavras-trocadas.png","Palavras trocadas que mudam a frase (5 de 6)",[
 c(195,"1. “Allah” virou “Allan”","","brahma allah",[1],"brahma allan",[1]),
 c(210,"2. “empíria” virou “empina”","","da empíria",[1],"da empina",[1]),
 c(224,"3. “não se deve julgá-la” virou “não se deve julgada”","","moderna e não se deve *",[5],"deve julgada",[1]),
 c(225,"4. “falta a todos” virou “falta a toldos”","","falta a todos",[2],"falta a toldos",[2])]),
("08-palavras-trocadas.png","Palavras trocadas que mudam a frase (6 de 6)",[
 c(227,"1. “sigo outro rumo” virou “sigo outro ramo”","","outro rumo",[1],"outro ramo",[1]),
 c(230,"2. “o fundamento dessa posição” virou “o fundamento cessa posição”","","dessa posição",[0],"fundamento cessa posição",[1]),
 c(231,"3. “em suas consequências” virou “era suas consequências”","","congruente *",[1],"congruente era suas",[1])]),
("09-letras-erradas-exemplos.png","Letras erradas: três exemplos dos mais comuns",[
 c(14,"1. “uma obra” virou “urna obra”","","* obra animal",[0],"urna obra",[0]),
 c(97,"2. “uma coisa” virou “unia coisa”","","coisa o não",[0],"unia coisa",[0],rel=[-180,-35]),
 c(103,"3. “física” virou “iisica”","","física",[0],"iisica",[0])]),
("10-palavras-dos-dois-lados.png","Dois casos em que o digitado está melhor que o impresso",[
 c(52,"1. O impresso traz “Amente”, sem o espaço","","amente",[0],"a mente",[0,1],pd=53),
 c(107,"2. O impresso traz “patências”; o digitado, “potências”","","patências",[0],"potências",[0])]),
("11-apagado-no-impresso.png","Onde a letra está apagada no impresso",[
 c(21,"1. “ao sabor” ou “no sabor”? Não deu para ler com certeza","O começo da palavra está apagado. O digitado leu “no”.","sabor das",[0],"no sabor",[0],rel=[-118,-40]),
 c(145,"2. “a seu sabor”: dá para ler, mas o digitado traz “a rou sabor”","","sabor",[0],"rou sabor",[0],rel=[-105,-20])]),
("12-nota-que-nao-e-do-livro.png","O que o digitado tem a mais: notas de dicionário",[
 c(14,"“Diastema” ganhou uma nota no pé da página que não existe no livro","No livro não há nota nenhuma nessa página. O digitado tem 13 notas que o livro não tem.","o diástema que",[1],"diastema gr intervalo",[0,1,2])])]
json.dump([dict(arquivo=a,titulo=t,casos=k) for a,t,k in G],open(sys.argv[1],'w',encoding='utf8'),ensure_ascii=False,indent=1)
