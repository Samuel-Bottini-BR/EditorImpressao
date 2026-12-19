"""Grava o relatorio para o Samuel nos tres formatos (relatorio.gravar). Os numeros vem dos .json desta pasta: se um deles
nao bater com o texto, o programa para em vez de gravar.

Uso (da raiz da copia): python relatorios/contas-repetidas-2026-12-19/provas/gravar_relatorio.py"""
import comum

import json

import relatorio

P = comum.AQUI


def ler(nome):
    return json.loads((P / nome).read_text(encoding="utf-8"))


comparacoes, contagens = ler("comparacoes.json"), ler("contagens.json")
regua = {p: {f["passo"]: f for f in ler(f"regua-{p}.json")} for p in ("palatino_p066", "escola_p035")}
medida, gravura = ler("medida_da_letra.json"), ler("gravura_uma_vez.json")


def conferir(certo, o_que):
    if not certo:
        raise SystemExit(f"o numero nao bate: {o_que}")


# --- as frases do relatorio que dependem de numero -----------------------------------------------------------------
IGUAIS = ("tinta", "sauvola", "capa", "sem_tinta", "cinza", "cor", "luz", "nivel", "engordar", "areas", "corte", "todas")
conferir(len(comparacoes) == 12 and all(v[t]["iguais"] for v in comparacoes.values() for t in IGUAIS), "as 12 iguais")
conferir(all(v["sem_troca_no_fim"]["iguais"] for v in comparacoes.values()), "sem troca no fim")
conferir(all(comparacoes[f"{p} melhorar"]["fundo_pronto"]["iguais"] for p in comum.PAGINAS), "Melhorar com o fundo pronto")
borda = comparacoes["escola_p035 magico_pro"]["fundo_pronto"]
conferir(borda["pontos"] == 548 and round(borda["media_onde_muda"]) == 5 and borda["maior"] == 21, "a borda da gravura")
conferir(all(comparacoes[f"{p} magico_pro"]["fundo_pronto"]["iguais"] for p in comum.PAGINAS[1:]), "so a Escola muda")
juntar = [v["sem_ida_e_volta"] for v in comparacoes.values() if "sem_ida_e_volta" in v]
conferir(len(juntar) == 8 and not any(f["iguais"] for f in juntar), "juntar os passos de cor muda nas 8")
pior, melhor = max(f["fracao"] for f in juntar), min(f["fracao"] for f in juntar)
conferir(0.045 < pior < 0.055 and 0.005 < melhor < 0.0065, "juntar: de 0,6% a 5%")
conferir(max(f["media_onde_muda"] for f in juntar) < 2.5 and max(f["maior"] for f in juntar) == 69, "juntar: tons")
conferir(all(c["iguais"] for g in gravura.values() for c in g["cartoes"].values()) and len(gravura) == 4
         and all((g["procuras_cada_um_por_si"], g["procuras_aproveitando"]) == (3, 1) for g in gravura.values()), "a gravura")
conferir(all(f["iguais"] for r in regua.values() for f in r.values()), "a regua")
conferir([medida[f"melhorar, {n} ao mesmo tempo, cabem 4"]["feitas"] for n in (1, 8)] == [20, 50]
         and medida["melhorar, 12 ao mesmo tempo, cabem 64"]["feitas"] == 20
         and all(m["paginas_iguais_as_de_uma_por_vez"] for m in medida.values()), "a medida da letra")
conferir(all(contagens[f"{p} preto_e_branco"]["contas"].get("Melhorar") is None for p in comum.PAGINAS), "PB sem Melhorar")
sobra = {c: 100 * v["quem_usa"]["o filtro da pagina"]["fracao"] for c, v in comparacoes.items() if "quem_usa" in v}
conferir(len(sobra) == 8 and 12.9 < min(sobra.values()) and max(sobra.values()) < 27.5, "quem usa")


def linha_da_regua(passo, rotulo):
    casas = [regua[p][passo] for p in ("palatino_p066", "escola_p035")]
    return (f"| {rotulo} | " + " | ".join(f"{c['hoje']} → {c['uma_vez_por_filtro']} → **{c['guardando_entre_os_passos']}**"
                                         for c in casas) + " |")


