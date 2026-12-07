"""One offline native join in the reviewed pack-custody scope."""
import os
import shutil
import socket
import signal
import subprocess
import sys
import time
from pathlib import Path
from bundle_capacity import GIB, check_capacity


def run():
    env = os.environ
    if (env.get("GITHUB_ACTIONS"), env.get("RUNNER_ENVIRONMENT"), env.get("GITHUB_JOB")) != ("true", "github-hosted", "pack-custody"):
        raise RuntimeError("Unexpected execution environment")
    if env["GITHUB_REPOSITORY"].lower() != "weepingangeis/zsortange" or os.geteuid() == 0:
        raise RuntimeError("Unexpected repository or account")
    if {name for _, name in socket.if_nameindex()} != {"lo"}:
        raise RuntimeError("Game processes require loopback-only networking")
    group = Path("/sys/fs/cgroup") / Path("/proc/self/cgroup").read_text().strip().split("::", 1)[1].lstrip("/")
    if (group / "memory.max").read_text().strip() != str(13 * GIB):
        raise RuntimeError("Expected reviewed memory scope")
    scratch = Path(env["RUNNER_TEMP"]).resolve(strict=True)
    client, server = scratch / "pack249-client-native", scratch / "pack249-server"
    if (server / "bundle_smoke").exists() or (client / "saves").exists():
        raise RuntimeError("Expected fresh game directories")
    packs = server / "datapacks"
    if packs.exists():
        shutil.copytree(packs, server / "bundle_smoke" / "datapacks")
    avatars = client / "figura" / "avatars"
    avatars.mkdir(parents=True, exist_ok=True)
    if any(avatars.iterdir()):
        raise RuntimeError("Expected an empty avatar directory")
    (server / "server.properties").write_text("online-mode=false\nserver-ip=127.0.0.1\nserver-port=25565\nlevel-name=bundle_smoke\nview-distance=2\nsimulation-distance=2\nenable-query=false\nenable-rcon=false\n")
    (client / "options.txt").write_text("guiScale:2\nrenderDistance:2\nsimulationDistance:2\nmaxFps:30\nenableVsync:false\nonboardAccessibility:false\ntutorialStep:none\n")
    processes = []
    log = scratch / "bundle-server.log"
    def wait_for(predicate, seconds):
        deadline = time.monotonic() + seconds
        while time.monotonic() < deadline:
            check_capacity(group, scratch, GIB, GIB)
            if predicate():
                return
            if any(p.poll() is not None for p in processes):
                raise RuntimeError("Game process exited before checkpoint")
            time.sleep(0.25)
        raise RuntimeError("Timed out at native checkpoint")
    def tail_contains(marker):
        with log.open("rb") as stream:
            stream.seek(max(0, log.stat().st_size - 262144))
            return marker.encode() in stream.read()
    with log.open("xb") as sout, (scratch/"bundle-client.log").open("xb") as cout:
        try:
            check_capacity(group, scratch, 2 * GIB, 12 * GIB)
            srv = subprocess.Popen(["java","-Xms512m","-Xmx3G","-Dneoforge.readTimeout=180","@libraries/net/neoforged/neoforge/21.1.249/unix_args.txt","nogui"],cwd=server,stdin=subprocess.PIPE,stdout=sout,stderr=subprocess.STDOUT,text=True,start_new_session=True)
            processes.append(srv)
            wait_for(lambda: tail_contains("Done ("), 1200)
            launch = Path(env["BUNDLE_UPSTREAM"]) / ".github/client249/launch.py"
            cli = subprocess.Popen([sys.executable,str(launch),str(client),"--join","127.0.0.1:25565","--name","Visitor"],stdout=cout,stderr=subprocess.STDOUT,start_new_session=True)
            processes.append(cli)
            wait_for(lambda: tail_contains("Visitor joined the game"), 1200)
            srv.stdin.write("give Visitor minecraft:amethyst_shard 1\nexecute if items entity Visitor inventory.* minecraft:amethyst_shard run say BUNDLE_ITEM_OK\nexecute if items entity Visitor hotbar.* minecraft:amethyst_shard run say BUNDLE_ITEM_OK\n")
            srv.stdin.flush()
            wait_for(lambda: tail_contains("[Server] BUNDLE_ITEM_OK"), 60)
            srv.stdin.write("stop\n")
            srv.stdin.flush()
            wait_for(lambda: srv.poll() == 0, 150)
            if not tail_contains("All dimensions are saved"):
                raise RuntimeError("Missing save confirmation")
            windows = subprocess.check_output(["xdotool","search","--onlyvisible","--class","Minecraft"],text=True).split()
            if len(windows) != 1:
                raise RuntimeError("Expected one native game window")
            from Xlib import X, display, protocol
            screen = display.Display()
            window = screen.create_resource_object("window", int(windows[0]))
            msg = protocol.event.ClientMessage(window=window, client_type=screen.intern_atom("WM_PROTOCOLS"), data=(32,[screen.intern_atom("WM_DELETE_WINDOW"),X.CurrentTime,0,0,0]))
            window.send_event(msg, event_mask=0)
            screen.sync()
            screen.close()
            if cli.wait(timeout=60) != 0:
                raise RuntimeError("Client failed to close normally")
            print("Verified native join, item receipt and saved shutdown")
        finally:
            for process in reversed(processes):
                if process.poll() is None:
                    os.killpg(process.pid, signal.SIGTERM)


if __name__ == "__main__":
    run()

