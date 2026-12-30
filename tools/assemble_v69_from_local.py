#!/usr/bin/env python3
"""Offline build assembly. No game data, audiovisual media, or saves are distributed."""
import argparse, hashlib, json, shutil, struct, subprocess, sys, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
CODE_SHA="67fcb85e1dcac321f9dc7530fe42651cf4d07ba560f2c1f92a4fde0f1852e436"
RELEASE_SHA="6ee9b51f3ff93e0863c5aebbe95de03e299389246c53089ba2fb3b72b63f2fd7"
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
    ap.add_argument("base",type=Path,help="Existing authorized locally prepared v67 or v60 game folder (not raw PC install)")
    ap.add_argument("original",type=Path,help="Local authorized original root with gamedata/ and gfxdata/ (use - if every runtime file already matches v67)")
    ap.add_argument("output",type=Path,help="New private game folder; must not exist")
    default_code=ROOT/"engine/DATA.PSP" if (ROOT/"engine/DATA.PSP").is_file() else ROOT/"source/EBOOT.PBP"
    ap.add_argument("--code",type=Path,default=default_code,help="Verified raw engine DATA.PSP or locally built code PBP")
    args=ap.parse_args(); base=args.base.resolve(); orig=args.original.resolve(); out=args.output.resolve()
    if out.exists() or out==base or base in out.parents: ap.error("Output must be new and outside existing game folder")

    files=json.loads((ROOT/"tools/v67-runtime-sha256.json").read_text())
    added={f for f in files if f.startswith("actions_v44/a") and 455<=int(Path(f).stem[1:])<=463}
    if len(added)!=9: raise RuntimeError("Missing source manifest")
    missing=[]
    for rel,sha in files.items():
        p=base/rel
        if p.is_file() and digest(p)==sha: continue
        if rel in added and not p.exists(): missing.append(rel);continue
        raise RuntimeError("Incompatible prepared local data: "+rel)
    if missing and (not (orig/"gamedata").is_dir() or not (orig/"gfxdata").is_dir()): ap.error("Local original gamedata/gfxdata required for missing pages")
    hdr,parts=split((base/"EBOOT.PBP").read_bytes())
    raw=args.code.read_bytes()
    if raw[:4]==b"\0PBP": _,codeparts=split(raw); raw=codeparts[6]
    if hashbytes(raw)!=CODE_SHA: raise RuntimeError("Engine code differs from exact verified v69")
    parts[6]=raw; merged=pack(hdr,parts)
    if hashbytes(merged)!=RELEASE_SHA: raise RuntimeError("Donor local PBP metadata does not match verified v60 XMB base")
    out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".nfh-v69-",dir=out.parent) as tmp:
        work=Path(tmp); overlay=work/"overlay"; stage=work/"game"; stage.mkdir()
        if missing:
            subprocess.run([sys.executable,str(ROOT/"tools/import-v67-added-pages.py"),str(orig),str(ROOT/"source"),str(overlay)],check=True)
        for rel,sha in files.items():
            p=(overlay if rel in missing else base)/rel
            if digest(p)!=sha: raise RuntimeError("Data hash mismatch: "+rel)
            q=stage/rel;q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q)
            if digest(q)!=sha: raise RuntimeError("Copy verification failed: "+rel)
        (stage/"EBOOT.PBP").write_bytes(merged)
        stage.rename(out)
    print("Private locally assembled v69:",out,RELEASE_SHA,"runtime files",len(files))
if __name__=="__main__": main()
