# PRIME FRAMEWORK — PHYSICS

The universal physics model: the carrier, the holonomy, the mass law, the field
equations, and the hunts. Created `011726Z NOV 26` on the CO's order.

**This repo stands on its own.** It does not point at another repo for anything it
needs. Where material also exists in `icosian-lattice-computer` (the compute /
IAM side) or in `prime-framework` (the original mixed repo), **the duplication is
deliberate and is not a defect to be cleaned up** — CO, `011800Z NOV 26`:

> *"if there is information that is duplicate between the icosian computer repo and
> the physics repo and/or the math repo, then so be it let it be duplicate and let
> each repo stand on its own so we aren't pointing at info"*

⇒ Do not replace a duplicated file with a cross-repo reference. Do not add
submodules. A reader with only this clone must be able to follow the physics.

---

## ⛔ READ THIS BEFORE YOU SEARCH — the corpus is `.docx`

**`grep` over a real `.docx` returns 0 SILENTLY.** It is a ZIP, not text. Two traps,
each of which defeats the naive fix for the other, both measured on this corpus:

1. A `.docx` is a zip ⇒ a text search finds nothing and reports success.
2. **Fourteen files in this tree are NAMED `.docx` but are plain UTF-8 text**, so a
   zip-only extractor skips them — also silently.

⇒ **Search `_sidecars/`, never the `.docx`.** Every document has a derived
plain-text sidecar at the mirrored path:

    _sidecars/<same relative path>.docx.md

The sidecars are **derived, never authoritative** — the `.docx` is the document, the
sidecar is the lens. They exist so `git diff _sidecars/` is a real prose diff instead
of an opaque binary blob. Regenerate at any time:

    python3 tools/extract_sidecars.py

It prints its own denominator (`walked / via zip / via text / written / failed`). A
run that cannot state those numbers is not a measurement. Current state: **425 walked,
411 via zip, 14 via text, 425 written, 0 failed** — a clean 1:1 against 425 `.docx`.

---

## What is here

| Path | What it is |
|---|---|
| `The Seven Books/` | the programme, Books 1–7, plus `The Work/` version history and the Referees/Instruments chapters |
| `CurrentNewTheoryV_9(RealMass)/` | **the live front.** `C-PrimeFramework_FieldEquationsV_3` (F1–F19) + `NewFindings/` (Hunt Codex, The Silence/Braid/Necklace/Gates, The Temporal Quintet) |
| `Corpus To Be Consolidated/` | Forward, Notation Reference, Epistemology, Branches, Field Equations, and the three hunt chapters |
| `history/` | `Rosetta-17JUL-Archive/` and `rosetta-2026-08-04/` — superseded corpus states, kept because the road to the current state is part of the record |
| `Compute Model/String Mathematics/` | **duplicated on purpose.** The mass law leans on the v6 quaternion transform `g₆` and the Golden-Arithmetic material; the physics must not have to reach into the compute repo to be followed |
| `tools/` | `extract_sidecars.py`, `make_milestone_*.py` |
| `PROVENANCE/` | RFC 3161 timestamp receipts and `stamp.sh`. See below |
| `_sidecars/` | derived plain-text mirrors. Regenerable; tracked so diffs are readable |

### Verification scripts at the root

`R32_massbridge_verify_HAILO{,_v2}.py` + its cold audit · `BOOST_SECTOR_verify_HAILO_v1.py`
· `BOOST_FORK_decide_HAILO_v1.py` + results · `SPINE_crosscheck_HAILO_v1.py` ·
`SPINE_Q001B_crosscheck_HAILO.py` · `string_math_to_lut_chain_HAILO.py` ·
`TICKPHASE_HAILO_v1.py` + `TICKPHASE_RESULTS.txt`.

Each is paired with its ledger. **A script without its ledger, or a ledger without its
script, is half an artifact** — keep them together.

