# Side-by-side trial · 20 December 2026

**Decision.** Start with [a Boughmark inspector and Gramps Web adapter](architecture.md). Keep LineageBox on the shortlist for families whose main goal is browsing photos. Neither tested path meets our full preservation and privacy requirements by default.

## Reproduce

Run `lab/compare.sh` with Docker and Python 3 on a disposable Linux host. The runner uses six fresh containers, one at a time, with networking disabled, no host ports and no host mounts. It copies in the invented [Orchard fixture](../../lab/orchard.ged) and generates a solid-color PNG. The synthetic photo has no detected or assigned face. Local HTTP calls go only to loopback inside each container. Containers and their anonymous volumes are removed on exit. The runner prints observations, not a certification.

Tested Linux x86-64, LineageBox 1.16.2 and Gramps Web 26.12.0 (API 3.27.0, Gramps 6.0.8). Version tags are in [the runner](../../lab/compare.sh). No real tree, public demo, cloud identity or model service was used. This compares server API behavior. UI safeguards may differ.

| Experiment | LineageBox | Gramps Web |
| --- | --- | --- |
| First import | Preview and apply returned 200. Two people, one family. | Raw import returned 201. Two people, one family. |
| Repeat same input in same tree | Still two people and one family after applying the default proposed matches. | Four people and two families. Raw import appended records. |
| Export both GEDCOM versions | Both returned 200. Names, accented character, approximate date, place, title and citation page present. | Same checks passed on ged and ged7 endpoints. |
| Vendor crop | No structured position. Position and photo ID text absent from direct export. | Position and photo ID text survived, with no structured position. |
| Missing PNG | Filename still present in GEDCOM. Bundle contained one entry. | Filename still present. Media request returned 404. |
| Present PNG | Watched folder, scan and ingest registered one image. Photo-enabled ZIP still had one entry and no original bytes. | Separate ZIP upload returned 201. Both media records after replay returned the exact PNG bytes. |
| Default access | Manual setup with accounts off allowed anonymous loopback export. Private export removed Eli’s name and kept both person records. | Anonymous people request returned 401. A signed-in guest saw Eli in the list and default GEDCOM. Explicit ExcludeAll living filter removed both names and person records, leaving two family records after replay. |

The products implement different photo workflows. [LineageBox's exporter](https://github.com/mutilator/LineageBox/blob/v1.16.2/lineagebox/gedcom.py) selects portraits and documents. The result above tests an untagged image, not a chosen face portrait. Gramps Web's successful media download proves the uploaded original is reachable, not that a plain GEDCOM contains it.

Eli had no death date and **no explicit private flag**. Guest visibility is a warning about relying on defaults, not evidence that private records are exposed. LineageBox [documents](https://github.com/mutilator/LineageBox/blob/v1.16.2/docs/family-accounts.md) enabling accounts and passkeys. Gramps Web [supports OIDC](https://www.grampsweb.org/install_setup/oidc/). Neither MFA nor passkey enrollment was exercised.

**Cross-import.** Each server received the other server's first 5.5.1 export from the missing-image case in a fresh container. Both produced two people and one family, with Zoë, Eli, ABT 1902, Example Bay, Imaginary parish and Folio 17 in both output formats. Gramps-originated extension text survived the trip into LineageBox. The reverse route lacked it. Replaying repeated each server's earlier counts. String checks do not prove every link or citation is attached to the right event.

## What remains compared with MyHeritage

| Family task | Evidence and gap | Boughmark direction |
| --- | --- | --- |
| Browse and edit | [LineageBox](https://github.com/mutilator/LineageBox/tree/v1.16.2) emphasizes a family media library. [Gramps Web](https://www.grampsweb.org/features/index.html) emphasizes genealogy, sources, maps and research. Neither trial measured usability. | One mobile-friendly path from photo to person to evidence, with contributor suggestions and undo. |
| Discover relatives and records | [Instant Discoveries](https://www.myheritage.com/help/en/articles/12852407-what-are-instant-discoveries) and [Record Matches](https://www.myheritage.com/help/en/articles/12852518-what-is-record-matching) depend on other trees and historical collections beyond a local install. | Local duplicate review first. Later add opt-in comparison of authorized trees and licensed or open catalogs. Cite every proposed link. |
| Restore family photos | Face grouping and digitization differ from [scratch repair](https://blog.myheritage.com/2021/05/introducing-photo-repair-new-feature-to-automatically-fix-scratched-and-damaged-photos/) and [LiveMemory](https://www.myheritage.com/help/en/articles/12852606-what-types-of-photos-can-i-use-with-livememory). No equivalent suite verified. | Keep originals, record crop provenance and offer optional labeled derivatives. |
| Explore DNA | [Gramps DNA tools](https://www.grampsweb.org/user-guide/dna/) work with supplied data. [MyHeritage DNA](https://www.myheritage.com/help/en/articles/12889357-what-kind-of-results-do-i-get-with-a-myheritage-dna-test) includes testing, ethnicity estimates and network matching. | Defer genetic data. Separate consent, storage and deletion are prerequisites. |
| Collaborate privately | Accounts and sharing exist. Defaults did not implement our living-person policy. | Require enrollment, explicit family roles, filtered exports and revocation tests before inviting real relatives. |

## Still unverified

Repeat on ARM64 and on a Proxmox guest. Test chosen portraits, duplicate basenames, URL-only media, alternative encodings, changed citations, GEDZIP import, XML recovery, private flags, shared-photo visibility, login recovery, session revocation and restoration into blank volumes. Measure larger trees before choosing resource limits. No production deployment is approved by these results.
