"""Capacity checks for the disposable Linux Actions runner."""
from pathlib import Path
import shutil

GIB = 1 << 30


def sample_headroom(group):
    fields = dict(line.split(":", 1) for line in Path("/proc/meminfo").read_text().splitlines())
    available = int(fields["MemAvailable"].split()[0]) * 1024
    samples = {"host": available}
    for depth, node in enumerate((group, *group.parents)):
        limit = node / "memory.max"
        if limit.exists() and limit.read_text().strip() != "max":
            remaining = int(limit.read_text()) - int((node / "memory.current").read_text())
            samples[f"cgroup_{depth}"] = remaining
        if node == Path("/sys/fs/cgroup"):
            break
    return samples


def available_bytes(group):
    return min(sample_headroom(group).values())


def check_capacity(group, scratch, required_disk, required_ram):
    if required_disk <= 0 or required_ram < GIB:
        raise ValueError("Missing disk budget or RAM reserve")
    sample = sample_headroom(group)
    limiting = min(sample, key=sample.get)
    if sample[limiting] < required_ram:
        raise RuntimeError(f"RAM reserve failed: {limiting=} required={required_ram} shortfall={required_ram-sample[limiting]} headroom={sample}")
    if shutil.disk_usage(scratch).free <= required_disk:
        raise RuntimeError("Insufficient scratch disk")

