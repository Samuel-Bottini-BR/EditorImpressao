"""Pilotar o programa de verdade, na tela do Samuel, com o mouse e o teclado do Windows (D-1073).

Conferência da primeira parte da prévia (ordem `ORDEM-conferencia-parte1.md`). O Samuel deixou usar a tela dele, à
vista, com o mouse e o teclado de verdade, inclusive a roda, e não usa o PC enquanto isso.

- `abrir()` abre o programa da cópia (`main.py`) com a pasta de dados separada (LOCALAPPDATA numa pasta nossa) e
  guarda o processo: só esse processo é fechado no fim (`fechar()`, pelo identificador do nosso próprio Popen).
- Antes de cada clique ou tecla, `a_frente()` confere que a janela que está na frente é do NOSSO processo; se não for,
  traz a nossa para a frente e confere de novo; se ainda não for, levanta erro e nada é clicado nem digitado.
- Os cliques, arrastos, a roda e as teclas vão pelo `SendInput` do Windows (o mesmo caminho do mouse de verdade).
- `foto()` tira o print da tela (ImageGrab), em pixels de verdade da tela.
- `elementos()` lê os botões e campos da janela pela Automação da Interface do Windows (o que um leitor de tela lê),
  para achar onde clicar pelo nome que o Kaique vê.

Não mexe em nenhum arquivo do programa. Seguro mudar: tempos de espera. Arriscado: tirar a conferência de `a_frente()`.
"""
from __future__ import annotations

import ctypes
import ctypes.wintypes as W
import json
import os
import subprocess
import time
from pathlib import Path

from PIL import ImageGrab

u32 = ctypes.windll.user32
k32 = ctypes.windll.kernel32
try:
    u32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))   # por monitor v2: coordenadas em pixels de verdade
except Exception:  # noqa: BLE001
    ctypes.windll.shcore.SetProcessDpiAwareness(2)

COPIA = Path(r"D:\programas\EditorImpressao\.claude\worktrees\conferencia-previa-parte1")
PYTHONW = Path(r"D:\programas\EditorImpressao\.venv\Scripts\pythonw.exe")
PYTHONW_BASE = Path(r"C:\Users\fotog\AppData\Local\Python\pythoncore-3.14-64\pythonw.exe")
TRAB = Path(r"C:\Users\fotog\AppData\Local\Temp\claude\s\162267314821\scratchpad\conf1")
ESTADO = TRAB / "processo.json"

# --- SendInput ---------------------------------------------------------------------------------------------------
INPUT_MOUSE, INPUT_KEYBOARD = 0, 1
MOVE, LDOWN, LUP, RDOWN, RUP, WHEEL, ABS, VDESK = 0x1, 0x2, 0x4, 0x8, 0x10, 0x800, 0x8000, 0x4000
KEYUP, UNICODE, EXTENDED = 0x2, 0x4, 0x1


class MOUSEINPUT(ctypes.Structure):
    _fields_ = [("dx", W.LONG), ("dy", W.LONG), ("mouseData", W.DWORD), ("dwFlags", W.DWORD), ("time", W.DWORD),
                ("dwExtraInfo", ctypes.c_size_t)]


class KEYBDINPUT(ctypes.Structure):
    _fields_ = [("wVk", W.WORD), ("wScan", W.WORD), ("dwFlags", W.DWORD), ("time", W.DWORD),
                ("dwExtraInfo", ctypes.c_size_t)]


class _U(ctypes.Union):
    _fields_ = [("mi", MOUSEINPUT), ("ki", KEYBDINPUT), ("pad", ctypes.c_byte * 32)]


class INPUT(ctypes.Structure):
    _fields_ = [("type", W.DWORD), ("u", _U)]


def _enviar(*entradas: INPUT) -> None:
    arr = (INPUT * len(entradas))(*entradas)
    n = u32.SendInput(len(entradas), arr, ctypes.sizeof(INPUT))
    if n != len(entradas):
        raise RuntimeError(f"SendInput recusou ({n} de {len(entradas)}), erro {k32.GetLastError()}")


def _mouse(flags: int, x: int = 0, y: int = 0, dados: int = 0) -> INPUT:
    i = INPUT(type=INPUT_MOUSE)
    i.u.mi = MOUSEINPUT(x, y, ctypes.c_uint32(dados).value, flags, 0, 0)
    return i


