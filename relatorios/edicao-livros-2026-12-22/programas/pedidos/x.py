p=J.projeto
escreva([(i+1,getattr(x,"borda_preta",None) if hasattr(x,"borda_preta") else None, x.filtro) for i,x in enumerate(p.paginas[:3])])
escreva(p.paginas[0].recorte, p.paginas[1].recorte)
escreva([k for k in vars(p.paginas[0]) ])
