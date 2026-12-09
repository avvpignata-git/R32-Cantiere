"""E2E exercise with synthetic fixtures only (Unix)."""
import pathlib,stat,subprocess,sys,tempfile
exe=pathlib.Path(sys.argv[1]).resolve(strict=True)
good=b'{"schema_version":1,"generation":1,"content":"Fixture"}'
bad=b'{"schema_version":1,"generation":1,"generation":2,"content":"Fixture"}'
with tempfile.TemporaryDirectory() as d:
    p=pathlib.Path(d)/"frame.json"
    assert subprocess.run([exe,p],input=good,capture_output=True).returncode==0
    assert stat.S_IMODE(p.stat().st_mode)&0o077==0
    for fixture in (bad,good[:-1],b" "*(1024*1024+1)):
        assert subprocess.run([exe,p],input=fixture,capture_output=True).returncode==2
        assert p.read_bytes()==good
    assert subprocess.run([exe],input=good,capture_output=True).returncode==2
    assert subprocess.run([exe,p/"missing"],input=good,capture_output=True).returncode==1
    assert p.read_bytes()==good
print("6 synthetic end-to-end CLI cases passed")
