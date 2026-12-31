"""Lista as paginas mexidas a mao no projeto guardado e o corte de cada uma. So le.
Uso: quais_a_mao.py <projeto.json> [paginas do PDF a mostrar inteiras, separadas por virgula]"""
import json, sys
j = json.load(open(sys.argv[1], encoding="utf-8")); P = [p for p in j["paginas"] if not p.get("apagada")]
print("paginas no projeto", len(j["paginas"]), "que saem", len(P))
mao = [(i + 1, p["mexida_a_mao"]) for i, p in enumerate(P) if p.get("mexida_a_mao")]
print(len(mao), mao)
for i in mao: print(i[0], P[i[0] - 1].get("recorte"))
for n in (sys.argv[2].split(",") if len(sys.argv) > 2 else []): print(n, {k: v for k, v in P[int(n) - 1].items() if v not in (None, [], False)})
