"""Content bindings for the development readings. A digest is not a proof."""
from hashlib import sha256
from pathlib import Path
import json
from check import docs, dictionary, ROOT, HERE, key, translate, replay
from inventory import TINA, MARKOV

def digest(text):
    return sha256(text.encode('utf-8')).hexdigest()

def bindings():
    rows=json.loads((ROOT/'papers/manifest.json').read_text())
    result=dict(toolchain=(ROOT/'lean-toolchain').read_text().strip(),
                editions=dict(tina=TINA,markov=MARKOV),files={},claims={},suffixes={})
    for path in ['RosettaMath/Book.lean','papers/manifest.json','books/Main.lean',
                 'books/reference.py','books/READ.md','books/check.py','books/Dispersion.lean',
                 'books/common.lex','books/tina.lex','books/markov.lex','books/tina.cme','books/markov.cme']:
        result['files'][path]=sha256((ROOT/path).read_bytes()).hexdigest()
    for profile in ['tina','markov']:
        contents=docs(profile)
        targets={k:translate(v,dictionary(profile)) for k,v in contents.items()}
        result['suffixes'][profile]=digest(replay(profile,targets,rows))
        for label,row in rows.items():
            if (profile=='tina')!=(row['paper']=='TINA'):continue
            names=[t['name'] for t in row['targets']]
            components=[key(n) for n in names if not n.endswith('FullStatement')]
            if not components:
                assert label=='conj:hier'
                components=['DispersionConjecture']
            result['claims'][label]=dict(profile=profile,source_block=row['sha256'],
                sections={k:dict(text=digest(contents[k]),expression=digest(targets[k])) for k in components},
                comparison_targets=names,open_conjecture=not names)
    assert len(result['claims'])==21
    return json.dumps(result,indent=2)+'\n'

if __name__=='__main__':
    text=bindings()
    (HERE/'bindings.json').write_text(text)
