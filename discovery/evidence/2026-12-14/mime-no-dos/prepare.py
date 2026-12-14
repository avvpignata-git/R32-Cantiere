import pathlib, re, sys
dest=pathlib.Path(sys.argv[1])
restricted=sys.argv[2]=='restricted'
mime=dest/'crates/mime'
for child in [mime,dest/'crates/codepage']:
    manifest=child/'Cargo.toml'
    if manifest.exists():
        t=manifest.read_text()
        assert '\n[dev-dependencies]\n' in t
        manifest.write_text(t.split('\n[dev-dependencies]\n',1)[0]+'\n')
if restricted:
    p=mime/'Cargo.toml'
    t=p.read_text()
    assert t.count('craft-codepage = { workspace = true }\n')==1
    p.write_text(t.replace('craft-codepage = { workspace = true }\n',''))
    p=dest/'Cargo.toml'
    p.write_text(p.read_text().replace(',"crates/codepage"','').replace('craft-codepage = { path = "crates/codepage" }\n',''))
    p=dest/'Cargo.lock'
    t=p.read_text()
    updated,n=re.subn(r'\[\[package\]\]\nname = "craft-codepage"\nversion = "[^"]+"\n\n','',t)
    assert n==1 and updated.count(' "craft-codepage",\n')==1
    p.write_text(updated.replace(' "craft-codepage",\n',''))
    p=mime/'src/charset.rs'
    t=p.read_text()
    start=t.index('    if let Some(table) = dos(&label)')
    stop=t.index('    let encoding =',start)
    t=t[:start]+t[stop:]
    start=t.index('/// The DOS code page a name means')
    stop=t.index('/// The character set a name means',start)
    p.write_text(t[:start]+t[stop:])
