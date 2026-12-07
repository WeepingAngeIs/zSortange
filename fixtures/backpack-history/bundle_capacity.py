"""Capacity checks for the disposable Linux Actions runner."""
from pathlib import Path
import shutil

GIB = 1 << 30


def available_bytes(group):
    fields = dict(line.split(":", 1) for line in Path("/proc/meminfo").read_text().splitlines())
    available = int(fields["MemAvailable"].split()[0]) * 1024
    for node in (group, *group.parents):
        limit = node / "memory.max"
        if limit.exists() and limit.read_text().strip() != "max":
            remaining = int(limit.read_text()) - int((node / "memory.current").read_text())
            available = min(available, remaining)
        if node == Path("/sys/fs/cgroup"):
            break
    return available


def check_capacity(group, scratch, required_disk, required_ram):
    if required_disk <= 0 or required_ram < GIB:
        raise ValueError("Missing disk budget or RAM reserve")
    if available_bytes(group) < required_ram:
        raise RuntimeError("Insufficient available RAM")
    if shutil.disk_usage(scratch).free <= required_disk:
        raise RuntimeError("Insufficient scratch disk")

