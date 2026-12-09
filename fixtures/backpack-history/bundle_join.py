"""One offline native join in the reviewed pack-custody scope."""
import re
import os
import shutil
import socket
import signal
import subprocess
import sys
import time
from pathlib import Path
from bundle_capacity import GIB, check_capacity, emit_memory_sample


def report_exit(role, code, paths):
    classes = ("ModLoadingException", "ModLoadingIssue", "NoClassDefFoundError", "ClassNotFoundException", "NoSuchMethodError", "NoSuchFieldError", "ExceptionInInitializerError", "MixinApplyError", "InvalidMixinException", "InjectionError", "IllegalStateException", "IllegalArgumentException", "OutOfMemoryError", "RuntimeException", "NullPointerException", "UnsupportedClassVersionError", "InvalidInjectionException", "JsonParseException", "FileNotFoundException", "KotlinReflectionNotSupportedError")
    mods = ("cobblemon", "cobblemonraiddens", "asymmetricbattles", "geckolib", "cloth_config", "kotlinforforge", "easier_cobblemon_starter", "raid_den_keeper_controls", "cobblemon_reactive_music_presets", "unyielding_dex")
    frame_pattern = re.compile(
        r"\bat\s+(?:[A-Za-z0-9_.@-]+/){0,2}"
        r"([A-Za-z_$][A-Za-z0-9_.$]*)\.([A-Za-z_$][A-Za-z0-9_$]*)"
        r"\((?:[A-Za-z0-9_$.-]+\.java(?::[0-9]+)?|Native Method|Unknown Source)\)"
    )
    print(f"Early exit role={role} code={code}", flush=True)
    frames = []
    for path in paths:
        if not path.is_file():
            continue
        with path.open("rb") as stream:
            stream.seek(max(0, path.stat().st_size - 524288))
            lines = stream.read(524288).decode("utf-8", "replace").splitlines()
        seen = set()
        for index, line in enumerate(lines):
            if not re.search(r"exception|error|caused by|failure|mod id:|failed|requires|missing|mixin", line, re.I):
                continue
            kinds = tuple(c for c in classes if re.search(r"\b" + c + r"\b", line))
            ids = tuple(m for m in mods if re.search(r"\b" + m + r"\b", line, re.I))
            if (kinds or ids) and (kinds, ids) not in seen and len(seen) < 24:
                seen.add((kinds, ids))
                label = "cause" if re.search(r"caused by", line, re.I) else "exception"
                print("Diagnostic " + label + " classes=" + ",".join(kinds) + " mod_ids=" + ",".join(ids), flush=True)
            if not kinds:
                continue
            block_frames = []
            for candidate in lines[index:min(index + 24, len(lines))]:
                match = frame_pattern.search(candidate)
                if match:
                    frame = match.group(1) + "#" + match.group(2)
                    if frame not in block_frames:
                        block_frames.append(frame)
                elif block_frames:
                    break
            for frame in block_frames:
                if frame not in frames and len(frames) < 16:
                    frames.append(frame)
    if frames:
        print("Diagnostic frames=" + ",".join(frames), flush=True)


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
    for directory in (server, client):
        config_dir = directory / "config" / "cobblemonraiddens"
        if config_dir.exists() and any(config_dir.iterdir()):
            raise RuntimeError("Expected a fresh default Raid Dens config")
    print("Using fresh native default raid configuration", flush=True)
    (server / "server.properties").write_text("online-mode=false\nserver-ip=127.0.0.1\nserver-port=25565\nlevel-name=bundle_smoke\nview-distance=2\nsimulation-distance=2\nenable-query=false\nenable-rcon=false\n")
    (client / "options.txt").write_text("guiScale:2\nrenderDistance:2\nsimulationDistance:2\nmaxFps:30\nenableVsync:false\nonboardAccessibility:false\ntutorialStep:none\n")
    processes = []
    log = scratch / "bundle-server.log"
    def guarded_capacity(phase, required_disk, required_ram):
        try:
            check_capacity(group, scratch, required_disk, required_ram)
        except RuntimeError:
            emit_memory_sample(group, phase + "_guard")
            raise

    def wait_for(predicate, seconds, phase):
        deadline = time.monotonic() + seconds
        next_sample = 0.0
        while time.monotonic() < deadline:
            guarded_capacity(phase, GIB, GIB)
            now = time.monotonic()
            if now >= next_sample:
                emit_memory_sample(group, phase)
                next_sample = now + 10
            if predicate():
                return
            for index, process in enumerate(processes):
                if process.poll() is None:
                    continue
                root = server if index == 0 else client
                paths = [log if index == 0 else scratch / "bundle-client.log", root / "logs/latest.log"]
                paths.extend(sorted((root / "crash-reports").glob("crash-*.txt"))[-1:])
                report_exit("server" if index == 0 else "client", process.returncode, paths)
                raise RuntimeError("Game process exited before checkpoint")
            time.sleep(0.25)
        raise RuntimeError("Timed out at native checkpoint")
    def tail_contains(marker):
        with log.open("rb") as stream:
            stream.seek(max(0, log.stat().st_size - 262144))
            return marker.encode() in stream.read()
    with log.open("xb") as sout, (scratch/"bundle-client.log").open("xb") as cout:
        try:
            guarded_capacity("pre_server_launch", 2 * GIB, 12 * GIB)
            print("GamePhase=server_startup", flush=True)
            srv = subprocess.Popen(["java","-Xms512m","-Xmx3G","-Dneoforge.readTimeout=180","@libraries/net/neoforged/neoforge/21.1.249/unix_args.txt","nogui"],cwd=server,stdin=subprocess.PIPE,stdout=sout,stderr=subprocess.STDOUT,text=True,start_new_session=True)
            processes.append(srv)
            wait_for(lambda: tail_contains("Done ("), 1200, "server_startup")
            print("GamePhase=server_ready", flush=True)
            source_launch = Path(env["BUNDLE_UPSTREAM"]) / ".github/client249/launch.py"
            source_text = source_launch.read_text(encoding="utf-8")
            original_heap = '"-Xmx9G" if args.join else "-Xmx11G"'
            scoped_heap = '"-Xmx7G" if args.join else "-Xmx11G"'
            if source_text.count(original_heap) != 1:
                raise RuntimeError("Pinned launcher heap expression did not match")
            launch = scratch / "bundle-smoke-client-launch.py"
            if launch.exists():
                raise RuntimeError("Expected a fresh scoped launcher copy")
            scoped_text = source_text.replace(original_heap, scoped_heap, 1)
            if scoped_text.replace(scoped_heap, original_heap, 1) != source_text:
                raise RuntimeError("Scoped launcher copy contains an unexpected change")
            launch.write_text(scoped_text, encoding="utf-8")
            if launch.read_text(encoding="utf-8") != scoped_text or original_heap in scoped_text or scoped_text.count(scoped_heap) != 1:
                raise RuntimeError("Scoped client heap override verification failed")
            print("ClientHeapCapGiB=7", flush=True)
            print("GamePhase=client_join", flush=True)
            cli = subprocess.Popen([sys.executable,str(launch),str(client),"--join","127.0.0.1:25565","--name","Visitor"],stdout=cout,stderr=subprocess.STDOUT,start_new_session=True)
            processes.append(cli)
            wait_for(lambda: tail_contains("Visitor joined the game"), 1200, "client_join")
            print("GamePhase=client_joined", flush=True)
            srv.stdin.write("give Visitor minecraft:amethyst_shard 1\nexecute if items entity Visitor inventory.* minecraft:amethyst_shard run say BUNDLE_ITEM_OK\nexecute if items entity Visitor hotbar.* minecraft:amethyst_shard run say BUNDLE_ITEM_OK\n")
            srv.stdin.flush()
            wait_for(lambda: tail_contains("[Server] BUNDLE_ITEM_OK"), 60, "item_receipt")
            srv.stdin.write("stop\n")
            srv.stdin.flush()
            wait_for(lambda: srv.poll() == 0, 150, "clean_shutdown")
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
    try:
        run()
    except Exception as error:
        print("Join harness stopped with " + type(error).__name__, flush=True)
        sys.exit(1)

