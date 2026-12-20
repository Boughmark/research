# Build decision

Phase 1 background. See the [Phase 2 results](comparison.md) and [current architecture decision](architecture.md).

First test a migration inspector against **LineageBox** and **Gramps Web**. A family should know which facts, pictures and permissions will survive before accepting an import. Build a reusable tool if existing products meet the other requirements. Offer improvements upstream before taking on a permanent fork.

## Evidence from upstream documentation and source

| Candidate | Why try it | Question that could rule it out |
| --- | --- | --- |
| [LineageBox](https://github.com/mutilator/LineageBox/tree/f141133d70) | AGPL-3.0-only, advertised arm64 and amd64 Docker images, local photo recognition, family accounts, passkeys, albums, spoken stories and a book. Its [importer](https://github.com/mutilator/LineageBox/blob/f141133d70/lineagebox/gedcom_import.py) handles citation pages and unresolved media. Its [guide](https://github.com/mutilator/LineageBox/blob/f141133d70/docs/user-guide.md) lists GEDCOM 7 and 5.5.1 export. | [Accounts default off on LAN](https://github.com/mutilator/LineageBox/blob/f141133d70/docs/family-accounts.md). Can installation enforce authentication immediately, restrict living relatives beyond branch membership and preserve vendor photo regions? |
| [Gramps Web](https://www.grampsweb.org/features/index.html) | Rich research model, search, maps, DNA tools and optional desktop sync. [OIDC](https://www.grampsweb.org/install_setup/oidc/) allows a local identity provider. [Import guidance](https://www.grampsweb.org/administration/import/) explains unrecognized GEDCOM notes. | Can a family use it without running a separate identity service or desktop? Verify passkeys, enforced MFA, media handling and permissions with the actual web API. |
| [webtrees](https://webtrees.net/gedcom/) | GEDCOM-focused control for comparing portability and custom tags. | Compare the same photo and citation case before considering it as the primary editor. |
| [Treemich](https://github.com/ShailChoksi/treemich) | Immich integration and independent tree UI with GEDCOM preview. | GitHub reported no license identifier. Verify redistribution rights before any reuse. |

These are advertised capabilities or source observations. Only the [desktop trial](trial.md) has run. No project has passed the acceptance tests yet.

## MyHeritage workflow targets

| Workflow | First useful version | Later investigation |
| --- | --- | --- |
| Build and navigate | Multiple partners, adoption, unknown parents, conflicting dates, name variants, ancestry and descendants, relationship paths | Fan charts, printable books, multilingual narrative |
| Research | Fact-level sources, scans, citation page, confidence, conflicting claims side by side | OCR with highlighted evidence, tasks, map and historical place names |
| Photos and memories | Originals, reversible face crops, albums, stories, timeline, family invitations and change history | Optional local face suggestions, transcription, restoration as labeled derivatives |
| Discover | Explainable duplicate suggestions within owned trees, preview differences and undo | Opt-in comparisons of authorized trees and licensed or open record indexes |
| DNA | Keep genetic material outside the initial product | Separately consented segment import and chromosome viewer, independent deletion and access controls |

[Record Matching](https://www.myheritage.com/help/en/articles/12852518-what-is-record-matching) depends on access to historical records. [DNA matches](https://education.myheritage.com/article/now-that-i-have-my-dna-results-what-can-i-do-with-them/) depend on comparison participants. A local install cannot supply another company's record licenses, member trees, testing lab or DNA network. Never scrape them or send a tree for matching by default.

## Decision rule

Reject any option that needs a hosted account for core work, silently loses a supported fact, exposes protected records or fails a clean restore. If both pass, compare time to first family photo, manual repairs per 100 records, idle RAM and upgrade steps. Prefer the smaller maintenance burden. If only migration fails, build the inspector and an adapter. Start a new service only after documenting which remaining failures cannot reasonably be fixed upstream.