TEXTO = f"""# Por que o programa é lento: as contas que ele faz mais de uma vez

**Do que se trata.** Você perguntou por que o programa demora. Li o código dos filtros e contei, em quatro páginas, quantas vezes
cada conta é feita. É só pesquisa: nada mudou no programa nem no PDF.

## A resposta

1. **Sim, o programa repete muita conta.** No Melhorar e no Mágico pro, ele pergunta três vezes "onde há tinta?" na mesma
   página, e refaz várias outras contas.
2. **Quase tudo dá para tirar sem mudar a imagem.** Tirei as repetições uma a uma, nas quatro páginas e nos três filtros: a
   página saiu igual, ponto por ponto.
3. **Em volta do filtro também se repete:** a régua, os filtros em tela cheia e o Automático refazem o que já estava pronto.
4. **O motor da prévia não precisa ser refeito.** Os três primeiros consertos ficam dentro do filtro, e o motor nem percebe.
   Outros dois só fazem ele guardar mais coisas.
5. **Não é culpa do Python sozinho.** As contas na página já rodam em C e C++. O que vi foi conta demais, e repetida.

## O que se repete

As páginas: Na escola de Jesus 35 (pintura), Siebmacher 9 (gravura de traço), Palatino 66 (texto) e Graduale 221 (grande). Todas
endireitadas, cortadas e com a gravura procurada.

| o que se repete | onde | quantas vezes | sai igual sem repetir? |
|---|---|---|---|
| "Onde há tinta?" | Melhorar e Mágico pro | 3 (no Preto e branco, 2) | **Sim**, nas 4 páginas |
| Separar a tinta do papel | Melhorar e Mágico pro | 4 ou 5, para 2 perguntas diferentes | **Sim**, nas 4 |
| O filtro Melhorar inteiro | Melhorar, quando a gravura passa de um quarto da folha | 2 na página toda, mais 1 em cada gravura | **Sim**, na Escola 35, a única das 4 com gravura assim |
| O filtro Melhorar inteiro | **Mágico pro**, com gravura grande | 1 na página toda, só por causa da gravura | **Não.** Muda 548 pontos na beirada dela (imagem abaixo) |
| Página em cinza, contas de cor, luz da folha, nível do papel, "é capa?", "há tinta?" | quase tudo no Melhorar e no Mágico pro | até 14 vezes a mesma | **Sim**, nas 4 |
| Procurar a gravura | os filtros em tela cheia, com a página no Original (na segunda parte da prévia, também os cartões) | 1 para cada filtro (3), e mais 1 quando você escolhe um | **Sim**, nas 4: com uma procura só, os três filtros saem iguais |
| Abrir a folha, medir o corte, procurar a gravura | cada clique no Automático | tudo de novo a cada opção | não conferi |
| O que não depende da régua | cada parada da régua | o filtro inteiro | **Sim**, em 2 páginas (Palatino 66 e Escola 35) |
| Medir a grossura da letra | ao gerar o PDF, com várias páginas juntas | 50 vezes para 20 medidas, com 8 páginas juntas | **Sim**, num livro de 16 páginas |

**A medida da letra é a surpresa.** O programa já guarda essa medida para não repetir, mas só tem lugar para quatro. Com muitas
páginas sendo feitas ao mesmo tempo, uma empurra a da outra para fora. Com uma página por vez, não se repete.

**O Preto e branco repete pouco.** Ele não roda o Melhorar por causa da gravura, como o Mágico pro faz.

## Quanto sobra de conta

Quantas vezes o filtro percorre a página inteira (em contas de biblioteca, sem contar a procura da gravura). Os três números
são: hoje → sem repetir dentro do filtro → guardando também de um clique para o outro.

| o que você faz | Palatino 66 | Escola 35 |
|---|---|---|
{linha_da_regua("escolher o Melhorar", "escolher o Melhorar")}
{linha_da_regua("regua do Melhorar para 60", "mexer na régua do Melhorar")}
{linha_da_regua("trocar para o Magico pro", "trocar para o Mágico pro")}
{linha_da_regua("regua do Magico pro para 60", "mexer na régua do Mágico pro")}
{linha_da_regua("trocar para o Preto e branco", "trocar para o Preto e branco")}

Isto é quantidade de conta, **não é tempo**: umas são mais pesadas que outras. Não medi tempo, como você pediu. Do relatório da
prévia, no seu computador, em dezembro: trocar para o Melhorar leva 1,9 segundo na página do meio e 7,5 na Graduale 221.

**E há conta que nem aparece na página.** No Melhorar e no Mágico pro, só de 13% a 27% dos pontos usam o resultado do filtro da
página inteira. O resto é pintado por cima logo depois: o papel vira branco, e a letra é tirada do original. Não sugiro mudar
isso agora, porque passa pelas limpezas que você ainda vai rever.

## Por onde começar, do mais seguro ao mais arriscado

| ordem | o conserto | muda a imagem? | o que toca no motor da prévia |
|---|---|---|---|
| 1 | O Melhorar com gravura grande usa o que já está pronto | não | nada |
| 2 | Dar lugar para mais medidas da letra | não | nada |
| 3 | Dentro do filtro, cada conta uma vez só, e a resposta passa de um passo para o outro | não | nada |
| 4 | Procurar a gravura uma vez para todos os filtros da página | não | ele guarda mais uma coisa: a gravura achada |
| 5 | A régua só refaz o que depende dela | não, nas 2 páginas conferidas | ele guarda as respostas da página. Gasta mais memória, e nas páginas muito grandes o limite de hoje já é apertado |
| 6 | O Automático aproveita a folha, o corte e a gravura de um clique para o outro | não conferi | nada na página grande; o Automático ganha o que guardar |
| 7 | Juntar vários passos numa peça em C++ | não conferi; pode mudar 1 tom | nada |
| 8 | Mágico pro sem o Melhorar a mais, e juntar passos de cor | **sim, pouco**: só se você olhar e aprovar | nada |

**A segunda parte da prévia pode continuar antes destes.** Ela já resolve uma parte: os cartões, a tela cheia e o "Ver de perto"
deixam de abrir a folha outra vez. O conserto 4 é o que falta nela: sem ele, cada cartão procura a gravura sozinho.

## As duas que mudam a imagem

**1. O Mágico pro com gravura grande.** Hoje ele faz o Melhorar na página toda só para a beirada da gravura. Sem isso mudam 548
pontos em 5,7 milhões, em média 5 tons de 255. A olho não vi diferença.

![Na escola de Jesus 35, Mágico pro](provas/imagens/relatorio-borda-da-gravura.png)

**2. Juntar dois passos de cor.** Muda de 0,6% a 5% dos pontos, quase sempre 1 ou 2 tons. Alguns poucos mudam bem mais (o maior, 69
tons). A olho também não vi, mas é mudança na letra inteira. Não recomendo agora.

![Palatino 66, Mágico pro](provas/imagens/relatorio-juntar-cor.png)

## Python é o problema?

Não do jeito que parece. No nosso programa, o Python só manda: quem percorre a página são peças em C e C++ (OpenCV, DoxaPy, as
do ScanTailor). O que vi foi ele mandar fazer conta demais. É a minha leitura do código: sem o tempo de cada passo, não dá para
provar quanto cada uma pesa.

- **O ScanTailor** é todo em C++. Faz o cinza da página uma vez, ao abrir, e separa a tinta uma vez. E não tem um filtro como o
  Melhorar ou o Mágico pro.
- **O programa do Internet Archive** é em Python, como o nosso, com as contas pesadas numa linguagem que vira C. Também faz o
  cinza uma vez só.

A lição dos dois é a mesma: fazer a conta uma vez e passar a resposta adiante. Trocar de linguagem vem depois.

## O que não deu para confirmar

- **Quanto tempo cada conserto tira.** O histórico não tem o tempo de cada passo, e não medi.
- **O notebook do Kaique.** Quantas páginas ele faz juntas depende da memória livre na hora. Não contei lá.
- **Quatro páginas não são o acervo.** Antes de cada conserto entrar, a comparação precisa rodar em todas as páginas de teste.
- **As opções desligadas de fábrica** (igualar a luz, desentortar, reduzir cores, "Só as letras") não foram contadas.
- **A segunda parte da prévia** foi lida e imitada, não rodada.

(Para consulta: pedido D-1079. Onde fica cada conta no código, e as provas: `ONDE-PAREI.md` e a pasta `provas`.)
"""

if __name__ == "__main__":
    print({k: round(v, 1) for k, v in sobra.items()})
    print({k: str(v) for k, v in relatorio.gravar(TEXTO, P.parent / "contas-repetidas").items()})
