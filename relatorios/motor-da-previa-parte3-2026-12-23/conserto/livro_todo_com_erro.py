"""Item 1 da ordem 2 (30/12/2026): o que acontece quando uma ferramenta falha no AUTOMÁTICO ou no livro todo, e o que o programa diz.

Abre uma cópia do Gradus (folhas 7 a 14, duas páginas por folha) no programa de verdade, escondido, roda o Automático pelo mesmo fio
do botão "Rodar", com um erro posto de propósito, e anota: onde cada folha foi dividida, os avisos do "Para revisar", as caixas de
aviso que apareceriam e o erros.log. Depois faz o PDF e guarda a soma de cada página. O ERRO É PEÇA DE MENTIRA (a DLL devolvendo
"faltou memória", ou MemoryError ao abrir uma folha); o resto é o programa de verdade.

Uso: livro_todo_com_erro.py <caso> <livro.pdf> <saida.json>      (CONF_CODIGO e CONF_DADOS como em ../conferencia-parte3/comum.py)
Casos: nenhum, dividir, conteudo, endireitar, uma_folha. Não muda nada do programa."""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "conferencia-parte3"))
from comum import *  # noqa: F403, E402

from core import analise  # noqa: E402
from core import automatico as A  # noqa: E402
from core import st_ferramentas as st  # noqa: E402

caso, livro, saida = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
FUNCAO = {"dividir": "st_ferramentas_dividir", "conteudo": "st_ferramentas_caixas", "endireitar": "st_ferramentas_endireitar"}
chamadas = []


def por_o_erro():
    if caso in FUNCAO:
        verdadeira = st.BibliotecaScanTailor.funcao
        st.BibliotecaScanTailor.funcao = lambda self, nome: (
            (lambda *_a: chamadas.append(1) or st.ERRO_MEMORIA) if nome == FUNCAO[caso] else verdadeira(self, nome))
    elif caso == "uma_folha":
        import core.pdf_io as pdf_io
        verdadeira = pdf_io.pagina_para_array

        def abre(doc, indice, *a, **k):
            if indice == 3:                                     # só a quarta folha
                chamadas.append(1)
                raise MemoryError("de mentira")
            return verdadeira(doc, indice, *a, **k)
        pdf_io.pagina_para_array = abre                         # core/automatico.medir o importa na hora


j = janela_com(livro)
t = j.tela_conferir
caixas = []
j.avisar = lambda mensagem, titulo="Um momento": caixas.append([titulo, mensagem])     # a caixa esperaria um clique
j._avisar_da_gravura = lambda *_: None
assentar(t)
por_o_erro()
pedido = A.Pedido([A.DIVIDIR, A.ENDIREITAR, A.CORTAR, A.LIMPAR],
                  {"dividir_folhas": True, "endireitar": True, "cortar_bordas": True, "filtro_padrao": "preto_e_branco",
                   "cortar_pelo_conteudo": True, "dividir_como": "scantailor"})
j.rodar_o_automatico(pedido=pedido, perguntar=False)
esperar(lambda: j.tarefa is None or not j.tarefa.isRunning(), 600, "automatico")
for _ in range(200):
    QCoreApplication.processEvents()
p = t.projeto
r = {"caso": caso, "caixas": caixas, "paginas": len(p.paginas),
     "folhas": [[f.dividir, round(f.posicao_corte, 4), round(float(f.angulo_detectado or 0), 2)] for f in p.folhas]}
if len(p.paginas) > len(p.folhas):
    assentar(t, 1800)
    n = len(p.paginas)
    pdf = pdf_de_verdade(p, set(range(n)), "prova")
    r["pdf"] = {i + 1: [im.shape[1], im.shape[0], hashlib.blake2b(im.tobytes(), digest_size=8).hexdigest()] for i, im in pdf.items()}
r["para_revisar"] = sorted({analise.descrever(c).titulo for x in list(p.paginas) + list(p.folhas) for c in x.alertas_pendentes})
r["o_erro_aconteceu"] = len(chamadas)
log = list(DADOS.rglob("erros.log"))
r["erros.log"] = [l for l in log[0].read_text(encoding="utf-8").splitlines() if l and not l.startswith(" ")][:12] if log else []
saida.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in r.items() if k != "pdf"}, ensure_ascii=False), flush=True)
fechar(j)
