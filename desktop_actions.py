"""Windows actions. Only called after matching a known action and confirming in the UI."""
import os, ctypes, shutil, subprocess, webbrowser
from datetime import datetime
from pathlib import Path
from urllib.parse import quote_plus

def open_application(cmd):
    name=cmd.removeprefix('open ')
    if name in ('downloads','documents','file explorer'):
        path=Path.home() / {'downloads':'Downloads','documents':'Documents','file explorer':''}[name]
        os.startfile(path)
    else:
        exe={'calculator':'calc.exe','notepad':'notepad.exe','paint':'mspaint.exe','task manager':'Taskmgr.exe'}[name]
        subprocess.Popen([str(Path(os.environ['SystemRoot'])/'System32'/exe)])
    return 'Launch requested for '+name+'.'

def open_website(cmd):
    if cmd.startswith('search '):
        service,query=cmd[7:].split(' for ',1)
        url={'google':'https://www.google.com/search?q=','youtube':'https://www.youtube.com/results?search_query='}[service]+quote_plus(query)
    else:
        site=cmd[5:]
        url='https://'+{'gmail':'mail.google.com','whatsapp':'web.whatsapp.com'}.get(site,site+'.com')
    return 'Opening in your browser.' if webbrowser.open(url) else 'Could not open the browser.'

def control_volume(cmd):
    key=173 if cmd.startswith('toggle') else 175 if cmd in ('volume up','increase volume') else 174
    for flags in (0,2):
        ctypes.windll.user32.keybd_event(key,0,flags,0)
    return 'Volume control sent.'

def system_info(cmd):
    import psutil
    ram=psutil.virtual_memory()
    disk=shutil.disk_usage(Path.home())
    b=psutil.sensors_battery()
    battery=f'{b.percent:.0f}%' if b else 'Unavailable'
    return f'CPU {psutil.cpu_percent(.25)}%   •   RAM {ram.percent}%\nAvailable memory {ram.available/2**30:.1f} GB\nBattery {battery}\nFree storage {disk.free/2**30:.1f} GB'

def take_screenshot(cmd):
    from PIL import ImageGrab
    path=Path(__file__).resolve().parent/'screenshots'
    path.mkdir(exist_ok=True)
    file=path/datetime.now().strftime('screen-%Y%m%d-%H%M%S-%f.png')
    ImageGrab.grab().save(file)
    return 'Saved locally to '+str(file)

def search_files(cmd):
    _,kind,term=cmd.split(' ',2)
    hits=[]
    for name in ('Desktop','Downloads','Documents'):
        for root,folders,files in os.walk(Path.home()/name):
            folders[:]=[f for f in folders if not f.startswith('.') and not os.path.isjunction(Path(root)/f)]
            for f in folders if kind=='folder' else files:
                if term.casefold() in f.casefold():
                    hits.append(str(Path(root)/f))
                    if len(hits)==10:return '\n'.join(hits)
    return '\n'.join(hits) or 'No match in Desktop, Downloads or Documents.'
