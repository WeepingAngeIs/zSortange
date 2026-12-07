"""Restore only reviewed pack content, without copying personal settings."""
import hashlib
import importlib.util
import json
import os
import shutil
import tempfile
import zipfile
from pathlib import Path


def check_pack(path):
    with zipfile.ZipFile(path) as archive:
        for n in archive.namelist():
            parts=[s.casefold() for s in Path(n.replace(chr(92),"/")).parts]
            if any(s in {"avatars","saves","crash-reports","logs"} for s in parts) or (parts and parts[-1]=="avatar.json"):
                raise ValueError(f"Unexpected user content in {path.name}")


def main():
    public=Path(os.environ["BUNDLE_UPSTREAM"])/".github/pack249"
    spec=importlib.util.spec_from_file_location("bundle_public_pack",public/"provision.py")
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    temp=Path(os.environ["RUNNER_TEMP"])
    server=temp/"pack249-server"
    client=temp/"pack249-client-native"
    cache=temp/"bundle-pack-cache"
    cache.mkdir()
    def place(path,source):
        check_pack(source)
        for game in ([client, server] if path.parts[0]=="datapacks" else [client]):
            dest=game/path
            dest.parent.mkdir(parents=True,exist_ok=True)
            if dest.exists():raise ValueError("Duplicate pack destination")
            shutil.copyfile(source,dest)
    for row in module.PACK["additional_packs"]:
        path=Path(row["path"])
        if len(path.parts)!=2 or path.parts[0] not in {"resourcepacks","datapacks"}:raise ValueError("Unexpected asset path")
        place(path,module.retrieve(row,cache))
    with zipfile.ZipFile(module.retrieve(module.PACK["pack"],cache)) as z:
        verified=json.loads((public/"configured-hashes.json").read_text())
        overrides=json.loads((public/"overrides.json").read_text())
        for name in ("config/cubalance-common.toml","config/c2me.toml","config/zfastnoise.mixin.properties","config/neoorigins/admin.toml"):
            data=z.read("overrides/"+name)
            if name=="config/cubalance-common.toml":
                if data.count(b"armor_percent = 100.0")!=1:raise ValueError("Unexpected balance default")
                data=data.replace(b"armor_percent = 100.0",b"armor_percent = 50.0")
            if hashlib.sha256(data).hexdigest()!=(verified[name] if name in verified else overrides[name]):
                raise ValueError("Reviewed gameplay setting differs")
            for game in (client,server):
                dest=game/name
                dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_bytes(data)
        for name,digest in json.loads((public/"overrides.json").read_text()).items():
            path=Path(name)
            if len(path.parts)!=2 or path.parts[0] not in {"resourcepacks","datapacks"}:continue
            data=z.read("overrides/"+name)
            if hashlib.sha256(data).hexdigest()!=digest:raise ValueError("Pack digest mismatch")
            local=cache/digest
            local.write_bytes(data)
            place(path,local)
if __name__=="__main__":
    main()

