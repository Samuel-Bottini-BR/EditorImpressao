import sys,json,copy,time,os
os.environ["LOCALAPPDATA"]=r"C:\Users\fotog\AppData\Local\Temp\claude\s\265229067787\scratchpad\pedag\dados"
sys.path.insert(0,"D:/programas/EditorImpressao")
import fitz,numpy as np,cv2
from modelos import Projeto
from core import pipeline, preto_e_branco_scantailor as st
from core.selecao import Selecao, retangulo, GRAVURA
S=sys.argv[1]; alvo=int(sys.argv[2])
d=json.load(open("D:/programas/EditorImpressao-arquivos/projetos-dos-livros/dados-2/EditorImpressao/projetos/pedagogia-1/projeto.json",encoding="utf-8"))
if "projeto" in d and isinstance(d["projeto"],dict): d=d["projeto"]
P=Projeto.de_dicionario(d); doc=fitz.open(P.caminho_entrada)
pg=[p for p in P.paginas if not p.apagada][alvo-1]; print(pg.indice)
i=P.paginas.index(pg)
def faz(nome,**k):
    q=copy.deepcopy(pg); marca=k.pop("marca",False)
    for a,b in k.items(): assert hasattr(q,a),a; setattr(q,a,b)
    if marca:
        q.guardar_selecao(Selecao(regioes=[retangulo(0,0,1,1,GRAVURA)]))
        q.gravuras_em_tons_de_cinza=True
    P.paginas[i]=q; t=time.time()
    im,_=pipeline.renderizar_pagina(doc,P,q,dpi=300)
    cv2.imwrite(f"{S}/{alvo}-{nome}.png", im if im.ndim==2 else cv2.cvtColor(im,cv2.COLOR_RGB2BGR)); print(nome,im.shape,round(time.time()-t,1),flush=True)
faz("original",filtro="original")
for f in (50,75,100): faz(f"auto-{f}",forca_preto=f)
for a in ("sauvola","otsu","wolf")+st.CODIGOS:
    for f in (50,75): faz(f"{a}-{f}",forca_preto=f,algoritmo_preto_branco=a)
faz("melhorar",filtro="melhorar"); faz("melhorar-0",filtro="melhorar",clareza_melhorar=0); faz("melhorar-25",filtro="melhorar",clareza_melhorar=25)
faz("melhorar-luz",filtro="melhorar",luz_igualar=True); faz("magico",filtro="magico_pro"); faz("magico-0",filtro="magico_pro",intensidade_magico=0)
faz("cinza-area",marca=True); faz("cinza-area-luz",marca=True,luz_igualar=True)
