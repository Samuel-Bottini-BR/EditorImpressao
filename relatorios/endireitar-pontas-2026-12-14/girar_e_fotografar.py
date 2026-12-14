import json, math, os, sys
from pathlib import Path
RAIZ=Path(sys.argv[1]); TMP=Path(sys.argv[2]); graus=float(sys.argv[3])
sys.path.insert(0,str(RAIZ)); os.chdir(RAIZ)
TMP.mkdir(parents=True,exist_ok=True); (TMP/'projetos').mkdir(exist_ok=True)
os.environ['QT_QPA_PLATFORM']='offscreen'; os.environ['LOCALAPPDATA']=str(TMP/'dados')
import time, cv2, numpy as np
from PySide6.QtCore import QPoint, Qt
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication
import projetos; projetos.pasta_dos_projetos=lambda: TMP/'projetos'
from tests.ajudante_do_automatico import rodar_como_o_conferir
from ui.janela_principal import JanelaPrincipal
from ui.tela_conferir import ABA_ANGULO
app=QApplication.instance() or QApplication([])
def esperar(f,m,t=120):
    fim=time.time()+t
    while time.time()<fim:
        app.processEvents(); time.sleep(.02)
        if f(): return
    raise SystemExit('nao chegou: '+m)
def assentar(tela):
    esperar(lambda: not tela.previas._pedidas and tela.previas._pool.activeThreadCount()==0,'assentar')
    for _ in range(40): app.processEvents(); time.sleep(.02)
    esperar(lambda: not tela.previas._pedidas and tela.previas._pool.activeThreadCount()==0,'assentar2')
def foto(w,n):
    w.grab().save(str(TMP/(n+'.png')))
d=json.loads((RAIZ/'gabarito/lista.json').read_text(encoding='utf-8'))['paginas']['palatino_p009']
livro=TMP/'livro.pdf'; livro.write_bytes((RAIZ/'gabarito'/d['pdf']).read_bytes())
j=JanelaPrincipal(); j.resize(1500,1000); j.abrir_livro(str(livro))
esperar(lambda: j.projeto is not None and j.previas is not None,'abrir')
if getattr(j,'aviso_do_fundo',None) is not None: j.aviso_do_fundo.done(0)
if len(sys.argv)<5: assert rodar_como_o_conferir(j, detectar_regioes=True)
tela=j.tela_conferir; j.show(); tela.escolher_ferramenta('endireitar'); assentar(tela)
v=tela.visualizadores[ABA_ANGULO]; foto(v,'1-antes'); foto(j,'1-janela')
a=v._area
pega=next(QPoint(x,y) for y in range(a.top()-30,a.bottom()+30,3) for x in range(a.left()-30,a.right()+30,3) if v._sobre_a_alca(QPoint(x,y)))
c=a.center(); dx,dy=pega.x()-c.x(),pega.y()-c.y()
QTest.mousePress(v,Qt.LeftButton,Qt.NoModifier,pega)
for k in range(1,11):
    r=math.radians(graus*k/10); alvo=QPoint(round(c.x()+dx*math.cos(r)-dy*math.sin(r)),round(c.y()+dx*math.sin(r)+dy*math.cos(r)))
    QTest.mouseMove(v,alvo); app.processEvents()
print('no giro',v.giro_ao_vivo(),'area',a,'widget',v.size()); foto(v,'2-no-giro'); foto(j,'2-janela')
QTest.mouseRelease(v,Qt.LeftButton,Qt.NoModifier,alvo); assentar(tela)
print('solto',v.giro_ao_vivo(),'angulo',tela.projeto.paginas[0].angulo_manual,'recorte',tela.projeto.paginas[0].recorte); foto(v,'3-solto'); foto(j,'3-janela')
import copy, fitz
from core.pipeline import processar
import dataclasses
pr=copy.deepcopy(tela.projeto); print([f.name for f in dataclasses.fields(pr) if 'saida' in f.name or 'destino' in f.name or 'caminho' in f.name])
for n in ('caminho_saida','saida','destino'):
    if hasattr(pr,n): setattr(pr,n,str(TMP/'SAIU.pdf'))
print('gravado em',processar(pr)); g=fitz.open(str(TMP/'SAIU.pdf')); print('paginas',len(g)); g[0].get_pixmap(dpi=100).save(str(TMP/'4-pdf.png')); g.close()
tela.previas.parar(); j.close()
