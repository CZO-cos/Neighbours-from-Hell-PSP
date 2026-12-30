#!/usr/bin/env python3
"""Prepare a private PSP/GAME/Neighbours-from-Hell directory, offline."""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=Path, help="Existing authorized locally prepared v67 or v60 game")
    parser.add_argument("original", type=Path, help="Authorized local original gamedata/ and gfxdata/ (or - for complete v67 data)")
    parser.add_argument("output_root", type=Path, help="New local staging directory (not the PSP card)")
    args = parser.parse_args()
    out=args.output_root.resolve()
    if out.exists():
        parser.error("Choose a new output staging directory")
    base=args.base.resolve()
    if out==base or base in out.parents:
        parser.error("Staging directory must not be inside your existing game")
    code=ROOT/"engine/DATA.PSP"
    if not code.is_file(): code=ROOT/"source/EBOOT.PBP"
    if not code.is_file(): parser.error("No verified bundled engine or locally built source/EBOOT.PBP")
    subprocess.run([sys.executable,str(ROOT/"tools/assemble_v69_from_local.py"),
                    str(base),str(args.original.resolve()),
                    str(out/"PSP/GAME/Neighbours-from-Hell"),"--code",str(code)],check=True)
    print("Ready: copy the prepared PSP folder to your Memory Stick; preserve existing saves if updating.")
if __name__=="__main__":main()
