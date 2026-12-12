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

    feitas=[]; antigo=QDialog.exec
    def falso(self): self.show(); feitas.append(self); return 0
    QDialog.exec=falso
    t.escolher_ferramenta(E.FERRAMENTA_MAO); assenta()
    def ad():
        t._alternar_antes_depois(); ate(lambda: t.vista_antes_depois.antes is not None and t.vista_antes_depois.depois is not None,60); gira(.5); foto(j,"13-antes-depois"); print("modo mao", t.aba_atual); medir("antes-depois: depois",arr(t.vista_antes_depois.depois)); medir("antes-depois: antes",arr(t.vista_antes_depois.antes)); t._alternar_antes_depois(); gira(.5)
    tenta("ad",ad)
    def painel():
        t.paineis.alternar("filtro") if "filtro" in str(getattr(t.paineis,"paineis","")) else None
        from ui.widgets import paineis as PP
        t.paineis.alternar(PP.PAINEL_FILTRO); gira(1); assenta(); gira(2); foto(j,"15-painel-filtro")
    tenta("painel",painel)
    def cad():
        from ui.automatico import _guardiao
        from core import automatico as AA
        w=j.abrir_o_automatico(etapa=AA.CADERNOS); w.resize(1300,850); w.show(); gira(1); fc=w.folhas_do_caderno
        ate(lambda: fc._qimagens is not None or fc._pix is not None,120); gira(1); foto(w,"33-caderno")
        b=[x for x in fc.findChildren(QPushButton) if "tela cheia" in x.text()]; print("botoes",[x.text() for x in fc.findChildren(QPushButton)])
        if b: b[0].click(); gira(1); foto(fc.tela_grande,"34-caderno-tela-grande"); 
        if fc.tela_grande: fc.tela_grande.close()
        w.close(); gira(.5)
    tenta("cad",cad)
    def imp():
        from ui.dialogo_impressao import DialogoImpressao
        w=DialogoImpressao(str(livro)); w.resize(1100,800); w.show(); ate(lambda: w.folha_na_tela is not None,60); gira(1); foto(w,"40-montar-para-imprimir"); w.close()
    tenta("imp",imp)
    def ini():
        la=j.tela_inicio.livro_aberto; print([x for x in dir(j.tela_inicio) if "livro" in x.lower() or "folhear" in x.lower()]); print([x for x in dir(la) if not x.startswith("_") and x in LivroDir(la)])
    def LivroDir(o): return [k for k in type(o).__dict__]
    tenta("ini",ini)
    def ini2():
        j._ir_para_o_inicio() if hasattr(j,"_ir_para_o_inicio") else j.telas.setCurrentIndex(0); gira(1); foto(j,"41-inicio-com-cartao")
    tenta("ini2",ini2)
    QDialog.exec=antigo
    print("feito",flush=True); os._exit(0)
if __name__=="__main__": main()
