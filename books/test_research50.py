"""Offline checks of the new corpus, spelling aliases, and bound replay receipt."""
import json
from hashlib import sha256
from pathlib import Path, PurePosixPath
import tempfile
import unittest

from check import HERE, compile_all, dictionary, docs, translate
from research50 import MANIFEST, PAPERS, TARGETS, groups, controls, audit, ALLOWED_AXIOMS
from reader import reading, notices

class Research50(unittest.TestCase):
    def test_corpus(self):
        lex = dictionary('research50')
        with tempfile.TemporaryDirectory() as tmp:
            result = compile_all(tmp, {'research50': HERE/'research50.cme'})
        self.assertEqual(len(PAPERS), 50)
        self.assertEqual(len(result), 66)
        self.assertEqual(set(result), set(TARGETS))
        self.assertEqual({t['paper'] for t in TARGETS.values()}, set(PAPERS))
        self.assertEqual(len({t['target'] for t in TARGETS.values()}), 66)
        for t in TARGETS.values():
            self.assertFalse(any(t['target'] in entry for entry in lex.values()))
        for paper, spec in PAPERS.items():
            self.assertEqual(spec['commit'], 'c35046c6f54f42487dcdc813a46d326f771723eb')
            self.assertEqual(spec['repo'], 'google-deepmind/formal-papers-2025')
            self.assertTrue(spec['title'] and spec['categories'])
            for part in spec['parts']:
                path = PurePosixPath(part['path'])
                self.assertFalse(path.is_absolute() or '..' in path.parts)
                self.assertEqual(path.parts[:2], ('arxiv', paper))
                self.assertTrue(1 <= part['first'] <= part['last'])

    def test_aliases(self):
        pairs = [
            ('For every real number x\nConclude x = x', 'For every x as real\nShow x = x'),
            ('For every natural number n\nConclude n = n', 'For every n as natural\nShow n = n'),
            ('There exists a rational number q\nConclude q = q', 'There exists q as rational\nShow q = q'),
            ('For every complex number z\nConclude z = z', 'For every z as complex\nShow z = z'),
            ('For every Boolean b\nConclude b = b', 'For every b as boolean\nShow b = b'),
            ('For every function f from natural to real\nConclude f(0) = f(0)', 'For every f as functions(natural,real)\nShow f(0) = f(0)'),
            ('For every finite subset S of natural\nConclude S = S', 'For every S as finiteSubsets(natural)\nShow S = S'),
            ('For every subset S of real\nConclude S = S', 'For every S as subsets(real)\nShow S = S'),
            ('For every finite index set I\nConclude 1 = 1', 'For every I as finite type\nShow 1 = 1'),
            ('For every finite small index set I\nConclude 1 = 1', 'For every I as finite small type\nShow 1 = 1'),
            ('For every real number x\nConclude x = x\nAlso: Boundary case\n  Assume x = 0\n  Conclude x ≤ 0',
             'For every x as real\nShow x = x\nAlso\n  Assume x = 0\n  Show x ≤ 0'),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/'aliases.cme'
            path.write_text('\n\n'.join('# '+key+str(i)+'\n'+pair[j] for i,pair in enumerate(pairs)
                                          for j,key in enumerate(('Natural','Original')))+'\n')
            result = compile_all(tmp, {'research50':path})
        for i in range(len(pairs)):
            self.assertEqual(result['Natural'+str(i)], result['Original'+str(i)])
        lex = dictionary('research50')
        for bad in ('Also:\n  Show 0 = 0', 'Also: x = y\n  Show 0 = 0',
                    'Also: !\n  Show 0 = 0', 'There exists a finite index set I\nShow 1 = 1'):
            with self.assertRaises((AssertionError, KeyError, IndexError, ValueError)):
                translate(bad, lex)

    def test_controls(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = controls(tmp)
        self.assertEqual(set(result), set(MANIFEST['controls']))
        for k,v in result.items():
            self.assertNotEqual(v, translate(docs('research50')[k], dictionary('research50')))

    def test_reader(self):
        source = docs('research50')['ShrinkageInterval']
        display = reading('ShrinkageInterval', source)
        self.assertIn(source, display)
        self.assertIn('Also: Strict case', display)
        self.assertIn('zero denominator', display)
        self.assertIn('ℝ', display)
        self.assertIn('not a replacement', display)
        self.assertTrue(any('empty for n=0' in t for t in notices('For every i as indices(n)')))
        self.assertTrue(any('clips negative values' in t for t in notices('asExtended(x)')))
        self.assertTrue(any('not assumed normalized' in t for t in notices('variance(X,P)')))

    def test_receipt(self):
        receipt = json.loads((HERE/'research50-results.json').read_text())
        for path,digest in receipt['inputs'].items():
            self.assertEqual(sha256((HERE.parent/path).read_bytes()).hexdigest(),digest,path)
        self.assertEqual(set(receipt['groups']),set(groups()))
        self.assertEqual(sum(g['matches'] for g in receipt['groups'].values()),66)
        self.assertEqual({paper for g in receipt['groups'].values() for paper in g['papers']},set(PAPERS))
        self.assertEqual({key for g in receipt['groups'].values() for key in g['nondefinitional_controls']},
                         set(MANIFEST['controls']))
        for group in receipt['groups'].values():
            self.assertEqual(len(group['axioms']),2*group['matches'])
            self.assertTrue(all(set(a)<=ALLOWED_AXIOMS for a in group['axioms'].values()))

    def test_audit_rejects_missing_or_unsound_reports(self):
        paper = next(iter(PAPERS))
        for log in ('', "'bad' depends on axioms: [sorryAx]", "'bad' depends on axioms: [untrusted]"):
            with self.assertRaises(ValueError):
                audit([paper], log)

if __name__=='__main__':
    unittest.main()
