"""Um projeto de prova de verdade para os testes das peças: a pasta principal no ramo único, o Livro, um papel de agente,
uma ordem guardada e a cópia de trabalho dela no seu ramo, saindo da partida. Cada teste muda só o que quer provar."""

import json
from pathlib import Path

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.repositorio_de_prova import RepositorioDeProva
from regras_dos_agentes.trava import chamador
from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from regras_dos_agentes.trava.comum import ordens_que_contam
from tests.trava_ordem_de_exemplo import CAMINHO, ordem

RAMO = "prova-2026-12-08"


class Projeto:
    def __init__(self, tmp_path: Path):
        self.repo = RepositorioDeProva.novo(tmp_path)
        self.raiz = self.repo.raiz
        git.configurar(self.raiz, "user.name", "prova")
        git.configurar(self.raiz, "user.email", "prova@exemplo")
        self.livro = {
            "D-605": "| D-605 | 03/11/2026 | \"nenhuma função nova [...]\" | x | x | x | x | x | x |",
            "D-957": "| D-957 | 08/12/2026 | \"a trava nova é uma peça por conferência\" | x | x | x | x | x | x |",
            "D-968": f"| D-968 | 08/12/2026 | \"pode\" à ordem `{CAMINHO}` | x | x | x | x | x | x |",
        }
        self.repo.escrever(".claude/agents/implementador.md", "---\nname: implementador\n---\n")
        self.repo.escrever(".claude/agents/verificador.md", "---\nname: verificador\n---\n")
        self.repo.escrever("regras_dos_agentes/exemplo.py", "X = 1\n")
        self.repo.escrever("CLAUDE.md", "# regras de prova\n")
        self._gravar_livro()
        self.partida = self.repo.commit("base")
        git._rodar_para_escrever(self.raiz, "branch", "-M", ordens_que_contam.RAMO_UNICO)
        self.copia = (tmp_path / "copia-prova").resolve()
        self.repo.criar_copia_de_trabalho(self.copia, RAMO)
        self.ordem_texto = self.ordem()
        self.gravar_ordem(self.ordem_texto)

    def _gravar_livro(self):
        self.repo.escrever("docs/plano/DECISOES.md", "# Livro\n\n" + "\n".join(self.livro.values()) + "\n")

    def decisao(self, numero: str, linha: str) -> None:
        """Acrescenta (ou troca) uma decisão no Livro e guarda no ramo único."""
        self.livro[numero] = linha
        self._gravar_livro()
        self.repo.commit(f"livro {numero}")

    def cabecalho(self, **trocas) -> str:
        linhas = {"Papel do agente": "implementador", "Tipo de serviço": "regras dos agentes",
                  "Cópia de trabalho": f"`{self.copia.as_posix()}`", "Ramo": f"`{RAMO}`",
                  "Commit de partida": f"`{self.partida[:8]}`", "Modelo": "Opus", "Esforço": "médio"}
        linhas.update({k.replace("_", " "): v for k, v in trocas.items()})
        return "\n".join(f"- **{k}:** {v}" for k, v in linhas.items() if v is not None)

    def ordem(self, cabecalho: dict | None = None, **trocas) -> str:
        return ordem(Cabeçalho=self.cabecalho(**(cabecalho or {})), **trocas)

    def gravar_ordem(self, texto: str, caminho: str = CAMINHO, guardar: bool = True) -> Path:
        arquivo = self.repo.escrever(caminho, texto)
        if guardar:
            self.repo.commit(f"ordem {caminho}")
        return arquivo

    def ctx_abrir(self, papel="implementador", modelo="opus", esforco="medium", prompt=None, ferramenta="Agent"):
        """O contexto de abrir agente, montado pelo chamador a partir do JSON do gancho (como o Claude Code manda)."""
        dados = {"subagent_type": papel, "model": modelo, "effort": esforco,
                 "prompt": prompt if prompt is not None else f"Ordem de serviço: `{CAMINHO}`\nFaça o serviço."}
        entrada = json.dumps({"hook_event_name": "PreToolUse", "tool_name": ferramenta,
                              "tool_input": {k: v for k, v in dados.items() if v is not None}})
        return chamador.contexto_do_gancho(entrada, self.raiz)

    def ctx_comando(self, momento=eg.PODE, caminho: str = CAMINHO, **extra):
        return chamador.contexto_do_comando(momento, self.raiz / caminho, **extra)
