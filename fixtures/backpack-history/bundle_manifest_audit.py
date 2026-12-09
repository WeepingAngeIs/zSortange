"""Audit the exact 16 Bundle Mods, Dolphin and required pinned providers."""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "bundle-manifest.jsonl"
EXPECTED_MANIFEST_SHA256 = "2d759a5afc4d4368731de06116dc6a02dbdad9d9a89b80db191db6ee14da8321"


def main():
    payload = MANIFEST.read_bytes()
    if hashlib.sha256(payload).hexdigest() != EXPECTED_MANIFEST_SHA256:
        raise SystemExit("Required-dependency manifest differs from the reviewed exact closure")
    rows = [json.loads(line) for line in payload.decode("utf-8").splitlines()]
    names = [row["filename"] for row in rows]
    digests = [row["sha256"] for row in rows]
    if len(rows) != 24 or len(set(names)) != 24 or len(set(digests)) != 24:
        raise SystemExit("Required closure must contain 24 unique file and digest pins")
    for row in rows:
        if Path(row["filename"]).name != row["filename"]:
            raise SystemExit("Unexpected manifest filename")
        if not re.fullmatch(r"[0-9a-f]{64}", row["sha256"]) or not isinstance(row["bytes"], int) or row["bytes"] <= 0:
            raise SystemExit("Required closure contains an invalid size or digest")
        if not isinstance(row["sides"], list) or not row["sides"] or not set(row["sides"]) <= {"client", "server"} or len(row["sides"]) != len(set(row["sides"])):
            raise SystemExit("Required closure contains an unsupported or duplicate side label")
    client = [row for row in rows if "client" in row["sides"]]
    server = [row for row in rows if "server" in row["sides"]]
    if (len(client), len(server)) != (23, 22):
        raise SystemExit("Required closure does not match its reviewed side counts")
    total = sum(row["bytes"] for row in rows)
    if total != 170504964:
        raise SystemExit("Required closure byte total differs from the reviewed pins")
    print(f"Required-closure manifest passed: 16 Bundle Mods plus Dolphin; 7 pinned providers; {len(rows)} unique JARs; client={len(client)}; server={len(server)}; unique_bytes={total}")


if __name__ == "__main__":
    main()
