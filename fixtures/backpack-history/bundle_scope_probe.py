"""Pre-download validation of the reviewed transient game cgroup."""
import os
import shutil
import socket
from pathlib import Path

from bundle_capacity import GIB, sample_headroom

ROOT = Path("/sys/fs/cgroup")
EXPECTED_MAX = 13 * GIB
EXPECTED_HIGH = 25 * GIB // 2


def main():
    env = os.environ
    if (env.get("GITHUB_ACTIONS"), env.get("RUNNER_ENVIRONMENT"), env.get("GITHUB_JOB")) != ("true", "github-hosted", "pack-custody"):
        raise RuntimeError("Unexpected execution environment")
    if env.get("GITHUB_REPOSITORY", "").lower() != "weepingangeis/zsortange" or os.geteuid() == 0:
        raise RuntimeError("Unexpected repository or account")
    if {name for _, name in socket.if_nameindex()} != {"lo"}:
        raise RuntimeError("Scope probe requires loopback-only networking")
    if "memory" not in (ROOT / "cgroup.controllers").read_text().split():
        raise RuntimeError("Required cgroup v2 memory controller unavailable")
    memberships = [line[3:] for line in Path("/proc/self/cgroup").read_text().splitlines() if line.startswith("0::")]
    if len(memberships) != 1:
        raise RuntimeError("Could not identify the transient game cgroup")
    group = ROOT / memberships[0].lstrip("/")
    maximum = (group / "memory.max").read_text().strip()
    high = (group / "memory.high").read_text().strip()
    swap = (group / "memory.swap.max").read_text().strip()
    if maximum != str(EXPECTED_MAX) or high != str(EXPECTED_HIGH) or swap != "max":
        raise RuntimeError("Transient game cgroup differs from the reviewed memory limits")
    scratch = Path(env["RUNNER_TEMP"]).resolve(strict=True)
    samples = sample_headroom(group)
    free_disk = shutil.disk_usage(scratch).free
    print(f"Verified transient game memory.max bytes: {maximum}")
    print(f"Verified transient game memory.high bytes: {high}")
    print("Verified transient game memory.swap.max: max")
    for source, value in samples.items():
        print(f"Transient-scope {source} available RAM bytes: {value}")
    limiting_headroom = min(samples.values())
    print(f"Transient-scope limiting RAM headroom bytes: {limiting_headroom}")
    print(f"Transient-scope available disk bytes: {free_disk}")
    if limiting_headroom < 12 * GIB or free_disk <= 12 * GIB:
        raise RuntimeError("Pre-download transient-scope capacity gate did not pass")
    print("Transient game scope capability passed before artifact download")


if __name__ == "__main__":
    main()