def _tecla(vk: int = 0, scan: int = 0, flags: int = 0) -> INPUT:
    i = INPUT(type=INPUT_KEYBOARD)
    i.u.ki = KEYBDINPUT(vk, scan, flags, 0, 0)
    return i


def _abs(x: float, y: float) -> tuple[int, int]:
    vx, vy = u32.GetSystemMetrics(76), u32.GetSystemMetrics(77)
    vw, vh = u32.GetSystemMetrics(78), u32.GetSystemMetrics(79)
    return int(round((x - vx) * 65535 / (vw - 1))), int(round((y - vy) * 65535 / (vh - 1)))


# --- o nosso processo e a nossa janela ------------------------------------------------------------------------------
_proc: subprocess.Popen | None = None


def abrir(args: list[str] | None = None) -> int:
    """Abre o programa da cópia, à vista, com a pasta de dados separada. Devolve o número do NOSSO processo."""
    global _proc
    env = dict(os.environ)
    env["LOCALAPPDATA"] = str(TRAB / "dados")
    env.pop("QT_QPA_PLATFORM", None)
    # O pythonw.exe do .venv é só um lançador: abre o Python de verdade como filho, e a janela nasce no filho (visto em
    # 15/12). Abrimos o Python de verdade direto, como o lançador faz (a variável __PYVENV_LAUNCHER__ aponta o .venv):
    # assim o número do nosso Popen é o do processo da janela.
    env["__PYVENV_LAUNCHER__"] = str(PYTHONW)
    _proc = subprocess.Popen([str(PYTHONW_BASE), "main.py", *(args or [])], cwd=str(COPIA), env=env)
    ESTADO.write_text(json.dumps({"pid": _proc.pid, "nasceu": _nascimento(_proc.pid)}), encoding="utf-8")
    return _proc.pid


def _nascimento(numero: int) -> int | None:
    """A hora em que o processo `numero` nasceu (o Windows reaproveita números; a hora não se repete)."""
    h = k32.OpenProcess(0x1000, False, numero)          # PROCESS_QUERY_LIMITED_INFORMATION
    if not h:
        return None
    try:
        c, e, kk, uu = W.FILETIME(), W.FILETIME(), W.FILETIME(), W.FILETIME()
        if not k32.GetProcessTimes(h, ctypes.byref(c), ctypes.byref(e), ctypes.byref(kk), ctypes.byref(uu)):
            return None
        return (c.dwHighDateTime << 32) | c.dwLowDateTime
    finally:
        k32.CloseHandle(h)


def pid() -> int:
    """O número do NOSSO processo, gravado na hora do Popen; confere que é o mesmo processo (mesma hora de nascer)."""
    if _proc is not None:
        return _proc.pid
    d = json.loads(ESTADO.read_text(encoding="utf-8"))
    if _nascimento(d["pid"]) != d["nasceu"]:
        raise RuntimeError("o nosso programa já fechou (o número não é mais dele): nada a pilotar")
    return d["pid"]


def _pid_da_janela(h) -> int:
    p = W.DWORD()
    u32.GetWindowThreadProcessId(h, ctypes.byref(p))
    return p.value


def _titulo(h) -> str:
    n = u32.GetWindowTextLengthW(h)
    b = ctypes.create_unicode_buffer(n + 1)
    u32.GetWindowTextW(h, b, n + 1)
    return b.value


def janelas() -> list[tuple[int, str, tuple[int, int, int, int]]]:
    """As janelas visíveis do NOSSO processo: (identificador, título, retângulo)."""
    meu, achadas = pid(), []

    @ctypes.WINFUNCTYPE(W.BOOL, W.HWND, W.LPARAM)
    def cada(h, _):
        if u32.IsWindowVisible(h) and _pid_da_janela(h) == meu:
            r = W.RECT()
            u32.GetWindowRect(h, ctypes.byref(r))
            achadas.append((h, _titulo(h), (r.left, r.top, r.right, r.bottom)))
        return True

    u32.EnumWindows(cada, 0)
    return achadas


