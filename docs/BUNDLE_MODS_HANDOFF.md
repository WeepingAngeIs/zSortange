# Bundle Mods handoff

Updated 2026-12-09 UTC. This is the continuation point, not a release or a full-pack pass. This branch is documentation only. Do not use it to launch tests.

## Goal and boundaries

Get the exact 16 Bundle Mods plus Dolphin working together against the intended Unyielding pack. Use standard free GitHub Actions on the existing approved isolated test fixture, Minecraft 1.21.1, NeoForge 21.1.249, Java 21, exact artifact hashes and sides, fresh synthetic worlds, and at least 1 GiB RAM headroom. No Figura models, credentials, raw private pack/config/log uploads, local gameplay runs, live changes, release, or merge.

## Read first

- [Exact subset pin manifest and harness](https://github.com/WeepingAngeIs/zSortange/tree/1aec522ef4d0c43967ca4ac3cbba16e55357439d/fixtures/backpack-history).
- [Passing Cobblemon + Kotlin control](https://github.com/WeepingAngeIs/zSortange/actions/runs/47882351350/job/146850174523).
- [Failing six-JAR raid stack, without Keeper](https://github.com/WeepingAngeIs/zSortange/actions/runs/47884189742/job/146856701613). Inputs staged; the server did not reach readiness. Sanitized evidence shows a NullPointerException associated with Cobblemon but no stack frame establishing a cause.
- [Both isolation jobs](https://github.com/WeepingAngeIs/zSortange/actions/runs/48381117281): the same failing roster minus only Raid Dens passed; Cobblemon + Kotlin + Asymmetric Battles also passed. Both verified native client join, item receipt, and saved shutdown. This implicates Raid Dens or its interaction in that fixture, not a universal incompatibility.
- [Keeper verification write-up](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/blob/4683e5eb587b7eff3ce121aba9ba8bf74dc735b2/docs/adventure-verification.md) and [matching six dependency hashes](https://github.com/WeepingAngeIs/zRaiden-keeper-controlls/blob/4683e5eb587b7eff3ce121aba9ba8bf74dc735b2/docs/dependency-provenance.json). The no-Keeper native baseline passed its seven cases; the overall run failed in a later, separate adventure phase. It also used Carry On and explicitly disabled natural den generation. Do not infer this establishes the same full-pack fixture.

## In flight

1. **Raid startup:** [the matched comparison](https://github.com/WeepingAngeIs/zSortange/actions/runs/48404995301/job/148664690934) staged the six exact JARs, but the dedicated server did not reach readiness and no client joined. Setting only `enable_spawning=false` did not fix startup. Do not rerun that change. Next, compare startup prerequisites against the known-good fixture and recover the relevant exception frames without publishing raw logs. Test only a verified, meaningful difference, with the same target hashes.
2. **Full-pack preflight:** the [frozen Main-derived manifest](https://github.com/WeepingAngeIs/zSortange/blob/1aec522ef4d0c43967ca4ac3cbba16e55357439d/fixtures/backpack-history/bundle-manifest.jsonl) has 360 exact pins. The preflight found existing public copies matching all 16 Bundle Mods and Dolphin, so this candidate does not need any new file exposure. Next: prepare a separate full-pack workflow, map the recorded operator-client and optional-server entries to the selected sides (359 client / 299 server), and verify staged hashes before the first same-runner boot and join. That run has not happened. TEST has different exact inputs and is not covered by this route; do not silently substitute Main for TEST.

## Finish line

The previous smaller batches covered **15 of 16 targets plus Dolphin** in native joins, not all together. After the startup issue and input access are resolved, the exact combined roster needs a fresh dedicated-server boot, a separate native client join, clean save/exit, and a native raid smoke test. Keep this file current with exact run links, what was proved, and the next unresolved gate. Do not repeat a covered or active test just because the chat changed.
