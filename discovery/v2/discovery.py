#!/usr/bin/env python3
"""R33 public-source discovery. Python 3.11+, gh, git. No execution of fetched code."""
import argparse, csv, datetime as dt, json, os, pathlib, re, subprocess, tempfile, tomllib
from urllib.error import HTTPError
from urllib.parse import urlparse
from urllib.request import Request, urlopen
BASES=('craft-libs','wordcraft','pdfcraft','mailcraft','figcraft','gridcraft','craft-anything','artcraft-services','craft-launcher','deckcraft','designcraft','note-craft','morluto/rea')
BUILD_ONLY={'craft-anything','rea'}
def scope(name): return 'CANTIERE' if name.rsplit('/',1)[-1] in BUILD_ONLY else 'runtime_candidate'
def tsv(path,headers,rows):
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(headers);w.writerows(rows)
def module_contains(path,file):
    folder=str(pathlib.PurePosixPath(path).parent)
    return folder=='.' or file.startswith(folder+'/')
TOPICS={'documenti':r'docx|ooxml|paragraph|revision|comment|layout|docbin|\bopc\b', 'locator':r'locator|bounding.box|annotation|span|coordinate|text.extract', 'PEC':r'smime|s/mime|asn.?1|\bber\b|\bcms\b|mime|daticert|\bpec\b', 'L0':r'headless|command|automation|\bmcp\b|\bcli\b|schema', 'persistenza':r'sqlite|transaction|migration|atomic|checkpoint', 'analisi':r'formula|table|spreadsheet|duckdb', 'design':r'design.token|snapshot|visual|swiftui|appkit|accessibility', 'CANTIERE':r'evidence|rebuild|decompile|differential|testkit|porting'}
LICENSES={'MIT','Apache-2.0','MIT OR Apache-2.0','Apache-2.0 OR MIT','BSD-2-Clause','BSD-3-Clause','ISC','Zlib','0BSD'}
def run(cmd,cwd=None,timeout=120):
    p=subprocess.run(cmd,cwd=cwd,text=True,capture_output=True,timeout=timeout,check=False)
    if p.returncode: raise RuntimeError(f'{cmd[0]} exit {p.returncode}: {p.stderr[-1200:]}')
    return p.stdout

def dump(path,obj): path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def _public_json(url):
    if urlparse(url).scheme != "https" or urlparse(url).netloc != "api.github.com":
        raise RuntimeError("Unexpected GitHub API URL")
    headers={"Accept":"application/vnd.github+json","User-Agent":"R33-T16-discovery","X-GitHub-Api-Version":"2022-11-28"}
    try:
        req=Request(url,headers=headers)
        # Sent only to exact api.github.com, never forwarded by redirects.
        token=os.environ.get("R33_GITHUB_TOKEN")
        if token:
            req.add_unredirected_header("Authorization","Bearer "+token)
        with urlopen(req,timeout=45) as r:
            return json.load(r),r.headers.get("Link","")
    except HTTPError as e:
        body=e.read(1500).decode("utf-8","replace")
        raise RuntimeError(f"GitHub API {e.code}: {body}") from None

def gh(endpoint,paginate=False):
    if os.environ.get("R33_GITHUB_MODE","public") == "gh":
        args=["gh","api","--method","GET","-H","X-GitHub-Api-Version: 2022-11-28",endpoint]
        if paginate: args+=["--paginate","--slurp"]
        x=json.loads(run(args)); return [i for page in x for i in page] if paginate else x
    url="https://api.github.com/"+endpoint
    out=[]
    while url:
        data,links=_public_json(url)
        if not paginate: return data
        out.extend(data)
        next_page=re.search(r'<([^>]+)>; rel="next"',links)
        url=next_page.group(1) if next_page else None
    return out

def first_fork_page(repo,pages):
    url="https://api.github.com/repos/"+repo+"/forks?sort=newest&per_page=100"
    out=[]
    for _ in range(pages):
        data,links=_public_json(url); out.extend(data)
        match=re.search(r'<([^>]+)>; rel="next"',links)
        if not match: return out,False
        url=match.group(1)
    return out,True

