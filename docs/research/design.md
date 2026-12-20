# A photograph as the way into the tree

Phase 1 background. See the [Phase 2 results](comparison.md) and [current architecture decision](architecture.md).

**Proposed interaction.** A relative opens a year-grouped gallery and selects a wedding photograph. Selecting a face opens a side panel with the full name, relationship to the viewer and a short timeline. “Show in tree” centers that person and preserves the selected photograph. Selecting the wedding date reveals the register page and two competing readings of the year. Back returns to the same scroll position. A relative can suggest a correction without changing the source.

Use warm paper backgrounds, ink text, deep pine selection, generous photo margins and a serif display face for names. Keep dates and controls in a readable sans serif. Avoid color-only relationship cues. Provide keyboard navigation, visible focus, reduced motion and a linear relationship list alongside the zoomable tree. On mobile, replace the side panel with a full-width sheet. Test at 360 px and desktop widths with long names and missing portraits.

**Import screen.** Show counts before saving. For the [trial](trial.md), display “2 people · 1 family · 1 source” followed by “Portrait missing” or “Portrait found · crop needs review”. Let the user locate a folder, inspect the original tag and compare the resulting crop. Keep staged records private until the owner accepts a reversible batch.

## Deployment proposal

Follow [Immich's architecture](https://docs.immich.app/developer/architecture/) for separating responsive API calls from background work. Start with one Compose project. Keep the upstream database authoritative when extending an existing app. An inspector can run as a disposable container with read-only inputs and a separate output directory.

If a new backend is justified, use one multi-architecture app image with web/API and worker commands, PostgreSQL for facts, citations, roles and durable jobs, and a mounted originals store. Derive thumbnails and search indexes asynchronously. Use idempotent jobs, bounded retries and visible failures. Keep OCR and face processing optional and local. Avoid requiring a separate queue service until measurements justify it.

Target Linux arm64 containers on Mac Studio and Linux amd64 in a Proxmox Debian VM. Use relative volume paths, a stable HTTPS hostname and a private container network. Expose only the web endpoint. Test upgrades on a restored copy first. Back up the database, originals, import mappings and necessary protected configuration together. Restore into empty volumes, verify media, roles and login, then regenerate derivatives. Roll back with the previous image and its matching snapshot.

## Security acceptance criteria

- Require a one-time owner setup and authenticated access even on the LAN. Use a maintained [WebAuthn](https://webauthn.guide/) implementation with user verification required, stable RP ID and exact HTTPS origins. Support multiple passkeys. Also offer password plus TOTP, with mandatory MFA for privileged accounts. A password alone must never bypass the policy.
- Provide single-use recovery codes, rate limits, secure cookies, CSRF protection and revocable sessions. Require fresh authentication to replace factors, invite admins or export an entire archive. Verify recovery after losing a device.
- Default to private trees. Separate owner, editor, contributor and viewer. Require explicit permission for living people and uncertain status. Enforce access on the server for originals, crops, search, jobs, links and exports. Remove location metadata from shared derivatives. Keep audit events free of family content.
- Stage uploads with strict file, expansion and path limits. Preserve original bytes privately. Never fetch embedded URLs automatically. Follow the [GEDCOM 7 specification](https://gedcom.io/specifications/FamilySearchGEDCOMv7.html) and document every conversion loss.
