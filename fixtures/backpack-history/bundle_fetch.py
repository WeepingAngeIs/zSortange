"""Verify local provider bytes by default. Only the isolated hosted job may download."""
import argparse
import concurrent.futures
import hashlib
import json
import os
import shutil
import sys
import urllib.parse
import urllib.request

from bundle_manifest_audit import ROOT, audited_rows, source_urls


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def read_url(url):
    parts = urllib.parse.urlsplit(url)
    if parts.scheme != "https" or parts.netloc != "mediafilez.forgecdn.net":
        raise ValueError("Unexpected source host")
    request = urllib.request.Request(url, headers={"User-Agent": "Unyielding-fixture-input-verification"})
    return urllib.request.build_opener(NoRedirect()).open(request, timeout=90)


def matches(path, row):
    if path.is_symlink() or not path.is_file() or path.stat().st_size != row["bytes"]:
        return False
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest() == row["sha256"]


def fetch_one(row, cache, hosted):
    name = row["filename"]
    out = cache / name
    if out.exists() or out.is_symlink():
        return matches(out, row)
    if not hosted:
        return False
    partial = out.with_suffix(".partial")
    for url in source_urls(name):
        try:
            with read_url(url) as src, partial.open("xb") as dst:
                shutil.copyfileobj(src, dst)
            if matches(partial, row):
                partial.replace(out)
                return True
        except (OSError, ValueError):
            pass
        finally:
            partial.unlink(missing_ok=True)
    return False


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--offline", action="store_true", help="Check cached bytes only (default)")
    mode.add_argument("--hosted", action="store_true", help="Fetch missing pins in the approved job")
    args = parser.parse_args()
    rows = audited_rows()
    if args.hosted and not (
        os.getenv("GITHUB_ACTIONS") == "true"
        and os.getenv("RUNNER_ENVIRONMENT") == "github-hosted"
        and os.getenv("GITHUB_REPOSITORY") == "WeepingAngeIs/zSortange"
        and os.getenv("GITHUB_JOB") == "pack-custody"
        and os.getenv("GITHUB_REF") == "refs/heads/experiment/bundle-six-clean-start"
    ):
        raise SystemExit("Expected the isolated six-provider job")
    # The retained dependency scanner and staging scripts prefer packaged paths.
    # A second copy must never shadow the file whose hash was checked here.
    for row in rows:
        packaged = ROOT / "bundle-inputs" / row["filename"]
        if packaged.exists() or packaged.is_symlink():
            raise SystemExit("Unexpected packaged provider")
    cache = ROOT / "verified-cache"
    if cache.is_symlink():
        raise SystemExit("Unexpected cache link")
    if args.hosted:
        cache.mkdir(exist_ok=False)
    if cache.exists() and not {p.name for p in cache.iterdir()} <= {r["filename"] for r in rows}:
        raise SystemExit("Unexpected cache contents")
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        results = list(pool.map(lambda row: fetch_one(row, cache, args.hosted), rows))
    print(json.dumps({"total": len(rows), "verified": sum(results), "missing_or_invalid": results.count(False)}))
    return int(not all(results))


if __name__ == "__main__":
    sys.exit(main())
