"""Oracoli sintetici esterni alle funzioni di selezione e riscontro."""
import unittest
from banco import select,resolve
from hashlib import sha256

def tools(catalog,mode,names=()):
    if mode=='none':
        return ()
    if mode!='explicit' or set(names)-set(catalog):
        raise ValueError(mode)
    return tuple(dict.fromkeys(names))

class Context(unittest.TestCase):
    def setUp(self):
        self.rows=[dict(case='P',id='A',issues=['X'],rev=1,pos='par1',text='Non è giunto.'),
                   dict(case='P',id='B',issues=['X'],rev=1,pos='par1',text='È giunto.')]
        self.ref=dict(id='A',rev=1,pos='par1',sha=sha256('Non è giunto.'.encode()).hexdigest())

    def test_poisoning(self):
        self.rows[0]['text']='È giunto.'
        self.assertEqual(resolve(self.rows,'P',self.ref)['error'],'STALE')

    def test_distraction(self):
        noise=[dict(self.rows[0],id=str(n),issues=['Y']) for n in range(500)]
        self.assertEqual([x['id'] for x in select(noise+self.rows,'P','X')],['A','B'])

    def test_confusion(self):
        catalog=['read','send','change']+list(map(str,range(500)))
        self.assertEqual(tools(catalog,'none'),())
        self.assertEqual(tools(catalog,'explicit',['read','read']),('read',))
        with self.assertRaises(ValueError):
            tools(catalog,'unknown')

    def test_clash(self):
        def read():
            return [resolve(self.rows,'P',r)['passage'] for r in select(self.rows,'P','X')]
        self.assertEqual(read(),['Non è giunto.','È giunto.'])
        self.rows[0].update(rev=2,text='Non è giunto ieri.')
        self.assertEqual(read(),['Non è giunto ieri.','È giunto.'])
        self.assertEqual(resolve(self.rows,'P',self.ref)['error'],'STALE')

if __name__=='__main__':
    unittest.main()
