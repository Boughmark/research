# Boughmark architecture decision · 20 December 2026

**Build the import and evidence layer first.** Use Gramps Web as the initial genealogy adapter and LineageBox as a reference for merge review and an optional future media integration. Do not fork either project yet. Require only one genealogy store. An operator should never have to keep two editable family trees in sync.

The [trial](comparison.md) found different strengths. Gramps Web exposes research records and returned original media bytes, but a repeated raw import duplicated the family. LineageBox avoided that duplicate and its portrait bundle omitted our untagged original. Neither exported a structured crop. The first independent Boughmark capability should be a portable archive with an explicit account of every conversion.

## Runtime

Adapt [Immich's client and server boundaries](https://docs.immich.app/developer/architecture/) and [background workers](https://docs.immich.app/administration/jobs-workers/). The family should see one installation and one sign-in. Start as a modular application, with the same image running in API and worker modes.

```mermaid
flowchart TD
  UI[Responsive web app] -->|HTTPS| API[Boughmark API and authorization]
  API --> PG[(PostgreSQL: roles, imports, evidence, jobs)]
  API -->|per-user access| G[Private Gramps Web adapter]
  API -->|authorized reads| F[Originals and derivatives]
  PG --> W[Worker]
  W -->|staged change sets| G
  W --> F
  W -. opt-in .-> ML[Offline OCR and face suggestions]
```

| Owner | Stores | Boundary |
| --- | --- | --- |
| Gramps Web | Accepted people, families, events, places, source citations | Supported API only. No direct writes into its database. Retain the native backend and test version compatibility. |
| Boughmark PostgreSQL | Accounts, tree membership, consent, import manifests, source-to-object mappings, conflicting claims and job state | No second editable genealogy. Derived timeline and search projections can be rebuilt. |
| File store | Immutable original files, vendor extensions with their parent paths, crop coordinates and derived previews | Private storage outside the web root. Deduplicate inside each archive. Never disclose cross-family matches. |
| Worker | Validation, thumbnails, OCR, exports and restore verification | Jobs reference archive and batch IDs. Recheck permissions before publishing a result. Optional ML has no network access. |

**Suggested stack.** SvelteKit and TypeScript for the responsive UI, FastAPI with generated OpenAPI clients for the adapter and Python workers. Use PostgreSQL jobs with leases, bounded retries and a transactional outbox. Add a dedicated queue only if measured latency warrants it. Standard local volumes suffice. No cloud object store or desktop Gramps prerequisite.

## Import contract

1. **Stage.** Accept GEDCOM 5.5.1 and 7, GEDZIP and separately supplied originals. Detect the actual format. Validate paths, encodings, size limits and archive expansion. Keep remote media URLs inert. Add Gramps XML and packages once round trips have fixtures.
2. **Explain.** Preserve raw tag hierarchy and distinguish resolved, missing, ambiguous, remote and unsupported media. Never select the first matching basename. Expose both source and interpreted date, citation and person. Show an unrecognized crop as pending until its coordinate convention is confirmed.
3. **Review.** An exact replay in the same archive returns the existing batch. Use source namespace and stable identifiers where available. Treat file-local GEDCOM IDs as scoped to that file. Rank possible matches by names, dates, places and relatives. Never merge from a name alone.
4. **Apply.** Authorize a preview against its tree revision. Lock writes per tree and persist each operation and mapping. Avoid blind raw re-import. If a call times out, reconcile with upstream before retry. Stop on conflicts. Undo only unchanged operations from this batch. Require a verified snapshot for bulk changes.
5. **Leave.** Export plain GEDCOM for compatibility, GEDZIP for portable media and an independent preservation package containing originals, source tree, extensions, mapping, evidence and a loss report. Test a new installation with the source directory disconnected. An interchange file alone is insufficient for recovery.

## Privacy and authentication

Serve one stable HTTPS origin, with backend ports private. Enroll the owner locally before enabling access. Require user-verified WebAuthn passkeys or password plus TOTP, mandatory MFA for privileged users and fresh verification for exports and factor changes. Provide single-use recovery codes and session revocation. Test synced and hardware passkeys separately. Never silently fall back to password-only access.

Combine upstream permissions with Boughmark's per-tree and per-person policy. Default living and unknown-status people to restricted. Apply the same rule to relationships, photos containing multiple people, search counts, citations, caches, downloads and exports. Deny when identity mapping is ambiguous. A service-wide administrator token cannot stand in for per-user authorization. Test delegated identity or isolated per-tree backends before enabling multi-user writes. Keep biometric suggestions opt-in and deletable.

## Deployment and next gate

Build linux/arm64 and linux/amd64 OCI images. Use one Compose project on Mac Studio under a Linux container runtime or in a Debian VM on Proxmox. Publish only the HTTPS endpoint. Keep database volumes local, mount source folders read-only and separate originals from disposable caches. Keep models optional. Quiesce writes and capture upstream state, mapping database, protected configuration and media at one revision. Restore offline into empty volumes, verify visibility, original bytes and login, then regenerate previews. Retain the previous images and matching snapshot for rollback.

**Next deliverable** is a read-only inspector. With the synthetic family, show two people, one family and a citation, offer the exact original for download, surface the unsupported crop, and return no new records on replay. Before enabling writes, demonstrate interrupted import recovery, explicit private-person exclusion, revoked access, clean restore and both CPU targets. If Gramps cannot support these through its API, revisit the adapter before designing a replacement database.
