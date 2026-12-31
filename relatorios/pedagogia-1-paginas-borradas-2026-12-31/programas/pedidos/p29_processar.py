# Clica em "Confirmar e processar" (as caixas que abrem são respondidas pelos pedidos seguintes).
c = J.tela_conferir
escreva("avisos pendentes antes:", sum(1 for p in J.projeto.paginas if p.alertas))
c.botao_processar.click()
escreva("voltou do clique; tela:", J.telas.currentIndex())
