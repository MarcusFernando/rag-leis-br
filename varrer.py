"""Varredura local conservadora; não prova ausência absoluta de segredos."""
from pathlib import Path
import os
import re
import sys

ROOT=Path(__file__).resolve().parent
patterns={
    'caminho_usuario': rb'/' + rb'(?:home|root|Users)/',
    'infra': rb'/' + rb'(?:srv|opt|var|tmp)/',
    'chave_privada': rb'-----BEGIN ' + rb'(?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
    'token_github': rb'gh' + rb'[pousr]_[A-Za-z0-9]{30,}',
    'chave_aws': rb'AK' + rb'IA[0-9A-Z]{16}',
    'identificadores_privados': rb'(?i)\b' + rb'eco' + rb'[_-](?:rag|leis|agentes|painel|briefing)\b',
    'credencial_atribuida': rb'(?i)(?:api[_-]?key|password|secret|token)\s*[:=]\s*["\x27][A-Za-z0-9_./+\-=]{16,}["\x27]',
}
terms=[x for x in os.environ.get('SCAN_TERMOS','').split('|') if x]
if terms:
    patterns['termos_privados_fornecidos'] = b'(?i)' + b'|'.join(re.escape(x.encode()) for x in terms)
else:
    print('AVISO: termos privados específicos não fornecidos')
compiled={name:re.compile(expr) for name,expr in patterns.items()}
counts={key:0 for key in patterns}
files=0
for p in ROOT.rglob('*'):
    if p.is_symlink():
        print('LINK NÃO EXAMINADO',p.relative_to(ROOT)); sys.exit(2)
    if not p.is_file():
        continue
    data=p.read_bytes(); files+=1
    for name,pattern in compiled.items():
        count=len(pattern.findall(data)); counts[name]+=count
        if count: print('MATCH',name,p.relative_to(ROOT),count)
print('Arquivos examinados:',files)
for name,count in counts.items(): print(name,count)
print('Limites: padrões conhecidos, não substituem revisão manual ou prova universal.')
sys.exit(bool(sum(counts.values())))