`TICKPHASE_HAILO_v1.py` answers the tick-phase question cold from the 120 vertices:
per-sector survival χ_α(C)/d_α, the mass spectrum {12,6,6,4,4,3,3,2,0}, the central
character split (vector `{1,3,3′,4,5}` / spinor `{2,2′,4′,6}`), the exact tick-invariance
of the length spectrum, and the ζ⁽³⁰⁾ → ς → √A_s chain. Every claim carries a negative
control that must fire.

---

## What is deliberately NOT here, and why

Absence here is a decision, not an oversight. Each of these was measured and excluded.

- **`Communications Model/TM/`** — ~25 MB of third-party Transpositional Modulation
  material (IEEE Asilomar papers, GOMAC presentations, a vendor portfolio deck) and it
  also contains personal purchase receipts. Third-party IP plus private documents:
  **needs its own container and the CO's decision.** Not physics.
- **`Compute Model/` except `String Mathematics/`** — Architecture, Chip Studio,
  Compiler, Coherence, Topological ISA, 600 Cell Code. That is the compute/IAM side and
  it lives in `icosian-lattice-computer`. Its `Architecture/` tree is additionally
  **364 MB of Vivado `.Xil` scratch**, which is build output, not content.
- **`~/rosetta-2026-08-04/Resources/`** — 1.7 GB, 1,814 files, a **third-party research
  library** (Ken Shoulders EVO / electron-cluster work, ICCF-10 LENR, Slingatron,
  IsotoPower, HyperSpectral, SEALINK, UCTP; 1.4 GB of it is one "Z Misc Project Fodder"
  directory). CO `011800Z`: *"the resources folder should be left out of everything…
  tertiary, adjacent, but not directly involved really."* It is not tracked in any repo.
- **`.venv/`, `.Xil/`, build output** — see `.gitignore`. Regenerable from what is
  tracked. The rule: *if it is regenerable from something tracked here it is ignored;
  if it is a document, a derivation, a ledger or an attestation it is tracked, including
  every superseded version.*

---

## PROVENANCE — RFC 3161, and it is part of the methodology

CO, `011800Z NOV 26`: *"that was your idea and I would like to keep it in our
methodology… keep it in the standard process for the physics repo too."*

RFC 3161 is the IETF Time-Stamp Protocol. You hash the manifest, send **only the
digest** to a Time Stamping Authority, and it returns a token signing
`(digest + its clock)` with its private key.

**WHAT A STAMP PROVES:** these exact bytes existed at this time, per two independent
authorities in two jurisdictions with no stake in the work.
**WHAT IT DOES NOT PROVE:** authorship, originality, or correctness. **Say both halves.**

The TSA never sees the content, which is what makes this safe for unpublished physics —
it fixes a priority date without disclosing anything. Two authorities (FreeTSA and
DigiCert) mean neither has to be trusted alone.

    PROVENANCE/stamp.sh

Repeatable and self-checking. It refuses a repo-scoped stamp over a dirty worktree,
because a stamp over uncommitted bytes attests something a clone cannot reproduce. It
reads back the **policy OID** and asserts which authority actually signed — a file named
`resp-freetsa-*` holding a DigiCert token is a lie that verifies as a failure. It runs a
**negative control** (verify the real token against a wrong query) and fails loudly if
that control does not fire. It stages to `/dev/shm` and installs only after every stamp
is taken, so it cannot dirty the tree it is about to attest. No `2>/dev/null` anywhere.

The chain, in order:

    manifest-*.txt   SHA-256 of every covered file (+ commit and tree hash)
    root-*.sha256    the hash OF that manifest  <- this is what gets stamped
    req-*.tsq        the timestamp query carrying that root
    resp-*.tsr       the two signed tokens, one per authority

**Repo-scoped** is the strong form: git-tracked files only, with commit and tree hashes
in the header, so a stranger can regenerate the manifest from a clone and check it
without trusting this machine. **Disk-scoped** covers working directories in no repo —
real evidence, but only checkable by someone holding the disk. The weaker form is
labelled as such wherever it appears.

Order of operations, and it matters: **commit first, then stamp, then commit the
receipts.** `stamp.sh` enforces the first half by refusing a dirty tree.
