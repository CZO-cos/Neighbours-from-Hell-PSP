#!/usr/bin/env python3
"""Offline build assembly. No game data, audiovisual media, or saves are distributed."""
import argparse, hashlib, json, shutil, struct, subprocess, sys, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
CODE_SHA="25d7bf55aeeb1b44470657a7baa25f4249be47946f643ae47ea6d392db13db90"
RELEASE_SHA="77c0ac556122a75dba45e424457663619f9572dbf57c574b0cda41021bbfaf54"
def hashbytes(b): return hashlib.sha256(b).hexdigest()
def digest(p): return hashbytes(p.read_bytes())
def split(data):
    if len(data)<40 or data[:4]!=b"\0PBP": raise ValueError("Invalid PBP")
    off=struct.unpack_from("<8I",data,8)
    if off[0]!=40 or sorted(off)!=list(off) or off[-1]>len(data): raise ValueError("Invalid offsets")
    return data[:8],[data[x:y] for x,y in zip(off,off[1:]+(len(data),))]
def pack(header,parts):
    off=[]; n=40
    for p in parts: off.append(n); n+=len(p)
    return header+struct.pack("<8I",*off)+b"".join(parts)
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("base",type=Path,help="Existing authorized locally prepared v60 game folder (not raw PC install)")
    ap.add_argument("original",type=Path,help="Local authorized original root with gamedata/ and gfxdata/")
    ap.add_argument("output",type=Path,help="New private game folder; must not exist")
    default_code=ROOT/"engine/DATA.PSP" if (ROOT/"engine/DATA.PSP").is_file() else ROOT/"source/EBOOT.PBP"
    ap.add_argument("--code",type=Path,default=default_code,help="Verified raw engine DATA.PSP or locally built code PBP")
    args=ap.parse_args(); base=args.base.resolve(); orig=args.original.resolve(); out=args.output.resolve()
    if out.exists() or out==base or base in out.parents: ap.error("Output must be new and outside existing game folder")
    if not (orig/"gamedata").is_dir() or not (orig/"gfxdata").is_dir(): ap.error("Original local gamedata/gfxdata required")
    files=json.loads((ROOT/"tools/v67-runtime-sha256.json").read_text())
    added={f for f in files if f.startswith("actions_v44/a") and 455<=int(Path(f).stem[1:])<=463}
    if len(added)!=9: raise RuntimeError("Missing source manifest")
    for rel,sha in files.items():
        if rel in added: continue
        p=base/rel
        if not p.is_file() or digest(p)!=sha: raise RuntimeError("Incompatible prepared local data: "+rel)
    hdr,parts=split((base/"EBOOT.PBP").read_bytes())
    raw=args.code.read_bytes()
    if raw[:4]==b"\0PBP": _,codeparts=split(raw); raw=codeparts[6]
    if hashbytes(raw)!=CODE_SHA: raise RuntimeError("Engine code differs from exact verified v67")
    parts[6]=raw; merged=pack(hdr,parts)
    if hashbytes(merged)!=RELEASE_SHA: raise RuntimeError("Donor local PBP metadata does not match verified v60 XMB base")
    out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".nfh-v67-",dir=out.parent) as tmp:
        work=Path(tmp); overlay=work/"overlay"; stage=work/"game"; stage.mkdir()
        subprocess.run([sys.executable,str(ROOT/"tools/import-v67-added-pages.py"),str(orig),str(ROOT/"source"),str(overlay)],check=True)
        for rel,sha in files.items():
            p=(overlay if rel in added else base)/rel
            if digest(p)!=sha: raise RuntimeError("Data hash mismatch: "+rel)
            q=stage/rel;q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q)
            if digest(q)!=sha: raise RuntimeError("Copy verification failed: "+rel)
        (stage/"EBOOT.PBP").write_bytes(merged)
        stage.rename(out)
    print("Private locally assembled v67:",out,RELEASE_SHA,"runtime files",len(files))
if __name__=="__main__": main()
