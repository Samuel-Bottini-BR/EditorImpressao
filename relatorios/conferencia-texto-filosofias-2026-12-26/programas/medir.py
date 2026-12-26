"""Mostra o que ha em cada um dos dois PDFs (paginas, tamanho, imagens, texto, indice). So le."""
import fitz, sys
for p in sys.argv[1:]:
    d = fitz.open(p); print(p, len(d), d.metadata); print(d.get_toc()[:60])
    for i in list(range(0,5))+[len(d)//2, len(d)-1]:
        g = d[i]; print(i+1, g.rect, [x[2:6] for x in g.get_images()][:3], len(g.get_text()))
    print(sum(len(g.get_text()) for g in d))