def git(repo,*args): return run(['git','-C',str(repo),*args],timeout=300)
def classify(value): return [k for k,v in TOPICS.items() if re.search(v,value,re.I)]
def inspect(repo,sha):
    try: root=tomllib.loads(git(repo,'show',sha+':Cargo.toml'))
    except RuntimeError: root={}
    wp=root.get('workspace',{}).get('package',{})
    paths=git(repo,'ls-tree','-r','--name-only',sha).splitlines()
    manifests=[p for p in paths if p.endswith('Cargo.toml') and not p.startswith(('vendor/','target/'))]
    modules=[]
    for path in manifests:
        try: m=tomllib.loads(git(repo,'show',sha+':'+path))
        except Exception: continue
        p=m.get('package',{}); name=p.get('name');
        if not name: continue
        license=p.get('license',wp.get('license',''))
        if isinstance(license,dict): license=wp.get('license','')
        folder=str(pathlib.PurePosixPath(path).parent)
        prefix='' if folder=='.' else folder+'/'
        files=[f for f in paths if f.startswith(prefix)]
        deps={}
        for k in ('dependencies','build-dependencies'):
            deps.update(m.get(k,{}))
        for target in m.get('target',{}).values():
            for k in ('dependencies','build-dependencies'): deps.update(target.get(k,{}))
        gui=[k for k,v in deps.items() if re.search(r'egui|eframe|winit|gtk|iced|tauri|cocoa|appkit|wgpu|^craft-ui',k,re.I) and not (isinstance(v,dict) and v.get('optional'))]
        tests=[f for f in files if '/tests/' in f or f.startswith(prefix+'tests/')]
        tags=classify(name+' '+str(p.get('description',''))+' '+' '.join(files[:300]))
        lib=prefix+'src/lib.rs' in paths or 'lib' in m
        if not tags: continue
        modules.append(dict(package=name,path=path,license=license,license_candidate=license in LICENSES,lib=lib,mandatory_gui_direct=gui,tests=tests[:30],topics=tags,dependencies=sorted(deps),features=m.get('features',{}),rust_version=p.get('rust-version',wp.get('rust-version')),source_sha=sha,stage='static_candidate' if lib and license in LICENSES and not gui else 'review_required'))
    return modules

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--out',default='r33-discovery-evidence');a.add_argument('--repo',action='append',help='Override default target list; name or owner/name');a.add_argument('--inventory-only',action='store_true');a.add_argument('--all-org',action='store_true',help='Include all non-archived org repositories');a.add_argument('--fork-pages',type=int,default=0,help='Public API fork page cap, 0 exhaustive');a.add_argument('--upstream-only',action='store_true',help='Inspect upstream without querying fork API');a.add_argument('--forks-per-repo',type=int,default=10);a.add_argument('--max-commits',type=int,default=100);a.add_argument('--rea-artifact',action='append',default=[],help='Explicitly authorized local artifact; never download/execute binaries');a.add_argument('--rea-bin',default='rea');args=a.parse_args()
    out=pathlib.Path(args.out).resolve();out.mkdir(parents=True,exist_ok=True); errors=[]; modules=[]; commits=[]; inventory=[]; forks=[]; divergences=[]; targets=args.repo or BASES
    if args.forks_per_repo<0 or args.max_commits<0 or args.fork_pages<0: a.error('Limits must be non-negative')
    if (out/'qualified.json').exists() and json.loads((out/'qualified.json').read_text()): a.error('Output contains qualified acquisitions; choose a fresh directory')
    try: org=gh('orgs/storytold/repos?type=public&per_page=100',True)
    except Exception as e: org=[]; errors.append({'repo':'storytold','error':str(e)})
    dump(out/'org.json',org)
    inventory=[{k:r.get(k) for k in ('full_name','archived','fork','default_branch','pushed_at','stargazers_count','forks_count','html_url','license','description')} for r in org];dump(out/'inventory.json',inventory)
    tsv(out/'storytold_repos.tsv',['repo','stars','forks','license','pushed_at','description'],[[r['full_name'],r['stargazers_count'],r['forks_count'],(r['license'] or {}).get('spdx_id','NONE'),r['pushed_at'],r['description']] for r in sorted(inventory,key=lambda x:x.get('pushed_at') or '',reverse=True) if not r['archived']])
    if args.all_org:
        targets=list(dict.fromkeys([*(targets),*(r['full_name'].split('/',1)[1] for r in inventory if not r['archived'])]))
    with tempfile.TemporaryDirectory(prefix='r33-discovery-') as tmp:
        for target in targets:
            name=target if '/' in target else 'storytold/'+target
            base=name.rsplit('/',1)[-1]
            if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+',name) or base in ('.','..'): errors.append({'repo':name,'error':'Invalid target'});continue
            try:
                meta=gh('repos/'+name); requested=name; name=meta['full_name']; branch=meta['default_branch']; sha=gh(f'repos/{name}/commits/{branch}')['sha']; repo=pathlib.Path(tmp)/name.replace('/','__')
                fs=[]; coverage='skipped' if args.upstream_only else 'all_pages'
                if not args.upstream_only:
                    try:
                        if args.fork_pages:
                            fs,partial=first_fork_page(name,args.fork_pages)
                            if partial: coverage='partial_page_cap'
                        else: fs=gh(f'repos/{name}/forks?sort=newest&per_page=100',True)
                    except Exception as e:
                        errors.append({'repo':name,'phase':'fork_inventory','error':str(e)})
                        coverage='error'
                fs=[f for f in fs if not f.get('archived') and not f.get('disabled') and f.get('full_name')!=name];fs.sort(key=lambda f:(f.get('pushed_at') or '',f.get('full_name','')),reverse=True)
                selected=fs[:args.forks_per_repo];forks.append({'requested':requested,'upstream':name,'branch':branch,'sha':sha,'forks_seen':len(fs),'fork_coverage':coverage,'selected':[f['full_name'] for f in selected]})
                tsv(out/f'forks_{name.replace("/","__")}.tsv',['full_name','stars','license','pushed_at','branch','selected'],[[f['full_name'],f.get('stargazers_count',0),(f.get('license') or {}).get('spdx_id','NONE'),f.get('pushed_at'),f['default_branch'],f in selected] for f in fs])
                if args.inventory_only: continue
                run(['git','clone','--bare','--filter=blob:none','--no-tags','https://github.com/'+name+'.git',str(repo)],timeout=300)
                git(repo,'fetch','--no-tags','origin',sha); upstream=inspect(repo,sha)
                for m in upstream: m.update(repo=name,url=f'https://github.com/{name}/blob/{sha}/{m["path"]}',scope=scope(name))
                modules.extend(upstream)
                for f in selected:
                    fn=f['full_name']; fb=f['default_branch'];
                    if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+',fn): continue
                    try:
                        head=gh(f'repos/{fn}/commits/{fb}')['sha'];git(repo,'fetch','--no-tags','https://github.com/'+fn+'.git',head)
                        mb=git(repo,'merge-base',sha,head).strip(); unique=git(repo,'rev-list','--no-merges','--right-only','--cherry-pick',sha+'...'+head).splitlines();
                        ahead=int(git(repo,'rev-list','--count',sha+'..'+head).strip()); changed=git(repo,'diff','--name-only',sha,head).splitlines(); divergences.append({'upstream':name,'fork':fn,'upstream_sha':sha,'head':head,'merge_base':mb,'ahead':ahead,'unique_nonmerge_patches':len(unique),'status':'verified_git'});
                        if not unique: continue
                        fm=inspect(repo,head)
                        for m in fm:
                            folder=str(pathlib.PurePosixPath(m['path']).parent);prefix='' if folder=='.' else folder+'/'
                            if not any(module_contains(m['path'],x) for x in changed): continue
                            m.update(repo=fn,url=f'https://github.com/{fn}/blob/{head}/{m["path"]}',scope=scope(name),upstream=name,upstream_sha=sha,merge_base=mb);modules.append(m)
                        for c in unique[:args.max_commits]:
                            files=git(repo,'diff-tree','--root','--no-commit-id','--name-only','-r',c).splitlines(); subject=git(repo,'show','-s','--format=%s',c).strip(); tags=classify(subject+' '+' '.join(files));
                            relevant=[m['package'] for m in fm if any(module_contains(m['path'],x) for x in files)]
                            if tags and relevant: commits.append(dict(repo=fn,upstream=name,sha=c,head=head,merge_base=mb,url=f'https://github.com/{fn}/commit/{c}',subject=subject,paths=files,topics=tags,packages=sorted(set(relevant)),stage='unique_patch_static_review',scope=scope(name)))
                        if len(unique)>args.max_commits: errors.append({'repo':fn,'note':'commit cap','unique':len(unique),'inspected':args.max_commits})
                    except Exception as e: errors.append({'repo':fn,'error':str(e)});divergences.append({'upstream':name,'fork':fn,'status':'error','error':str(e)})
            except Exception as e: errors.append({'repo':name,'error':str(e)})
    # Priority is transparent triage, NOT proof of reuse. No stars in score.
    for m in modules: m['priority']=3*int(m['lib'])+3*int(m['license_candidate'])+2*int(not m['mandatory_gui_direct'])+2*int(bool(m['tests']))+min(3,len(m['topics']))
    modules.sort(key=lambda m:(m['stage']=='static_candidate',m['priority']),reverse=True)
    eligible={(m['repo'],m['source_sha'],m['package']) for m in modules if m['stage']=='static_candidate'}
    for c in commits: c['candidate_packages']=[p for p in c['packages'] if (c['repo'],c['head'],p) in eligible];c['priority']=3*len(c['candidate_packages'])+min(3,len(c['topics']))+2*int(any('/tests/' in f for f in c['paths']))
    commits.sort(key=lambda c:c['priority'],reverse=True)
    # REA is explicitly optional; source-first for open source. No installation or target execution.
    rea=[]
    for artifact in args.rea_artifact:
        try:
            p=pathlib.Path(artifact).resolve(strict=True); assert p.is_file();
            if not rea: dump(out/'rea-help.json',{'help':run([args.rea_bin,'--help'])})
            import hashlib
            digest=hashlib.file_digest(p.open('rb'),'sha256').hexdigest(); data=json.loads(run([args.rea_bin,'inspect-artifact',str(p),'--json'],cwd=out,timeout=300));dump(out/f'rea-{digest}.json',data);rea.append({'sha256':digest,'file':p.name,'stage':'artifact_inspected'})
        except Exception as e: errors.append({'rea':artifact,'error':str(e)})
    dump(out/'divergences.json',divergences);tsv(out/'divergent_forks.tsv',['upstream','fork','upstream_sha','head','merge_base','ahead','unique_nonmerge_patches','status'],[[r.get(k,'') for k in ('upstream','fork','upstream_sha','head','merge_base','ahead','unique_nonmerge_patches','status')] for r in divergences]);dump(out/'modules.json',modules);dump(out/'commits.json',commits);dump(out/'forks.json',forks);dump(out/'errors.json',errors);dump(out/'rea.json',rea);dump(out/'qualified.json',[]) # intentionally empty until independently reviewed build/test evidence
    report=['# R33 – Discovery ArtCraft','',f'UTC: {dt.datetime.now(dt.timezone.utc).isoformat()}',f'Modalità: {"solo inventario" if args.inventory_only else "analisi statica"}. Organizzazione: {len(inventory)} repository pubblici. Moduli: {len(modules)}. Commit distinti esaminati e pertinenti: {len(commits)}. Errori/limiti: {len(errors)}.','', '## Candidati statici (non qualificati)','', '|Priorità|Scope|Crate|Licenza dichiarata|SHA|Fonte|','|---:|---|---|---|---|---|']
    for m in modules:
        if m['stage']=='static_candidate': report.append(f"|{m['priority']}|{m['scope']}|{m['package']}|{m['license']}|{m['source_sha'][:12]}|[manifest]({m['url']})|")
    report+=['','## Commit unici con candidati statici','','|Priorità|Scope|Commit|Crate|','|---:|---|---|---|']
    for c in commits:
        if c['candidate_packages']: report.append(f"|{c['priority']}|{c['scope']}|[{c['sha'][:12]}]({c['url']})|{', '.join(c['candidate_packages'])}|")
    report+=['','## Qualificati','Nessuno automaticamente. Richiedere revisione del diff, licenza effettiva e transitiva, compilazione/test isolati, prova di integrazione e confronto con fixture R33. Consultare errors.json per lacune e limiti.'];(out/'REPORT.md').write_text('\n'.join(report)+'\n');print(out/'REPORT.md')
if __name__=='__main__': main()
