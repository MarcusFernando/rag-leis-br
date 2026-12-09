"""Consulta local de índice jurídico; não verifica vigência."""
import re
import sqlite3
from pathlib import Path

DB = Path(__file__).with_name('leis.db')
AVISO = 'Confira o texto oficial e sua vigência; conversão não certificada.'
MODEL = 'sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2'

def citar_artigo(norma: str, artigo: int):
    if not norma.strip() or artigo < 1:
        raise ValueError('Norma e artigo são obrigatórios')
    with sqlite3.connect(f'file:{DB}?mode=ro', uri=True) as con:
        con.row_factory = sqlite3.Row
        rows = con.execute('''SELECT c.texto AS match, m.artigo, m.titulo, m.fonte_url,
          m.acervo_commit, m.origem_tipo, m.origem_sha256, m.capturado_em
          FROM chunks c JOIN lei_chunk_meta m ON m.chunk_id=c.id
          WHERE m.artigo=? AND instr(lower(m.titulo),lower(?))>0
          ORDER BY c.id LIMIT 20''', (artigo,norma)).fetchall()
    return [dict(row, aviso=AVISO) for row in rows]

def buscar_lei(pergunta: str, k: int = 5):
    if not pergunta.strip() or not 1 <= k <= 20:
        raise ValueError('Pergunta obrigatória; k deve estar entre 1 e 20')
    import sqlite_vec
    from fastembed import TextEmbedding
    vector = next(iter(TextEmbedding(MODEL).embed([pergunta])))
    with sqlite3.connect(f'file:{DB}?mode=ro', uri=True) as con:
        con.enable_load_extension(True)
        sqlite_vec.load(con)
        con.enable_load_extension(False)
        con.row_factory = sqlite3.Row
        pool=max(50,k*8)
        dense=[r[0] for r in con.execute('SELECT rowid FROM vec_chunks WHERE embedding MATCH ? AND k=? ORDER BY distance',(sqlite_vec.serialize_float32(vector),pool))]
        words=[w for w in re.findall(r'\w+',pergunta.lower()) if len(w)>2]
        expr=' OR '.join('"'+w+'"' for w in words)
        lex=[r[0] for r in con.execute('SELECT rowid FROM chunks_fts WHERE chunks_fts MATCH ? ORDER BY bm25(chunks_fts) LIMIT ?',(expr,pool))] if expr else []
        scores={}
        for ids,weight in ((dense,1.0),(lex,0.5)):
            for rank,cid in enumerate(ids): scores[cid]=scores.get(cid,0)+weight/(60+rank)
        fused=sorted(scores,key=lambda cid:scores[cid],reverse=True)
        selected=[]; seen=set()
        for source, limit in ((fused,k-1),(lex,1),(fused,k),(lex,k)):
            if limit <= 0: continue
            added=0
            for cid in source:
                row=con.execute('''SELECT c.texto AS match, m.artigo,m.titulo,m.fonte_url,m.acervo_commit,m.origem_tipo,m.origem_sha256,m.capturado_em,m.relpath FROM chunks c JOIN lei_chunk_meta m ON m.chunk_id=c.id WHERE c.id=?''',(cid,)).fetchone()
                key=(row['relpath'],row['artigo'])
                if key in seen: continue
                selected.append(dict(row,aviso=AVISO)); seen.add(key); added+=1
                if added>=limit or len(selected)>=k: break
            if len(selected)>=k: break
        return selected
