import concurrent.futures, hashlib, io, json, pathlib, re, subprocess, sys, tarfile, tomllib
lock=pathlib.Path(sys.argv[1])
dest=pathlib.Path(sys.argv[2]).resolve()
dest.mkdir(parents=True,exist_ok=True)
pkgs=[p for p in tomllib.loads(lock.read_text())['package'] if 'source' in p]
def vendor(p):
    n,v,sha=p['name'],p['version'],p['checksum']
    assert p['source']=='registry+https://github.com/rust-lang/crates.io-index'
    assert re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9_-]*',n) and re.fullmatch(r'[A-Za-z0-9.+-]+',v)
    key=f'{n}-{v}'
    data=subprocess.check_output(['curl','-fsSL','--retry','2','--max-time','45',f'https://static.crates.io/crates/{n}/{key}.crate'])
    assert hashlib.sha256(data).hexdigest()==sha, key
    files={}
    with tarfile.open(fileobj=io.BytesIO(data),mode='r:gz') as arc:
        for e in arc:
            path=pathlib.PurePosixPath(e.name)
            assert path.parts[0]==key and '..' not in path.parts and not path.is_absolute(),e.name
            if e.isdir(): continue
            assert e.isfile() and len(path.parts)>1,e.name
            rel=pathlib.PurePosixPath(*path.parts[1:]).as_posix()
            assert rel not in files and rel!='.cargo-checksum.json',rel
            raw=arc.extractfile(e).read()
            d=dest/key/rel
            d.parent.mkdir(parents=True,exist_ok=True)
            d.write_bytes(raw)
            files[rel]=hashlib.sha256(raw).hexdigest()
    (dest/key/'.cargo-checksum.json').write_text(json.dumps({'package':sha,'files':files},sort_keys=True))
    return key,sha,'build.rs' in files
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
    for row in pool.map(vendor,pkgs): print(*row,sep='\t')

