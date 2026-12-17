"""Reproduce only against trusted, pinned public checkouts."""
from pathlib import Path
import argparse, json, subprocess, tempfile, time
from inventory import inventory, TNAME, MNAME, TINA, MARKOV, FULL, outlines
from context import tina_checks, markov_checks, records
from cases import cases
from replay import tina, markov
from textwrap import indent
from layout import lines_for, stats

def display(text):
    """Reflow long phrases at grouping boundaries without changing a token."""
    from witness import witness
    if len(text)<=90: return text
    lines=[]
    line=''
    depth=0
    for word in text.split():
        if line and (len(line)+len(word)>=88 or
                (word.startswith('(') and len(line)>=42 and word.startswith(('(For','(Let','(There')))):
            lines.append(line)
            line='  '*min(depth,9)
        line+=(' ' if line.strip() else '')+word
        depth+=word.count('(')-word.count(')')
    lines.append(line)
    if witness(' '.join(lines))!=witness(text):
        raise ValueError('Layout changed a phrase')
    return indent('\n'.join(lines),'    ')

def report(rows):
    out=['# Development readings',
         'Each context is part of the specification. Formula exercises have free parameters. Reverse outlines derive from Lean and supply no independent evidence about the paper. See README for the grammar.']
    for label,row in rows.items():
        rev=TINA if row['paper']==TNAME else MARKOV
        base=f"https://github.com/ANRGUSC/{row['paper']}/blob/{rev}/"
        out.append(f"## [{label}]({base}{row['source']}#L{row['line']})")
        if label in FULL:
            out.append('**Closed CME under the gain formulation.** '+(
                'The proof expands smoothness and obtains feasibility from interiority.' if label=='thm:marginal_balance' else
                'Strict superiority is required over all distinct feasible competitors, also with a nonnegative cap.'))
            out.append(f"[The section assumes a positive baseline]({base}{row['source']}#L698-L708). "
                       "See [the weak and strict comparison proofs](Gain.lean).")
        elif row['contexts']:
            out.append('**CME with Lean context.** Read the binders and dictionary together with the formula.')
        else:
            out.append('**Partial only.**' if row['targets'] else '**Open conjecture without a locked target.**')
        for key in row['contexts']:
            target,scope,bindings,txt=records[key]
            out.append(f'### {key}')
            lines=lines_for(txt)
            if len(lines)>3:
                preview='\n'.join(lines)
                out.extend(['Reading aid, with each assumption applying to the remaining lines',
                            indent(preview,'    '),
                            f'Grouping depth changes from {stats(txt)[1]} to {stats(preview)[1]}.',
                            '<details><summary>Controlled text</summary>',display(txt),'</details>'])
            else:
                out.append(display(txt))
            if scope:
                out.append('Lean context and dictionary')
                out.append(indent(scope+'\n'+'\n'.join(f'{k} := {v if isinstance(v,str) else v[1]}' for k,v in bindings.items()),'    '))
        if label in cases:
            _,variables,text,formula,note=cases[label]
            out.extend(['Separate formula exercise with parameters '+variables, display(text),note])
        for target in row['targets']:
            out.extend([f"<details><summary>Reverse outline of {target['name']}</summary>",
                        f"[Original declaration]({base}{target['file']})",indent(target['outline'],'    '),'</details>'])
    return '\n\n'.join(out)+'\n'

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('tina',type=Path)
    ap.add_argument('markov',type=Path)
    ap.add_argument('--freeze',action='store_true')
    ap.add_argument('--check',choices=['tina','markov','both'])
    args=ap.parse_args()
    rows=inventory(args.tina,args.markov)
    root=Path(__file__).resolve().parent
    manifest=json.loads(json.dumps(rows))
    for row in manifest.values():
        for target in row['targets']:del target['outline']
    for name,text in [('READINGS.md',report(rows)),('manifest.json',json.dumps(manifest,indent=2)+'\n')]:
        if args.freeze: (root/name).write_text(text)
        elif (root/name).read_text()!=text: raise ValueError(f'Stale {name}')
    for key,paper,source,checkout,extensions in [('tina',TNAME,tina,args.tina,tina_checks),
                                                    ('markov',MNAME,markov,args.markov,markov_checks)]:
        part=[r for r in rows.values() if r['paper']==paper]
        n=sum(len(r['targets']) for r in part)
        k=sum(len(r['contexts']) for r in part)
        print(paper,len(part),'claims',n,'outlines',k,'context readings',flush=True)
        if args.check not in (key,'both'):continue
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'Replay.lean'
            path.write_text(source(checkout)+extensions()+outlines(rows,paper))
            start=time.monotonic()
            proc=subprocess.run(['lake','env','lean','-j2','-DmaxHeartbeats=2000000','-s','65536',str(path)],
                capture_output=True,text=True)
            result=proc.stdout+proc.stderr
            print(result)
            if proc.returncode or 'sorryAx' in result or 'declaration uses' in result:
                raise RuntimeError('Replay failed')
            receipts=[line for line in result.splitlines() if 'axioms' in line and line.startswith("'")]
            if sum('.readBack' in line for line in receipts)!=n or sum('.locked' in line for line in receipts)!=k:
                raise RuntimeError('Missing axiom report')
            print('Passed',round(time.monotonic()-start,2),'seconds')

if __name__=='__main__':main()
