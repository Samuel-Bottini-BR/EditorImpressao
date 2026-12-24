# Na janela que abriu depois do segundo "Confirmar e processar" (p29):
#  - "Antes de processar": só clica "continuar assim mesmo" se TODAS as páginas da lista já estiverem em
#    GUARDA["lista_avisos"] (as que eu abri no mosaico do q_ver_avisos). Se houver página nova na lista, NÃO continua e
#    diz quais (lição de 23/12: a janela volta com outras páginas).
#  - "Confirmar" (sem avisos): não faz nada; o p31 segue.
# Continuação de 24/12. Arriscado: continuar sem conferir a lista.
from core import avisos as AV
esperar(3, lambda: modal() is not None)
m = modal()
nome = type(m).__name__ if m else None
escreva("caixa:", nome)
if nome == "JanelaDosAvisos":
    p = J.projeto
    agora = set()
    for a in m.avisos:
        if a.alvo == AV.FOLHA:
            agora |= {pg.indice + 1 for pg in p.paginas if pg.folha == a.indice and not pg.apagada}
        else:
            agora.add(a.indice + 1)
    vistas = set(GUARDA.get("lista_avisos", {}))
    novas = sorted(agora - vistas)
    escreva("páginas na lista:", len(agora), "já vistas:", len(agora & vistas), "novas:", novas)
    if novas:
        escreva("NÃO continuei: há páginas novas na lista; abra-as primeiro (q_ver_avisos)")
    else:
        m.botao_continuar.click()
        escreva("clicado: continuar assim mesmo (todas as páginas da lista foram abertas no mosaico)")
