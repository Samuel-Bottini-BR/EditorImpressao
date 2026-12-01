"""Quanto custa a cópia descartável INTEIRA (todos os arquivos do git), para comparar com a de só código."""
import sys, tempfile, time
from pathlib import Path
RAIZ = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(RAIZ))
from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.repositorio_de_prova import RepositorioDeProva
with tempfile.TemporaryDirectory(prefix="copia_inteira_") as p:
    r = RepositorioDeProva.novo(p); t0 = time.perf_counter(); n = 0; tam = 0
    for c in git.arquivos_do_git(RAIZ):
        o = RAIZ / c
        if o.is_file():
            d = r.raiz / c; d.parent.mkdir(parents=True, exist_ok=True); b = o.read_bytes(); d.write_bytes(b); n += 1; tam += len(b)
    t1 = time.perf_counter(); r.commit("partida"); t2 = time.perf_counter()
    print(f"cópia inteira: {n} arquivos, {tam/1e6:.0f} MB, copiados em {t1-t0:.1f} s, commit de partida em {t2-t1:.1f} s, total {t2-t0:.1f} s")
