"""Offline checks. External proof replay is a separate integration test."""
import tempfile
import re
import unittest
from check import HERE, docs, dictionary, compile_all, translate
from engineering import PAPERS, PINS, FILES, TARGETS, targets, comparisons, audit, controls, CHANGES

class Engineering(unittest.TestCase):
    def test_corpus(self):
        with tempfile.TemporaryDirectory() as tmp:
            negative=controls(tmp)
            translations=compile_all(tmp,{'engineering':HERE/'engineering.cme'})
        self.assertEqual(len(translations),49)
        self.assertEqual(list(translations),list(TARGETS))
        self.assertEqual(set(PINS),set(FILES))
        self.assertEqual(set(PAPERS.values()),set(PINS))
        self.assertEqual(len(set(TARGETS.values())),len(translations))
        for paper in PINS:
            self.assertTrue(targets(paper))
            src=comparisons(paper,translations,negative)
            self.assertEqual(src.count('fail_if_success'),1)
            changed,=set(targets(paper)) & set(CHANGES)
            self.assertNotEqual(negative[changed],translations[changed])
            self.assertEqual(src.count('theorem match'),len(targets(paper)))
            with self.assertRaises(ValueError):
                audit(paper,'')
            with self.assertRaises(ValueError):
                audit(paper,"'bad' depends on axioms: [sorryAx]")
        for t in TARGETS.values():
            self.assertNotIn(t,(HERE/'engineering.lex').read_text())
        self.assertIn('∀ ve >',translations['UniformStability'])
        self.assertIn('∃ vd >',translations['UniformStability'])
        self.assertIn('∀ vk ≥ vn',translations['UniformStability'])

    def test_reader(self):
        guide=(HERE/'ENGINEERING.md').read_text()
        corpus=docs('engineering')
        self.assertIn(corpus['EnergyDrift'],guide)
        lines=(HERE/'engineering.cme').read_text().splitlines()
        sections=re.findall(r'engineering.cme#L(\d+)',guide)
        self.assertEqual(len(sections),len(PINS))
        self.assertEqual({lines[int(n)-1][2:] for n in sections},
                         {next(iter(targets(paper))) for paper in PINS})

    def test_summand(self):
        expr=translate('For every f as sequence\nFor every T as natural\nShow sumBefore(k,T,f(k + 1) − f(k)) = 0',dictionary('engineering'))
        self.assertIn('Finset.range (vT), ((vf (vk + 1)) - (vf (vk))))',expr)

    def test_bounds(self):
        from pathlib import Path
        with tempfile.TemporaryDirectory() as tmp:
            source=Path(tmp)/'bounds.cme'
            expected={}
            for word,op in [('above','>'),('below','<'),('from','≥'),('through','≤')]:
                for q,prefix in [('For every','∀'),('There exists','∃')]:
                    name=word+q.split()[0]
                    expected[name]=(f'{q} i {word} 1\nShow i = i',f'{prefix} vi {op} 1, (vi = vi)')
            source.write_text('\n\n'.join('# '+k+'\n'+v[0] for k,v in expected.items()))
            self.assertEqual(compile_all(tmp,{'engineering':source}),{k:v[1] for k,v in expected.items()})

    def test_shadowing(self):
        for bad in ['For every x as real\nThere exists x above 0\nShow x = x',
                    'For every real inner product space E\nFor every E as real\nShow E = E']:
            with self.assertRaises(AssertionError):
                translate(bad,dictionary('engineering'))

if __name__=='__main__':
    unittest.main()
