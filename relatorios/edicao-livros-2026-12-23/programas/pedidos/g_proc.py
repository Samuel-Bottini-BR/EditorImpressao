p=J.projeto
escreva({k:getattr(p,k) for k in vars(p) if "borda" in k or "corte" in k.lower()})
GUARDA["arquivo"]="MFS-006-editado-4"; GUARDA["destino"]=str(RAIZ/"saida_edicao3b/pdfs/MFS-006-editado-4.pdf"); GUARDA["nome"]="MFS006d"
