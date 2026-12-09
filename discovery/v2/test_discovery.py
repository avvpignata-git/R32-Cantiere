import json, pathlib, tempfile, subprocess, sys, unittest
from unittest.mock import patch
import discovery as d

class DiscoveryTests(unittest.TestCase):
    def test_inventory(self):
        org=[dict(full_name='storytold/x',archived=False,license=None,stargazers_count=3,forks_count=2,pushed_at='2026-01-01',description='x')]
        forks=[dict(full_name='a/x',default_branch='dev',pushed_at='2026-01-02',stargazers_count=100),dict(full_name='b/x',default_branch='topic',pushed_at='2026-01-03',stargazers_count=1)]
        def gh(endpoint,paginate=False):
            if endpoint.startswith('orgs/'): return org
            if '/forks?' in endpoint: return forks
            if '/commits/trunk' in endpoint: return {'sha':'a'*40}
            if endpoint=='repos/storytold/x': return {'full_name':'storytold/x','default_branch':'trunk'}
            raise AssertionError(endpoint)
        with tempfile.TemporaryDirectory() as t, patch.object(d,'gh',gh), patch.object(sys,'argv',['discovery','--inventory-only','--repo','x','--forks-per-repo','1','--out',t]):
            d.main(); p=pathlib.Path(t); f=json.loads((p/'forks.json').read_text())[0]
            self.assertEqual(f['selected'],['b/x']); self.assertEqual(f['branch'],'trunk'); self.assertEqual(json.loads((p/'qualified.json').read_text()),[]); self.assertTrue((p/'storytold_repos.tsv').exists());self.assertEqual(json.loads((p/'errors.json').read_text()),[])
    def test_module_and_patch_equivalence(self):
        with tempfile.TemporaryDirectory() as t:
            p=pathlib.Path(t)
            def g(*a): return subprocess.check_output(['git','-C',t,*a],text=True,stderr=subprocess.STDOUT).strip()
            g('init','-b','trunk');g('config','user.email','fixture@example.invalid');g('config','user.name','Fixture');(p/'src').mkdir();(p/'Cargo.toml').write_text('[package]\nname="docx-fixture"\nversion="0.1.0"\nlicense="MIT"\n');(p/'src/lib.rs').write_text('pub fn a() {}\n');g('add','.');g('commit','-m','base');base=g('rev-parse','HEAD');(p/'src/lib.rs').write_text('pub fn a() {}\npub fn revision() {}\n');g('commit','-am','upstream revision');up=g('rev-parse','HEAD');g('checkout','-b','fork',base);(p/'src/lib.rs').write_text('pub fn a() {}\npub fn revision() {}\n');g('commit','-am','same patch different message');(p/'src/lib.rs').write_text('pub fn a() {}\npub fn revision() {}\npub fn locator() {}\n');g('commit','-am','new locator');head=g('rev-parse','HEAD');self.assertEqual(g('rev-list','--no-merges','--right-only','--cherry-pick',up+'...'+head).splitlines(),[head]);m=d.inspect(p,head)[0];self.assertTrue(m['lib']);self.assertEqual(m['stage'],'static_candidate');self.assertTrue(d.module_contains('Cargo.toml','src/lib.rs'));self.assertFalse(d.module_contains('crates/a/Cargo.toml','crates/ab/src/lib.rs'))
if __name__=='__main__': unittest.main()
