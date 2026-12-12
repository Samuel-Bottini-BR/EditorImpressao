"""Todos os lugares com imagem de pagina, abertos no programa escondido (12/12/2026). Copia de 12 paginas
da Escola (33 a 44): a pagina 9 daqui e a 41 do livro. Filtro Melhorar na 9. So le."""
import os,sys,time,copy,traceback
from pathlib import Path
S=Path(__file__).parent; R=S/"dados_todas"; (R/"projetos").mkdir(parents=True,exist_ok=True); P=S/"todas"; P.mkdir(exist_ok=True)
os.environ["QT_QPA_PLATFORM"]="offscreen"; os.environ["QT_QPA_FONTDIR"]=r"C:\Windows\Fonts"; os.environ["LOCALAPPDATA"]=str(R/"local")
sys.path.insert(0, r"D:\programas\EditorImpressao"); sys.stdout.reconfigure(encoding="utf-8")
def main():
    import projetos; projetos.pasta_dos_projetos=lambda:R/"projetos"
    import cv2,numpy as np,fitz
    from PySide6.QtWidgets import QApplication,QDialog,QPushButton
    from PySide6.QtCore import QTimer
    from PySide6.QtGui import QImage
    from core import filtros as F
    from core.pdf_io import abrir_pdf,pagina_para_array
    from core.pipeline import processar
    A=Path(r"D:\programas\EditorImpressao-arquivos\TESTES EDITOR DE IMPRESSAO\LIVROS PARA TESTE")
    livro=R/"escola12.pdf"
    if not livro.exists():
        o=fitz.open(next(p for p in A.glob("*.pdf") if p.name.startswith("Na escola"))); n=fitz.open(); n.insert_pdf(o,from_page=32,to_page=43); n.save(livro); n.close(); o.close()
    app=QApplication.instance() or QApplication([])
    from ui.janela_principal import JanelaPrincipal
    from ui import tela_conferir as TC
    from ui.widgets import trilha_agrupada as T, editor_selecao as E
    def gira(seg=0.5):
        f=time.monotonic()+seg
        while time.monotonic()<f: app.processEvents(); time.sleep(.01)
    def ate(c,seg=120):
        f=time.monotonic()+seg
        while time.monotonic()<f:
            app.processEvents()
            try:
                if c(): return True
            except Exception: pass
            time.sleep(.02)
        return False
    def foto(w,n): w.grab().save(str(P/(n+".png")))
    def arr(pix):
        q=pix.toImage().convertToFormat(QImage.Format_RGB888); b=np.frombuffer(q.constBits(),np.uint8).reshape(q.height(),q.bytesPerLine())[:,:q.width()*3].reshape(q.height(),q.width(),3)
        return cv2.cvtColor(b.copy(),cv2.COLOR_RGB2BGR)
    sv=lambda n,a:cv2.imencode(".png",a)[1].tofile(str(P/(n+".png")))
    j=JanelaPrincipal(); j.resize(1500,900); j.show(); gira()
    foto(j,"00-inicio")
    j.abrir_livro(str(livro)); gira(1)
    if getattr(j,"aviso_do_fundo",None) is not None: j.aviso_do_fundo.done(0)
    t=j.tela_conferir; ate(lambda:t.projeto is not None and t.previas is not None); i=8
    pv=lambda:t.previas
    calmo=lambda: pv().ja_pronta(t.indice_pagina,t._dpi_atual) is not None and pv()._pool.activeThreadCount()==0 and pv()._pool_cartoes.activeThreadCount()==0 and not pv()._pedidas
    def assenta():
        for _ in range(4): ate(calmo); gira(.4)
    t.ir_para_pagina(i); assenta(); t._escolher_filtro(F.MELHORAR); assenta()
    # o PDF de verdade desta pagina
    cop=copy.deepcopy(t.projeto)
    for p in cop.paginas: p.apagada=p.indice!=cop.paginas[i].indice
    cop.montar_cadernos=False; cop.caminho_saida=str(R/"p9.pdf"); d=abrir_pdf(processar(cop)); pdf=pagina_para_array(d,0,dpi=300); d.close(); sv("_pdf",pdf)
    pdf=pdf if pdf.ndim==3 else cv2.cvtColor(pdf,cv2.COLOR_GRAY2BGR)
    def medir(n,a):
        if a is None: print(n,"| sem imagem",flush=True); return
        a=a if a.ndim==3 else cv2.cvtColor(a,cv2.COLOR_GRAY2BGR); sv("img-"+n,a)
        h,w=a.shape[:2]; r=cv2.resize(pdf,(w,h),interpolation=cv2.INTER_AREA); g=lambda x:cv2.GaussianBlur(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),(3,3),0).astype(int)
        print(f"{n} | {w}x{h} | diferente do PDF em {100*float((abs(g(a)-g(r))>48).mean()):.2f}% | proporcao {w/h:.3f} (pdf {pdf.shape[1]/pdf.shape[0]:.3f})",flush=True)
    def tenta(nome,fn):
        try: fn()
        except Exception as e: print("ERRO",nome,repr(e)[:200]); traceback.print_exc(limit=3)
    for nome,fer in (("marcar-mao",E.FERRAMENTA_MAO),("dividir",T.FERRAMENTA_DIVIDIR),("cortar",T.FERRAMENTA_CORTAR),("endireitar",T.FERRAMENTA_ENDIREITAR),("mover",T.FERRAMENTA_MOVER),("filtro",T.FERRAMENTA_FILTROS)):
        def f(nome=nome,fer=fer):
            t.escolher_ferramenta(fer); gira(.5)
            if nome!="dividir": assenta()
            else: gira(3)
            foto(j,"10-"+nome)
            aba=t.aba_atual; v=t.visualizadores.get(aba); px=getattr(v,"_pixmap",None) if v is not None else None
            if px is None: px=t.editor_selecao._pixmap
            medir(nome,arr(px) if px is not None else None)
        tenta(nome,f)
    def cart():
        for k,c in t.cartoes.items():
            px=getattr(c,"_pixmap",None) or getattr(getattr(c,"amostra",None),"_pixmap",None) or getattr(getattr(c,"desenho",None),"pixmap",None)
            print("figurinha",k,type(c).__name__, None if px is None else f"{px.width()}x{px.height()}")
        foto(j,"11-figurinhas")
    tenta("cart",cart)
    def mini():
        a=t.tira._miniaturas[i]._pixmap; medir("miniatura",arr(a))
    tenta("mini",mini)
    t.escolher_ferramenta(E.FERRAMENTA_MAO); assenta()
    def lado(): t.definir_mostrar(TC.DUAS); gira(1); assenta(); foto(j,"12-duas-lado-a-lado"); t.definir_mostrar(TC.UMA); assenta()
    tenta("lado",lado)
    def ad():
        t._alternar_antes_depois(); gira(1); assenta(); foto(j,"13-antes-depois"); medir("antes-depois: depois",arr(t.vista_antes_depois.depois)); medir("antes-depois: antes",arr(t.vista_antes_depois.antes)); t._alternar_antes_depois(); gira(.5)
    tenta("ad",ad)
    def todas(): t.abrir_todas_as_paginas(); gira(4); foto(j,"14-todas"); t._voltar_das_todas(None); gira(.5)
    tenta("todas",todas)
    # janelas modais: exec vira show
    feitas=[]; antigo=QDialog.exec
    def falso(self): self.show(); feitas.append(self); return 0
    QDialog.exec=falso
    def amp():
        t.ampliar(comparar=True); w=feitas[-1]; gira(3); assenta(); gira(6); foto(w,"20-ver-de-perto-comparar"); medir("ver de perto",arr(w.vista._pixmap)); medir("comparar: o outro filtro",arr(w.vista_b._pixmap) if w.vista_b._pixmap else None); print("outro =",w.combo_comparar.currentText()); w.close(); gira(.5)
    tenta("amp",amp)
    def tcf():
        t.abrir_filtros_em_tela_cheia(); w=feitas[-1]; gira(8); assenta(); gira(3); foto(w,"21-filtros-tela-cheia"); medir("filtros em tela cheia: depois",arr(w.vista.depois) if w.vista.depois else None); w.close(); gira(.5)
    tenta("tcf",tcf)
    def aut():
        from ui.automatico import _guardiao
        j.abrir_o_automatico(); gira(1); w=j.janela_do_automatico if hasattr(j,"janela_do_automatico") else feitas[-1]
        pn=w.antes_e_depois; parado=lambda: not _guardiao().tarefas
        gira(1); ate(parado); gira(1); ate(parado)
        foto(w,"30-automatico"); a,dp=pn.visor._crus; medir("automatico: antes",a); medir("automatico: depois",dp)
        pn.botao_tela_cheia.click(); gira(1); tc=pn.tela_cheia
        if tc: 
            foto(tc,"31-automatico-tela-cheia"); b=[x for x in tc.findChildren(QPushButton) if x.text()=="comparar"][0]; b.click(); gira(1); ate(parado); gira(1); foto(tc,"32-automatico-comparar"); tc.close(); gira(.5)
        globals()["JA"]=w
    tenta("aut",aut)
    def cad():
        w=globals()["JA"]; fc=w.folhas_do_caderno
        print([x for x in dir(w) if "etapa" in x.lower()][:30]); print([x for x in dir(w.lista if hasattr(w,'lista') else w.painel) if "etapa" in x.lower()][:30] if hasattr(w,'lista') or hasattr(w,'painel') else '')
    tenta("cad",cad)
    QDialog.exec=antigo
    print("feito",flush=True); os._exit(0)
if __name__=="__main__": main()
