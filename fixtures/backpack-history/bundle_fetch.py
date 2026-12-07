import concurrent.futures
import hashlib
import json
import os
import shutil
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
UPSTREAM = "https://raw.githubusercontent.com/WeepingAngeIs/Server-Jars/411857009b8e05f606bb0b5b70648dcce8a9623b/.github/pack249/profile.json"


def read_url(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Unyielding-fixture-input-verification"}), timeout=45)


def main():
    with read_url(UPSTREAM) as response:
        catalog = {row["name"]: row for row in json.load(response)["mods"]}
    rows = [json.loads(line) for line in (ROOT/"bundle-manifest.jsonl").read_text(encoding="utf-8-sig").splitlines()]
    cache = ROOT/"verified-cache"
    cache.mkdir(exist_ok=True)
    def fetch(row):
        name = row["filename"]
        if Path(name).name != name:
            raise ValueError("Unexpected filename")
        packaged = ROOT/"bundle-inputs"/name
        out = cache/name
        if not packaged.exists() and not out.exists():
            source = catalog[name]
            partial = out.with_suffix(".partial")
            for url in dict.fromkeys([source.get("modrinth"),source["url"]]):
                if not url:
                    continue
                parts = urllib.parse.urlsplit(url)
                if parts.scheme != "https" or parts.hostname not in {"mediafilez.forgecdn.net","cdn.modrinth.com"}:
                    raise ValueError("Unexpected source host")
                escaped = parts._replace(path=urllib.parse.quote(parts.path,safe="/%")).geturl()
                try:
                    with read_url(escaped) as src, partial.open("wb") as dst:
                        shutil.copyfileobj(src,dst)
                    with partial.open("rb") as stream:
                        if hashlib.file_digest(stream,"sha256").hexdigest() != row["sha256"]:
                            raise ValueError("Published digest differs")
                    partial.replace(out)
                    break
                except (OSError, ValueError):
                    partial.unlink(missing_ok=True)
            else:
                return name
        item = packaged if packaged.exists() else out
        with item.open("rb") as stream:
            if item.stat().st_size != row["bytes"] or hashlib.file_digest(stream, "sha256").hexdigest() != row["sha256"]:
                return name
        return None
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        missing = [item for item in pool.map(fetch, rows) if item]
    print(json.dumps({"total":len(rows),"missing":missing}),flush=True)
    return int(bool(missing))


if __name__ == "__main__":
    sys.exit(main())

