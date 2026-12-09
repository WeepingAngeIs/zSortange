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



MEMORY_SAMPLE_PHASES = {
    "scope_monitor", "scope_guard", "pre_server_launch",
    "pre_server_launch_guard", "server_startup", "server_startup_guard",
    "server_ready", "client_join", "client_join_guard", "client_joined",
    "item_receipt", "item_receipt_guard", "clean_shutdown",
    "clean_shutdown_guard",
}


def emit_memory_sample(group, phase):
    """Print only allowlisted phase labels and numeric cgroup/process totals."""
    if phase not in MEMORY_SAMPLE_PHASES:
        phase = "unknown"
    try:
        stat = {}
        for line in (group / "memory.stat").read_text().splitlines():
            fields = line.split()
            if len(fields) == 2 and fields[0] in {"anon", "file", "kernel"}:
                try:
                    stat[fields[0]] = int(fields[1])
                except ValueError:
                    pass
        current = int((group / "memory.current").read_text().strip())
        limit_text = (group / "memory.max").read_text().strip()
        scope_available = int(limit_text) - current if limit_text != "max" else -1
        swap = int((group / "memory.swap.current").read_text().strip())
        headroom = sample_headroom(group)
        pids = [value for value in (group / "cgroup.procs").read_text().split() if value.isdigit()]
        rss_total = 0
        rss_count = 0
        for process_id in pids:
            try:
                status = Path(f"/proc/{process_id}/status").read_text().splitlines()
            except (FileNotFoundError, ProcessLookupError, PermissionError):
                continue
            for field in status:
                if field.startswith("VmRSS:"):
                    try:
                        rss_total += int(field.split()[1]) * 1024
                        rss_count += 1
                    except (IndexError, ValueError):
                        pass
                    break
        print(
            "MemorySample "
            f"phase={phase} current_bytes={current} "
            f"anon_bytes={stat.get('anon', -1)} file_bytes={stat.get('file', -1)} "
            f"kernel_bytes={stat.get('kernel', -1)} kernel_metric_available={int('kernel' in stat)} "
            f"swap_bytes={swap} process_count={len(pids)} rss_process_count={rss_count} "
            f"aggregate_rss_bytes={rss_total} host_available_bytes={headroom.get('host', -1)} "
            f"scope_available_bytes={scope_available} "
            f"limiting_headroom_bytes={min(headroom.values()) if headroom else -1}",
            flush=True,
        )
    except Exception:
        print(f"MemorySample phase={phase} diagnostic_available=0", flush=True)
