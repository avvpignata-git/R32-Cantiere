"""Bounded public GitHub fork probe. No clone/execution; use Git for patch equivalence."""
import argparse
import concurrent.futures
import csv
import json
import pathlib
from urllib.parse import quote
from catalog_probe import ref,NAME
from discovery import _public_json, first_fork_page

TARGETS=("craft-libs","craft-anything","artcraft","wordcraft","pdfcraft","gridcraft","figcraft",
         "deckcraft","designcraft","craft-launcher","artcraft-services","UCSLabs/mailcraft","morluto/rea")
CURATED=[
 ("storytold/artcraft","jooray/artcraft","venice-byok"),
 ("storytold/craft-anything","dylanmtaylor/craft-anything",None),
 ("storytold/craft-anything","Martin-Aziz/craft-anything",None),
 ("storytold/craft-anything","fabox-os/craft-anything",None),
 ("storytold/craft-libs","dylanmtaylor/craft-libs",None),
 ("storytold/craft-libs","D13GOOOO/craft-libs",None),
]

def inventory(target):
    repo=target if "/" in target else "storytold/"+target
    url="https://api.github.com/repos/"+repo
    try:
        meta,_=_public_json(url)
        canonical=meta["full_name"]
        known,more=first_fork_page(canonical,2)
        eligible=[r for r in known if not r.get("archived") and not r.get("disabled")]
        selected=sorted(eligible,key=lambda x:(x.get("pushed_at") or "",x["full_name"]),reverse=True)[:2]
        return dict(repo=canonical,base=ref(meta)[0],reported=meta.get("forks_count"),listed=len(known),
                    active=len(eligible),more=more,picks=[(r["full_name"],r["default_branch"]) for r in selected])
    except Exception as e:
        return dict(repo=repo,error=str(e))

def compare(task):
    upstream,base,fork,branch=task
    record=dict(upstream=upstream,upstream_sha=base,fork=fork,branch=branch)
    try:
        if not NAME.fullmatch(fork) or not NAME.fullmatch(upstream):
            raise ValueError("invalid fork identity")
        if not branch:
            meta,_=_public_json("https://api.github.com/repos/"+fork)
            branch=meta["default_branch"]
        head,observed=ref({"full_name":fork,"default_branch":branch})
        record.update(branch=branch,head=head)
        if not head or not base:
            raise ValueError("upstream or fork ref not verified")
        spec=quote(base+"..."+fork.split("/")[0]+":"+head,safe=":.")
        data,_=_public_json("https://api.github.com/repos/"+upstream+"/compare/"+spec)
        record.update(status=data.get("status"),ahead=data.get("ahead_by"),behind=data.get("behind_by"),
                      merge_base=data.get("merge_base_commit",{}).get("sha"),
                      changed_paths=[x.get("filename") for x in data.get("files",[])][:100],
                      ahead_commits=[x.get("sha") for x in data.get("commits",[])][:100],
                      interpretation="GitHub ancestry; not patch equivalence or suitability")
    except Exception as e:
        record.update(status="error",error=str(e))
    return record

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out",type=pathlib.Path)
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        inventory_rows=list(pool.map(inventory,TARGETS))
        bases={r["repo"]:r["base"] for r in inventory_rows if "base" in r}
        pairs={(r["repo"],f,b) for r in inventory_rows for f,b in r.get("picks",[])}|set(CURATED)
        work=[(r,bases.get(r,""),f,b) for r,f,b in sorted(pairs,key=str)]
        for name,value in [("scope.json",inventory_rows),("comparisons.json",list(pool.map(compare,work)))]:
            (args.out/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+"\n")
    print(args.out)
if __name__=="__main__":
    main()
