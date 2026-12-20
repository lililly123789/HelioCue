"""Optional macOS speech adapter. One recording per caption."""
from pathlib import Path
import subprocess,sys,os

def lines(path):
    return [s.strip() for s in Path(path).read_text(encoding='utf8').splitlines()
            if s.strip() and not s.strip().startswith('#')]

if __name__=='__main__':
    source,folder=sys.argv[1:]
    Path(folder).mkdir(parents=True,exist_ok=True)
    for i,line in enumerate(lines(source)):
        subprocess.run(['say','-v',os.getenv('VOICE','Tingting'),'-r','205',
                        '-o',str(Path(folder)/f'{i:03}.aiff'),'--',line],check=True)
