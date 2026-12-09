"""Public Git reference census, separate from module or fork qualification."""
import argparse
import concurrent.futures
import csv
import os
import pathlib
import re
import subprocess
from discovery import gh

ORG=("storytold","artcraft-candidates")
NAME=re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
SHA=re.compile(r"[0-9a-f]{40}")

def ref(row):
    name=row["full_name"]
    branch=row.get("default_branch") or ""
    if not NAME.fullmatch(name) or not branch or any(c in branch for c in "\t\r\n"):
        return "", "invalid upstream metadata"
    try:
        p=subprocess.run(["git","ls-remote","--exit-code","--heads",f"https://github.com/{name}.git",f"refs/heads/{branch}"],
            check=True,capture_output=True,text=True,timeout=18,env={**{k:v for k,v in os.environ.items() if k != "R33_GITHUB_TOKEN"},"GIT_TERMINAL_PROMPT":"0"})
        got=[line.split("\t")[0] for line in p.stdout.splitlines() if line.endswith("\trefs/heads/"+branch)]
        if len(got)==1 and SHA.fullmatch(got[0]):
            return got[0],"observed"
        return "","ref not unique"
    except (subprocess.CalledProcessError,subprocess.TimeoutExpired) as e:
        return "",type(e).__name__

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out",type=pathlib.Path)
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    rows=[]
    for org in ORG:
        for x in gh(f"orgs/{org}/repos?type=public&per_page=100",True):
            rows.append((org,x))
    rows.sort(key=lambda t:(t[0],t[1]["full_name"].lower()))
    cols=["group","repo","archived","fork","branch","sha","ref_status","gh_license","forks_reported"]
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        results=pool.map(ref,[r for _,r in rows])
        with (args.out/"catalog-pins.tsv").open("w",encoding="utf-8",newline="") as f:
            w=csv.writer(f,delimiter="\t",lineterminator="\n"); w.writerow(cols)
            for (org,r),(sha,status) in zip(rows,results):
                w.writerow([org,r["full_name"],bool(r["archived"]),bool(r["fork"]),r.get("default_branch"),sha,status,(r.get("license") or {}).get("spdx_id"),r.get("forks_count")])
if __name__=="__main__":
    main()
