"""EDITH Windows shortcut and windowed entry point. Install using Setup_EDITH.cmd."""
import os
import sys
from pathlib import Path
import subprocess

HOME = Path(__file__).resolve().parent
VENV = HOME / ".venv" / "Scripts" / "pythonw.exe"
LAUNCHER = HOME / "edith_start.pyw"
ICON = HOME / "edith_release.ico"

def make_icon():
    # Draw a compact version of the dashboard's concentric control.
    from PIL import Image, ImageDraw
    im = Image.new("RGBA",(512,512))
    draw = ImageDraw.Draw(im)
    def bounds(r):
        return (256-r,256-r,256+r,256+r)
    draw.ellipse(bounds(250),fill="#03101f",outline="#1ebcf3",width=12)
    for angle in range(0,360,90):
        draw.arc(bounds(219),angle+6,angle+75,fill="#40eeff",width=23)
        draw.arc(bounds(179),angle+32,angle+110,fill="#127db8",width=12)
    for r,c in [(150,"#08334c"),(121,"#076c8c"),(96,"#11bada"),(71,"#78faff"),(50,"#efffff")]:
        draw.ellipse(bounds(r),fill=c)
    im.save(ICON,format="ICO",sizes=[(n,n) for n in (16,24,32,48,64,128,256)])

def install():
    missing = [p.name for p in (HOME/"edith_app.py",HOME/"edith_app.html",HOME/"desktop_actions.py",VENV,LAUNCHER) if not p.is_file()]
    if missing:
        raise FileNotFoundError("Extract all files beside edith_app.py. Missing: "+", ".join(missing))
    try:
        make_icon()
    except (ImportError,OSError):
        print("Using the Python icon.")
    script = r"""
$ErrorActionPreference = 'Stop'
$desktop = [Environment]::GetFolderPath('DesktopDirectory')
if (-not $desktop) { throw 'Windows desktop folder unavailable.' }
$path = Join-Path $desktop 'EDITH 1.0.lnk'
$shell = New-Object -ComObject WScript.Shell
$shortcut = $shell.CreateShortcut($path)
if ((Test-Path -LiteralPath $path) -and ($shortcut.Description -ne 'EDITH 1.0 desktop assistant')) {
    throw 'An unrelated EDITH shortcut exists. Rename it first.'
}
$shortcut.TargetPath = $env:EDITH_PY
$shortcut.Arguments = '"' + $env:EDITH_ENTRY + '"'
$shortcut.WorkingDirectory = $env:EDITH_HOME
$shortcut.IconLocation = $env:EDITH_ICON + ',0'
$shortcut.Description = 'EDITH 1.0 desktop assistant'
$shortcut.Save()
if (-not (Test-Path -LiteralPath $path)) { throw 'Desktop shortcut was not created.' }
Write-Output "Created $path"
"""
    env = dict(os.environ,EDITH_PY=str(VENV), EDITH_ENTRY=str(LAUNCHER),
               EDITH_HOME=str(HOME),EDITH_ICON=str(ICON if ICON.is_file() else VENV))
    subprocess.run(["powershell.exe","-NoProfile","-NonInteractive","-Command",script],env=env,check=True)
    print("Done. Double-click EDITH 1.0 on your desktop.")

def run():
    os.chdir(HOME)
    for name in ("stdout","stderr"):
        if getattr(sys,name) is None:
            setattr(sys,name,open(os.devnull,"w"))
    from edith_app import launch
    launch()

if __name__ == "__main__":
    if "--install" in sys.argv:
        install()
    else:
        try:
            run()
        except Exception as exc:
            import ctypes
            ctypes.windll.user32.MessageBoxW(None, f"Could not open EDITH.\n{exc}\nCheck your EDITH folder.", "EDITH", 16)
