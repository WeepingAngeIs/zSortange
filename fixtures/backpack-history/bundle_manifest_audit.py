"""Offline identity and fresh-directory checks for the six-provider comparison."""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "bundle-manifest.jsonl"
EXPECTED_MANIFEST_SHA256 = "9705c75f8e51e1428ba3cfda7c6367e2a7af513a4924f8c628d5b4a95891cc8b"
EXPECTED_BYTES = 155141628

# Official CurseForge file IDs in manifest order.
SOURCES = {
    "Cobblemon-neoforge-1.8.4+1.21.1.jar": 9341850,
    "asymmetricbattles-neoforge-1.5.5-1.21.1.jar": 10107731,
    "cloth-config-15.0.140-neoforge.jar": 5729127,
    "cobblemonraiddens-neoforge-0.14.5-1.21.1.jar": 10110130,
    "geckolib-neoforge-1.21.1-4.9.3.jar": 8893490,
    "kotlinforforge-5.12.0-all.jar": 8335665,
}


def source_urls(name):
    folder, number = divmod(SOURCES[name], 1000)
    leaf = quote(name, safe="")
    return (f"https://mediafilez.forgecdn.net/files/{folder}/{number}/{leaf}",)


def audited_rows(manifest=MANIFEST):
    payload = manifest.read_bytes()
    if hashlib.sha256(payload).hexdigest() != EXPECTED_MANIFEST_SHA256:
        raise SystemExit("Manifest does not match the six-provider receipt")
    rows = [json.loads(line) for line in payload.decode("utf-8").splitlines()]
    if len(rows) != 6 or tuple(row["filename"] for row in rows) != tuple(SOURCES):
        raise SystemExit("Catalog coverage or order differs from the six-provider receipt")
    if len({row["sha256"] for row in rows}) != 6 or len(set(SOURCES.values())) != 6:
        raise SystemExit("Duplicate digest or source file ID")
    if any(row["sides"] != ["client", "server"] for row in rows):
        raise SystemExit("All six providers must be present on both sides")
    if sum(row["bytes"] for row in rows) != EXPECTED_BYTES:
        raise SystemExit("Six-provider byte total differs from the receipt")
    return rows


def check_preboot(scratch, manifest=MANIFEST):
    from bundle_verify import verify

    audited_rows(manifest)
    for side, folder in (("server", "pack249-server"), ("client", "pack249-client-native")):
        root = scratch / folder
        for name in ("showdown", "bundle_smoke", "saves"):
            path = root / name
            if path.is_symlink() or path.exists():
                raise SystemExit(f"{side}: unexpected prior Showdown or world state")
        verify(manifest, side, root / "mods")
    print("Verified both staged rosters and clean Showdown and world directories")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--preboot", type=Path, metavar="SCRATCH")
    args = parser.parse_args()
    if args.preboot is not None:
        check_preboot(args.preboot.resolve(strict=True))
    else:
        audited_rows()
        print(f"Six-provider receipt passed: 6 unique files, client=6, server=6, bytes={EXPECTED_BYTES}")


if __name__ == "__main__":
    main()