def principal() -> int:
    """A janela principal do nosso processo (título "Editor de Impressão...")."""
    for h, t, r in janelas():
        if t.startswith("Editor de Impress"):
            return h
    raise RuntimeError(f"janela principal não achada: {janelas()}")


def frente_e_nossa() -> bool:
    h = u32.GetForegroundWindow()
    return bool(h) and _pid_da_janela(h) == pid()


def a_frente(h: int | None = None) -> None:
    """Garante que a janela da frente é do nosso processo; se não for, traz a nossa (h, ou a principal)."""
    if frente_e_nossa():
        return
    h = h or principal()
    for _ in range(3):
        # truque conhecido: uma tecla Alt solta destrava o SetForegroundWindow
        _enviar(_tecla(0x12), _tecla(0x12, flags=KEYUP))
        u32.ShowWindow(h, 9 if u32.IsIconic(h) else 5)
        u32.SetForegroundWindow(h)
        time.sleep(0.3)
        if frente_e_nossa():
            return
    raise RuntimeError("a janela do programa não está na frente: nada foi clicado nem digitado")


def fechar() -> None:
    """Fecha só a NOSSA janela (WM_CLOSE) e espera o NOSSO processo acabar."""
    for h, _t, _r in janelas():
        u32.PostMessageW(h, 0x0010, 0, 0)
    if _proc is not None:
        try:
            _proc.wait(60)
        except subprocess.TimeoutExpired:
            pass


# --- mouse e teclado ----------------------------------------------------------------------------------------------
class _PONTO(ctypes.Structure):
    _fields_ = [("x", W.LONG), ("y", W.LONG)]


def _e_nosso_o_ponto(x: float, y: float) -> bool:
    """O que está na tela no ponto (x, y) é uma janela do NOSSO processo? (WindowFromPoint e a janela-raiz dela.)
    Em 15/12 um item do Histórico rolado para fora da vista tinha coordenada em cima da barra de tarefas, e o clique
    abriu as "Configurações rápidas" do Windows: desde então nenhum clique sai sem esta conferência."""
    h = u32.WindowFromPoint(_PONTO(int(x), int(y)))
    if not h:
        return False
    raiz = u32.GetAncestor(h, 2)                          # GA_ROOT
    return _pid_da_janela(raiz or h) == pid()


def _so_no_nosso(x: float, y: float) -> None:
    if not _e_nosso_o_ponto(x, y):
        raise RuntimeError(f"o ponto ({x:.0f}, {y:.0f}) não é do nosso programa: nada foi clicado")


def mover(x: float, y: float) -> None:
    a_frente()
    ax, ay = _abs(x, y)
    _enviar(_mouse(MOVE | ABS | VDESK, ax, ay))


def clicar(x: float, y: float, duplo: bool = False, direito: bool = False, espera: float = 0.25) -> None:
    a_frente()
    _so_no_nosso(x, y)
    ax, ay = _abs(x, y)
    d, s = (RDOWN, RUP) if direito else (LDOWN, LUP)
    _enviar(_mouse(MOVE | ABS | VDESK, ax, ay))
    time.sleep(0.05)
    _enviar(_mouse(d | ABS | VDESK, ax, ay), _mouse(s | ABS | VDESK, ax, ay))
    if duplo:
        time.sleep(0.05)
        _enviar(_mouse(d | ABS | VDESK, ax, ay), _mouse(s | ABS | VDESK, ax, ay))
    time.sleep(espera)


def arrastar(x0: float, y0: float, x1: float, y1: float, passos: int = 25, pausa: float = 0.02,
             parar_no_fim: float = 0.0) -> None:
    """Aperta em (x0, y0), anda até (x1, y1) em `passos` e solta. `parar_no_fim`: segura parado antes de soltar."""
    a_frente()
    _so_no_nosso(x0, y0)
    _so_no_nosso(x1, y1)
    ax, ay = _abs(x0, y0)
    _enviar(_mouse(MOVE | ABS | VDESK, ax, ay))
    time.sleep(0.1)
    _enviar(_mouse(LDOWN | ABS | VDESK, ax, ay))
    time.sleep(0.15)
    for i in range(1, passos + 1):
        x, y = x0 + (x1 - x0) * i / passos, y0 + (y1 - y0) * i / passos
        bx, by = _abs(x, y)
        _enviar(_mouse(MOVE | ABS | VDESK, bx, by))
        time.sleep(pausa)
    time.sleep(parar_no_fim)
    bx, by = _abs(x1, y1)
    a_frente()
    _enviar(_mouse(LUP | ABS | VDESK, bx, by))
    time.sleep(0.3)


