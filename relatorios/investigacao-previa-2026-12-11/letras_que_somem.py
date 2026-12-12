"""Caminho inteiro (12/12/2026): copia do livro, janela escondida, Melhorar; tela e PDF, com e sem a limpeza embutida."""
import os,sys,shutil,time,copy
from pathlib import Path
R=Path(__file__).parent/"dados"; (R/"projetos").mkdir(parents=True,exist_ok=True)
os.environ["QT_QPA_PLATFORM"]="offscreen"; os.environ["LOCALAPPDATA"]=str(R/"local")
sys.path.insert(0, r"D:\programas\EditorImpressao")
def main():
    import projetos; projetos.pasta_dos_projetos=lambda:R/"projetos"
    import cv2,numpy as np
    from PySide6.QtWidgets import QApplication
    from core import filtros as F
    from core.pdf_io import abrir_pdf
    from core.pipeline import renderizar_pagina
    from ui.janela_principal import JanelaPrincipal
    app=QApplication.instance() or QApplication([])
    A=Path(r"D:\programas\EditorImpressao-arquivos\TESTES EDITOR DE IMPRESSAO\LIVROS PARA TESTE")
    livro=R/"escola.pdf"
    if not livro.exists(): shutil.copyfile(next(p for p in A.glob("*.pdf") if p.name.startswith("Na escola")),livro)
    def esperar(c,s=240):
        f=time.monotonic()+s
        while time.monotonic()<f:
            app.processEvents()
            if c(): return True
            time.sleep(.03)
    j=JanelaPrincipal(); j.resize(1400,860); j.abrir_livro(str(livro))
    for _ in range(20): app.processEvents()
    if getattr(j,"aviso_do_fundo",None) is not None: j.aviso_do_fundo.done(0)
    t=j.tela_conferir; esperar(lambda:t.projeto is not None and t.previas is not None)
    orig=F._limpar_o_papel_de_verdade; pula=lambda o,s,dentro_da_gravura=False:s
    from core import detectar_regioes as D
    ro=D.refinar_para_tinta
    def semb(img,p):
        a,b=ro(img,p); return np.zeros_like(a),np.zeros_like(b)
    sv=lambda n,a:cv2.imencode(".png",a)[1].tofile(str(Path(__file__).parent/n))
    g=lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) if x.ndim==3 else x
    for n in (41,5):
        i=n-1; t.ir_para_pagina(i); t._escolher_filtro(F.MELHORAR); pv=t.previas; calma=0; f=time.monotonic()+240
        while calma<60 and time.monotonic()<f:
            app.processEvents(); ok=pv.ja_pronta(i,t._dpi_atual) is not None and not pv._pedidas and not pv._medidas_a_espera and pv._pool.activeThreadCount()==0
            calma=calma+1 if ok else 0; time.sleep(.03)
        tela=pv.ja_pronta(i,t._dpi_atual); sv(f"int-p{n}-tela.png",tela)
        doc=abrir_pdf(str(livro)); pr=copy.deepcopy(t.projeto)
        for dpi in (110,300):
            for nome,fn,bl in (("com",orig,True),("sembloco",orig,False),("semnada",pula,False)):
                F._limpar_o_papel_de_verdade=fn; D.refinar_para_tinta=ro if bl else semb
                p2=copy.deepcopy(pr); a,_=renderizar_pagina(doc,p2,p2.paginas[i],dpi=dpi); sv(f"b-p{n}-{dpi}-{nome}.png",a)
                extra="" 
                if dpi==110 and nome=="com": extra=f" igual a tela: {a.shape==tela.shape and float((np.abs(g(a).astype(int)-g(tela))>8).mean())}"
                print(n,dpi,nome,a.shape,"tinta %.3f%%"%(100*(g(a)<170).mean()),"dpi da tela",t._dpi_atual,extra,flush=True)
            F._limpar_o_papel_de_verdade=orig; D.refinar_para_tinta=ro
        doc.close()
    pv.parar(); j.close(); [app.processEvents() for _ in range(10)]
if __name__=="__main__": main()
