"""Run with python books/test.py. No Mathlib or paper projects needed."""
import json
import re
import tempfile
import unittest
from check import HERE,ROOT,compile_all,docs,key,dictionary,replay
from reference import translate
from guide import render, NOTES

class TestBook(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest=json.loads((ROOT/'papers/manifest.json').read_text())
        with tempfile.TemporaryDirectory() as tmp:
            cls.programs=compile_all(tmp)

    def test_coverage(self):
        self.assertEqual(len(self.manifest),21)
        self.assertEqual(set(self.programs),set(NOTES))
        for label,row in self.manifest.items():
            if label=='conj:hier':
                self.assertFalse(row['targets'])
                self.assertIn('DispersionConjecture',self.programs)
            else:
                self.assertTrue(row['targets'])
                for t in row['targets']:
                    k=key(t['name'])
                    if not k.endswith('Full'):self.assertIn(k,self.programs)
        for p,n in [('tina',13),('markov',14)]:
            src=replay(p,self.programs,self.manifest)
            self.assertEqual(src.count(':= by rfl'),n)
            self.assertNotIn('theorem matchDispersionConjecture',src)

    def test_bindings(self):
        from manifest import bindings
        self.assertEqual(bindings(), (HERE/'bindings.json').read_text())

    def test_display(self):
        guide=(HERE/'READ.md').read_text()
        self.assertEqual(render(),guide)
        blocks=re.findall(r'```text\n(.*?)\n```',guide,re.S)
        self.assertEqual(blocks,list(docs('tina').values())+list(docs('markov').values()))

    def test_standalone(self):
        for k,prog in self.programs.items():
            self.assertNotRegex(prog,r'Statement|Paper(?:Group|Allocation|Point|Thresholds|Parity)|sorry|by\s|#')
            self.assertTrue(prog.startswith(('∀','(∀')),k)

    def test_rejection(self):
        for bad in ['Assume x = 1','Show True','Show (1 = 0','Show X.lean','Show 1 #eval',
                    'Also\nShow 1 = 1','Show 1 = 1\n    Show 0 = 0',
                    'For every x as real\nLet x = 2\nShow x = x']:
            with self.assertRaises((KeyError,IndexError,AssertionError,ValueError)):
                translate(bad,dictionary('tina'))

    def test_mutations(self):
        for k,a,b in [('Recurrence','throughIndex','belowIndex'),
                      ('PersistentPair','r ≤ D','r < D'),
                      ('OneCut','1-2*p','1-p'),
                      ('VarianceLimit','There exists f','For every f'),
                      ('C12','0 ≤ g','0 < g'),
                      ('C16','0 ≤ D','0 < D'),
                      ('C07','X(t-d)','X(t)')]:
            p='tina' if k.startswith('C') else 'markov'
            changed=docs(p)[k].replace(a,b,1)
            self.assertNotEqual(translate(changed,dictionary(p)),self.programs[k])

if __name__=='__main__':unittest.main()
