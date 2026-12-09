import json,hashlib,shutil,sys,zipfile
from pathlib import Path
from bundle_fetch import ROOT
from bundle_verify import side_applies, verify

def stage():
    scratch=Path(sys.argv[1]).resolve(strict=True)
    manifest=ROOT/"bundle-manifest.jsonl"
    rows=[json.loads(s) for s in manifest.read_text(encoding="utf-8-sig").splitlines()]
    for side, folder in (("client","pack249-client-native"),("server","pack249-server")):
        dest=scratch/folder/"mods"
        dest.mkdir(parents=True,exist_ok=False)
        for r in rows:
            if not side_applies(r["sides"], side): continue
            src=ROOT/"bundle-inputs"/r["filename"]
            if not src.exists(): src=ROOT/"verified-cache"/r["filename"]
            target=dest/r["filename"]
            try:
                target.hardlink_to(src)
            except OSError:
                shutil.copyfile(src,target)
        verify(manifest,side,dest)
if __name__=="__main__":
    stage()

