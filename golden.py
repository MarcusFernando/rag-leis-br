"""Repete as dez questões históricas no índice entregue."""
import hashlib
import json
from pathlib import Path
import servico

ROOT=Path(__file__).resolve().parent

def main():
    questions=json.loads((ROOT/'QUESTOES.json').read_text(encoding='utf-8'))
    results=[]
    for number,(question,relpath,article) in enumerate(questions,1):
        rows=servico.buscar_lei(question,5)
        hit=any(r['relpath']==relpath and r['artigo']==article and 'Art.' in r['match'] for r in rows)
        results.append({'numero':number,'hit':hit,'top5':[[r['relpath'],r['artigo']] for r in rows]})
    result={'score':sum(r['hit'] for r in results),'total':len(results),'db_sha256':hashlib.sha256((ROOT/'leis.db').read_bytes()).hexdigest(),'resultados':results}
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__': main()
