"""Verify exact selected files and root mod identities before native startup."""
import hashlib
import json
import sys
import tomllib
import zipfile
from pathlib import Path




SIDE_LABELS = {
    "client": frozenset(("client", "operator client")),
    "server": frozenset(("server", "optional server")),
}


def side_applies(sides, side):
    if side not in SIDE_LABELS:
        raise ValueError("Unknown game side")
    return bool(SIDE_LABELS[side].intersection(sides))


def verify(manifest, side, directory):
    rows = [json.loads(line) for line in manifest.read_text(encoding="utf-8-sig").splitlines()]
    selected = [r for r in rows if side_applies(r["sides"], side)]
    expected = {r["filename"]: r for r in selected}
    if len(expected) != len(selected):
        raise ValueError("Duplicate manifest filename")
    if set(expected) != {p.name for p in directory.iterdir()}:
        raise ValueError(f"{side}: staged roster differs from manifest")
    ids = {}
    required = []
    for name, row in expected.items():
        path = directory / name
        with path.open("rb") as stream:
            if path.stat().st_size != row["bytes"] or hashlib.file_digest(stream, "sha256").hexdigest() != row["sha256"]:
                raise ValueError(f"{side}: identity mismatch for {name}")
        with zipfile.ZipFile(path) as jar:
            for metaname in ("META-INF/neoforge.mods.toml", "META-INF/mods.toml"):
                if metaname in jar.namelist():
                    metadata = tomllib.loads(jar.read(metaname).decode("utf-8-sig"))
                    break
            else:
                continue
            for mod in metadata.get("mods", []):
                mod_id = mod["modId"]
                if mod_id in ids:
                    raise ValueError(f"{side}: duplicate {mod_id} in {ids[mod_id]} and {name}")
                ids[mod_id] = name
            for declarations in metadata.get("dependencies", {}).values():
                for dep in declarations:
                    if dep.get("side", "BOTH").lower() not in ("both", side):
                        continue
                    if dep.get("type", "required" if dep.get("mandatory", True) else "optional") == "required":
                        required.append((name, dep["modId"]))
    return ids, required


if __name__ == "__main__":
    ids, required = verify(Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]))
    print(f"Verified {len(ids)} root mod IDs and collected {len(required)} applicable required declarations")

