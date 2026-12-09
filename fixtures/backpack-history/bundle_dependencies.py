"""Check required provider closure including declared Jar-in-Jar dependencies."""
import io
import json
import sys
import tomllib
import zipfile
from collections import defaultdict
from pathlib import Path
from bundle_verify import side_applies

PLATFORM = {"minecraft", "neoforge", "java"}
def scan(jar, owner, records, nested=False):
    paths = set(jar.namelist())
    for path in ("META-INF/neoforge.mods.toml","META-INF/mods.toml"):
        if path not in paths:
            continue
        data = tomllib.loads(jar.read(path).decode("utf-8-sig"))
        for mod in data.get("mods",[]):
            records.append((owner,mod["modId"],nested,data.get("dependencies",{}).get(mod["modId"],[])))
        break
    children = []
    if "META-INF/jarjar/metadata.json" in paths:
        children = [s["path"] for s in json.loads(jar.read("META-INF/jarjar/metadata.json"))["jars"]]
    if owner.startswith("the-menu-works-") and "META-INF/themenuworks/game.jar" in paths:
        children.append("META-INF/themenuworks/game.jar")
    for path in children:
        with zipfile.ZipFile(io.BytesIO(jar.read(path))) as sub:
            scan(sub,owner,records,True)

def run(root):
    rows=[json.loads(x) for x in (root/"bundle-manifest.jsonl").read_text(encoding="utf-8-sig").splitlines()]
    records={}
    absent=[]
    for row in rows:
        name=row["filename"]
        path=root/"bundle-inputs"/name
        if not path.exists():path=root/"verified-cache"/name
        if not path.is_file():
            absent.append(name)
            continue
        with zipfile.ZipFile(path) as jar:
            records[name]=[]
            scan(jar,name,records[name])
    if absent:
        raise RuntimeError("Missing exact files: "+", ".join(absent))
    for side in ["client","server"]:
        declared=[item for row in rows if side_applies(row["sides"], side) for item in records[row["filename"]]]
        ids=defaultdict(set)
        for owner,mid,nested,deps in declared:
            if not nested:ids[mid].add(owner)
        duplicates={mid:sorted(files) for mid,files in ids.items() if len(files)>1}
        provided=PLATFORM|{mid for _,mid,_,_ in declared}
        missing=sorted({(owner,dep["modId"]) for owner,mid,nested,deps in declared for dep in deps
            if dep.get("type","required" if dep.get("mandatory",True) else "optional")=="required"
            and dep.get("side","BOTH").lower() in {"both",side} and dep["modId"] not in provided})
        print(json.dumps({"side":side,"missing":missing,"duplicate_outer_ids":duplicates}))
        if duplicates or missing:raise SystemExit(1)
if __name__=="__main__":
    run(Path(__file__).resolve().parent)

