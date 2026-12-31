"""As páginas com risco preto de N cm ou mais (de fábrica 3), lidas da saída do riscas.py, numa linha (para o registro).
Uso: python riscas_lista.py <saída do riscas.py> [cm]. Continuação de 24/12."""
import re
import sys
t = open(sys.argv[1], encoding="utf-8").read().splitlines()[1:]
cm = float(sys.argv[2]) if len(sys.argv) > 2 else 3.0
ps = [re.match(r"\s*p\. (\d+)", l).group(1) for l in t
      if re.match(r"\s*p\. \d+", l) and any(float(x) >= cm for x in re.findall(r"([\d.]+) cm", l))]
print(len(ps), ", ".join(ps))
