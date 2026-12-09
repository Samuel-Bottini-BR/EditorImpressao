# Para a gerente copiar no workflow "Testes no Windows" (volta 3 da trava, 09/12/2026)

O workflow mora no ramo `claude/list-server-files-gkos8v` (`.github/workflows/testes-windows.yml`), fora do ramo da
trava. Este arquivo não é um workflow (é `.md`, o GitHub não o roda): é o texto a copiar, como o do juiz do porteiro.

## 1. A Jedi nos testes (D-1015)

O `tests/test_trava_testes_afetados.py` precisa da Jedi (`requirements-dev.txt`, só do desenvolvimento). No job
`suite`, no passo "Bibliotecas (versoes da .venv do Samuel)", depois do `pip install -r .github/requisitos-windows.txt`:

```yaml
          if (Test-Path requirements-dev.txt) { python -m pip install -r requirements-dev.txt }
```

(o passo roda no PowerShell do Windows; o `requirements-dev.txt` vem do ramo testado, depois do `trocar_codigo.sh`).
No PC: `.venv\Scripts\python.exe -m pip install -r requirements-dev.txt`.

## 2. O trabalho "Falha na partida" (D-1007)

Dentro de `jobs:`, no mesmo nível de `suite:`. O nome do trabalho tem de ser exatamente `Falha na partida` (a K21 lê a
marca só no registro dele: `conversa_com_o_github.TRABALHO_DA_FALHA`). E acrescentar `falha_na_partida` ao `needs:` do
job `resumo`.

```yaml
  falha_na_partida:
    name: Falha na partida
    if: ${{ inputs.ramo != '' && inputs.partida != '' && !inputs.velocidade && !inputs.antes_depois && !inputs.so_janela && !inputs.velocidade_ab }}
    runs-on: windows-latest
    timeout-minutes: 60
    steps:
      - name: Codigo do programa (este commit)
        uses: actions/checkout@v4
        with:
          fetch-depth: 0                       # o commit de partida tem de estar no repositório
      - name: Trocar o codigo pelo do ramo pedido
        shell: bash
        env:
          RAMO_PEDIDO: ${{ inputs.ramo }}
        run: bash .github/scripts/trocar_codigo.sh "$RAMO_PEDIDO"
      - name: Python ${{ env.PYTHON_VERSION }}
        uses: actions/setup-python@v5
        with:
          python-version: ${{ env.PYTHON_VERSION }}
          allow-prereleases: true
      - name: Bibliotecas
        run: |
          python -m pip install --upgrade pip
          python -m pip install -r .github/requisitos-windows.txt
          if (Test-Path requirements-dev.txt) { python -m pip install -r requirements-dev.txt }
      - name: Os testes novos no codigo da partida
        shell: bash
        env:
          PARTIDA: ${{ inputs.partida }}       # por variavel, nunca colado no comando
        run: python -m regras_dos_agentes falha-na-partida --partida "$PARTIDA"
```

E o campo novo em `workflow_dispatch.inputs`:

```yaml
      partida:
        description: "Commit de partida da ordem (para o trabalho Falha na partida, D-1007); vazio = nao roda"
        required: false
        default: ""
```

Disparar: `gh workflow run "Testes no Windows" -R Samuel-Bottini-BR/EditorImpressao --ref claude/list-server-files-gkos8v -f ramo=<ramo> -f partida=<commit>`.

**Cuidado:** o `trocar_codigo.sh` precisa deixar o histórico do git (o commit de partida) na pasta; confira se ele faz
`git checkout` (fica) ou copia os arquivos (o `git archive` da partida falharia, e a marca sai "NAO CONFERIDO", nunca
"PASSOU"). **Ressalva, como a do juiz antes dele:** o trabalho roda o `regras_dos_agentes` do ramo do agente; um agente
que mudasse o `falha_na_partida.py` para escrever "PASSOU" seria trapaça de propósito (fica com o conferente, D-925);
para tirar isso, o trabalho rodaria o arquivo do ramo único, como o juiz, depois de a volta 3 ser juntada.
