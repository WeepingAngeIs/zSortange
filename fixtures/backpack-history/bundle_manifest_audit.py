"""Static audit for the frozen Main-derived 360-JAR roster."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "bundle-manifest.jsonl"
ALLOWED_SIDE_LABELS = {"client", "server", "operator client", "optional server"}


def main():
    rows = [json.loads(line) for line in MANIFEST.read_text(encoding="utf-8-sig").splitlines()]
    names = [row["filename"] for row in rows]
    digests = [row["sha256"] for row in rows]
    if len(rows) != 360 or len(set(names)) != 360 or len(set(digests)) != 360:
        raise SystemExit("The frozen full roster must contain 360 unique file and digest pins")
    for row in rows:
        if not re.fullmatch(r"[0-9a-f]{64}", row["sha256"]) or not isinstance(row["bytes"], int) or row["bytes"] <= 0:
            raise SystemExit("The frozen roster contains an invalid size or digest")
        if not isinstance(row["sides"], list) or not set(row["sides"]) <= ALLOWED_SIDE_LABELS:
            raise SystemExit("The frozen roster contains an unsupported side label")
    client = [row for row in rows if {"client", "operator client"}.intersection(row["sides"])]
    server = [row for row in rows if {"server", "optional server"}.intersection(row["sides"])]
    operator_client = sum("operator client" in row["sides"] for row in rows)
    optional_server = sum("optional server" in row["sides"] for row in rows)
    if (len(client), len(server), operator_client, optional_server) != (359, 299, 3, 2):
        raise SystemExit("The recorded full-side roster does not match its reviewed counts")
    total = sum(row["bytes"] for row in rows)
    print(f"Manifest pins passed: {len(rows)} unique JARs; client={len(client)}; server={len(server)}; operator_client={operator_client}; optional_server={optional_server}; unique_bytes={total}")


if __name__ == "__main__":
    main()
