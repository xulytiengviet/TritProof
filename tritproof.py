#!/usr/bin/env python3
"""One-command verification; incomplete evidence is never a proof pass."""
import argparse, hashlib,json,os, pathlib, platform,re, shutil,subprocess,sys
ROOT=pathlib.Path(__file__).resolve().parent
def run(name,cmd):
    try:
        p=subprocess.run(cmd,cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=300)
        status="PASS" if p.returncode==0 else "FAIL"
        output=p.stdout
    except (OSError,subprocess.TimeoutExpired) as e:
        status="UNAVAILABLE";output=str(e)
    print(f"[{status}] {name}\n{output}",file=sys.stderr)
    return {"name":name,"status":status,"command":cmd,"output":output}
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("command",choices=["verify","test"])
    ap.add_argument("--report",default="audit-result.json")
    ap.add_argument("--cdcabi");ap.add_argument("--b27-g2p")
    args=ap.parse_args()
    tests=[run("Python reference",[sys.executable,"tests/test_core.py"]),run("Native C parity",[sys.executable,"tests/test_native.py"]),run("JavaScript parity",["node","tests/test_js.mjs"])]
    if args.command=="verify":
        source=(ROOT/"proofs/Core.lean").read_text()
        if re.search(r"\b(sorry|admit|axiom|native_decide)\b",source):proof={"name":"Lean kernel","status":"FAIL","output":"Forbidden proof shortcut"}
        else:proof=run("Lean kernel",["lean","proofs/Core.lean"])
    else:proof={"name":"Lean kernel","status":"NOT_RUN","output":"test profile only"}
    up={"name":"Upstream conformance","status":"NOT_RUN","output":"Provide authorized checkouts via both flags"}
    if bool(args.cdcabi)!=bool(args.b27_g2p):ap.error("both upstream paths required")
    if args.cdcabi:up=run("Upstream conformance",["node","integrations/check-upstream.mjs",str(pathlib.Path(args.cdcabi).resolve()),str(pathlib.Path(args.b27_g2p).resolve())])
    hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(ROOT.rglob("*")) if p.is_file() and p.suffix in (".lean",".py",".c",".h",".mjs",".json",".md",".yml") and not any(x.startswith(".git") and x!=".github" or x=="__pycache__" for x in p.relative_to(ROOT).parts) and p.resolve()!=pathlib.Path(args.report).resolve() and p.name!="audit-result.json"}
    hashes["lean-toolchain"]=hashlib.sha256((ROOT/"lean-toolchain").read_bytes()).hexdigest()
    test_pass=all(x["status"]=="PASS" for x in tests) and up["status"] in ("PASS","NOT_RUN")
    profile="PASS" if test_pass and proof["status"]=="PASS" else "INCOMPLETE" if test_pass and proof["status"] in ("NOT_RUN","UNAVAILABLE") else "FAIL"
    report={"schema":"tritproof-evidence/1","version":"1.0.0-rc.1","reference_profile":profile,"tests":tests,"proof":proof,"upstream":up,"environment":platform.platform(),"sha256":hashes,"full_ecosystem":"NOT_CERTIFIED","independent_audit":"NOT_RUN","score":None}
    pathlib.Path(args.report).write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps({k:report[k] for k in ("reference_profile","full_ecosystem","independent_audit","score")}))
    return 0 if (test_pass if args.command=="test" else profile=="PASS") else 1
if __name__=="__main__":sys.exit(main())
