# The missing portrait

Phase 1 background. See the [Phase 2 results](comparison.md) and [current architecture decision](architecture.md).

On 20 December 2026 both synthetic cases passed on Linux x86_64 using Gramps Desktop 6.0.8 from Flatpak, Bash and Python 3. Run from the repository root with that Flatpak installed.

```sh
lab/trial.sh present
lab/trial.sh missing
```

The runner disables network access and uses a new temporary Gramps home for each run. It imports the same invented GEDCOM 5.5.1 family with and without a generated PNG, exports GEDCOM and Gramps XML, checks the GEDCOM and removes the workspace. The fixture mimics vendor extensions. It is not a vendor export.

| Observation | Present | Missing |
| --- | --- | --- |
| Two people, accented name, parent and child roles, approximate year, place, source title and page | Retained | Retained |
| Exported file reference | Resolves to identical bytes in the trial directory | Exists but does not resolve, warning in note |
| Photo ID, crop flag and position | Note text only | Note text only |

Passing means the observed behavior was reproduced. It does not certify lossless transfer. The PNG was accessible during export. This does not prove a portable media bundle, and the XML was not evaluated.

## Next comparison

1. Pin both server versions and record platform, image digest privately, runtime and configuration. Use empty volumes, local HTTPS and blocked outbound traffic. Start without AI. Repeat on arm64 and amd64.
2. Run both cases, add two different files with the same basename, a URL-only reference, and a private living child. Record resolved, missing, ambiguous, blocked and note-only fields. Require explicit mapping before fetching external photos. Preserve unknown tags with their parent context.
3. Import twice without duplicates. Change one citation, export 5.5.1 and 7, then open each in a fresh installation with the original directory unavailable. Compare relations, dates, source links, photo bytes and crop coordinates, ignoring rewritten IDs. Test [GEDZIP](https://gedcom.io/gedzip/) separately from arbitrary ZIP files and test Gramps XML plus media packages. List unsupported paths explicitly.
4. Sign in as a restricted relative. Check thumbnails, autocomplete, maps, shared albums and exports for withheld facts. Revoke the invitation and active sessions. Restore into empty volumes and repeat. Record each result as pass, fail or untested with a minimal reproducer.
