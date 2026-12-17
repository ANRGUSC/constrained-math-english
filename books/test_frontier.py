"""Offline compiler, scope, provenance and corruption-control tests."""
import tempfile
import json
from hashlib import sha256
import unittest
from pathlib import Path
from check import HERE, compile_all, dictionary, docs, translate
from frontier import PAPERS, TARGETS, groups, audit, controls, CHANGES

class Frontier(unittest.TestCase):
    def test_corpus(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = compile_all(tmp, {'frontier':HERE/'frontier.cme'})
        self.assertEqual(len(PAPERS),20)
        self.assertEqual(len(result),len(TARGETS))
        self.assertEqual(set(result),set(TARGETS))
        self.assertEqual({t['paper'] for t in TARGETS.values()},set(PAPERS))
        self.assertEqual(len({t['target'] for t in TARGETS.values()}),len(TARGETS))
        lex=dictionary('frontier')
        for t in TARGETS.values():
            self.assertFalse(any(t['target'] in entry for entry in lex.values()))
        for spec in PAPERS.values():
            self.assertRegex(spec['commit'],r'^[0-9a-f]{40}$')
            for part in spec['parts']:
                self.assertLessEqual(part['first'],part['last'])
        self.assertEqual(sum(map(len,groups().values())),20)

    def test_new_syntax(self):
        texts = {
            'Generic':'For every X as finite type\nFor every Y as second finite type\nFor every f as functions(X,Y)\nFor every x as X\nShow f(x) = f(x)',
            'Distinct':'For every z as real\nFor every x distinct from z\nShow x ≠ z',
            'Outside':'For every S as subsets(real)\nFor every x not in S\nShow not (x in S)',
            'Product':'For every f as sequence\nFor every S as finiteSubsets(natural)\nShow productIn(i,S,f(i) + 1) = 0',
        }
        with tempfile.TemporaryDirectory() as tmp:
            source=Path(tmp)/'new.cme'
            source.write_text('\n\n'.join('# '+k+'\n'+v for k,v in texts.items()))
            result=compile_all(tmp,{'frontier':source})
        self.assertIn('{vX : Type u} [Fintype vX]',result['Generic'])
        self.assertIn('{vY : Type v} [Fintype vY]',result['Generic'])
        self.assertIn('∀ vx ≠ vz',result['Distinct'])
        self.assertIn('∀ vx ∉ vS',result['Outside'])
        self.assertIn('∏ vi ∈ (vS), ((vf (vi)) + 1)',result['Product'])
        lex=dictionary('frontier')
        for bad in ['For every X as finite type\nFor every X as real\nShow X = X',
                    'There exists X as field\nShow X = X',
                    'For every X Y as finite type\nShow X = Y']:
            with self.assertRaises(AssertionError):
                translate(bad,lex)

    def test_controls(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = controls(tmp)
        self.assertEqual(set(result),set(CHANGES))
        sources = docs('frontier')
        lex = dictionary('frontier')
        for name, changed in result.items():
            self.assertNotEqual(changed,translate(sources[name],lex))

    def test_receipt(self):
        receipt = json.loads((HERE/'frontier-results.json').read_text())
        for path,expected in receipt['inputs'].items():
            self.assertEqual(sha256((HERE.parent/path).read_bytes()).hexdigest(),expected,path)
        self.assertEqual(set(receipt['groups']),set(groups()))
        self.assertEqual(sum(g['matches'] for g in receipt['groups'].values()),len(TARGETS))
        self.assertEqual({n for g in receipt['groups'].values() for n in g['nondefinitional_controls']},set(CHANGES))

    def test_reject_missing_or_extra_axioms(self):
        paper=next(iter(PAPERS))
        with self.assertRaises(ValueError):
            audit([paper],'')
        with self.assertRaises(ValueError):
            audit([paper],"'matchBad' depends on axioms: [sorryAx]")

if __name__ == '__main__':
    unittest.main()
