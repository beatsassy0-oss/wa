import re
from urllib.parse import unquote


def normalizer(analyse):
    b=analyse.get('body','')
    p=analyse.get('path','')
    if isinstance(b,bytes):
        b=b.decode('utf-8')
    if isinstance(p,bytes):
        p=p.decode('utf-8')
    for i in range(3):
      b=unquote(b)
      p=unquote(p)
    b = re.sub(r'/\*.*?\*/', '', b)
    p = re.sub(r'/\*.*?\*/', '', p)
    b = re.sub(r'(?<=\w)\s+(?=\w)', '', b)
    p = re.sub(r'(?<=\w)\s+(?=\w)', '', p)
    b = re.sub(r'--', '', b)
    p = re.sub(r'--', '', p)
    b = re.sub(r'\s+', '', b.lower().strip())
    p = re.sub(r'\s+', '', p.lower().strip())
    analyse['body']=b
    analyse['path']=p
    return analyse