def apertar(x: float, y: float) -> None:
    a_frente()
    _so_no_nosso(x, y)
    ax, ay = _abs(x, y)
    _enviar(_mouse(MOVE | ABS | VDESK, ax, ay))
    time.sleep(0.05)
    _enviar(_mouse(LDOWN | ABS | VDESK, ax, ay))


def andar_apertado(x: float, y: float) -> None:
    a_frente()
    ax, ay = _abs(x, y)
    _enviar(_mouse(MOVE | ABS | VDESK, ax, ay))


def soltar(x: float, y: float) -> None:
    a_frente()
    ax, ay = _abs(x, y)
    _enviar(_mouse(LUP | ABS | VDESK, ax, ay))


def roda(x: float, y: float, cliques: int, ctrl: bool = False) -> None:
    """Gira a roda do mouse sobre (x, y): positivo = para cima (afastar o dedo), um clique = 120."""
    a_frente()
    _so_no_nosso(x, y)
    mover(x, y)
    time.sleep(0.1)
    for _ in range(abs(cliques)):
        a_frente()
        if ctrl:
            _enviar(_tecla(0x11))
        _enviar(_mouse(WHEEL, dados=120 if cliques > 0 else -120))
        if ctrl:
            _enviar(_tecla(0x11, flags=KEYUP))
        time.sleep(0.12)


VK = {"enter": 0x0D, "esc": 0x1B, "tab": 0x09, "ctrl": 0x11, "shift": 0x10, "alt": 0x12, "z": 0x5A, "y": 0x59,
      "a": 0x41, "s": 0x53, "o": 0x4F, "p": 0x50, "del": 0x2E, "back": 0x08, "right": 0x27, "left": 0x25,
      "up": 0x26, "down": 0x28, "pgdn": 0x22, "pgup": 0x21, "home": 0x24, "end": 0x23, "f11": 0x7A, "space": 0x20}


def tecla(*nomes: str) -> None:
    """Aperta uma combinação ("ctrl", "z") e solta na ordem inversa."""
    a_frente()
    vks = [VK[n] if n in VK else ord(n.upper()) for n in nomes]
    _enviar(*[_tecla(v) for v in vks])
    time.sleep(0.03)
    _enviar(*[_tecla(v, flags=KEYUP) for v in reversed(vks)])
    time.sleep(0.2)


def escrever(texto: str) -> None:
    a_frente()
    for ch in texto:
        _enviar(_tecla(scan=ord(ch), flags=UNICODE), _tecla(scan=ord(ch), flags=UNICODE | KEYUP))
        time.sleep(0.005)
    time.sleep(0.2)


# --- print ------------------------------------------------------------------------------------------------------------
def foto(destino: Path | str | None = None, caixa: tuple[int, int, int, int] | None = None):
    img = ImageGrab.grab(bbox=caixa, all_screens=True)
    if destino:
        Path(destino).parent.mkdir(parents=True, exist_ok=True)
        img.save(str(destino))
    return img


AZUL_DA_BOLINHA = (53, 111, 215)


def _onde_fica_a_bolinha() -> tuple[int, int, int, int] | None:
    """A bolinha "Esta página: carregando" fica logo à direita do botão "›" da barra de baixo (ui/tela_conferir)."""
    seta = [e for e in elementos() if e.get("n") == "›" and e.get("t") == "Button" and e["r"][1] > 900]
    if not seta:
        return None
    x0, y0, x1, y1 = seta[0]["r"]
    return x1, y0, x1 + 22, y1                       # só a primeira bolinha (a da página); a do livro vem depois


def bolinha_girando(img, caixa) -> bool:
    import numpy as np
    if caixa is None:
        return False
    a = np.asarray(img)[caixa[1]:caixa[3], caixa[0]:caixa[2]].astype(int)[:, :, :3]
    return int((np.abs(a - np.array(AZUL_DA_BOLINHA)).max(axis=2) < 30).sum()) > 4


