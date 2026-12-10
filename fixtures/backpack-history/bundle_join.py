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
    """Render bounded exception chains and validated identifiers, never log text."""
    import io
    import contextlib
    import zipfile

    exception_types = frozenset((
        "ModLoadingException", "ModLoadingIssue", "NoClassDefFoundError",
        "ClassNotFoundException", "NoSuchMethodError", "NoSuchFieldError",
        "ExceptionInInitializerError", "MixinApplyError", "InvalidMixinException",
        "InjectionError", "InvalidInjectionException", "IllegalStateException",
        "IllegalArgumentException", "OutOfMemoryError", "RuntimeException",
        "NullPointerException", "UnsupportedClassVersionError", "JsonParseException",
        "FileNotFoundException", "KotlinReflectionNotSupportedError",
        "InvocationTargetException", "ExecutionException", "CompletionException",
        "ServiceConfigurationError", "UnknownHostException", "Exception",
        "ClassCastException", "LinkageError", "VerifyError", "AssertionError",
        "IndexOutOfBoundsException", "NoSuchElementException", "IOException",
        "ReportedException", "IllegalAccessError", "AbstractMethodError",
    ))
    support_frames = frozenset((
        ("java.util.Objects", "requireNonNull"),
        ("java.lang.Class", "forName"),
        ("java.lang.reflect.Method", "invoke"),
        ("java.lang.reflect.Constructor", "newInstance"),
        ("java.net.InetAddress", "getLocalHost"),
        ("java.util.concurrent.CompletableFuture", "join"),
        ("java.util.concurrent.CompletableFuture", "reportJoin"),
        ("org.apache.logging.log4j.core.util.NetUtils", "getLocalHostname"),
        ("org.apache.logging.log4j.core.LoggerContext", "setConfiguration"),
        ("org.apache.logging.log4j.core.LoggerContext", "lambda$setConfiguration$0"),
        ("net.neoforged.fml.ModLoader", "waitForTransition"),
        ("net.neoforged.fml.ModLoader", "loadMods"),
        ("net.neoforged.fml.loading.targets.CommonLaunchHandler", "preLaunch"),
    ))
    library_prefixes = ("kotlin.", "kotlinx.", "org.", "java.", "javax.")
    # The staged side has already passed the exact manifest/hash checks. Its
    # class entries form the mod-class allowlist; no new files are downloaded.
    mod_classes = set()
    class_sources = {}
    method_cache = {}
    nested_budget = [32 * 1024 * 1024]
    class_entry = re.compile(r"(?:[A-Za-z_$][A-Za-z0-9_$]*/)*[A-Za-z_$][A-Za-z0-9_$]*[.]class")

    def read_classes(archive, origin, nested_path=()):
        for member in archive.infolist():
            if class_entry.fullmatch(member.filename):
                name = member.filename[:-6].replace("/", ".")
                mod_classes.add(name)
                class_sources.setdefault(name, []).append((origin, nested_path, member.filename))
            elif (len(nested_path) < 2 and member.filename.startswith("META-INF/")
                  and member.filename.endswith(".jar")
                  and 0 < member.file_size <= min(16 * 1024 * 1024, nested_budget[0])):
                nested_budget[0] -= member.file_size
                with zipfile.ZipFile(io.BytesIO(archive.read(member))) as nested:
                    read_classes(nested, origin, nested_path + (member.filename,))

    try:
        folder = "pack249-server" if role == "server" else "pack249-client-native"
        for jar in sorted((Path(os.environ["RUNNER_TEMP"]) / folder / "mods").glob("*.jar")):
            with zipfile.ZipFile(jar) as archive:
                read_classes(archive, jar)
    except (OSError, KeyError, ValueError, zipfile.BadZipFile):
        # Fail closed for mod identifiers if the public staged allowlist fails.
        mod_classes.clear()
        class_sources.clear()

    def class_methods(data):
        # Read only constant-pool UTF-8 strings and declared method names.
        # No class loading, code execution, source text or artifacts are used.
        if data[:4] != b"\xca\xfe\xba\xbe" or len(data) > 2 * 1024 * 1024:
            return set()
        cursor = [8]

        def take(size):
            start = cursor[0]
            cursor[0] += size
            if cursor[0] > len(data):
                raise ValueError("Invalid class boundary")
            return data[start:cursor[0]]

        def number(size):
            return int.from_bytes(take(size), "big")

        strings = {}
        count = number(2)
        index = 1
        sizes = {3: 4, 4: 4, 5: 8, 6: 8, 7: 2, 8: 2, 9: 4, 10: 4,
                 11: 4, 12: 4, 15: 3, 16: 2, 17: 4, 18: 4, 19: 2, 20: 2}
        while index < count:
            tag = number(1)
            if tag == 1:
                strings[index] = take(number(2)).decode("utf-8", "replace")
            else:
                take(sizes[tag])
            index += 2 if tag in (5, 6) else 1
        take(6)
        take(2 * number(2))

        def members(collect):
            found = set()
            for _ in range(number(2)):
                take(2)
                name = strings.get(number(2), "")
                take(2)
                for _ in range(number(2)):
                    take(2)
                    take(number(4))
                if collect and re.fullmatch(r"[A-Za-z_$][A-Za-z0-9_$]{0,119}|<init>|<clinit>", name):
                    found.add(name)
            return found

        members(False)
        return members(True)

    def allowed_methods(class_name):
        if class_name in method_cache:
            return method_cache[class_name]
        methods = set()
        for origin, nested_path, entry in class_sources.get(class_name, ()):
            try:
                with contextlib.ExitStack() as stack:
                    archive = stack.enter_context(zipfile.ZipFile(origin))
                    for member in nested_path:
                        archive = stack.enter_context(zipfile.ZipFile(io.BytesIO(archive.read(member))))
                    if archive.getinfo(entry).file_size <= 2 * 1024 * 1024:
                        methods.update(class_methods(archive.read(entry)))
            except (OSError, KeyError, ValueError, IndexError, zipfile.BadZipFile):
                pass
        method_cache[class_name] = methods
        return methods

    frame_pattern = re.compile(
        r"^at\s+(?:[A-Za-z0-9_.+@-]{1,160}/){0,2}"
        r"((?:[A-Za-z_$][A-Za-z0-9_$]*\.)*[A-Za-z_$][A-Za-z0-9_$]*)\."
        r"([A-Za-z_$][A-Za-z0-9_$]{0,119}|<init>|<clinit>)"
        r"\((?:[A-Za-z0-9_$.-]+\.(?:java|kt|kts|scala)(?::[0-9]{1,9})?"
        r"|Native Method|Unknown Source)\)"
        r"(?:\s+~?\[[^\]\r\n]{0,320}\])?"
        r"(?:\s+\{[^{}\r\n]{0,4096}\})?$"
    )
    heading_pattern = re.compile(
        r"^(?:(Caused by|Suppressed):\s*|Exception in thread \"[^\"\r\n]{0,160}\"\s*"
        r"|(?:Exception message|Failure message):\s*)?"
        r"((?:[A-Za-z_$][A-Za-z0-9_$]*\.)*[A-Za-z_$][A-Za-z0-9_$]*)"
        r"(?::.*)?$"
    )
    log_prefix = re.compile(r"^(?:\[[^\]\r\n]{0,320}\][ \t]*(?=\[)){0,3}\[[^\]\r\n]{0,320}\]:?[ ]?")
    fatal_pattern = re.compile(
        r"\bFATAL\b|failed to (?:start|load)|loading errors encountered|"
        r"error during mod loading|mod loading error|failure message:|"
        r"exception message:|ModLoadingException|ModLoadingIssue|"
        r"exception in server tick loop|encountered an unexpected exception", re.I
    )
    detail_pattern = re.compile(
        r"^(?:Stacktrace:|Details:|Mod (?:File|Version|Issue URL):|"
        r"Failure message:|Exception message:|\.{3} [0-9]+ more)"
    )
    chains = []
    serial = 0
    for path in paths[:3]:
        if not path.is_file():
            continue
        with path.open("rb") as stream:
            stream.seek(max(0, path.stat().st_size - 524288))
            lines = stream.read(524288).decode("utf-8", "replace").splitlines()
        chain = node = None
        pending_fatal = -1
        last_structure = -100
        suppressed_indent = None
        for index, raw in enumerate(lines):
            if len(raw) > 8192:
                chain = node = None
                continue
            stripped = raw.lstrip()
            prefix = log_prefix.match(stripped)
            payload = stripped[prefix.end():] if prefix else raw
            indent = len(payload) - len(payload.lstrip())
            text = payload.strip()
            if fatal_pattern.search(text):
                pending_fatal = index + 48
            heading = heading_pattern.fullmatch(text)
            if heading:
                relation, qualified = heading.groups()
                kind = qualified.rsplit(".", 1)[-1]
                if kind not in exception_types and not kind.endswith(("Exception", "Error", "Issue")):
                    heading = None
            if heading and relation == "Suppressed":
                suppressed_indent = indent
                continue
            if suppressed_indent is not None:
                if heading and relation != "Suppressed" and indent < suppressed_indent:
                    suppressed_indent = None
                elif heading and relation is None:
                    suppressed_indent = None
                    chain = node = None
                else:
                    continue
            if heading:
                cause = relation == "Caused by" and chain is not None and index - last_structure <= 64
                if not cause:
                    serial += 1
                    chain = {"nodes": [], "fatal": False, "serial": serial}
                    chains.append(chain)
                node = {"kind": kind if kind in exception_types else None,
                        "relation": "caused_by" if cause else ("orphan_cause" if relation else "root"),
                        "mod": [], "context": [], "frames_seen": 0, "omitted_frames": 0}
                chain["nodes"].append(node)
                chain["fatal"] |= index <= pending_fatal or kind in ("ModLoadingException", "ModLoadingIssue")
                last_structure = index
                continue
            frame = frame_pattern.fullmatch(text)
            if frame and node is not None and index - last_structure <= 64:
                class_name, method = frame.groups()
                if len(class_name) > 240:
                    continue
                node["frames_seen"] += 1
                is_mod = class_name in mod_classes and not class_name.startswith(library_prefixes)
                if ((class_name, method) in support_frames
                        or (class_name in mod_classes and method in allowed_methods(class_name))):
                    bucket = node["mod" if is_mod else "context"]
                    identifier = (class_name, method)
                    if len(bucket) < 2 and all(value[:2] != identifier for value in bucket):
                        bucket.append((class_name, method, node["frames_seen"]))
                else:
                    node["omitted_frames"] += 1
                last_structure = index
                continue
            if not text or detail_pattern.match(text):
                continue
            # An unrelated event or prose never creates a causal link or frame.
            chain = node = None

    def rank(value):
        has_mod = any(node["mod"] for node in value["nodes"])
        return (value["fatal"], has_mod, value["serial"])

    selected = []
    seen = set()
    for chain in sorted(chains, key=rank, reverse=True):
        signature = tuple((node["kind"], node["relation"], tuple(node["mod"]), tuple(node["context"]))
                          for node in chain["nodes"])
        if signature in seen or not any(node["kind"] or node["mod"] or node["context"] for node in chain["nodes"]):
            continue
        seen.add(signature)
        selected.append(chain)
        if len(selected) == 2:
            break

    safe_role = role if role in ("server", "client") else "unknown"
    safe_code = str(code) if isinstance(code, int) and -255 <= code <= 255 else "unknown"
    print(f"Early exit role={safe_role} code={safe_code}", flush=True)
    if not selected:
        print("Diagnostic selection=no_allowlisted_exception_chain", flush=True)
    for chain_number, chain in enumerate(selected, 1):
        nodes = chain["nodes"]
        indices = list(range(len(nodes)))
        if len(nodes) > 6:
            retained = {0}
            first_mod = next((index for index, node in enumerate(nodes) if node["mod"]), None)
            if first_mod is not None:
                retained.add(first_mod)
            for index in reversed(range(len(nodes))):
                if len(retained) == 6:
                    break
                retained.add(index)
            indices = sorted(retained)
        previous = -1
        for position in indices:
            node = nodes[position]
            relation = node["relation"]
            if previous >= 0 and position != previous + 1:
                relation = "after_omitted_causes"
            previous = position
            # All output values below are fixed labels, enumerated exceptions,
            # numbers, or identifiers from validated stack-frame records.
            kind = node["kind"] or "omitted"
            print(f"Diagnostic chain={chain_number} node={position} relation={relation} exception={kind}", flush=True)
            if node["omitted_frames"]:
                print(f"Diagnostic omissions chain={chain_number} node={position} unallowlisted_frames={node['omitted_frames']}", flush=True)
            for category in ("mod", "context"):
                for class_name, method, frame_position in node[category]:
                    print(f"Diagnostic frame chain={chain_number} node={position} kind={category} position={frame_position} class={class_name} method={method}", flush=True)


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


