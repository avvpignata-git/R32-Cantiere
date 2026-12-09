"""Prepare the pinned WordCraft library's DOCX-only production closure."""
import argparse
import json
import pathlib
import shutil
import subprocess
import tomllib
import zipfile

PIN="4d175476c6d1f5edc677553509cf88e5178de228"
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("upstream",type=pathlib.Path)
p.add_argument("out",type=pathlib.Path)
a=p.parse_args()
def git(*args):
 return subprocess.check_output(["git","-C",a.upstream,*args])
if git("rev-parse","HEAD").decode().strip()!=PIN:
 raise ValueError("unexpected source revision")
def render(v):
 if isinstance(v,dict):return "{"+", ".join(f"{json.dumps(k)} = {render(x)}" for k,x in v.items())+"}"
 if isinstance(v,list):return "["+", ".join(render(x) for x in v)+"]"
 return json.dumps(v)
root=tomllib.loads(git("show",PIN+":Cargo.toml").decode())
deps=root["workspace"]["dependencies"]
a.out.mkdir(parents=True,exist_ok=False)
(a.out/"Cargo.lock").write_bytes(git("show",PIN+":Cargo.lock"))
todo=["crates/docx"];seen=set();inherited=set()
while todo:
 base=todo.pop()
 if base in seen:continue
 seen.add(base)
 prefix=base+'/'
 raw=git("show",PIN+":"+prefix+"Cargo.toml").decode()
 # Keep production tables/feature declarations. The nine audited dev tables are last.
 raw=raw.split("[dev-dependencies]",1)[0]
 manifest=tomllib.loads(raw)
 if "build" in manifest["package"] or "build-dependencies" in manifest:
    raise ValueError("unexpected build script")
 paths=git("ls-tree","-r","--name-only",PIN,"--",prefix).decode().splitlines()
 if prefix+"build.rs" in paths:raise ValueError("unexpected build.rs")
 for path in paths:
    rel=path.removeprefix(prefix)
    if rel!="README.md" and not rel.startswith("src/"):continue
    dest=a.out/path;dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_bytes(git("show",PIN+":"+path))
 (a.out/base/"Cargo.toml").write_text(raw)
 groups=[manifest,*manifest.get("target",{}).values()]
 for group in groups:
    for name,value in group.get("dependencies",{}).items():
        if isinstance(value,dict) and value.get("workspace"):
            inherited.add(name)
            dep=deps[name]
            if isinstance(dep,dict) and "path" in dep:todo.append(dep["path"])
package=root["workspace"]["package"]
data=["[workspace]",'resolver = "3"',"members = "+render(sorted(seen)),"[workspace.package]"]
data.extend(f"{k} = {render(v)}" for k,v in package.items())
data.append("[workspace.dependencies]")
data.extend(f"{json.dumps(k)} = {render(deps[k])}" for k in sorted(inherited))
data.append("[workspace.lints.rust]")
(a.out/"Cargo.toml").write_text("\n".join(data)+"\n")
tests=a.out/"crates/docx/tests"
tests.mkdir()
shutil.copyfile(pathlib.Path(__file__).with_name("docx.rs"),tests/"t16_docx.rs")
ns="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
doc=f"""<w:document xmlns:w="{ns}"><w:body>
<w:p><w:r><w:t>Titolo sintetico</w:t></w:r></w:p>
<w:p><w:del w:id="1" w:author="Fixture"><w:r><w:delText>Precedente</w:delText></w:r></w:del><w:ins w:id="2" w:author="Fixture"><w:r><w:t>Nuovo</w:t></w:r></w:ins></w:p>
<w:sectPr/></w:body></w:document>"""
types="""<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>"""
rels="""<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>"""
with zipfile.ZipFile(tests/"synthetic.docx","w") as z:
 for name,text in (("[Content_Types].xml",types),("_rels/.rels",rels),("word/document.xml",doc)):
    z.writestr(zipfile.ZipInfo(name),text)
from xml.etree import ElementTree as ET
rootxml=ET.fromstring(doc)
assert [n.text for n in rootxml.iter(f"{{{ns}}}t")]==["Titolo sintetico","Nuovo"]
assert [n.text for n in rootxml.iter(f"{{{ns}}}delText")]==["Precedente"]
