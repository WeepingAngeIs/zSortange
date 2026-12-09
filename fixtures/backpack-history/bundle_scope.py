"""Keep the two full-pack JVMs away from the hosted worker's own memory allowance."""
import os
from bundle_capacity import GIB, check_capacity, emit_memory_sample
from pathlib import Path
import signal
import subprocess
import sys
import time


def main():
    assert os.environ["GITHUB_ACTIONS"] == "true" and os.environ["RUNNER_ENVIRONMENT"] == "github-hosted"
    assert os.environ["GITHUB_JOB"] == "pack-custody" and os.geteuid() != 0
    script = Path(sys.argv[1]).resolve(strict=True)
    assert script.parent == Path(__file__).resolve().parent
    assert script.name in {"bundle_join.py", "bundle_scope_probe.py"}
    cgroups = Path("/sys/fs/cgroup")
    assert "memory" in (cgroups/"cgroup.controllers").read_text().split()
    run, attempt = (int(os.environ[k]) for k in ("GITHUB_RUN_ID","GITHUB_RUN_ATTEMPT"))
    scope = f"storage-pack-{run}-{attempt}-{script.stem.replace('_','-')}-{os.getpid()}.scope"
    group = cgroups / "system.slice" / scope
    high = 25*(1024**3)//2
    maximum = 13*1024**3
    pid = os.fork()
    if pid == 0:
        os.kill(os.getpid(), signal.SIGSTOP)
        os.execv(sys.executable,[sys.executable,"-u",str(script),*sys.argv[2:]])
    try:
        _, state = os.waitpid(pid, os.WUNTRACED)
        assert os.WIFSTOPPED(state)
        # Systemd attaches an existing unprivileged process. No game or its arguments
        # are passed to the privileged process, and the Actions worker stays outside.
        subprocess.run(["sudo","-n","busctl","--system","--quiet","call","org.freedesktop.systemd1",
            "/org/freedesktop/systemd1","org.freedesktop.systemd1.Manager","StartTransientUnit",
            "ssa(sv)a(sa(sv))",scope,"fail","6","Slice","s","system.slice","MemoryAccounting","b","true",
            "MemoryHigh","t",str(high),"MemoryMax","t",str(maximum),"MemorySwapMax","t",str(2**64-1),
            "PIDs","au","1",str(pid),"0"],check=True)
        for _ in range(100):
            if f"0::/system.slice/{scope}" in Path(f"/proc/{pid}/cgroup").read_text().splitlines():break
            time.sleep(.1)
        else:
            raise RuntimeError("The worker process did not enter its RAM-limited scope")
        assert (group/"memory.high").read_text().strip()==str(high)
        assert (group/"memory.max").read_text().strip()==str(maximum)
        assert (group/"memory.swap.max").read_text().strip()=="max"
        os.kill(pid,signal.SIGCONT)
        samples=0
        min_ram=None
        min_disk=None
        max_rss=0
        max_swap=0
        from bundle_capacity import available_bytes
        import shutil
        while True:
            child,status = os.waitpid(pid,os.WNOHANG)
            if child:
                pid=None
                print(f"Overlap samples={samples} minimum_available_bytes={min_ram} minimum_disk_bytes={min_disk} maximum_group_rss_bytes={max_rss} maximum_swap_bytes={max_swap}",flush=True)
                raise SystemExit(os.waitstatus_to_exitcode(status))
            try:
                check_capacity(group,Path(os.environ["RUNNER_TEMP"]),GIB,GIB)
            except RuntimeError:
                emit_memory_sample(group,"scope_guard")
                print("ScopeCapacityGuard=stopped",flush=True)
                raise SystemExit(1)
            if samples % 10 == 0:
                emit_memory_sample(group,"scope_monitor")
            events=dict(line.split() for line in (group/"memory.events").read_text().splitlines())
            if int(events.get("oom",0)) or int(events.get("oom_kill",0)):
                raise RuntimeError("OOM event in test scope")
            spare=(group/"memory.swap.current").read_text().strip()
            resident=(group/"memory.current").read_text().strip()
            ram=available_bytes(group)
            disk=shutil.disk_usage(os.environ["RUNNER_TEMP"]).free
            min_ram=ram if min_ram is None else min(ram,min_ram)
            min_disk=disk if min_disk is None else min(disk,min_disk)
            rss=0
            for proc in (group/"cgroup.procs").read_text().split():
                try:
                    fields=Path(f"/proc/{int(proc)}/status").read_text().splitlines()
                    rss+=sum(int(x.split()[1])*1024 for x in fields if x.startswith("VmRSS:"))
                except (FileNotFoundError,ProcessLookupError):pass
            max_rss=max(max_rss,rss)
            max_swap=max(max_swap,int(spare))
            samples+=1
            time.sleep(1)
    finally:
        if pid is not None:
            try: os.kill(pid,signal.SIGKILL)
            except ProcessLookupError: pass
        subprocess.run(["sudo","-n","systemctl","stop","--no-block",scope],check=False)


if __name__=="__main__":
    main()
