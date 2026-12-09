"""Peça 2: o papel existe em `.claude/agents/`, é o da ordem e lista no `skills:` as skills obrigatórias dele, cada uma em
`.claude/skills/<nome>/SKILL.md` (D-998); o Workflow, que não diz o papel, é recusado (D-907). Pega o E22. Teste:
tests/test_trava_c02_papel.py."""

from __future__ import annotations

import yaml

from ...porteiro_mudancas import QUEM_CONFERE
from ..comum import entrada_do_gancho as eg
from ..comum.ordem_lida import normal
from ..comum.recusa import Recusa

NUMERO = 2
MOMENTOS = (eg.ABRIR_AGENTE,)
PASTA_DOS_PAPEIS = ".claude/agents"
PASTA_DAS_SKILLS = ".claude/skills"
# A tabela "papel → skills obrigatórias", num lugar só (D-998; a gerente diz quais são, 09/12/2026). O papel de quem
# confere é o de `QUEM_CONFERE` (a lista única); todo outro papel é de trabalho.
SKILLS_OBRIGATORIAS = {"trabalho": ("sem-gambiarra",), "conferente": ("sem-gambiarra", "conferir-a-entrega")}


def papeis(raiz) -> list[str]:
    """Os papéis que existem: os arquivos de `.claude/agents/` da pasta principal."""
    pasta = raiz / PASTA_DOS_PAPEIS
    return sorted(p.stem for p in pasta.glob("*.md")) if pasta.is_dir() else []


def skills_obrigatorias(papel: str) -> tuple[str, ...]:
    """As skills que o arquivo do papel tem de listar."""
    return SKILLS_OBRIGATORIAS["conferente" if normal(papel) in QUEM_CONFERE else "trabalho"]


def cabeca(arquivo) -> dict:
    """A frente YAML de um `.md` (entre os dois `---` do começo), como o Claude Code lê; {} se não há. `yaml.YAMLError`
    e `OSError` sobem (a peça 4 recusa)."""
    texto = arquivo.read_text(encoding="utf-8").replace("\r\n", "\n")
    if not texto.startswith("---\n") or "\n---" not in texto[3:]:
        return {}
    dados = yaml.safe_load(texto[4:texto.index("\n---", 3)])
    return dados if isinstance(dados, dict) else {}


def problemas_das_skills(raiz, papel: str) -> list[str]:
    """O que falta para o papel nascer com as skills obrigatórias: listadas no `skills:` (lista YAML ou texto com
    vírgulas) e existindo, sem `disable-model-invocation: true` (a documentação: essa não carrega, e a que falta é
    pulada calada)."""
    lista = cabeca(raiz / PASTA_DOS_PAPEIS / f"{papel}.md").get("skills") or []
    if isinstance(lista, str):
        lista = [s.strip() for s in lista.split(",")]
    listadas = [str(s).strip() for s in lista if str(s).strip()]
    saida = []
    for nome in skills_obrigatorias(papel):
        if nome not in listadas:
            saida.append(f"o papel {papel} não lista a skill {nome} no skills: de {PASTA_DOS_PAPEIS}/{papel}.md")
            continue
        arquivo = raiz / PASTA_DAS_SKILLS / nome / "SKILL.md"
        if not arquivo.is_file():
            saida.append(f"a skill {nome} do papel {papel} não existe ({PASTA_DAS_SKILLS}/{nome}/SKILL.md)")
        elif cabeca(arquivo).get("disable-model-invocation") is True:
            saida.append(f"a skill {nome} tem disable-model-invocation: true e não carrega no agente")
    return saida


def conferir(ctx) -> list[Recusa]:
    """As recusas do papel do pedido (existe, é o da ordem, tem as skills obrigatórias)."""
    e = ctx.entrada
    if e is None:
        return []
    if e.ferramenta == "Workflow":
        return [Recusa(NUMERO, "o Workflow não diz o papel de cada agente", "abra cada agente pelo seu papel")]
    if not e.papel:
        return [Recusa(NUMERO, "o pedido não diz o papel do agente (subagent_type)")]
    if e.papel not in papeis(ctx.raiz):
        return [Recusa(NUMERO, f"o papel {e.papel} não existe em {PASTA_DOS_PAPEIS}/")]
    recusas = []
    if ctx.ordem is not None:
        da_ordem = ctx.ordem.cabecalho().papel
        if da_ordem and normal(da_ordem) != normal(e.papel):
            recusas.append(Recusa(NUMERO, f"o papel do pedido ({e.papel}) não é o da ordem ({da_ordem})"))
    return recusas + [Recusa(NUMERO, p, "quem escreve o skills: do papel é a gerente (D-998)")
                      for p in problemas_das_skills(ctx.raiz, e.papel)]