def esperar_quieta(caixa=(40, 76, 1870, 790), parada: float = 2.0, limite: float = 90.0, intervalo: float = 0.35):
    """Espera a página chegar: a bolinha da página parada (ela gira enquanto a página não chega, D-1046) e a área de
    trabalho sem mudar por `parada` segundos. Devolve (segundos até chegar, o print inteiro). Limite vencido: levanta
    erro (nunca dá como pronta uma tela que ainda está carregando)."""
    import numpy as np
    t0 = time.time()
    onde = _onde_fica_a_bolinha()
    ultima, desde = None, None
    while True:
        img = ImageGrab.grab(all_screens=True)
        a = np.asarray(img)[caixa[1]:caixa[3], caixa[0]:caixa[2]]
        agora = time.time()
        girando = bolinha_girando(img, onde)
        if not girando and ultima is not None and a.shape == ultima.shape and np.array_equal(a, ultima):
            if desde is None:
                desde = agora
            if agora - desde >= parada:
                return round(desde - t0, 2), img
        else:
            desde = None
        ultima = a
        if agora - t0 > limite:
            raise RuntimeError(f"a página não chegou em {limite} s (bolinha girando: {girando})")
        time.sleep(intervalo)


# --- o que a janela mostra (Automação da Interface do Windows) ------------------------------------------------------
_PS = r"""
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
Add-Type -AssemblyName UIAutomationClient
Add-Type -AssemblyName UIAutomationTypes
$raiz = [System.Windows.Automation.AutomationElement]::RootElement
$cond = New-Object System.Windows.Automation.PropertyCondition([System.Windows.Automation.AutomationElement]::ProcessIdProperty, [int]$args[0])
$jan = $raiz.FindAll([System.Windows.Automation.TreeScope]::Children, $cond)
$saida = New-Object System.Collections.ArrayList
foreach ($j in $jan) {
  $todos = $j.FindAll([System.Windows.Automation.TreeScope]::Subtree, [System.Windows.Automation.Condition]::TrueCondition)
  foreach ($e in $todos) {
    try {
      $c = $e.Current
      if ($c.IsOffscreen) { continue }
      $r = $c.BoundingRectangle
      if ($r.IsEmpty) { continue }
      $st = ''
      if ($c.ControlType.ProgrammaticName -eq 'ControlType.CheckBox') {
        try { $st = $e.GetCurrentPattern([System.Windows.Automation.TogglePattern]::Pattern).Current.ToggleState.ToString() } catch {}
      }
      [void]$saida.Add(@{s=$st; n=$c.Name; t=$c.ControlType.ProgrammaticName.Replace('ControlType.',''); c=$c.ClassName; a=$c.AutomationId; r=@([int]$r.Left,[int]$r.Top,[int]$r.Right,[int]$r.Bottom); h=$c.HelpText; e=$c.IsEnabled})
    } catch {}
  }
}
$saida | ConvertTo-Json -Compress -Depth 4
"""


def elementos() -> list[dict]:
    """Os elementos à vista das janelas do NOSSO processo: nome, tipo, retângulo (pixels de verdade)."""
    arq = TRAB / "uia.ps1"
    arq.write_text(_PS, encoding="utf-8-sig")
    r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(arq), str(pid())],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180)
    txt = r.stdout.strip()
    if not txt:
        return []
    d = json.loads(txt)
    return d if isinstance(d, list) else [d]


def achar(nome: str, tipo: str | None = None, exato: bool = True, lista: list[dict] | None = None) -> list[dict]:
    lista = elementos() if lista is None else lista
    out = []
    for e in lista:
        n = e.get("n") or ""
        if (n == nome if exato else nome.lower() in n.lower()) and (tipo is None or e.get("t") == tipo):
            out.append(e)
    return out


def centro(e: dict) -> tuple[float, float]:
    x0, y0, x1, y1 = e["r"]
    return (x0 + x1) / 2, (y0 + y1) / 2


def clicar_em(nome: str, tipo: str | None = None, exato: bool = True, indice: int = 0, lista=None, **kw) -> dict:
    achados = achar(nome, tipo, exato, lista)
    if not achados:
        raise RuntimeError(f"não achei '{nome}' ({tipo})")
    e = achados[indice]
    clicar(*centro(e), **kw)
    return e
