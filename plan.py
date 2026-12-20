"""Turn prose into editable scenes. Optional on-device Ollama headings."""
import json
import re
import sys
from pathlib import Path
from urllib.request import build_opener, ProxyHandler, HTTPRedirectHandler, Request

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args):
        return None

def heading(lines,model):
    if not model:
        return lines[0][:14].rstrip('，。？！')
    prompt='请用十二个汉字以内概括这段旁白，只返回标题，不要解释。\n'+''.join(lines)
    data=json.dumps(dict(model=model,prompt=prompt,stream=False)).encode()
    req=Request('http://127.0.0.1:11434/api/generate',data,{'Content-Type':'application/json'})
    with build_opener(ProxyHandler({}),NoRedirect()).open(req,timeout=100) as result:
        return json.load(result)['response'].strip().splitlines()[-1].replace('|','')[:16]

def plan(text,model=None):
    units=[]
    for phrase in re.split(r'(?<=[，。？！；])|\n',text.strip()):
        phrase=phrase.strip().lstrip('#').strip()
        while phrase:
            units.append(phrase[:26])
            phrase=phrase[26:]
    if not units: raise ValueError('Empty text')
    out=['# '+heading(units,model)]
    for i in range(0,len(units),3):
        group=units[i:i+3]
        out+=['## '+heading(group,model),*group]
    return '\n'.join(out)+'\n'

if __name__=='__main__':
    print(plan(Path(sys.argv[1]).read_text(encoding='utf8'),*sys.argv[2:]))
