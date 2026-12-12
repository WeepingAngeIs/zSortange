# Bundle Mods handoff

Updated 2026-12-12 (UTC). This branch contains the Bundle Mods investigation record.

## Seven-JAR Keeper client gate prepared offline

**Pending local approval and native evidence.** The [previous receipts](https://github.com/WeepingAngeIs/zSortange/blob/0ad073e9569780e88cede272dba2b960258f759f/docs/BUNDLE_MODS_HANDOFF.md#seven-jar-keeper-beta4-dedicated-server-passed) establish a rendered six-provider join and a separate seven-JAR dedicated startup, status command and saved shutdown. Neither proves a seven-JAR client login or Keeper interaction. Leave the CurseForge warning for the designated local verifier. No game, installer or hosted job ran for this preparation.

### Inputs and evidence

- Use Minecraft **1.21.1**, NeoForge **21.1.249**, Java **21** and a disposable loopback world. Require the same **7 JARs, 155,245,517 bytes per side**, no Mega Showdown, harness mod or other extras. Use the [six exact provider hashes and Keeper integration receipt](#exact-input-receipts). Insert Keeper immediately after Cobblemon in the [six-row manifest](https://github.com/WeepingAngeIs/zSortange/blob/597373d0fe886a57529bd0dfe276b9064f556fb7/fixtures/backpack-history/bundle-manifest.jsonl). The compact seven-line JSONL with LF endings and a final LF hashes to `52aa8a1a5dc1466ff36bbaaf0868c964f80e1a3d5ea1ab5c9e88e6c6ec8ed366`.
- Rehashed all seven published inputs independently. The [Keeper candidate archive](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/actions/runs/48624927164/artifacts/16442938477) matched its ZIP digest. Its sole beta.4 JAR is 103,889 bytes, SHA-256 `7a87b77faeb7cea1b7d6d36c203063f1e000d5e2719ae7e343cc9137f987fede`. Two temporary copies of the roster passed offline checks. These checks say nothing about the contents of the reserved machine.
- The [earlier Keeper UI evidence](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/actions/runs/48624927164/artifacts/16442873497) used the same product hash with Mega Showdown and extra mods. Its [End-rate test](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/blob/e3ff59317d913a77bca2799d5e7cca02355fd213/src/uitest/java/dev/anya/raidkeeper/uitest/UiSettingsClient.java#L80) is a reference only. Keeper registers an [optional channel](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/blob/e3ff59317d913a77bca2799d5e7cca02355fd213/src/main/java/dev/anya/raidkeeper/net/KeeperNetwork.java#L48). A successful join can still lack the settings screen.

### Single-session check after approval

Use the authorized local session only. Keep the player stationary. Use the existing disposable operator with [permission level 2 or higher](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/blob/e3ff59317d913a77bca2799d5e7cca02355fd213/src/main/java/dev/anya/raidkeeper/server/KeeperCommands.java#L11). Run `/raidkeeper open` as that player. Use the dedicated server console without a slash for `raidkeeper status` and `raidkeeper reload`. Wait for each response, spacing opens by more than 500 ms and saves by more than 250 ms.

Let **A** be the observed initial **Natural generation** switch and **B** its opposite. This one switch avoids changing hardness or dimension policies. At every row compare all four [effective status fields](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/blob/e3ff59317d913a77bca2799d5e7cca02355fd213/src/main/java/dev/anya/raidkeeper/config/KeeperValues.java#L138) locally. Only `enableSpawning` may change. Require identical `canBreak`, `spawnRates` and `tierWeights` throughout, comparing maps by key and tier lists in order.

| Observation | Action and required evidence | Console status |
| --- | --- | --- |
| Baseline | Confirm a separate rendered client in the world and the same server's join event. Open **Raid Den Keeper Controls**. Require the connected world visible around the panel and usable **Save**, **Reload** and **Close**. | A |
| Draft | Toggle [Natural generation](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/blob/e3ff59317d913a77bca2799d5e7cca02355fd213/src/main/java/dev/anya/raidkeeper/client/KeeperSettingsScreen.java#L133) to B. Require an unsaved draft. | A |
| Saved | Click **Save** once. Require a [fresh successful snapshot](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/blob/e3ff59317d913a77bca2799d5e7cca02355fd213/src/main/java/dev/anya/raidkeeper/net/KeeperNetwork.java#L68) with `Saved.`, B visible and controls active. A pending state or refresh error fails. | B |
| Screen reloaded | Toggle back to A without saving. Click [**Reload**](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/blob/e3ff59317d913a77bca2799d5e7cca02355fd213/src/main/java/dev/anya/raidkeeper/client/KeeperSettingsScreen.java#L220). Require a refreshed screen showing B. This discards the draft. | B |
| Disk reloaded | **Close** to the connected world. Run `raidkeeper reload`, require `Reloaded the four raid controls.`, then check status and reopen to B. This [rereads the native file](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/blob/e3ff59317d913a77bca2799d5e7cca02355fd213/src/main/java/dev/anya/raidkeeper/server/KeeperService.java#L196). Do not use Minecraft `/reload`. | B |
| Restored | Set A, **Save** once, require a successful response, close, run `raidkeeper reload` again and require success. Recheck all controls against baseline. | A |

Disconnect normally and close the client. Stop the disposable server cleanly. Require all dimensions saved and both processes exited cleanly. Record join, screen, Save, draft discard, disk reload, restoration and world save separately. Status equality alone cannot establish a rendered client, a successful command, a settings write or a world save.

**Failure handling.** Stop at the first failed checkpoint and preserve only its stage and safe outcome. If the server accepted a change, restore A through a fresh authorized screen when safe, then verify the restoration. Record any unconfirmed restoration explicitly. Never retry a pending Save or force a stale revision. Keep settings, player identifiers, game logs and saves private. No repeat control or second native run.

### Offline verification result

A private read-only checker compares two distinct exact rosters and the six ordered status samples above. The private source checkpoint is `2ea4b5ff0db45cda77f34dcbef472920e7e324b7` on the handoff prerequisite `0ad073e9569780e88cede272dba2b960258f759f`. The source patch reproduced all five text files byte-for-byte. Eight automated tests passed, including both toggle directions, unexpected settings changes and invalid input rejection. The two temporary rosters passed with seven verified per side. Negative controls rejected a shared directory, an extra JAR, missing Keeper, linked Keeper, truncation and a same-length digest mismatch. The status samples were synthetic. No native pass was inferred.

The following sections retain the earlier investigation in chronological context. The single-session check above is the current gate.

## Six-provider dedicated server startup passed

**[Passed on the first and only attempt](https://github.com/WeepingAngeIs/zSortange/actions/runs/48913179284/job/150433496586).** The clean six-provider server with **Raid Dens 0.14.5 and Asymmetric Battles 1.5.5** reached readiness. The harness sent `stop`, verified the all-dimensions save message and a new `bundle_smoke/level.dat`, and required exit code 0. The combined startup and saved-shutdown step took 41 seconds. One job ran and GitHub reported zero artifacts. This supersedes the [previous binary recovery blocker](https://github.com/WeepingAngeIs/zSortange/blob/01a320e7496dbf6438001694ea325d4cc3745b77/docs/BUNDLE_MODS_HANDOFF.md#six-provider-binary-recovery).

### Evidence and scope

- Recovered the six [exact CurseForge files](#exact-input-receipts) from the official CDN. Every SHA-256 matched the supplied digest, the original six-row receipt and the [manifest](https://github.com/WeepingAngeIs/zSortange/blob/597373d0fe886a57529bd0dfe276b9064f556fb7/fixtures/backpack-history/bundle-manifest.jsonl). The private preparation commit `75608707e0cc70690fb672893e7565184bec794c` passed its real-byte offline checks with six verified, zero missing or invalid, and **155,141,628 bytes on each side**. Both rosters passed the required ID, duplicate outer ID and fresh world/Showdown checks.
- Both Raid Dens and Asymmetric Battles embed Cloth Config 15.0.140. The embedded archives have the same 670 unpacked file entries by name and content. All 669 files from the standalone pin match those entries. The one extra embedded entry is nesting metadata. All six external JARs were kept unchanged.
- [Run 48913179284, attempt 1](https://github.com/WeepingAngeIs/zSortange/actions/runs/48913179284/job/150433496586) used the [server-only workflow](https://github.com/WeepingAngeIs/zSortange/blob/597373d0fe886a57529bd0dfe276b9064f556fb7/.github/workflows/bundle-required-deps-native.yml) at [`597373d0fe88`](https://github.com/WeepingAngeIs/zSortange/commit/597373d0fe886a57529bd0dfe276b9064f556fb7) on one public `ubuntu-24.04` runner. This narrower variant kept the pinned manifest, used only [official CurseForge downloads](https://github.com/WeepingAngeIs/zSortange/blob/597373d0fe886a57529bd0dfe276b9064f556fb7/fixtures/backpack-history/bundle_manifest_audit.py) for the six providers, and omitted client launch. The runner independently rechecked all six sizes and digests, both staged rosters and the clean preboot state. Minecraft 1.21.1, NeoForge 21.1.249 and Java 21 passed setup.
- The [dedicated server](https://github.com/WeepingAngeIs/zSortange/blob/597373d0fe886a57529bd0dfe276b9064f556fb7/fixtures/backpack-history/bundle_join.py) used default raid settings, a fresh disposable world, isolated loopback, a 3 GiB heap cap, the original 13 GiB scope cap and a 1 GiB reserve. Keeper, Mega Showdown and the rest of the pack were absent. No provider JAR, game log, config or world was committed or uploaded as an artifact.

### Interpretation and next gate

The [older six-provider control](https://github.com/WeepingAngeIs/zSortange/actions/runs/48408252326/job/148676405634) failed before readiness. The updated pair passed this checkpoint with the four other pins held fixed. The [24-JAR Raid Dens callback failure](https://github.com/WeepingAngeIs/zSortange/actions/runs/48437785512/job/148781069914) did not recur in this six-provider startup. Both provider versions changed together, so the result cannot identify which change mattered or establish that the 24-JAR roster works.

The hosted run did not launch a client. The separate local run below verified the client join; these are two distinct receipts.

## Six-provider local client join passed

**2026-12-12 (UTC).** A real Minecraft client joined the disposable loopback server and loaded into the world with the same six pinned JARs. All six SHA-256 hashes matched on both the client and server. The run used Minecraft 1.21.1, NeoForge 21.1.249 and Java 21, with a 4 GiB client heap cap and a 3 GiB server heap cap. The client disconnected normally, the server logged saves for all dimensions, and both game processes stopped. No Keeper, Mega Showdown or additional mods were present. No installed test or live pack was changed.

This verifies the six-provider join and saved shutdown. A test-item transfer and peak memory measurement were not verified. This does not establish compatibility for Keeper beta.4 or either larger roster.

**Next comparison:** In a separately authorized disposable setup, preserve the six-provider control and add only the [exact Keeper beta.4 JAR](#exact-input-receipts) to both sides, still without Mega Showdown. Verify the seven digests, a real client join, one Keeper-specific action and a saved shutdown. Record any harmless item transfer separately from the join. Do not repeat the six-provider startup or join just to reproduce the existing result.

## Seven-JAR Keeper beta.4 dedicated server passed

**2026-12-12 (UTC).** A separate disposable Windows server used the exact six provider JARs above plus Keeper Controls `0.1.0-beta.4`. The Keeper JAR SHA-256 was `7a87b77faeb7cea1b7d6d36c203063f1e000d5e2719ae7e343cc9137f987fede`; Mega Showdown was absent. Minecraft 1.21.1 with NeoForge 21.1.249 and Java 21 reached readiness on loopback. The server console found the Keeper command and `raidkeeper status` returned the expected initial configuration. All dimensions saved and the process exited with code 0.

This verifies the seven-JAR dedicated server and a read-only Keeper command. The separate client import was prepared but no client joined this seven-JAR run; the in-game menu and save/reload remain pending. The six-JAR client join above remains the valid control. No installed or live pack was changed.

## Six-provider binary recovery

> Historical result, superseded by the [successful six-provider startup](#six-provider-dedicated-server-startup-passed).

**Blocked before staging.** All six historical receipts match. **0 of 6 provider binaries were recovered** for a fresh SHA-256 check. No startup, client join or save ran. The [earlier Raid Dens failure](https://github.com/WeepingAngeIs/zSortange/actions/runs/48437785512/job/148781069914) remains open. No synthetic tests were repeated.

The local commit `75608707e0cc70690fb672893e7565184bec794c`, parent, tree, patch and Git bundle matched the [pinned handoff](https://github.com/WeepingAngeIs/zSortange/blob/6a0539fea5ababa2c2199be205657d725576bb1b/docs/BUNDLE_MODS_HANDOFF.md). The [Keeper dependency declarations](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/blob/e3ff59317d913a77bca2799d5e7cca02355fd213/build.gradle#L345) identify the same six file IDs. The `dependencies.sha256` receipt in [artifact 16442873497](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/actions/runs/48624927164/artifacts/16442873497) agrees with the [six input pins](#exact-input-receipts) by file ID, byte count and SHA-256. These are the missing files under both naming conventions.

| Original dependency receipt name | Required fixture filename |
| --- | --- |
| `cobblemon-687131-9341850.jar` | `Cobblemon-neoforge-1.8.4+1.21.1.jar` |
| `asymmetric-battles-api-1717490-10107731.jar` | `asymmetricbattles-neoforge-1.5.5-1.21.1.jar` |
| `cloth-config-348521-5729127.jar` | `cloth-config-15.0.140-neoforge.jar` |
| `cobblemonraiddens-1349231-10110130.jar` | `cobblemonraiddens-neoforge-0.14.5-1.21.1.jar` |
| `geckolib-388172-8893490.jar` | `geckolib-neoforge-1.21.1-4.9.3.jar` |
| `kotlin-for-forge-351264-8335665.jar` | `kotlinforforge-5.12.0-all.jar` |

### Artifact and cache checks

- The ZIP digests for artifact 16442873497 and older artifacts [15692228774](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/actions/runs/47051314662/artifacts/15692228774) and [15422726453](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/actions/runs/46509969031/artifacts/15422726453) matched GitHub. All three archives contained zero JARs. The older receipts match only the four unchanged pins. The [Keeper workflow](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/blob/e3ff59317d913a77bca2799d5e7cca02355fd213/.github/workflows/hosted-verification.yml#L58) uploads evidence and the separate Keeper product.
- No provider archive surfaced in the reviewed Bundle runs or dependency artifact listings. Two saved pack exports referenced the four unchanged file IDs and contained no JAR entries. The checked local caches had no candidate bytes. The [Keeper build used Gradle caching](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/blob/e3ff59317d913a77bca2799d5e7cca02355fd213/.github/workflows/hosted-verification.yml#L37), but the GitHub connector rejected Actions cache inventory requests. Remote cache contents remain unknown.
- GitHub returned 404 for the required zSortange ref `experiment/bundle-six-clean-start`. There were no queued, waiting or in-progress zSortange runs at the check. Hosted mode requires that ref and the `pack-custody` job. An empty queue cannot establish fixture availability or health.

### Next step for the six JARs

Recover only the six original JARs from an already authorized dependency cache. Match each to the [six-row receipt](#exact-input-receipts) by size and full SHA-256, including the outer Kotlin all-JAR. Copy verified bytes unchanged under the right-hand names into `fixtures/backpack-history/verified-cache/` in a disposable copy of the private commit. From its root run `python3 -B fixtures/backpack-history/bundle_fetch.py --offline`. Require six verified and zero missing or invalid before dependency scanning, two-sided staging and preboot checks. Keep the cache private.

Native testing also requires an available, healthy, idle isolated fixture with this exact patch and the [existing runtime and memory guards](#offline-reproduction-and-next-gate). Keep Keeper and Mega Showdown out. Do not publish the fixture or use the older hosted roster.

## Six-provider fixture prepared locally

**Offline validation passed. Native startup remains open.** The [previous handoff](https://github.com/WeepingAngeIs/zSortange/blob/6b7b2b1214670a8f1db1a790426cac6d7befb6a6/docs/BUNDLE_MODS_HANDOFF.md) identified two delivery problems. The private patch replaces the outdated catalog lookup with a fixed six-file mapping and replaces the 24-row audit with the exact six-row audit. The public workflow and the upstream catalog remain unchanged. No Actions job, game, installer or live provider download was run for this update.

### Recover the private change

Use the [exact experiment base](https://github.com/WeepingAngeIs/zSortange/commit/98c6494e417a9d78f96179b6722e888265b6372f) as the prerequisite. The handoff branch contains documentation only. The two private delivery files are alternatives, and neither is a public repository asset.

| Identity | Verified value |
| --- | --- |
| Git parent | `98c6494e417a9d78f96179b6722e888265b6372f` |
| Private local commit | `75608707e0cc70690fb672893e7565184bec794c` |
| Result tree | `77176c44a1a742b3ee3fe2158237641282e45775` |
| Private format-patch | `Bundle-Six-Providers.patch` · SHA-256 `02122822f6cf50c4d792e4355f45ad87c0a5a8dedf4ea03206018ca75e513f40` |
| Private incremental Git bundle | `Bundle-Six-Providers.bundle` · SHA-256 `40e39aadd1ce5412aa9e77a7b45bdb4155e94846d40a4f8fb1324007919505d3` |

The source checkout used the published Git object metadata and 11 verified fixture blobs. The original commit and tree hashes matched the remote base. The patch applied cleanly to a fresh export of the base files. A separate local Git import of the bundle against its prerequisite reproduced the exact parent, commit, tree and six changed text files. No JARs are in the change. Applying the mail patch can create a different commit ID because of the committer metadata. Compare the resulting tree or use the bundle to recover the exact commit.

### Verified preparation

- The [six-provider receipt below](#exact-input-receipts) matches [Keeper evidence artifact 16442873497](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/actions/runs/48624927164/artifacts/16442873497) by CurseForge file ID, byte count and SHA-256 for all six entries. The evidence ZIP SHA-256 and its run and commit identifiers were verified again. The [earlier binary audit](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/actions/runs/48623839557/job/149429056314) covers the two replacements.
- The six-row manifest has SHA-256 `9705c75f8e51e1428ba3cfda7c6367e2a7af513a4924f8c628d5b4a95891cc8b`. Both sides require the same **6 JARs and 155,141,628 bytes**. The patch maps Asymmetric Battles 1.5.5 to CF 10107731 and Raid Dens 0.14.5 to CF 10110130. The four unchanged rows and decoded public source URLs match the prior pins. Keeper, Mega Showdown, Dolphin and other product inputs are excluded.
- The branch-specific workflow change stays private. Its sparse checkout omits the 17 packaged product inputs. Fetching defaults to offline verification. The hosted mode is gated to the isolated job. Before startup the proposed fixture rechecks staged hashes and outer IDs on both sides and rejects prior worlds or Showdown state. Seven retained helpers, including the native launcher harness, diagnostics, dependency scanner, staging and memory safeguards, remained byte-identical.
- **10 offline tests passed** with temporary synthetic archives. They cover receipt and route mapping, manifest tampering, cache and shadow-file rejection, wrong sizes and hashes, hosted-mode refusal, two-sided staging and corruption, missing nested providers, duplicate outer IDs, stale state and workflow wiring. Shell syntax and embedded Python parsing passed.
- **Local real-byte check stopped with 0 of 6 cached.** No fresh provider hash or live CDN response was observed here. Real JAR scanning, staging and the server/client checkpoints remain pending. The [original startup exception](https://github.com/WeepingAngeIs/zSortange/actions/runs/48437785512/job/148781069914) is still unresolved.

### Offline reproduction and next gate

1. From a disposable local checkout containing the prerequisite, verify the private delivery file's SHA-256. Import `refs/heads/local/six-provider-preflight` from the incremental Git bundle or apply the mail patch on a local branch at the parent. Keep this change local. The exact private instructions are in `docs/BUNDLE_SIX_OFFLINE.md`.
2. From the checkout root with Python 3.11+ and PyYAML, run `python3 -B fixtures/backpack-history/bundle_manifest_audit.py` and `python3 -B fixtures/backpack-history/test_six_offline.py`. These are the two offline preparation checks. They require no JARs.
3. To check an authorized local cache, use `python3 -B fixtures/backpack-history/bundle_fetch.py --offline`. Any missing or mismatched file stops the real staging path. With all six exact files available, follow the private reproduction notes for dependency scanning, staging into a new temporary directory and the preboot check. The catalog entries are verified against receipts, while network delivery remains untested.
4. The next native gate remains the clean six-provider test below under separate authorization. Require a ready server, separate native client join, item receipt, saved world and clean exit. Preserve Minecraft 1.21.1, NeoForge 21.1.249, Java 21, default raid settings, loopback isolation, the existing heap caps and 1 GiB reserve. Retain only bounded sanitized diagnostics on failure.
5. Only after that pass, add the [exact Keeper beta.4 JAR](#exact-input-receipts) on both sides immediately after Cobblemon. Reverify the archive and its sole inner JAR separately. The projected seven-row audit is **155,245,517 bytes** with SHA-256 `52aa8a1a5dc1466ff36bbaaf0868c964f80e1a3d5ea1ab5c9e88e6c6ec8ed366`. A separate delivery and audit change is required for this gate.

## Earlier offline provider comparison and next test

**2026-12-11.** The strongest lead is the Asymmetric Battles first-install bug when Mega Showdown is absent. The original dependency declarations accepted the failing roster. Changing Raid Dens alone would create two new incompatibilities. The next proposed check is a fresh six-JAR provider startup with Raid Dens **0.14.5** and Asymmetric Battles **1.5.5**, with Keeper omitted. It has **not run**. This entry records a documentation-only review.

### What failed and what passed

- [24-JAR startup evidence](https://github.com/WeepingAngeIs/zSortange/actions/runs/48437785512/job/148781069914) used the [same manifest](https://github.com/WeepingAngeIs/zSortange/blob/98c6494e417a9d78f96179b6722e888265b6372f/fixtures/backpack-history/bundle-manifest.jsonl) as [the first job](https://github.com/WeepingAngeIs/zSortange/actions/runs/48431697385/job/148759715432). All pins, required providers and outer IDs passed. Startup stopped before readiness, with an `ExecutionException` caused by a `NullPointerException`. The first two retained NPE frames were Raid Dens `StatusEffectsReloadListener#lambda$postLoad$0` and Cobblemon `ShowdownThread#queue`. The hostname exception was separate. No reserve stop, native join or clean save was observed.
- [Five providers without Raid Dens](https://github.com/WeepingAngeIs/zSortange/actions/runs/48381117281/job/148579064211) passed native join, item receipt and saved shutdown. [The six-provider default fixture](https://github.com/WeepingAngeIs/zSortange/actions/runs/48408252326/job/148676405634) added only the pinned 0.14.2 JAR and failed before readiness with **no Keeper**. Its older diagnostics do not establish the same method. The controls show that Keeper was unnecessary for a startup failure. They do not isolate one null reference.
- [Keeper owner's binary audit](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/actions/runs/48623839557/job/149429056314) inspected the two Raid Dens releases and Asymmetric Battles 1.5.5. [Keeper owner's beta.4 job](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/actions/runs/48624927164/job/149432932376) passed dedicated-server and rendered-client checks, including settings save/reload and native den visibility. Both runtime identity receipts include Mega Showdown 1.3.3, Carry On, other supporting mods and a Keeper test harness. That fixture exercises a different Showdown installation path. The clean six-provider startup and updated bundle remain unverified.

### Binary compatibility

All proposed rows use Minecraft **1.21.1**, NeoForge **21.1.249**, Java **21**, and both sides. Version labels below omit the Minecraft suffix where unambiguous. [Provider audit implementation](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/blob/c0a0aae5ce2492ea69a2c02dec97c06fcf0d2999/ci/audit_0145.py) and [packaged Keeper checks](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/blob/e3ff59317d913a77bca2799d5e7cca02355fd213/ci/provider_0145.py) explain the two receipts.

| Constraint | Failed roster | Intended roster |
| --- | --- | --- |
| Keeper → Raid Dens | [beta.3](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/blob/09e6c0db062a90f7160a57608eabfe2bcd742f4c/src/main/resources/META-INF/neoforge.mods.toml) requires exactly `0.14.2+1.21.1` | [beta.4](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/blob/e3ff59317d913a77bca2799d5e7cca02355fd213/src/main/resources/META-INF/neoforge.mods.toml) requires exactly `0.14.5+1.21.1` |
| Keeper → other inputs | Exact Cobblemon `1.8.4+1.21.1`, NeoForge `21.1.249`, Minecraft `1.21.1`, Cloth `[15.0.140,16)` | Same requirements, confirmed in the packaged beta.4 JAR |
| Raid Dens → Asymmetric Battles | 0.14.2 requires ≥1.4.0. Pinned 1.4.2 satisfies it. | 0.14.5 requires ≥1.5.0. Old 1.4.2 fails. Pinned 1.5.5 satisfies it. |
| Raid Dens → Cobblemon | Requires ≥1.8.4 | Requires ≥1.8.2. Keep 1.8.4. |
| Raid Dens → other peers | Minecraft 1.21.1, NeoForge ≥21.1.214, GeckoLib ≥4.7.0 | Same. Keep 21.1.249 and GeckoLib 4.9.3. Mega Showdown is optional in both. |
| Asymmetric Battles → runtime | 1.4.2 accepts Minecraft 1.21.1, NeoForge ≥21.1.214, Cobblemon ≥1.8.2 | 1.5.5 accepts the same pins. |

A mixed beta.3 / 0.14.5 or beta.4 / 0.14.2 pair is invalid. A 0.14.5 / 1.4.2 provider pair is also invalid. The original beta.3 / 0.14.2 / 1.4.2 set met the stated ranges, so the previous NPE cannot be attributed to a declared minimum-version violation.

### Source evidence and uncertainty

The reviewed Raid Dens [0.14.2 callback](https://github.com/necro50n3/cobblemon-raiddens/blob/a69dcd59d3e8314f3625f2e40fb2c715c4e261f3/neoforge/src/main/java/com/necro/raid/dens/neoforge/events/reloader/StatusEffectsReloadListener.java) and [0.14.5 callback](https://github.com/necro50n3/cobblemon-raiddens/blob/2a05a48277ef48102985690157fbab38db1cf0a5/neoforge/src/main/java/com/necro/raid/dens/neoforge/events/reloader/StatusEffectsReloadListener.java) share Git blob `32682ee1a7a553bf55cf849c34dd27123aa8fa8b`. Their [old](https://github.com/necro50n3/cobblemon-raiddens/blob/a69dcd59d3e8314f3625f2e40fb2c715c4e261f3/common/src/main/java/com/necro/raid/dens/common/reloaders/StatusEffectsReloadImpl.java) and [new](https://github.com/necro50n3/cobblemon-raiddens/blob/2a05a48277ef48102985690157fbab38db1cf0a5/common/src/main/java/com/necro/raid/dens/common/reloaders/StatusEffectsReloadImpl.java) common reloaders also share blob `166fd7cb03865dbe3d99fde5412732d18a0824f1`. The callback requests the JavaScript binding `receiveConditionData` from the Graal service and invokes it for loaded statuses.

The default Asymmetric Battles [1.4.2 entry script](https://github.com/necro50n3/asymmetric-battles-api/blob/20fde2820f05af6053e2d56b7e8396b2ea8bb01b/common/src/main/resources/assets/asymmetricbattles/showdown/index.js#L114) and [1.5.5 entry script](https://github.com/necro50n3/asymmetric-battles-api/blob/2e61417fe21f871bf3cc163250096a94e118f42b/common/src/main/resources/assets/asymmetricbattles/showdown/index.js#L114) both define that function. The [1.4.2 loader](https://github.com/necro50n3/asymmetric-battles-api/blob/20fde2820f05af6053e2d56b7e8396b2ea8bb01b/common/src/main/java/com/necro/asymmetric/battles/common/showdown/ShowdownLoader.java) copies the entry script to `showdown/sim/index.js`. The [1.5.5 loader](https://github.com/necro50n3/asymmetric-battles-api/blob/2e61417fe21f871bf3cc163250096a94e118f42b/common/src/main/java/com/necro/asymmetric/battles/common/showdown/ShowdownLoader.java) copies it to `showdown/index.js`. Both skip this entry-script copy when Mega Showdown is loaded. The upstream [1.4.3 change](https://github.com/necro50n3/asymmetric-battles-api/commit/34c94895bb66f933ebe6036dd2eb4f4b85a20e01) corrects the destination, and its [changelog](https://github.com/necro50n3/asymmetric-battles-api/blob/34c94895bb66f933ebe6036dd2eb4f4b85a20e01/CHANGELOG.md) identifies a first-install crash without Mega Showdown. That closely matches this disposable fixture. The [NeoForge hook in 1.4.2](https://github.com/necro50n3/asymmetric-battles-api/blob/20fde2820f05af6053e2d56b7e8396b2ea8bb01b/neoforge/src/main/java/com/necro/asymmetric/battles/neoforge/mixin/GraalShowdownUnbundlerMixin.java) and [the hook in 1.5.5](https://github.com/necro50n3/asymmetric-battles-api/blob/2e61417fe21f871bf3cc163250096a94e118f42b/neoforge/src/main/java/com/necro/asymmetric/battles/neoforge/mixin/GraalShowdownUnbundlerMixin.java) invoke the loader at the end of Cobblemon's Showdown unbundling. Their mixin priorities also differ, so the destination is not the only upstream change.

**Inference only.** The older installation path could leave the expected binding unavailable during reload. No runtime receipt identifies the null expression or the loaded script. The [0.14.2](https://github.com/necro50n3/cobblemon-raiddens/blob/a69dcd59d3e8314f3625f2e40fb2c715c4e261f3/gradle.properties) and [0.14.5](https://github.com/necro50n3/cobblemon-raiddens/blob/2a05a48277ef48102985690157fbab38db1cf0a5/gradle.properties) source revisions are version-matched references. Neither the source comparison nor the official changelog attests that each reviewed source commit built the exact tested binary. Updating the two providers together can establish whether the target pair starts, but cannot assign a fix to either provider individually.

### Exact input receipts

The following historical rows are for comparison only. The [frozen Bundle manifest](https://github.com/WeepingAngeIs/zSortange/blob/98c6494e417a9d78f96179b6722e888265b6372f/fixtures/backpack-history/bundle-manifest.jsonl) and [previous provider receipts](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/blob/4683e5eb587b7eff3ce121aba9ba8bf74dc735b2/docs/dependency-provenance.json) anchor these inputs. Do not repeat this failing set.

| Historical filename | Bytes | SHA-256 | Provenance |
| --- | ---: | --- | --- |
| `cobblemonraiddens-neoforge-0.14.2-1.21.1.jar` | 2,959,087 | `d3926cfcd26af4a35fd1382fe0bb48de915dba87a84741c9ebe2e593a730616b` | [CF 9523022](https://www.curseforge.com/minecraft/mc-mods/cobblemonraiddens/files/9523022) |
| `asymmetricbattles-neoforge-1.4.2-1.21.1.jar` | 1,347,403 | `5d56bc196f041250811e6e27b83a37074fe72ccbba3d2ef639775b4b6ad9e8ab` | [CF 9524450](https://www.curseforge.com/minecraft/mc-mods/asymmetric-battles-api/files/9524450) |
| `Raid-Den-Keeper-Controls-1.21.1-neoforge-0.1.0-beta.3.jar` | 104,857 | `0a2ec9f7a4bf14d3b3d1490f2bdfe3850a13097bfa99e53d11ed5f35745813c1` | [Frozen Keeper input](https://github.com/WeepingAngeIs/zSortange/blob/98c6494e417a9d78f96179b6722e888265b6372f/fixtures/backpack-history/bundle-manifest.jsonl#L7) |

**Proposed six-provider receipt.** Use exactly these external files on each side in the order below. CF numbers identify NeoForge distribution files. Byte counts and SHA-256 values were cross-checked against the Keeper job's dependency receipt. The two replacements also match its earlier static binary audit.

| Filename | Bytes | SHA-256 | Source |
| --- | ---: | --- | --- |
| `Cobblemon-neoforge-1.8.4+1.21.1.jar` | 141,635,727 | `89306baca7b4332fc4dcc448507b45ca0133254c70f77990a63c500ed9a7b863` | [CF 9341850](https://www.curseforge.com/minecraft/mc-mods/cobblemon/files/9341850) |
| `asymmetricbattles-neoforge-1.5.5-1.21.1.jar` | 1,421,375 | `9a369734efb8cb1326ea9ca3ddfbca7a5134cc1415ac341a86f9fe07be3d42c7` | [CF 10107731](https://www.curseforge.com/minecraft/mc-mods/asymmetric-battles-api/files/10107731) |
| `cloth-config-15.0.140-neoforge.jar` | 1,163,890 | `65e722e0d98431a07c45f8bdd8d529a217cc8c175fde1740248bd5c1b4f3c0d4` | [CF 5729127](https://www.curseforge.com/minecraft/mc-mods/cloth-config/files/5729127) |
| `cobblemonraiddens-neoforge-0.14.5-1.21.1.jar` | 3,006,829 | `727ef6f46f9fa468f5c817c67163826516c92b84f2eb4ebd3128a928b82d2992` | [CF 10110130](https://www.curseforge.com/minecraft/mc-mods/cobblemonraiddens/files/10110130) |
| `geckolib-neoforge-1.21.1-4.9.3.jar` | 634,531 | `20a1995e4074f387ff549e2c57ea79dd7d41ee83c6afb9dd6a6e840e592d1c47` | [CF 8893490](https://www.curseforge.com/minecraft/mc-mods/geckolib/files/8893490) |
| `kotlinforforge-5.12.0-all.jar` | 7,279,276 | `095aed94f21b4e55895b21ea957750ae3ab829fbcfc6d3c66a3489f5f1128d46` | [CF 8335665](https://www.curseforge.com/minecraft/mc-mods/kotlin-for-forge/files/8335665) |

**Keeper integration receipt.** Reserve this seventh row for the subsequent Keeper check. It remains outside the provider-only comparison.

| Filename | Bytes | SHA-256 of JAR | Source |
| --- | ---: | --- | --- |
| `Raid-Den-Keeper-Controls-1.21.1-neoforge-0.1.0-beta.4.jar` | 103,889 | `7a87b77faeb7cea1b7d6d36c203063f1e000d5e2719ae7e343cc9137f987fede` | [Candidate 16442938477](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/actions/runs/48624927164/artifacts/16442938477) |

- Independently checked the [candidate ZIP](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/actions/runs/48624927164/artifacts/16442938477) SHA-256 `ea2baa61b1284f3c20c6e1262df8175495ea86482fe7a11b3f605c8cb93657fc`, the sole inner JAR's hash and size, and its NeoForge dependency declarations. [Evidence ZIP 16442873497](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/actions/runs/48624927164/artifacts/16442873497) SHA-256 `069b978deba79bc990c84a8024a38b07b4cedaa075b42a628016b459fe9f981a` also matched. Both are tied to [Keeper commit e3ff59317d91](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/commit/e3ff59317d913a77bca2799d5e7cca02355fd213). GitHub listed expiry on **2027-01-09 UTC**. A future rebuild needs its own identity check.
- The exact outer Kotlin for Forge 5.12.0 JAR has the table digest. Its nested `thedarkcolour.kffmod-5.12.0.jar` has SHA-256 `fffaadd2379bd43c2fc3263481b0a2abf1942d1efa053fa8946da78843de1c29`, matching both Keeper runtime receipts. Keep the outer JAR as the input. Keep the standalone Cloth Config hash even if embedded copies report the same version.

### Historical delivery blocker and test design

1. Use the [historical six-provider shape](https://github.com/WeepingAngeIs/zSortange/blob/5f8e3937b0ec01cad403625a9c6f8bd51ee3a23c/.github/workflows/stock-occupied-recovery.yml) with **only two replacements**. Select Raid Dens 0.14.5 and Asymmetric Battles 1.5.5 as pinned above. Hold the other four rows fixed. Omit Keeper, Mega Showdown, other optional providers, the remaining Bundle targets and Dolphin. This preserves the clean no-Keeper comparison and avoids the failed pair.
2. Verify the six hashes, sizes, declared dependencies, duplicate IDs and side placement before launch. Use a fresh disposable world and fresh Showdown state, default provider settings, loopback isolation, the existing 3 GiB server and 7 GiB client caps, 13 GiB shared limit, 1 GiB reserve and [bounded failure diagnostics](https://github.com/WeepingAngeIs/zSortange/blob/98c6494e417a9d78f96179b6722e888265b6372f/fixtures/backpack-history/bundle_join.py). Start the server first. Stop on the first failure and retain only the sanitized chain and allowed frames. Distinguish recurrence of the original callback from a different failure.
3. If the server reaches readiness, continue the same fixture with a separate native client, join, item receipt and clean saved shutdown. A pass covers only the six-provider combination. The smallest subsequent Keeper comparison adds just the verified beta.4 JAR on both sides. Bundle integration would then retain 21 original rows and replace the three historical rows above in place, keeping Dolphin and NeoOrigins unchanged.

**Delivery gate.** The [frozen catalog](https://github.com/WeepingAngeIs/Server-Jars/blob/411857009b8e05f606bb0b5b70648dcce8a9623b/.github/pack249/profile.json) still provides only the old Raid Dens and Asymmetric Battles filenames. The [existing fetcher](https://github.com/WeepingAngeIs/zSortange/blob/98c6494e417a9d78f96179b6722e888265b6372f/fixtures/backpack-history/bundle_fetch.py) resolves by exact name and the [manifest audit](https://github.com/WeepingAngeIs/zSortange/blob/98c6494e417a9d78f96179b6722e888265b6372f/fixtures/backpack-history/bundle_manifest_audit.py) fixes the old 24-row digest, counts and total. For a future isolated test, explicitly map CF **10110130** and **10107731** to the verified public provider files and bind the six-row audit before any launch. The original [workflow](https://github.com/WeepingAngeIs/zSortange/blob/98c6494e417a9d78f96179b6722e888265b6372f/.github/workflows/bundle-required-deps-native.yml) selects beta.3. The later Keeper check needs the verified beta.4 artifact through an authorized delivery path. The ZIP digest cannot stand in for the JAR digest. This documentation update made no workflow, provider, product or fixture changes and launched no job.

**Reproducible manifest checksums.** These are offline projections only. Use the original field order `filename`, `bytes`, `sha256`, `sides`, compact UTF-8 JSON per row, no BOM, LF including the final line. Each provider and Keeper has sides ordered client then server. For seven rows, insert Keeper after Cobblemon. For 24, preserve the original manifest order and side lists.

| Roster | Unique bytes | Client / server counts | Manifest SHA-256 |
| --- | ---: | --- | --- |
| Proposed six | 155,141,628 | 6 / 6 | `9705c75f8e51e1428ba3cfda7c6367e2a7af513a4924f8c628d5b4a95891cc8b` |
| With beta.4 | 155,245,517 | 7 / 7 | `52aa8a1a5dc1466ff36bbaaf0868c964f80e1a3d5ea1ab5c9e88e6c6ec8ed366` |
| Intended 24 | 170,625,710 | 23 / 22 | `a4ccc11b26e0c65524669f271e8678d45e7cf7ff2ce49bf5568d2de83aa2cdfc` |

## Prior bounded startup diagnostics

The user authorized one diagnostic-only follow-up to [run 48431697385](https://github.com/WeepingAngeIs/zSortange/actions/runs/48431697385). Before making it, the current handoff, branch run list and repository queued/in-progress runs were checked: no newer cause evidence or active follow-up was found.

### Change and safeguards

- Exactly one file changed: [`fixtures/backpack-history/bundle_join.py`](https://github.com/WeepingAngeIs/zSortange/blob/98c6494e417a9d78f96179b6722e888265b6372f/fixtures/backpack-history/bundle_join.py), and only its `report_exit` failure-diagnostic function. [Commit comparison](https://github.com/WeepingAngeIs/zSortange/compare/4dc780cba5424f5d2a000620035ab273bd7afa94...98c6494e417a9d78f96179b6722e888265b6372f).
- The old filter's global 16-frame budget admitted early generic frames, and its source-location pattern accepted `.java` but not Kotlin `.kt`. The new selector prioritizes fatal startup chains, preserves explicit `Caused by:` links, keeps the first allowed mod-bearing node even in a deep chain, handles Kotlin and NeoForge frame formatting, and separates suppressed branches and unrelated roots.
- Output is limited to fixed labels/counts, enumerated exception types, exact class/method identifiers read from the already-staged public JAR classfiles, and a small fixed support-frame allowlist. Unknown or runtime-generated methods are omitted with numeric counts. Exception messages, source locations, paths, configurations, credentials and raw log text are not emitted.
- Bounds: the existing maximum of three 512 KiB log tails; at most two selected chains, six nodes per chain, two mod and two support frames per node. Omitted causal gaps and orphan causes are explicitly marked. This filter cannot establish what an omitted runtime-generated frame did.
- **19 synthetic checks passed**, including Kotlin/fatal priority, explicit causes, unrelated roots, suppressed exceptions with log prefixes, deep-chain retention, NeoForge crash details, malformed classfiles, nested JAR symbols, forged method names, and secret/path/URL canaries. Independent review repeated the suite. The assembled source SHA-256 is `c409dbe8e59a077903ce49ad3f29b18db59c0492dc903499842c89067facc06a`.
- The non-diagnostic source and `run()` remain byte-identical; non-diagnostic AST equality was also checked. The workflow, all 24 filename/size/hash pins, 23-client/22-server placement, Minecraft 1.21.1 / NeoForge 21.1.249 / Java 21, loopback namespace, disposable setup, 3 GiB server / 7 GiB client caps, 13 GiB shared limit and 1 GiB reserve are unchanged.
- Exactly one new run was triggered on the existing isolated branch: [run 48437785512](https://github.com/WeepingAngeIs/zSortange/actions/runs/48437785512), [job 148781069914](https://github.com/WeepingAngeIs/zSortange/actions/runs/48437785512/job/148781069914), commit `98c6494e417a9d78f96179b6722e888265b6372f`.

### Verified result

The one follow-up completed **failure**, attempt **1**, at the exact diagnostic commit above. It reached only `GamePhase=server_startup`; the server exited with code `0` before readiness.

**The first failing mod method is now retained.** The selected startup chain is explicitly:

```text
ExecutionException
  caused_by: NullPointerException
  frame 1: com.necro.raid.dens.neoforge.events.reloader.StatusEffectsReloadListener#lambda$postLoad$0
  frame 2: com.cobblemon.mod.common.battles.ShowdownThread#queue
```

The two mod frames are positions **1** and **2** on the NPE node, and their method names were checked against the exact staged JAR classfiles. This establishes an NPE at Raid Dens' status-effect reload callback, reached through Cobblemon's Showdown queue, as the cause of the retained `ExecutionException`. It **does not identify the null expression/value, explain why it was null, or establish a dependency-version incompatibility**. Seventeen frames on the wrapper node and seven on the NPE node were omitted by the allowlist; this is deliberately incomplete stack evidence.

A separate selected chain contains an omitted outer exception and `UnknownHostException`. There is no retained causal edge linking that chain to the Raid Dens NPE. Do not present the hostname exception as its established cause.

| Phase | Observed result |
| --- | --- |
| Hosted Java runtime | Passed; OpenJDK `21.0.13.1` |
| Exact manifest and artifact checks | Passed; same 24 JARs / 170,504,964 union bytes |
| Required dependencies, outer IDs and sides | Passed; 23 client / 22 server |
| Minecraft / NeoForge installation, scope and capacity gates | Passed |
| Server startup | Failed before readiness; NPE chain above retained |
| Native client join and item receipt | Not reached |
| Clean save/shutdown | Not verified |

There was no observed reserve-guard stop. Across 26 samples, minimum available memory was **11,901,005,824 bytes**, minimum free disk **92,983,951,360 bytes**, maximum game-group RSS **1,958,215,680 bytes**, and maximum swap **0**. The first observed stop was the server exit, not a full-pack capacity limit.

### Previous investigation gate

The runner has supplied the requested first mod callsite. The next gate is **read-only inspection of the exact pinned Raid Dens callback and its Cobblemon Showdown initialization contract**, before proposing any code, fixture or dependency change.

The [official source revision for this callback](https://github.com/necro50n3/cobblemon-raiddens/blob/a69dcd59d3e8314f3625f2e40fb2c715c4e261f3/neoforge/src/main/java/com/necro/raid/dens/neoforge/events/reloader/StatusEffectsReloadListener.java) queues status-effect registration into the Graal Showdown service, obtains the JavaScript member `receiveConditionData`, and invokes it for loaded status entries. Its [version properties](https://github.com/necro50n3/cobblemon-raiddens/blob/a69dcd59d3e8314f3625f2e40fb2c715c4e261f3/gradle.properties) declare Raid Dens `0.14.2+1.21.1` and Cobblemon `1.8.4+1.21.1`. This identifies the intended operation to inspect; **no exact JAR-to-source-commit attestation was found**, so the source alone does not establish the null expression in the tested binary.

Verify the null-sensitive operation and the relevant Showdown binding/initialization contract against Raid Dens SHA-256 `d3926cfcd26af4a35fd1382fe0bb48de915dba87a84741c9ebe2e593a730616b` and Cobblemon SHA-256 `89306baca7b4332fc4dcc448507b45ca0133254c70f77990a63c500ed9a7b863`. A null JavaScript receiver is not a verified runtime finding. Do not alter either hash, infer universal incompatibility, or dispatch another experiment from that hypothesis.

No further retry is authorized by this continuation. Do not run the 360-JAR job, restart the former chat, change pins or safeguards, or treat the required-dependency result as full-pack or optional-integration proof.

## Earlier required-dependency package run (48431697385)

Anya stopped the former Bundle Mods GitHub Runner Handoff chat. Do not restart it, retry the 360-JAR job, or resume the historical hostname/cold-title investigations below automatically. The current task is one native startup/join/save check for all 16 exact Bundle Mods plus Dolphin and only their required pinned providers.

### Exact package and preparation

- Package: **24 distinct external JARs**, **23 client / 22 server**, **170,504,964 bytes** in the union.
- All 16 Bundle targets and the sole Dolphin candidate retain their exact previously verified hashes. The seven external providers are Cobblemon 1.8.4, Raid Dens 0.14.2, Asymmetric Battles 1.4.2, Cloth Config 15.0.140, GeckoLib 4.9.3, Kotlin for Forge 5.12.0, and NeoOrigins 2.2.27.
- [Exact 24-JAR manifest](https://github.com/WeepingAngeIs/zSortange/blob/4dc780cba5424f5d2a000620035ab273bd7afa94/fixtures/backpack-history/bundle-manifest.jsonl), SHA-256 `2d759a5afc4d4368731de06116dc6a02dbdad9d9a89b80db191db6ee14da8321`.
- Static reconciliation covers 58 client / 56 server required-provider and language-loader edges: no missing required provider, unsatisfied declared version range, duplicate outer mod ID, or present declared incompatibility. Inputs remain Minecraft 1.21.1 / NeoForge 21.1.249 / Java 21.
- Standalone Cloth Config retains its approved exact `65e722e0…` hash. The same-version embedded alternatives are not silently substituted; actual runtime Jar-in-Jar selection was not observed before failure.
- The 17 custom input files were already public in the existing fixture. The seven dependency files use the existing frozen public source catalog. No JAR, user configuration, private input, Figura model or credential was newly uploaded.
- [Independent workflow](https://github.com/WeepingAngeIs/zSortange/blob/4dc780cba5424f5d2a000620035ab273bd7afa94/.github/workflows/bundle-required-deps-native.yml) on `experiment/bundle-required-deps-native-check`; commit `4dc780cba5424f5d2a000620035ab273bd7afa94`.
- Only the new workflow, selected manifest and manifest-audit assertions changed from harness base `4c40d40d647502e0aa955e3fcc96ad5dba2a29ce`. Join, scope, capacity and scope-probe scripts are unchanged. The job retains the 3 GiB server / 7 GiB client caps, 13 GiB shared game limit, 1 GiB reserve, loopback-only network namespace, fresh synthetic world and sanitized diagnostics. Neither the raid branch nor the 360-JAR branch was changed.
- Exactly one new standard public `ubuntu-24.04` Actions job was triggered: [run 48431697385](https://github.com/WeepingAngeIs/zSortange/actions/runs/48431697385), [job 148759715432](https://github.com/WeepingAngeIs/zSortange/actions/runs/48431697385/job/148759715432).

### Verified hosted result

The job completed **failure**, attempt **1**, at the exact commit above. The preparation passed; the server stopped before readiness.

| Phase | Observed result |
| --- | --- |
| Hosted runtime | Passed; OpenJDK `21.0.13.1` |
| Exact input verification | All 24 filenames, byte counts and SHA-256 pins passed; no missing input |
| Required providers and outer mod IDs | Both sides passed with `missing=[]` and `duplicate_outer_ids={}` |
| Side staging | Client: 23 JARs / 170,486,781 bytes; server: 22 JARs / 170,205,319 bytes |
| Pinned Minecraft / NeoForge installation and post-stage capacity | Passed |
| Server startup | Only `GamePhase=server_startup` was reached; `Early exit role=server code=0` before readiness |
| Separate native client join and item receipt | Not reached |
| Clean save and shutdown | Not verified |

The bounded diagnostics included `ClassNotFoundException` and `NullPointerException`, the latter on a record associated with `cobblemon`. Other records named `geckolib` and `asymmetricbattles` without establishing a separate exception. The captured frames begin with `java.net.InetAddress#getLocalHost`, Log4j `NetUtils#getLocalHostname` / `LoggerContext`, and continue through launch initialization. **No failing mod method or explicit fatal cause chain was retained.** Those logging frames cannot be assigned as the cause of the Cobblemon exception marker, and this result does not prove which mod or provider caused the exit.

The reserve guard did **not** stop the job. Across 25 samples, minimum available memory was **11,677,360,128 bytes**, minimum free disk was **92,983,939,072 bytes**, maximum game-group RSS was **2,181,709,824 bytes**, and maximum swap was **0**. There was no retained JVM OOM marker. This is a server-startup failure with incomplete cause evidence, not an observed full-pack capacity stop.

### Previous next step (addressed by the diagnostic continuation above)

The exact package is now hash-verified and staged on the hosted runner. The immediate blocker is **server startup before readiness**, with insufficient sanitized evidence to name the failing method.

The smallest concrete next step is a failure-diagnostic correction on this isolated required-dependency fixture: retain the final mod-loading exception's bounded cause chain and first relevant mod class/method frame, keeping exception-to-frame associations. The current [`report_exit` implementation](https://github.com/WeepingAngeIs/zSortange/blob/4dc780cba5424f5d2a000620035ab273bd7afa94/fixtures/backpack-history/bundle_join.py) scans records in order and shares one 16-frame budget across all examined logs, so earlier logging frames can consume the budget. Any correction must preserve the class/method-only sanitization and omit messages, paths, raw logs and configuration data.

No diagnostic change or second run was made in this continuation. Keep all 24 pins, side assignments and memory safeguards fixed for any separately authorized follow-up. Do not restart the former chat, retry the 360-JAR job, revive hostname/cold-title probes, swap dependency hashes, or use additional capacity experiments to investigate this startup exit.

This is the required-dependency package only. It does not certify the 360-JAR Unyielding pack, TEST variants, optional integration behavior, CU parity with absent optional mods, or raid gameplay. Do not substitute another hash or repeat this exact job without a new reason.

## Long-term goal and boundaries

Get the exact 16 Bundle Mods plus Dolphin working together against the intended Unyielding pack. Use standard free GitHub Actions on the existing approved isolated test fixture, Minecraft 1.21.1, NeoForge 21.1.249, Java 21, exact artifact hashes and sides, fresh synthetic worlds, and at least 1 GiB RAM headroom. No Figura models, credentials, raw private pack/config/log uploads, local gameplay runs, live changes, release, or merge.

## Read first

- [Exact subset pin manifest and harness](https://github.com/WeepingAngeIs/zSortange/tree/1aec522ef4d0c43967ca4ac3cbba16e55357439d/fixtures/backpack-history).
- [Passing Cobblemon + Kotlin control](https://github.com/WeepingAngeIs/zSortange/actions/runs/47882351350/job/146850174523).
- [Failing six-JAR raid stack, without Keeper](https://github.com/WeepingAngeIs/zSortange/actions/runs/47884189742/job/146856701613). Inputs staged; the server did not reach readiness. Sanitized evidence shows a NullPointerException associated with Cobblemon but no stack frame establishing a cause.
- [Both isolation jobs](https://github.com/WeepingAngeIs/zSortange/actions/runs/48381117281): the same failing roster minus only Raid Dens passed; Cobblemon + Kotlin + Asymmetric Battles also passed. Both verified native client join, item receipt, and saved shutdown. This implicates Raid Dens or its interaction in that fixture, not a universal incompatibility.
- [Keeper verification write-up](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/blob/4683e5eb587b7eff3ce121aba9ba8bf74dc735b2/docs/adventure-verification.md) and [matching six dependency hashes](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/blob/4683e5eb587b7eff3ce121aba9ba8bf74dc735b2/docs/dependency-provenance.json). The no-Keeper native baseline passed its seven cases; the overall run failed in a later, separate adventure phase. It also used Carry On and explicitly disabled natural den generation. Do not infer this establishes the same full-pack fixture.

## Earlier investigations (historical; do not resume automatically)

1. **Raid startup:** The one-setting comparison [run 48404995301](https://github.com/WeepingAngeIs/zSortange/actions/runs/48404995301/job/148664690934) staged the same six pinned JARs and sides; seeding only `enable_spawning=false` did not reach server readiness. The six-JAR default-config run [48408252326](https://github.com/WeepingAngeIs/zSortange/actions/runs/48408252326/job/148676405634) verified its pins with no missing dependencies or duplicate IDs, then exited with code 0 before server readiness. No client joined. Its sanitized output contained `NullPointerException` and `ClassNotFoundException`, with `InetAddress#getLocalHost`, Log4j `NetUtils#getLocalHostname` / `LoggerContext`, and NeoForge `CommonLaunchHandler#preLaunch` frames. No Cobblemon method or explicit cause chain was retained. The failure-only diagnostic keeps class and method names without raw log lines or paths ([fixture commit](https://github.com/WeepingAngeIs/zSortange/commit/5f8e3937b0ec01cad403625a9c6f8bd51ee3a23c)).
  
   **Matched control and hostname evidence:** The passing `WithoutRaidDens` job in [run 48381117281](https://github.com/WeepingAngeIs/zSortange/actions/runs/48381117281/job/148579064211) used the same five of six pinned JARs and completed native join, item receipt, and shutdown. Its retained Actions log has no hostname exception frames, but the successful run did not emit failure-only diagnostics and its raw runner-side game logs were not retained, so that absence does not establish what the process logged. The passing control and failing six-JAR run both use the same loopback-only `unshare --net` game namespace. Thus that namespace is not the distinguishing fixture condition. The earliest clear input difference is the addition of the pinned Raid Dens JAR; this implicates Raid Dens or an interaction without proving causation. The separate no-Keeper baseline in zRaiden used ordinary networking and additional settings, so it is not the matched control.
  
   Two hostname-probe attempts did not reach Minecraft. [Run 48412623095](https://github.com/WeepingAngeIs/zSortange/actions/runs/48412623095) staged inputs but the source-mode Java probe returned an unclassified result; no mapping was applied. [Run 48413725480](https://github.com/WeepingAngeIs/zSortange/actions/runs/48413725480) staged inputs and compiled the probe, but the Java class process exited with an unclassified status/output pair; no mapping was applied. Both stopped before the join harness, server startup, and client join, so neither resolves hostname lookup or pack compatibility. The next gate is to fix the probe's Java launch classification using only allowlisted result categories, then decide whether another hostname test is still warranted; prioritize the Raid Dens-specific startup difference.
2. **Main-derived 360-JAR comparison:** The frozen [360-pin manifest](https://github.com/WeepingAngeIs/zSortange/blob/1aec522ef4d0c43967ca4ac3cbba16e55357439d/fixtures/backpack-history/bundle-manifest.jsonl) passed static roster audit: 360 unique filenames and SHA-256 pins, 359 client / 299 server entries, including 3 operator-client and 2 optional-server entries. The manifest sums to 1,044,252,202 bytes. Preflight source review matched 342 entries to the frozen public profile and 18 to already-present fixture copies; all expected byte sizes match. No JARs or pack/config data were added to the repository.

   The isolated workflow and branch are [main-360-native-comparison.yml](https://github.com/WeepingAngeIs/zSortange/blob/experiment/main-360-native-check/.github/workflows/main-360-native-comparison.yml) on `experiment/main-360-native-check`. [Run 48419232517](https://github.com/WeepingAngeIs/zSortange/actions/runs/48419232517) passed the hosted-runtime step and static roster audit, then stopped at the reviewed cgroup guard with `Runner does not match the reviewed free-runner memory scope`. The guard failed before it printed disk or memory measurements, so no measured free-space value is available. Artifact fetch and hash checks, dependency/duplicate-ID checks, staging, Minecraft installation, and the post-stage 12 GiB disk gate were skipped. No server or client started, no save or join was tested, and no raid smoke was run. This run establishes a runner-scope blocker only; it gives no mod-compatibility result.

   **Corrected full-bundle run 2:** [run 48421676100](https://github.com/WeepingAngeIs/zSortange/actions/runs/48421676100) passed the corrected pre-download capacity check and transient-scope capability test. It passed exact hashes, dependencies, duplicate IDs, side staging, exact runtime installation, and the 12 GiB disk / 1 GiB RAM post-stage gates. At its reserve stop, the generic harness did not label the phase; that run alone cannot establish whether server readiness or client launch had occurred.
   
   **Instrumented full-bundle run 3:** [run 48424622764](https://github.com/WeepingAngeIs/zSortange/actions/runs/48424622764) used the same 360-pin roster, runtime, game scope, launcher behavior, and safety guards. It passed the same preflight/staging/install/capacity steps and reached `GamePhase=server_ready`, then launched the client and entered `GamePhase=client_join`. The last server-startup sample before client launch had 4,421,414,912 bytes current, 4,260,728,832 anon, 141,783,040 file, 18,575,360 kernel, 0 swap, and 2 processes.
   
   At the reserve stop during client join, the numeric scope sample was: current=12,890,234,880 bytes; anon=12,615,561,216; file=228,864,000; kernel=45,301,760; swap=0; process_count=4; aggregate_rss=12,789,325,824. Scope available was 1,068,408,832 bytes, limiting headroom was 1,068,146,688, and host MemAvailable was 2,866,806,784. The 1 GiB guard threshold is 1,073,741,824, so the limiting headroom was short by 5,595,136 bytes. The sample shows the increase after client launch was predominantly anonymous process memory; file cache and kernel totals were comparatively small. No client-joined marker, item check, saved shutdown, or raid smoke was reached.
   
   The pinned upstream launcher selects client `-Xmx9G` for `--join` ([source](https://github.com/WeepingAngeIs/Server-Jars/blob/411857009b8e05f606bb0b5b70648dcce8a9623b/.github/client249/launch.py)); the server remains `-Xmx3G`. The run 3 telemetry supported a client-heap comparison, but did not include Java heap-used per process.
   
   **Scoped 7 GiB client-heap comparison, run 4:** [run 48426934688](https://github.com/WeepingAngeIs/zSortange/actions/runs/48426934688) passed the exact 360-pin hash/dependency/side staging, runtime install, and capacity gates. For the synthetic join only, the harness made a fresh temporary copy of the pinned launcher, verified that its sole source change was the join-time `-Xmx9G` expression becoming `-Xmx7G`, and logged `ClientHeapCapGiB=7`. The shared launcher source and installed profiles were untouched. The server reached `GamePhase=server_ready`; the client entered `GamePhase=client_join`.
   
   At the immediate `client_join_guard` stop, numeric totals were current=12,885,155,840 bytes; anon=12,607,504,384; file=232,230,912; kernel=44,797,952; swap=0; process_count=4; aggregate_rss=12,781,023,232; host MemAvailable=3,152,465,920. Limiting headroom was 1,073,487,872 bytes, 253,952 bytes below the required 1 GiB. The run did not log a JVM OOM; the reserve guard stopped it before a client-joined marker. No item receipt or clean save/exit was reached, and the harness does not run a raid gameplay case.
   
   The 7 GiB cap comparison did not provide enough measured margin: the guard-stop cgroup current was only 5,079,040 bytes below the prior 9 GiB run's stop sample, and no native join passed. This does not establish that the client heap stayed below 7 GiB; JVM heap-used per process is not measured. Do not claim compatibility or retry the same cap unchanged. The next gate is to determine why the lower configured cap did not materially reduce charged memory before choosing a different, separately authorized change. No raw logs, process arguments, saves, or JARs were emitted or uploaded. TEST remains outside this Main-derived comparison.

**Cold-title-first feasibility check (not dispatched):** I checked the existing approved harness and the cited Dex reference before considering a new Actions job. The current [bundle join harness](https://github.com/WeepingAngeIs/zSortange/blob/experiment/main-360-native-check/fixtures/backpack-history/bundle_join.py) starts the 3 GiB server first, waits for its ready marker, then launches the client with `--join 127.0.0.1:25565`. The [pinned launcher](https://github.com/WeepingAngeIs/Server-Jars/blob/411857009b8e05f606bb0b5b70648dcce8a9623b/.github/client249/launch.py) implements that as Quick Play by default. Its `UQ_TEST_JOIN_FROM_TITLE=1` switch only suppresses Quick Play; the current harness has no settled-title signal or menu-to-connect driver. Its `xdotool` use is limited to closing the client window. The frozen [360-pin manifest](https://github.com/WeepingAngeIs/zSortange/blob/1aec522ef4d0c43967ca4ac3cbba16e55357439d/fixtures/backpack-history/bundle-manifest.jsonl) contains no test-probe entry.

The cited [Dex run 46820798124](https://github.com/WeepingAngeIs/zUnyielding-Dex/actions/runs/46820798124) succeeded for its own production job. Its [runtime script](https://github.com/WeepingAngeIs/zUnyielding-Dex/blob/7e0ee9abe0bc81351f002711159a19c4d4e6231e/scripts/ci-production.py) waits for a cold-client title-ready marker before starting the server, then uses a separate test-only [ProductionClientProbe](https://github.com/WeepingAngeIs/zUnyielding-Dex/blob/7e0ee9abe0bc81351f002711159a19c4d4e6231e/src/productionSmoke/java/dev/anya/unyieldingdex/productionprobe/ProductionClientProbe.java) to call Minecraft's native `ConnectScreen.startConnecting` after server readiness. That probe is absent from this fixture and is not part of the 360 pinned client JARs; bringing it in would change the approved fixture. It also does not establish an ordinary Multiplayer-menu navigation path.

**Blocker:** the first blocked phase is cold client startup to a verified settled title, followed by a reliable local connect after server boot. The approved bundle harness cannot perform or verify that sequence without adding a new probe or guessing UI interaction. Therefore no cold-title-first Actions run was dispatched. This is a harness-capability blocker, not a new runtime failure or a compatibility result. The 7 GiB run 4 remains the latest full-bundle evidence: the server became ready, then the reserve guard stopped client loading before join. A reviewed, in-scope title-ready and local-connect path is required before this comparison can run. TEST remains outside this Main-derived fixture.

## Prior full-pack finish line (historical)

The previous smaller batches covered **15 of 16 targets plus Dolphin** in native joins, not all together. Full-bundle run [48426934688](https://github.com/WeepingAngeIs/zSortange/actions/runs/48426934688) tested the scoped client `-Xmx7G` change. Server readiness passed, but the 1 GiB guard stopped the client during join loading with only 253,952 bytes of reserve shortfall. Client join, item receipt, clean save/exit, and raid gameplay remain unverified. The lower configured cap did not produce a meaningful observed memory margin. The requested cold-title-first comparison was not dispatched because the approved harness lacks a title-ready-to-local-connect path; the Dex reference relies on a separate test-only probe outside this fixture.
