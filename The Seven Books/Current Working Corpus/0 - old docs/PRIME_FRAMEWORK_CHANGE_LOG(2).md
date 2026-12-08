# Prime Framework — version-to-version change log

Compiled by reading the corpus oldest to newest. Each entry records what was added, reworded, regraded, retracted or dropped between one version and the next. It records changes; it does not judge them.

**Convention for referee input (set by the author, 16 Nov 2026).** Wherever a grade, wording or status was changed because of a "referee note", a "referee grading" or any referee input, the change is recorded here and tagged **[REFEREE-DRIVEN]** so it can be found. That tag marks provenance only. A referee-driven change carries **no weight on the framework itself**: it is not treated as evidence for or against any result, and the framework's own derivations and gradings are read on their own terms.

**Author's statement on the referee (16 Nov 2026).** The referee "was grading on incomplete reads", was "intentionally designed to be biased", and "its grades seeped into the corpus". This is the reason for the convention above. It also means the referee-driven grades in later documents are contamination of the record, not revisions the framework made to itself, and this log treats them that way: located, tagged, and set aside.

**Status: in progress.** Coverage so far is listed at the end.

Sources are the documents in `prime-framework-physics` and `prime-framework`.

**Order.** Taken from the creation/modification timestamps stored inside each Word document (`CORPUS_DOC_DATES.tsv`), not from folder names. The true sequence of the corpus is:

| # | When (UTC) | Set | Status in this log |
|---|---|---|---|
| 1 | 28 Jun – 6 Jul | Loose early documents: Progress Milestone 15 (**logged**), Milestone "Final Needs Parsing" (**logged**), Full First Principals V_1_0 – V_1_2 and Claim Proofs (**logged**), Normalization To Lepton To Quark (**logged**), Milestones 2 (**logged**), The Five Structural Axioms (**logged**); Chat-Lattice and Bud (session records, **scanned**) | **complete** |
| 2 | 6 Jul, 09:49 – 11:19 | Current Standing Documents V_1, V_2, V_3 | **complete** |
| 3 | 6 Jul, 16:48 – 21:45 | Current Spatial Documents V_0, V_0_1, V_1 – V_6 (Spacetime, Mass, Gravity, Whole) | **complete** (followed through the Field Equations) |
| 4 | 6 Jul 22:15 – 7 Jul 14:35 | Current Full Theory V_0, V_1, V_2, V_3 (Final), Consolidated Audit | **logged below** |
| 5 | 7 Jul 13:58 – 20:14 | The three component audits; V_3 New Findings; Working Hypothesis | **complete** |
| 6 | 7 Jul 22:34 – 13 Jul | Current New Theory V_4, V_5, V_6 and their New Findings; V_7 (Dynamo), undated | V_4 complete; V_5 Field Equations **logged** (referee event located); rest in progress |
| 7 | 10 – 14 Jul | Corpus To Be Consolidated (the latest corpus); Seven Books, First Pass; Referees and Instruments; V_9 New Findings | not yet read in sequence |
| 8 | 17 – 18 Jul | String Mathematics; Seven Books, Construction | not yet read |
| 9 | 15 Jul onward | Everything outside the corpus: the ledger repo, Maths 5, the lattice computer, Maths 8, the November repos | not yet read |

So the entries below (set 4) sit in the middle of the sequence, not at its start. "Baseline" means the first state recorded in this log so far; it will be re-anchored once sets 1–3 are read. Twelve documents carry no usable internal date (a generator default); they are placed by their folder.

---

## Set 1 — the earliest recorded state

### Progress Milestone 15 (28 June 2026, 01:22 UTC) — read in full
Title: "Derivation of Emergent Gauge Interactions, Particle Masses, and Low-Energy Structures from Operator-Algebraic and Information-Theoretic Axioms." Prepared "for Verification Manager review".

| Area | State on 28 June |
|---|---|
| Axiom base | Cited by label: R6, R9–R15b, M7–M9, Theorem LI. Operator-algebraic and information-theoretic. |
| States | "Archons" as unit vectors / rank-1 projections **in Hilbert space, via the Piron–Solèr representation theorems** (M7–M9). |
| Information function | I(p,q) = −log\|⟨p\|q⟩\|², graded Theorem: invariance (R15b) + additivity (R12b) + a Cauchy functional equation; normalised at the binary point to one archon α = log 2. |
| The 600-cell | 120 vertices, H₄ of order 14,400; overlaps squared {0, 1/4, φ²/4, 1/(4φ²)}; I-values a geometric progression in log φ. "No 1/3 overlap appears." |
| Two sectors | A golden (600-cell) sector and an A₄/S₄ sector with overlap 1/3, I = log 3, "residing in ℂ²". |
| E8 | Elser–Sloane map folds E8 roots onto four chiral, φ-scaled copies of the 600-cell. |
| Group | The 120 form 2A₅ under quaternion multiplication ("zero failures in 100 tests"). H₄ = (2A₅)² by simultaneous left/right multiplication. |
| Colour | From **octonions**: icosians inside ℍ ⊂ 𝕆, G₂ = Aut(𝕆), stabiliser of Im ℍ is SU(3); chain G₂ ⊃ SU(3) ⊃ S₃. |
| Dimension | A Scott-continuous projection operator T with five intertwining equations; H₄ → H₃ selects three spatial dimensions. |
| Metric | Fisher–Rao: g = ∂∂ log ρ₃ + λη, the Hessian of a projected information density ρ₃. |
| Dynamics | Renormalisation-group flow with one- and two-loop β-functions; a G₂ → SU(3) breaking scale μ_break. |
| Masses | m_f = y_f·v(1 + δ), **with v = 246.22 GeV** and a Gaussian-plus-constant ρ₃ profile; nine fermion masses quoted in MeV/GeV as matching "at the sub-1% level". |
| Low energy | Λ_QCD, nucleon masses, atoms via "standard QED results with small curvature corrections". |

Its own status summary: Theorems = the information function, uniqueness of three dimensions, the metric form. Open = the numerical value of μ_break.

**How this relates to what comes later (recorded, not judged)**
- By Theory V_0 (6 July) the load-bearing rule is that nothing may be founded on mass–energy equivalence or on "an imported Hilbert-space construct", and measured masses may appear only as checks. Milestone 15 uses Hilbert space via Piron–Solèr as its foundation and takes v = 246.22 GeV as an input.
- The Fisher–Rao / Hessian metric, the G₂ / octonion route to colour, the RG flow and the Scott-continuous projection do not appear in Theory V_0–V_3. Where each is dropped is in sets 1–3, still to be read.
- Two threads survive in changed form: the 600-cell with its golden overlaps, and the information measure I(p,q) = −log\|⟨p\|q⟩\|² with its Cauchy-equation argument, which reappears in September as "Route A" of `HILBERT_BORN_FOR_FREE.md`, there marked provisional.
- "H₄ = (2A₅)² by simultaneous left/right multiplication" is the first appearance of the two-sided action.

### Milestone Document "Final Needs Parsing" (28 June 2026, 13:57 UTC) — read in full
Same day, about twelve hours after Milestone 15. Credited inside as "Grok (as Mathematical Collaborator) in dialogue with User". The file holds a compact record followed by an expanded "exhaustive" rewrite of the same chain.

**Same as Milestone 15:** archons in Hilbert space via Piron–Solèr; the information function by a Cauchy equation; the 600-cell as 2A₅ with H₄ = (2A₅)² "by simultaneous left- and right-multiplication"; the Elser–Sloane E8 containment; colour from G₂ ⊃ SU(3) with SU(3) = Stab_G₂(Im ℍ); the Scott-continuous projection T; the Hessian metric g = ∂∂ log ρ₃ + λη; β-functions; ρ₃ "normalized to the electroweak vev v ≈ 246.22 GeV".

**Added relative to Milestone 15**
- **Declared toolkit:** C*- and von Neumann algebras, Connes non-commutative geometry and spectral triples, quantum channels and relative entropy, Knaster–Tarski / Kleene fixed points, category theory.
- **Information function in bits:** written with log₂.
- **Vertex neighbourhood census:** each vertex has 24 class-1 + 40 class-2 + 24 class-3 + 30 orthogonal = 119 others. Common neighbours of a class-2 pair: 6 / 14 (seven antipodal pairs) / 6 / 6.
- **G₂ conjecture stated as holonomy:** "the holonomy of the connection R17 on archon space contains G₂ as its full group." Marked "not yet proved" in the compact record and "addressed" for G1–G3 in the expanded one.
- **"9.0647 bits":** an aggregate information content for the particle mapping, ≈ 535 distinguishable states; five "information categories", with hypercharge "from tetrahedral 1/3" and generations "from H₄ → H₃".
- **Planck-scale spectral triple:** ℋ = L²(Im 𝕆 ≅ ℝ⁷) with a Gaussian ρ₃ measure; D = Clifford-twisted G₂ derivations plus a Hessian perturbation; "toy eigenvalues" ≈ 9.94 … 70.07.
- **Predictions listed:** modified dispersion E² = p² + m² + β(E/E_P)ⁿ, black-hole entropy corrections, a curvature bound, mild dark-energy w ≈ −1 + δ.
- **Low-energy and cosmological claims:** hydrogen −13.598 eV, deuteron 2.2246 MeV, material properties (Drude, Wiedemann–Franz, quartz piezoelectric), "Keplerian orbits as coherence extrema", and vacuum energy suppressed by exp(−c·ΔI·N) to ~10⁻¹²⁰.
- **Self-assessment:** "All quantitative results self-verify against data"; "no internal inconsistencies".

**How this relates to what comes later (recorded, not judged)**
- Eight days later, Theory V_0's Epistemology defines CONSISTENCY as agreement "by inversion-then-match … explicitly not a derivation", and its demarcation rule excludes anything "calibrated against … an eigenvalue promoted to a mass, or any imported Hilbert-space construct". Every mass and energy figure in this document is of the kind that rule excludes.
- The neighbourhood census 24 / 40 / 24 / 30 is the same carrier the later documents describe as shells (1, 12, 32, 42, 32, 1); the classes here are grouped by squared overlap, the later shells by graph distance. Worth reconciling the two counts when the Spatial Documents are read.
- "Holonomy of the connection R17" is the earliest use of *holonomy* in the corpus, and it is attached to G₂, not to 2I.

**Middle third (read): the rest of the main record, the "Low-Energy Discoveries" report, and the start of the "Atomic Physics" report**
- **Vacuum energy:** ρ_Λ ≈ ρ_QFT · exp(−c·ΔI·N) with ΔI ≈ 4, N ≈ 5 "effective projection layers", c ≈ 1.5, giving 10⁻¹²⁰ to 10⁻¹⁵⁰.
- **Overlap-to-bits table:** 1/4 → 2 bits; φ²/4 ≈ 0.6545 → ~0.61 bits; 1/(4φ²) ≈ 0.0955 → ~3.39 bits. These three squared overlaps are the later alphabet (1/2)², (φ/2)², (1/(2φ))².
- **Mass rule stated:** m ∝ √I_q, with CKM elements "from generation-layer overlaps".
- **Scope of claimed matches:** hydrogen −13.59844 eV, fine and hyperfine structure, the 21 cm line, helium, deuteron, ionisation energies and electronegativities for H, He, Li, C, Fe, Cu, U, Ne, magnetism, conductivity, piezoelectricity, cymatics, Keplerian orbits and flat galactic rotation curves, DNA base pairing. Each is described as following from the Hessian of log ρ₃ and "coherence extrema".
- **Stated limitations:** the Planck-scale spectrum of D, exact M19 multiplicities, and the E8 → H₄ projection matrix are "partially explicit"; "full closure is iterative".
- **"Coherence"** enters as a working principle: coherence maximisation through fixed-point convergence of T and gradients of ρ₃ "selects ground states".
- **Layering language:** "H₄ layering", "generation layers", "projection layers" — an early form of the later scale/rung/floor vocabulary.

**Final third (read): the rest of the atomic report, the "Compound and Molecular Properties" report, and the "Planetary Orbits, Galactic Interactions, and Black Hole Physics" report**
- **Molecular claims:** H₂ binding ≈ 4.52 eV, H₂O and CH₄ geometries, DNA base-pairing energies and replication fidelity, molecular-magnet exchange constants, organic conductivity. Bonding is tied to the 600-cell's "class-2 pair structure" (14 common neighbours in 7 antipodal pairs) and to "tetrahedral 1/3 factors".
- **Astrophysical claims:** Keplerian orbits as "coherence extrema"; flat galactic rotation curves from ρ₃ gradients "without new particles"; black-hole singularities "resolved into noncommutative cores"; Bekenstein–Hawking entropy with logarithmic corrections.
- **Recurring working principle across all four reports:** stable structures are extrema of coherence, i.e. minima of relative entropy weighted by I(p,q), and entropy monotonicity (the data-processing inequality) supplies every bound.
- **Stated limits in every report:** "exact multi-electron numerics", "full numerical integration", "computational and iterative".

**The whole document is now read.**

**Threads from 28 June that are still present later, in changed form (recorded, not judged)**
- *Relative entropy and data-processing monotonicity.* Here it bounds curvature and "selects ground states". In Theory V_0 it is the arrow of time: S(p‖Haar) strictly decreasing under the bistochastic tick.
- *The squared-overlap alphabet {1/4, φ²/4, 1/(4φ²)}.* Later the overlap alphabet {±1, ±φ/2, ±1/2, ±1/(2φ), 0}.
- *Tetrahedral 1/3.* Here a separate sector giving hypercharge; in Theory V_0 it is arccos(1/3), "the single conditional input".
- *Simultaneous left/right multiplication, H₄ = (2A₅)².* Later the 7,200-element left×right rotation group and the two-sided tick g₅·q·g₆.
- *A density whose gradients source geometry (ρ₃).* Later ρ̂_e = S(ρ_e‖Haar) − ⟨S⟩ as the source in the native Regge–Einstein relation.

**Threads from 28 June not present in Theory V_0** (where each is dropped is in the documents between, still to read): Hilbert space by Piron–Solèr as foundation; octonions and G₂; the E8 folding as a derivation step; the Scott-continuous projection T and the dcpo; the Hessian / Fisher–Rao metric; renormalisation-group β-functions and μ_break; the spectral triple on Im 𝕆; v = 246.22 GeV as a normalisation; the "9.0647 bits"; all atomic, molecular, material, galactic and black-hole matches; the "Verification Manager" framing.

### Full First Principals V_1_0 → V_1_1 → V_1_2 (29 June 2026, 08:52 – 10:53 UTC) — V_1_0 read in full, the other two as full diffs
"A self-contained derivation manual", written the day after the milestones. Three versions inside two hours.

**State at V_1_0**
- **The axioms are written out for the first time.** R6: states are unit vectors ("archons") in a Hilbert space. R9: invariance. R10b: additivity along a projection chain, I(p,r) = I(p,q) + I(q,r). R12b: a Cauchy-type equation. R13: monotonicity. R14–R15b: normalisation and base-2 scaling.
- **Three "M-series" structure axioms:** M21 projection mechanics (T∘P = P∘T = P), M22 emergent metric from the Hessian of log ρ₃, M24 β-functions with G₂ Dynkin indices and curvature corrections.
- **ρ₃ is called an ansatz:** "Gaussian plus constant plus weak H₄ modulation, with parameters fixed by fixed-point conditions."
- **An effective potential:** V_eff = ∫ρ₃[I(p,q) + δV_ρ₃ + δV_curv] dV, with Seeley–DeWitt coefficients from the spectral action Tr f(D/Λ).
- **Vacuum suppression** now with c = 1 ("the natural normalization from bit scaling"); Milestone "Final" had c ≈ 1.5.
- **Mass rule:** m_f ∝ √I_f · v_eff(ρ₃ minimum).
- **Combinatorial section names 2I for the first time** ("120 vertices, corresponding to the binary icosahedral group 2I") alongside the earlier "2A₅", and **introduces the 24-cell as the binary tetrahedral group 2T**. Stabiliser orders given as 10, 6, 10.
- **Numerical support described:** gradient flow of ρ₃ on a 32³ grid ("curvature-proxy shifts of +30.1%") and toy diagonalisations of D "scaled to 50×50 or larger".
- **Closing claim:** "This foundation is complete at first order."

**V_1_0 → V_1_1: one section added**
- **§7 "Foundational Claim."** The framework is "advanced as a truly unifying and complete first-principles foundation for physics", unifying all four forces. It then sets its own burden: "every agreement with known physics must arise from the framework's internal mathematics rather than from external fitting alone."

**V_1_1 → V_1_2: mostly reformatting, plus three axioms made explicit**
- **M7–M9** stated as "Piron–Solèr axioms for quantum logic / orthomodular lattices": the representation space carries an orthomodular lattice compatible with the Hilbert inner product.
- **M23 "BC Theorem"** defined as a background combinatorial theorem on transitivity and stabilisers of finite geometries.
- **M19** listed as an axiom: quantum numbers are assigned through five geometric categories linked to G₂ branching.
- The ρ₃ ansatz gains the gloss "geometrically motivated, not arbitrary".
- A placeholder is added: "§8 Expanded Justifications and Proofs for Major Claims — [Prepared section text to be inserted and refined here.]"

**How this relates to what comes later (recorded, not judged)**
- The burden sentence in §7 is the earliest statement of what becomes, by 6 July, the three-warrant discipline and the rule that a match by inversion is "explicitly not a derivation".
- The orthomodular-lattice route (M7–M9) is the one `HILBERT_BORN_FOR_FREE.md` later calls "Route A" and marks provisional.
- M19 is an *axiom* here. By Theory V_1 the map from the native lattice to Standard Model multiplets is graded COMPARISON, "not derivation".
- 2T and the 24-cell enter here as a support for stabiliser checks; in the Seven Books they become the five inscribed 24-cells and the second chirality theorem.

### Full First Principals and Claim Proofs V_1_0 (29 June 2026, 11:48 UTC) — the added material read in full
An hour after V_1_2. It fills the §8 placeholder: every claim of "proven / derived / verified / grounded" is listed with a status, a proof or derivation, and a note on "potential pushbacks (what is assumed vs. shown)".

**New at this step: a four-way status classification** — Axiomatic / Derived theorem / Combinatorial verification / Numerical realization. This is the first grading scheme in the corpus.

| Claim | Status given | What the note concedes |
|---|---|---|
| The R- and M-series axioms are consistent and minimal | Axiomatic | "Justification (not proof)". They are "the weakest set that reproduces observed physics as outputs". |
| 1. Uniqueness of I(p,q) | Derived theorem | Relies on monotonicity/continuity for regularity (rules out Hamel-basis solutions). |
| 2. Least fixed point P of T | Derived (Kleene / Knaster–Tarski) | "Scott continuity of T is a technical assumption", "verified numerically". |
| 3. Emergent metric from the Hessian of log ρ₃ | **Definition** + derivation of curvature terms | "The form of the emergence is a motivated definition." |
| 4. G₂ branching and SU(3) colour | Standard representation theory + combinatorial verification | The Lie-algebraic branching "is standard math"; the framework's own contribution is that stabiliser orders 10, 6, 10 and an S₃ appear in the 600-cell. |
| 5. Vacuum suppression | Derived from layered overlaps | ΔI ≈ 4 and N ≈ 5 are "computed … not assumed". |
| 6. Mass generation m ∝ √I · v_eff | Derived from overlaps + fixed-point profile | — |
| 7. 600-cell and 24-cell combinatorics | Explicit finite verification | "Checkable by hand or computer … no continuity or limiting arguments." |
| 8. Numerical evolution | Numerical realization | "Not a proof of existence … an explicit constructive verification." |

**How this relates to what comes later (recorded, not judged)**
- This is where the corpus first separates *what is assumed* from *what is shown*, claim by claim. One week later the four statuses have become the three warrants THEOREM / CONDITIONAL / CONSISTENCY.
- Claim 3 already grades the Hessian metric as a definition. The same move recurs for G_nat: THEOREM at Theory V_0, DEFINITION by Field Equations V3 ("that definition rearranged … not an independent prediction").
- Claim 7 is the only item whose status is "explicit finite verification" with no caveat. The finite 600-cell facts are the part of this layer that Theory V_0 keeps as THEOREM.
- Claim 4 depends on octonions (G₂ = Aut(𝕆)). The later corpus excludes the octonions by Artin's theorem; where that exclusion first appears is still to be read.

### Normalization To Lepton To Quark Deep (2 July 2026) — read in full
Two different things in one file: a note on the ρ₃ normalisation, then a pasted working session on holonomy.

**Part 1 — the ρ₃ profile and the mass scale**
- ρ₃(r) = A·exp(−r²/2σ²) + B + ε·f_H4(r), with ∫ρ₃ dV = 1; σ and the others "not free", fixed by ∂V_eff/∂σ = 0.
- One global v_eff for all fermions; flavour dependence only through I_f and the H₄ layer weighting.
- **Residuals are stated openly for the first time:** leptons sub-percent, up-type quarks ~1.1%, down-type ~4%. "These are not fundamental failures."
- **An anchoring is admitted:** "the overall mass scale is set once by the normalized profile minimum (often anchored to a single well-measured mass such as the electron or top quark)."

**Part 2 — a holonomy calculation on a graph with transposition edges** (conversational working notes)
- Setting: edges carry transpositions in S₃ acting on nonzero vectors of F₂²; an "admissible graph" of total degree 44 (edge types 12 + 20 + 12).
- **Every triangle, all 22,320, has transposition holonomy.** Forced by parity: odd × odd × odd is odd, and the only odd elements of S₃ are transpositions. "The lattice has no trivial plaquette. Propagation is globally frustrated at the finest scale."
- **Even loops land in A₃** = {identity, 3-cycle}. On 4-cycles: identity 52,325, 3-cycle 91,838.
- **A stratification by loop parity:** odd loops carry "force" transport, even loops carry "closure / gravity" transport; "the forces and the closure-object … live on different loop-parities and can't be mixed by transport". Called "the 3+1 split appearing for the third independent time".
- **Large loops equidistribute within their parity class** (identity fraction 0.4109 → 0.3333 by L = 14); "large loops lose all memory except parity". The one conserved macroscopic quantity is the sign map S₃ → Z₂.
- **First derived correlation length:** lifted transfer operator eigenvalues λ₁ = 44, λ₂ = 23.416, ratio 0.532, ξ ≈ 1.59 lattice steps.
- **A self-correction in the notes:** the raw 0.637 "was just the finite-size value of this 2/3 … good that we didn't numerology it."
- A4 and "the 3-cycle (your 'gravity candidate', Σ = φ, Π = 1/8)" are cited, so the five axioms and the triad valuation already exist by 2 July, earlier than the document that states them.

### Milestones 2 — two documents (3 July 2026, 19:44 – 22:08 UTC) — both read in full
These sit between the 2 July notes and the 4 July axioms document, and both already work from A1–A5.

**"Session identifier: Grok Working Model With Demons"** — a session summary in a fixed format: results with a stated strength and basis, sharpened definitions, dead ends, dependencies.
- **Base stated as** "User's axioms A1–A5 and iterative clarifications on 1+5+5+1 geometry, trinary observers, phase circulations, time leak, curvature sum rule". This is the earliest mention of A1–A5 by label, the 1+5+5+1 geometry, and a "time leak".
- **Koide from A3:** "quadrature addition from independence of the two within-observers, with curvature completing the third generation". Graded "proved from axioms".
- **A time-leak running:** m_i(t) = m_i^stab·(1 + 0.003·e^(−t)), t in "ring-closure units" (hops/5), from a Fisher–KPP front (A2). The same 0.003 "intrinsic geometric mismatch" drives every running quantity.
- **Weak mixing:** sin²θ_W = 2/(φ + 3) at leading order, ≈ 0.231 after corrections.
- **Strong coupling:** α_s bracketed 0.0645–0.1687, "midpoint 0.117"; g₃ = g_NA·φ.
- **Other items:** a CKM–PMNS phase relation, Higgs vev and mass scalings in powers of φ, a redshift law.
- **Redefinitions:** the strong interaction "excluding the external/without-observer"; the Higgs field as "a condensate of observer overlap modes".
- **A "Dead ends" section**, the first in the corpus: the strong coupling had included the without-observer; "abandoned when user clarified 'the strong is not from external observer'".
- The title says "With Demons": this is a working model that still contains mass-energy-founded quantities, which A1 calls demons.

**"Milestone 4 Chat Extraction"** — a hand-off audit in a mathematician's voice, referring to a "Milestone V".
- **Graded "settled, theorem-grade":**
  - Carrier = 2I, "forced by A4+A5 → H₄ → 600-cell", as a classification result about non-crystallographic reflection groups in dimension 4.
  - **Affine E₈ by McKay:** nine irreps, Σd² = 120, marks summing to 30 = h (the Coxeter number). Read as the fusion category of the carrier, "not as a compact finite-dimensional gauge group".
  - **A Tannaka / Doplicher–Roberts finiteness obstruction:** finite fusion data reconstructs only a finite group, so "a continuous group is reachable only affinely". Framed as a proof, "not a failure to find SU(3)×SU(2)×U(1)".
- **Graded "verified numerically, mechanism clear":**
  - **Phase quantum 360°/h = 12°.** Observer per-tick shifts: applier 36° (mark 3), agreer 60° (mark 5), difference 24° (mark 2), beat 12° (mark 1), ring 72° (mark 6); marks sum to 30 and tile one revolution.
  - **Sub-hop structure:** phase accrues entirely at the transport sub-stage, none at apply / agree / arbitrate, "consistent with atomicity (A2b)".
  - **Phase gauge group ℤ/6 = ℤ/2 × ℤ/3**, from windings 1/2, 5/6, 1/3.
  - **Observer seating on E₈ nodes:** arbiter at the affine node (mark 1), applier at both mark-3 nodes, agreer at the mark-5 node.
- **Placed under "explicit caution":**
  - ℤ/6 matching the Standard Model centre: "a genuine and precise coincidence", kept "in the comparison, annotated column".
  - **The frustrated spin-connection** is "an unbuilt object that everything curvature-related leans on". The deficit ε is "settled and demon-free (dihedral angle-sum, no metric)", but a connection realising it is gauge-underdetermined. "A genuine open item."
  - Orbital orderings: the author instructed that excluding them as mass-energy-laden "was an SM-framing reflex, not a theorem"; accepted, with the ordering itself left OPEN.

**What is new by 3 July (recorded, not judged)**
- The 600-cell is now *selected* by axioms (A4 + A5) and not just used.
- Octonions and G₂ are absent from both documents. E₈ now enters through McKay on the carrier's own representations, not through an Elser–Sloane folding.
- The three observer roles have angular rates (36°, 60°) whose beat is 12° and whose product structure gives order 30. This is the first appearance of what later becomes the order-30 tick g₅·q·g₆.
- ε is already "demon-free" here; the open question is the connection, which is the thread that runs to "holonomy" at Theory V_0 and "torsion development" at the Consolidated Audit.
- "COMPARISON" is used as a grade for the first time.

### The Five Structural Axioms, "Simple" (4 July 2026) — read in full
The first document that states A1–A5.

| Axiom | Statement | What it is said to force |
|---|---|---|
| **A1 Cold derivation** | Nothing imported from established physics; "in particular no relation that presupposes mass–energy equivalence (E = mc², dispersion relations, or 'an operator eigenvalue is a physical mass')". | "Demon-free" as a hard constraint. |
| **A2 Single-step adjacency** | Registration passes information only to adjacent neighbours: one tick equals one hop. | The step operator and, with A3, the Dirac operator; a Fisher–KPP (logistic-front) relaxation. |
| **A3 Trinary observer (2 within, 1 without)** | Two independent within-observers (an applier and an agreer) and one external without-observer that holds the global view, handles chirality, and breaks ties. Process: apply ‖ agree – arbitrate – transfer. | The recurring 3+1 split. Independence of the two within makes their contributions add in quadrature, forcing A = √2 and Q = 2/3. The tie-breaker's chirality role is "the conserved Z₂ that survives to all scales". |
| **A4 Invariant scalability** | Self-similar at every scale; no privileged absolute scale. | Kills the diminished / hyperbolic rivals. Forbids absolute dimensional predictions ("the peg wall"): only dimensionless ratios. Also "protects mass stability — because mass² lives in the Hessian of log ρ₃". |
| **A5 Non-colinearity of observers** | No three registrations are colinear. | Kills the crystallographic polytopes, leaving H₄ / the 600-cell. |

**What changed between 29 June and 4 July (recorded, not judged)**
- **The axiom base is replaced.** The R-series and M-series (Hilbert space, Cauchy equation, Piron–Solèr, projection T, Hessian metric, β-functions, M19) give way to five structural axioms about derivation discipline, locality, the observer, scale and non-degeneracy.
- **The mass–energy denial enters as A1.** It names exactly what 28–29 June used: dispersion relations and "an operator eigenvalue is a physical mass".
- **"Holonomy" changes meaning.** On 28 June it was the holonomy of a connection "R17" containing G₂. On 2 July it is computed on a finite graph, and frustration, parity and a conserved Z₂ appear.
- **A = √2 has its origin stated here:** the independence of the two within-observers of A3.
- **A residue of the older layer remains inside A4:** "mass² lives in the Hessian of log ρ₃". The Hessian is gone from Theory V_0 two days later.
- **A4's "peg wall"** (no absolute dimensional predictions) is in direct tension with the absolute masses in MeV and GeV quoted on 28 June. The corpus resolves it in favour of A4: from Theory V_0 on, only dimensionless ratios are native and masses appear only as checks.

### Session records (not corpus) — "Chat-Lattice Through 2 Scalar Fields" and "Bud" (4 – 6 July 2026)
**Status of these two files, per the author:** historical records of other agents' chats during early development, kept for studying AI interaction, for information not otherwise in the corpus, or to log the line of progress. They are **not statements of the framework's position** and are not read as such here.

**How they were read:** scanned for the first appearance of ideas and for material absent from the corpus, not line by line. Chat-Lattice is 144 KB, Bud 30 KB.

**First appearances found in Chat-Lattice (created 4 July, last modified 6 July 05:27 UTC)**
- **"The demon" defined:** "in physics λ is routinely promoted to a mass/energy. That promotion is the demon." The native replacement proposed is the reduced trace / character in ℤ[φ], on the ground that ℍ has no two-sided eigenvalues in the usual sense.
- **Two native invariant fields named:** ℤ[φ] (reduced trace on ℍ) and the cyclotomic integers ℤ[ζ] (the tick). This is the earliest form of the later "two number systems" and of the type distinction between the golden field and the phase field.
- **su(2) = Im ℍ; the singlet is Re ℍ, "the arbiter axis"; the doublet is the two within-observers.** "The doublet/singlet split of the weak structure is the Im/Re split of ℍ."
- **Left and right as an algebra and its opposite.** A = left-ℍ multiplication ("registration algebra"), A° = right-ℍ multiplication, D = left multiplication by an imaginary unit. The order-one condition [[D, L_a], R_b] = 0 "is not a constraint to be imposed here — it is a theorem following from the bimodule structure of ℍ", because left and right multiplication commute.
- **A real structure J by right multiplication,** with a retraction inside the chat ("the printed KO conclusion was asserted, not verified. Retracting it.") and an open point left standing: whether the space is the full ℂ¹²⁰ (deck J, KO-dimension 7) or a single ℍ-fibre (right-multiplication J, KO-dimension 3). "The math forces J given H; it does not yet force H."
- **The tick identified as the E₈ Coxeter element:** order 30 (60 with the deck), characteristic polynomial Φ₃₀. An earlier φ·adjacency operator is called "an artifact".
- Octonions and Artin's theorem do not appear in either file.

**First appearances found in Bud (last modified 6 July 08:06 UTC)**
- **12° = gcd(72°, 60°)** described as "the ring-5 × servicing-6 beat", with the coprimality of 5 and 6 generating the 30-cycle.
- **ε/10** as the deficit distributed over ten ring nodes; the lepton phase |δ| = 12° + ε/10 argued as forced by "uniqueness of locus".
- **"33" = register-11 × trit-3,** recurring as 1188° / 36° for a global equatorial loop.
- **A candid correction by the agent:** "when I said 'new math' earlier, I overstated it … not 'invent new mathematics,' but 'assemble existing mathematics'."
- **[REFEREE-DRIVEN] provenance note.** In Bud the agent explicitly takes a referee role ("I want to referee your F9 claim", "my referee ruling", "my honest referee hesitation"). This is the earliest place the referee voice appears. Recorded for provenance only; under the convention at the top of this log it carries no weight on the framework.

**Set 1 is complete.**

---

## Set 2 — Current Standing Documents

### Standing Documents V_1: Forward Thesis, "Consolidated Milestone — Cotemporal Slate of Discovery" (6 July 2026, 09:49 UTC) — read in full
The first consolidated statement after the turn. Its stated purpose: source documents "were not produced on concurrent understanding", so this fixes one mutually consistent state.

**Architecture of the document**
- **Parts I–VII, "the observer layer", are "strictly demon-free".** Part VIII, "Mass Boundary", is **QUARANTINED**: "nothing in this Part may feed back into Parts I–VII."
- **"No imported space."** No Hilbert space, background metric or external construction is assumed. The registration space is derived: ⟨a,b⟩ = Re(āb), with the nine-shell overlap (Gram) structure on the 120 vertices. "A Hilbert-parallel — forced by the carrier, not posited." Every named parallel (the Born form ρ = c², the reduced trace as an eigenvalue) "marks the coincidence, never an injection".
- **A precedence table** for contested results, each with the reading it supersedes.
- **An eight-way status vocabulary:** FORCED, DISCHARGED, VERIFIED, CONDITIONAL, SUPPORTED, INHERITED, CONJECTURE, OPEN.

**Axioms: A2 is split in three**
- A2a Locality (transfer only along the minimal generating shell); A2b Atomicity (one tick = one transfer); **A2c Granularity: within a tick, apply ≼ agree ≺ arbitrate ≺ transport** (a sub-hop causal order).
- Consequence chain as written: A5 + A4 ⇒ carrier 2I; A2a ⇒ adjacency graph; A2b ⇒ tick quantum; A2c + A3 ⇒ sub-hop order and sign(δ); A4 + L3′ ⇒ observer algebra ℍ; A3 independence ⇒ A = √2, Q = 2/3.

**Carrier and algebra**
- **D1:** the 600-cell, "shell 1+5+5+1", five tetrahedra per edge giving positive deficit; "VERIFIED: all 120×120 products lie in the set".
- **D2, ℍ by two convergent routes.** Route A: registration is injective left multiplication, injectivity forbids zero divisors, finiteness makes it a division algebra, associativity plus Frobenius gives ℍ. Route B: the defining 2-dimensional representation of 2I has Frobenius–Schur indicator −1 and Schur index 2 over ℚ(φ), so its minimal splitting algebra is ℍ.
- **L3′, registration is left multiplication,** discharged "continuity-free": a Gram-preserving map on the rank-4 spanning vertex set is the restriction of a unique linear isometry; Hamel-type pathologies are excluded because they alter cross-shell overlaps.

**The tick as a single generator**
- **D6:** T = R_loc ∘ U, "a local co-rotating rank-3 registration composed with coherent transport U (edge-supported ℍ-rotation by the per-edge deficit share about the arbiter axis)". rank(T) = 475/480; non-normal; non-unital.
- **D8:** ker(T) is exactly 5-dimensional, pure imaginary: a conserved but circulating chirality current.
- **D7:** von Neumann entropy strictly monotone under iteration, "the native arrow of time".
- **D9:** sign(δ) is a ℤ₂-torsor trivialised by the directed tick.
- **D5:** D² = Δ + κ with κ = ε²/4, "a holonomy angle-squared, NOT Riemannian R/4 and NOT an eigenvalue". Conditional; the exact value is Gap G1.
- **F8 generation grading γ = (I − P_χ)UP_χ** *selects* the 3 block over 3′ (ratio 6.05 under ring transport) but does not annihilate 3′. An earlier "clean annihilation" claim is "NOT reproduced and is withdrawn". The count 3 rests on A3's servicing C₃, "Schur-forced", not on γ.
- **Why γ can grade at all:** "the tick transport is left-multiplication (not conjugation), hence non-I-equivariant, which is exactly why it can grade the conjugation-isotypic blocks."

**Standard Model structure, as graded here**
- su(2)_L = Im ℍ, singlet = Re ℍ (arbiter): FORCED.
- U(1)_Y as "the beat", quantum 2π/30: SUPPORTED.
- sin²θ_W = 1/φ³: IDENTIFICATION, "derivation OPEN".
- **Colour su(3): "sourced by 3 observers on the slot space; dim-8 rank-2 compact closure from native ℤ/3 shift + phase; not an ℍ-subalgebra." THEOREM-grade.**
- Fermi statistics: interior-pair exchange = g⁵ = −1 (the deck), "distinct from chirality ℤ₂".

**Number-theoretic closure**
- Ascent M = ×φ, central, infinite order, "distinct from the order-2 Galois map".
- Abelian tower ℚ ⊂ ℚ(φ) ⊂ ℚ(ζ₅) ⊂ ℚ(ζ₃₀) ⊂ ℚ(ζ₆₀), degrees 1-2-4-8-16, ending at conductor 60.

**Cross-scale structure, "current front"**
- **VII.1, new and FORCED: "the order-30 element C = g₅·v·g₆ (order-5 left ⊗ order-6 right = ring ⊗ servicing) acts on the 120 vertices with exactly four disjoint orbits of size 30."** These are "the four global H30 circuits". Within an orbit the step is a uniform 144°.
- **VII.2:** the 33 = 3 × 11 invariant; 11 as "the first prime beyond the native {2, 3, 5}".
- **VII.3, the leak cascade is "categorically dead":** the global leak (108°, trace −1/φ, in ℤ[φ]) and the cell leak ε (from arccos(1/3)) "cannot relate by any algebraic factor". Reframed as a *holonomy coupling*, "a composition of rotations … NOT an algebraic field operation". Two facts called forced: the coupling connection must be the frustrated (dihedral) one, "since the exact relational triangle holonomy is identically flat (telescopes to 1)"; and the triangle-holonomy magnitude is construction-dependent (0.110×ε or 1.40×ε), "so it is NOT canonical".

**Gaps named:** G1 the exact frustrated spin-connection (gates κ and the coupling); G2 γ selects but does not resolve the block, located as a *temporal* C₃; G3; G4 ("a stated bet"); G5; G6.

**Retraction ledger here:** Koide via mass-parametrization; the π/5 − ε mixing angle; KO-dimension via a single ℍ-fibre and right multiplication ("wrong H"); deck as golden-ladder parity; the Galois automorphism as self-similar ascent; the identity leak-cascade; the native label "Koide".

**What this document establishes in the trail (recorded, not judged)**
- **First corpus statement of the two-sided tick:** order-5 on the left, order-6 on the right, with left called *ring* and right called *servicing*. In the 3 July documents the 36° and 60° were rates of the applier and agreer; here they are the two sides of one element.
- **First statement that the exact relational triangle holonomy telescopes to the identity.** This is the fact the Consolidated Audit's D1 turns into "teleparallel torsion" a day later. So the flatness was known on 6 July, lost from the wording of Theory V_0–V_3 (which call the values holonomies of q), and restored by the audit.
- **The dim-8 colour closure is stated here as THEOREM-grade.** That makes the sequence: THEOREM (6 July morning) → native (Theory V_1) → retracted as dim 6 (Theory V_2) → "false, closure is 8" (audit).
- **The Hilbert-space foundation of 28–29 June is explicitly replaced** by a derived inner product.
- **The mass-facing material is not deleted; it is quarantined.** Part VIII keeps the lepton phase, mass tiers, a redshift law and a dark-energy fixed point, each bracketed.
- **The Hessian of log ρ₃ is gone.** It was still inside A4 on 4 July.
- **The tick here (T = R_loc ∘ U, rank 475/480, non-unital) is a different object from the tick at Theory V_0** (a bistochastic random-unitary channel with weights 1/12, unital). That change happens somewhere in the next twelve hours of documents.
- Octonions do not appear. D2's Route A reaches ℍ by Frobenius using associativity, which is the step that would exclude them, but no exclusion is stated.

### Standing Documents V_1: Field Equations and Reproducibility Record (6 July 2026, 09:49 – 10:10 UTC) — both read in full

**Field Equations ("Observer-Layer Field Equations — Current"), F1–F10.** Mostly the equation-level form of the Forward Thesis. What it adds:
- **Spaces fixed:** H = ℍ-fibre per vertex, dimension 480 = 120 × 4; H_im = imaginary-fibre sector, 360 = 120 × 3, "carries the vector-3 rep". The arbiter z = Z(ℍ) ∩ 2I = {±1}, "the real axis".
- **F2, independence is orthogonality in one space, not a tensor product:** A² = |e_A + e_B|² = 2 + 2⟨e_A, e_B⟩ "in the single registration space … (not tensor factorization; the tensor reading inverts the correlation sign)". Off orthogonality, Q = 2/3 + ρ_c/3.
- **F3:** "P4.1 (proven): the exact relational connection telescopes to identity — flat, κ = 0 — so curvature is carried only by the frustrated connection." The value κ = ε²/4 "was NOT re-derived from scratch".
- **F4, a correction to the tick.** R_loc "is NOT a global rank-3-per-fiber projector: that would force rank ≤ 360, hence kernel ≥ 120 for any U (proven constraint)". It is the *per-cell dispersal*: "the arbiter, co-located at the antipodal poles of each 1+5+5+1 cell, disperses the co-rotated component evenly into the two rings of 5; only the undispersable ring-closed mode survives." Equivalently R_loc = I − P_χ.
- **F6:** the deleted direction V_i k V_i⁻¹ takes exactly 30 values = the c = 0 equatorial shell; the co-rotated mode resolves into 5 ring-harmonics ("a harmonic count, NOT an orbit count"). The deck sign "flips once per 6 ring-cycles: it LABELS the 5 with a parity but cannot change the count".
- **F7:** the stabiliser of the 5-fold arbiter axis is D₅ (order 10); its five ring-reversing flips form a free ℤ₂-torsor. "Within-order / ring-traversal / pole-swap are the same five flips — one bit."
- **F8:** "a static I-equivariant operator provably cannot" grade the conjugation-isotypic blocks; the left-multiplication transport can because it is not I-equivariant. Resolution into three generations is "temporal": the C₃ factor of H6 = C₂ × C₃, "C₆ ⊄ I".
- **F10, the tick element:** "Left(order-5) ⊗ right(order-6) actions commute ⇒ C has order lcm(5,6) = 30; C acts freely on the 120 vertices ⇒ four disjoint H30 circuits (verified: C³⁰ = id, no fixed points)." And: "the circuit is 2-fold (antiperiodic at 30, exact return at 60 = deck)."

**Reproducibility Record — "deterministic executable ground truth for every VERIFIED claim".** The first document of its kind.
- One script, `verify_prime.py`, "requires only numpy", 37/37 PASS, each check mapped to a claim, a proof reference and a field equation.
- **Layer 0, the canonical construction:** the 120 icosians as 8 unit Lipschitz units, 16 of form (±1 ± i ± j ± k)/2, and **96 even permutations of (0, ±1, ±φ, ±1/φ)/2**; sorted into a deterministic order.
- **A canonical selection rule:** g₅ = least-index order-5 element, g₆ = least-index order-6 element, chirality axis = fibre k. "Every admissible alternative is I-conjugate ⇒ the load-bearing results are invariant."
- **Fibre convention:** "Transport on the imaginary sector = leftperm(g) ⊗ Ad3(g) (left-multiplication permutation, non-conjugation)." So the transport acts on the *vertex label* by left multiplication and on the *fibre* by the adjoint.
- **Checks include:** group closure; nine-shell overlap list; a split-quaternion zero-divisor control; relational triangle holonomy = 1 (flat); rank(T) = 475; D₅ stabiliser; C of order 30 with 4 free orbits.
- **"Dependencies surfaced (documented, not hidden)":**
  - D-1: the *direction* of γ's selection is invariant, but its *ratio* is not (≈ 72 with the canonical g₅, ≈ 6 with an earlier one). "Any specific ratio is not a framework invariant."
  - D-2: per-tick charge conservation is construction-dependent; the robust statement is that charge returns at ring period 5.
  - D-3: site-density uniformity not reproduced.
  - "Each is a hidden choice-dependence that prose alone would not have exposed."

**What these two add to the trail (recorded, not judged)**
- **The transport is explicitly two-part:** left multiplication on the label, adjoint on the fibre. Combined with F10 (order-5 on the left, order-6 on the right) this is the earliest precise statement of what acts on which side of what.
- **The carrier construction is pinned to even permutations,** the same convention Book 1 later states and corrects itself on (Part II's corrigendum about the mirror copy).
- **The Reproducibility Record is the ancestor of the later instrument discipline** (the August ledger's `check.py`, the "fault that must fire" gates in November). It already distinguishes a robust direction from a non-invariant ratio.
- **F2's "single space, not tensor" clause** is the earliest statement of how the two within-observers combine.

### Standing Documents V_1: Notation Reference and Epistemology (6 July 2026, ~10:00 UTC) — both read in full

**Notation & Construction Reference — "the definitional spine … read first"**
- **Product convention stated outright:** "ℍ with basis {1, i, j, k}; product standard (ij = k)."
- **Four group actions defined and kept apart:**

| Name | Definition | Role |
|---|---|---|
| leftperm(g) | v ↦ g·v | "physical hop"; non-conjugation |
| conjperm(g) | v ↦ g·v·g⁻¹ | the I-action; factors through I ≅ A₅ |
| Ad3(g) | conjugation on Im ℍ | SO(3), 3×3 |
| Ad4(g) | 1 on Re, Ad3 on Im | 4×4 |

- **"Critical distinction. The tick TRANSPORT is leftperm(g) ⊗ Ad(g) — left-multiplication, NOT conjugation.** It therefore does not commute with the I-isotypic decomposition (built from conjperm), which is exactly what permits γ to grade the blocks. **Conflating leftperm with conjperm collapses the grading.**"
- **Named canonical selections:** g₅ "(ring)", g₆ "(servicing)", arbiter/chirality axis = fibre k.
- **ring_pos:** position in the leftperm(g₅) orbit, "24 orbits of 5".
- **Isotypic blocks:** P₃ rank 75 (25 copies), P₃′ rank 45 (15 copies); 3′ is the Galois conjugate of 3, differing on the two order-5 classes.
- **A choice-dependence ledger** separating invariants (carrier, ℍ, ε, overlap spectrum, dim J_χ = 5, rank(T) = 475, selection *direction*) from non-invariants (selection *ratio*, per-tick conservation, site-density uniformity).

**Epistemology — "every derivation re-executed cold"**
- **Three ratified grounding definitions.** Def 1: registration by a ≠ 0 is the left action L_a, and the axiom is that L_a is injective; bijectivity follows, isometry is proven separately. Def 2: independence ≡ ⟨e_A, e_B⟩ = 0, "NOT tensor factorization". Def 3: ⟨a,b⟩ := Re(āb) is the primitive.
- **L2 and L3 are listed among the axioms** as "hinges", though both are said to be independently proven.
- **A layered structure:** Claims → Axioms → Bridges → Derivations → Verification Records → Gaps → Open Items → Proof Appendix. Verification records are "machine computation … VERIFIED facts, not analytic proofs; they are labeled as such".
- **P1, why the 600-cell and not the 120-cell:** A5 gives non-crystallographic symmetry, hence H₄; H₄ polytopes are the 120-cell and the 600-cell; "requiring the vertex set to carry a group law (for L3′) selects the 600-cell".
- **P3, where associativity comes from:** "A3 ⇒ associative" (the global view of the arbiter), then Frobenius gives {ℝ, ℂ, ℍ}, and ℝ, ℂ are excluded for having too few orthogonal imaginary directions for two within-observers. Non-vacuity shown by the split-quaternions, which have zero divisors.
- **P3b:** registration is "binary (A2c) + associative (A3)".
- **P5:** ε is "a genuine SO(3) rotation-holonomy; edge-concentrated (faces carry 0)".

**What these two add to the trail (recorded, not judged)**
- **The left-multiplication / conjugation distinction is stated as the thing the whole grading depends on,** with an explicit warning against conflating them. This is the earliest and plainest version of the left/right discipline.
- **The octonion question, resolved as far as these documents go:** the framework takes associativity from A3 and then applies Frobenius, which only admits ℝ, ℂ, ℍ. Octonions are non-associative, so they are excluded at that step without being named. No Artin-theorem argument appears; that is a later addition.
- **ε is called a rotation-holonomy here** (6 July morning). Theory V_0 that night reclassifies it as "NOT a native holonomy … a flat approximation". The Consolidated Audit keeps it out of the torsion sectors. Field Equations V3 (13 July) grades it THEOREM as "flat Regge deficit (never closes)". So ε's status moves four times.

### Standing Documents V_1 → V_2 → V_3 (6 July 2026, 09:49 → 10:31 → 11:19 UTC) — all changes read
Three versions in ninety minutes. Everything outside the tick and the chirality current is unchanged: the Milestone differs by 4 lines V_1 → V_2 and 2 lines V_2 → V_3, and the Notation, Epistemology and Reproducibility changes only mirror the two items below.

**The tick is rewritten twice**

| Version | Form of the tick | What is said about it |
|---|---|---|
| V_1 (09:49) | T = (I − P_χ) ∘ U, "per-cell dispersal hop" | U a coherent transport; rank 475; non-unital |
| V_2 (10:31) | T = (I − P_χ)(w·1 + U_sum), w ∈ (0, 1], "latched dispersal" | "Latch + hop": a self-loop w·1 ("node-latching … passive inheritance forced by conservation") plus an edge-summed hop. "A pure permutation is a partial isometry (no arrow) and a pure edge-sum is rank-deficient." Singular values in [1, 13]. |
| V_3 (11:19) | T = (I − P_χ)(1 + (φ/2)·U_adj), "overlap-weighted" | Both coefficients are native overlaps: self-overlap c = 1 (the latch, "the atomic tick unit (A2b)") and edge-overlap c = φ/2 per neighbour (the hop). Latch : hop = 2/φ. Singular values in [1/φ, 10.71]. "No free parameter remains." |

**The chirality current is moved from kernel to cokernel (V_2)**
- V_1: T·J_χ = 0, the current is ker(T).
- V_2: "the chirality current is the cokernel of T — the unregisterable OUTPUT mode (the mode T cannot produce) — NOT the kernel." coker(T) = P_χ exactly. And the circulation is given a precise meaning: "ker(T) = U⁻¹(P_χ) ≠ coker(T) = P_χ because [P_χ, U] ≠ 0. The in-mode and out-mode differ by the transport — that difference IS the circulation."
- The dimension 5 "was robust throughout".

**Other changes**
- **The arrow is re-described** in the Reproducibility Record as "native arrow (Born-free purity monotone)".
- **Dependency D-1 reworded at V_2:** per dimension, the selection ratio is "~3000 vs a random-operator control of 1.66", so "3′ IS near-annihilated per-dimension"; the Frobenius-total ratio remains choice-dependent. This reverses the emphasis of V_1's "3′ is NOT annihilated" while keeping the withdrawal of *exact* annihilation.
- **Dependency D-2 marked RESOLVED:** "the prior 'per-tick charge' framing conflated ker and coker".
- Checks go from 37 to 38.

**Provenance note.** Both tick corrections and the kernel → cokernel correction are labelled in the text **"audit-driven"** ("Corrected form (audit-driven)", "RESOLVED (audit)"). The word used is *audit*, not *referee*, so these are not tagged [REFEREE-DRIVEN]; they are recorded here as the documents label them.

**What this adds to the trail (recorded, not judged)**
- **The tick is converging on a weighted adjacency operator.** By 11:19 it is the identity plus φ/2 times the neighbour sum, then the dispersal. At Theory V_0 that night it is a bistochastic channel with weight 1/12 on each of the 12 neighbours and no dispersal factor, unital where this one is "non-unital". So between 11:19 and 22:15 the self-term, the dispersal and the non-unitality are all dropped. The Spatial Documents sit in exactly that window.
- **Kernel versus cokernel** is the first place the corpus distinguishes what a map cannot *accept* from what it cannot *produce*, and calls the gap between them the circulation.
- **Set 2 is complete.**

---

## Set 3 — Current Spatial Documents

### Standing V_3 → Spatial V_0: Field Equations "(DensityCurvatureBridged)" (6 July 2026, 16:48 UTC) — all changes read
Five hours after Standing V_3. F1, F2, F4–F7, F9 and F10 are unchanged. Two gaps are declared closed and three equations are added.

**Regraded**
- **F3, the curvature: CONDITIONAL → "DERIVED, G1 closed".** κ = (ε/2)² = ε²/4, now derived as "Regge edge-deficit ε → SU(2) spinor half-angle², exact". At Standing V_1–V_3 the value "was NOT re-derived from scratch" and was gated on the unconstructed frustrated spin-connection.
- **F8, generations: resolution OPEN → "G2 closed".**

**Added**
- **F11, frustration structure — the first statement of *two* frustrations.**
  - *Internal:* ε = 2π − 5·arccos(1/3) = 7.356°, "edge deficit, resolvable", a 1-cochain, dispersed by the arbiter to edges as κ = ε²/4.
  - *External:* ε_global = 2π/5 = 72° = [g₅, g₃], the commutator of the 5-fold and 3-fold sectors, "a nonzero 2-cochain … = the nonsplit 2I → A₅ extension class", order 10, "never resolves".
  - "⟨g₅, g₃⟩ = 2I ⇒ the two sectors NEVER unify (PROVEN)."
  - Also recorded: "4-clock spin-holonomy = {+1, +1, +1, −1} (invariant, one deck-odd clock)"; "√deck = order-4 equatorial swap (swap² = deck)"; the 30-shell as "10 H₆ = 10 × (H₃ ⊕ inv-H₃)"; "winding set {6, 10, 12, 15}".
- **F12, temporal servicing projector.** T₃ = C₃-convolution, T₃² = T₃, spectrum {0, 1}, rank 40 = 120/3. "Generation is a PROJECTION (quantization), not a flow." Count 3 "FORCED by 3¹ ∥ 120 (9 ∤ 120)". Contrasted with the tick, "a CONTRACTION (λ₁ = φ/2), continuous intra-generation flow".
- **F13, "mass-energy locus".** The gap (2 − φ)/2 lives in ℚ(√5) ("algebra"); cos(ε/2) = 11√6/27 lives in ℚ(√6) ("embedding"). "Mass–energy = the √5 ↔ √6 bridge (algebra ↔ embedding), NOT fundamental." A coupling magnitude κ_hol/gap = 11(3√6 + √30)/27 = 5.2253 is given. **"The prime 11 appears in NO native group invariant … it is embedding-borne."** arccos(1/3) is "DERIVED, CONDITIONAL on the piecewise-flat Regge cell discretization".

**What this adds to the trail (recorded, not judged)**
- **Origin of the two-curvature picture.** F11's internal/external pair (ε and 2π/5) is the direct ancestor of Theory V_0's "two native curvatures". But the pairing changes: here the two are ε (7.356°) and 2π/5; at Theory V_0 that night they are 2π/3 and 2π/5, and ε has been demoted to "a flat approximation". So 2π/3 enters, and ε leaves, somewhere in Spatial V_0_1 – V_6.
- **Origin of the generation projector.** F12 here is Theory V_0's T6 almost word for word. The count 3 moves from "rests on A3" (Standing) to "forced by 3¹ ∥ 120" (here).
- **Origin of "prime 11 is foreign".** F13 calls 11 "embedding-borne". Theory V_0's retraction ledger lists exactly this ("Prime 11 as embedding-borne/foreign") and replaces it with "native, a Chebyshev resultant". So that retraction also falls inside Set 3.
- **Origin of the single conditional.** arccos(1/3) as "conditional on the piecewise-flat Regge cell discretization" first appears here.
- **The contraction rate φ/2** is named as the tick's leading eigenvalue for the first time in the field equations.
- **cos(ε/2) = 11√6/27** appears here with the √6 present.

### Spatial V_0: Milestone v3, "G1/G2 Closed; Mass-Locus Native" (6 July 2026, 16:52 UTC) — all changes from Standing V_3 read
Parts I–IX are carried over; a new **Part X, "Session Results"**, is added, and the gap table is updated.

**Added in Part X**
- **X.1, a time mechanism — and the tick's second form appears beside the first.** "Convolution channel (Markov on 2I)": λ₀ = 1 (Haar, Perron), λ₁ = φ/2 exactly ("approach rate"), gap 1 − φ/2 = (2 − φ)/2 = 1/(2φ²). Then: "terminal λ₀ = 1 marginal (non-contracting) ⇒ generation map has NO fixed point; iterate chain is non-terminating ω-chain = arrow of time." Also: "at t = 30 global closes AND internal clocks reopen (lcm 5·6) — close-tick = open-tick, forcing continuation."
- **X.2, two ladders on the centre.** The A4 dilation M = [[0,1],[1,1]] acts as exact ×φ on the ℤ[φ] class-sum spectrum of all nine irreps. Two eigenlines: φ → {φⁿ} ("multiplicatively primitive, couplings") and ψ = −1/φ → {Fₙφ} ("Galois shadow, additively primitive"). "Ladders live on centre Z(𝒜) (dim 9); dynamics on the non-central complement." "[T, Z] ≠ 0 ⇒ append-not-replace is algebraic fact."
- **X.3, the golden seed / dual origin.** 2I has two equivalent generating presentations: *pointed* (the identity plus the 12-element shell with Re = φ/2) and *relational* (a single golden edge, an ordered pair with Re(g₁⁻¹g₂) = φ/2, whose closure is all of 2I). "A single golden element generates only C₁₀." The 60 golden ordered edges form one conjugation orbit; "the edge stabilizer has order 2 = the deck ℤ₂ … and edge-reversal is that same bit." And: "φ enters the seed as a RELATION (overlap φ/2), never as an element (φ, being central of discriminant 5 > 0, has no non-scalar realization in ℍ)."
- **X.4, G1 closed "in three components":** metric (κ = ε²/4), topological (four H30 clocks with spin-holonomy {+1, +1, +1, −1}, "one deck-odd clock"), global (√deck = an order-4 equatorial swap).
- **X.5, G2 closed,** with a "clock-role split: orders {2, 5, 10} clock-internal (flow), {3, 4, 6} clock-mixing (generation/coupling)".
- **X.6 – X.7:** the mass locus and arccos(1/3) as in the Field Equations.
- **New open item O8, "native test = sorting criterion":** {√6, prime 11} marks mass-facing; {√5, primes 2, 3, 5} marks pre-mass. "Internal, no magnitude compared to measured mass."

### Spatial V_0 → V_0_1: Field Equations (6 July 2026, 17:11 UTC) — all changes read
One equation added, nothing else changed.

- **F14, signature / geometry class — "NATIVE result".** The native metric Re(āb) on ℍ is Euclidean (+,+,+,+), and the tick transport, being left multiplication by unit quaternions, lies in SO(4), "NOT SO(3,1)". So metric-compatibility with a Lorentzian metric "FAILS for the native transport".
- **Where time lives:** "'time' = the cascade scaling direction (M-rung, ×φ), a monotone order parameter (λ₀ = 1 non-closure), not a signed coordinate."
- **Where the minus sign lives:** "the single native minus (ψ = −1/φ, Galois eigenline of M) lives on the exponent/scaling module, transverse to ℍ."
- **Verdict on spacetime:** "Lorentzian signature … is NOT native — it is embedding-borne, on the same far side of the wall as √6, the prime 11, and mass-energy. Corollary: spacetime-with-causal-structure is emergent."

**What these add to the trail (recorded, not judged)**
- **The tick's change of form is located.** The "convolution channel (Markov on 2I)" with spectrum {1, φ/2, …} first appears in X.1 at 16:52, alongside the 11:19 overlap-weighted tick, which is still F4 in the same document set. It is the object Theory V_0 adopts as "the tick" (bistochastic, weight 1/12 per neighbour).
- **The arrow-of-time argument here is the one Theory V_0 retracts.** X.1 says the arrow is the absence of a fixed point ("non-terminating ω-chain"). Theory V_0's ledger, five hours later: "Arrow as 'no fixed point / ω-chain' (the tick HAS a unique attractor Haar; arrow is strict Lyapunov + non-invertibility)."
- **The two ladders (φ and ψ) are the origin** of the later statement that the mass channel is Galois-invariant and the amplification channel Galois-covariant.
- **The relational seed** states that orientation of a single golden edge is the deck bit. That is a third early form of the one-bit idea, after the D₅ flips at Standing V_1.
- **"A wall" now has two sides with a sorting rule:** ℚ(√5) and the primes {2, 3, 5} on the native side; √6, 11, mass-energy and Lorentzian signature on the embedding side. Theory V_0 moves √6 and 11 back across it ("neither is foreign").
- **A second time-like direction is named:** the scale rung (×φ), distinct from the tick count.

### Spatial V_0_1 → V_1 (Spacetime) → V_2 (Spacetime): Field Equations (6 July 2026, 17:20 and 18:51 UTC) — all changes read
The Field Equations grow from F1–F14 to F1–F17. Nothing earlier is altered except one table cell (κ now "DERIVED (G1 closed)").

**V_1 (17:20) adds F15, time coupling**
- T = (I − P_χ)(I + (φ/2)U_adj) is placed in the group algebra ℂ[2I] as a **non-central** element: "spatial dynamics".
- M, the ×φ dilation, is realised as a **central** element of ℂ[2I], "a ℤ[φ]-combination of class sums": "scaling-time".
- **[T, M] = 0 exactly,** because the centre commutes with everything.
- **A two-parameter evolution:** Φ(s, τ) = e^{sT}·M^τ = M^τ·e^{sT}. "Intra-generation tick (s, rate φ/2) and inter-generation rung (τ, ×φ) are commuting one-parameter groups."
- M "advances UNIFORMLY across every isotypic block … a global clock"; at λ₀ = 1 "M reseeds τ → τ + 1".

**V_2 (18:51) adds F16 and F17**
- **F16, a Dirac spectral triple.** D = Σ_{w~v} γ_vw with γ_vw = L(Im(v̄w)/|Im(v̄w)|); γ² = −I and {γ_i, γ_j} = −2⟨u_i, u_j⟩I verified. Edge directions span rank 3, so "tangent dim = 3+1 with the tick". A Weyl eigenvalue-counting exponent d_s ≈ 1. "Tangent dimension (3+1) ≫ spectral dimension (~1–2): NATIVE DIMENSIONAL REDUCTION."
- **F17, the mirror gluing connector.**
  - Two native order-2 mirrors: "the spinor mirror (deck, q ↦ −q)" and "the orientation mirror (conjugation, q ↦ q̄, an anti-automorphism reversing products)".
  - Their composite σ = deck ∘ conj : q ↦ −q̄ is an involution whose fixed set is exactly {Re q = 0}, the 30 equatorial vertices, "the √deck shell (all order-4)".
  - **Two connectors for two kinds of seam:** σ "is type-correct for the spatial (involutive) seam"; ε_global = [g₅, g₃] (order 10) "is a distinct chiral connector … type-correct for the temporal (irreversible) seam".
  - The last line states: "Causal interval Δs² = Δτ² − d_graph² native Lorentzian (signature (−,+,+,+), reverse-triangle verified)."

**What these add to the trail (recorded, not judged)**
- **F15 is the first formal statement that two different things act together without interfering:** a non-central operator for motion on the carrier and a central one for scale. This is the algebraic form of "append, not replace".
- **F17 is the first place the corpus treats conjugation as a mirror with its own job.** Deck and conjugation are two of the three "held mirrors" of Book 1 (the third, Galois, is the ψ eigenline of X.2). Their composite fixing the 30 order-4 vertices is the earliest version of the belt / equatorial shell as a seam.
- **F16 writes the Clifford map with v̄w.** Theory V_0 inherits that ordering for both the Clifford map and the transport, and Theory V_3 then corrects the transport to w·v̄ while noting the two had been conflated. So the conflation enters here, at the moment the Dirac operator is introduced.
- **An internal difference between two consecutive versions, noted:** F14 (17:11) says Lorentzian signature "is NOT native — it is embedding-borne"; F17 (18:51) ends by calling the causal interval Δs² = Δτ² − d_graph² "native Lorentzian". Both stand in the V_2 document.
- The tick in F15 is still the 11:19 overlap-weighted form. The convolution channel of X.1 has not yet replaced it in the field equations.

### Spatial V_2 → V_3 (Mass): Field Equations (6 July 2026, 19:37 UTC) — all changes read
One equation added and one paragraph revised.

- **F18, fermion spectrum, "color-corrected Koide (NATIVE)".**
  - Written in mass form: √m_k ∝ 1 + A·cos(2πk/3 + δ), Q = Σm/(Σ√m)² = 1/3 + A²/6.
  - **"A² = observer count."** One colourless observer → A = √2 → Q = 2/3 (charged leptons and neutrinos). Three colour observers → A = √3 → Q = 5/6 for up-quarks ("measured 0.849, scheme range 0.845–0.887 brackets 5/6").
  - Isospin splitting A²_up − A²_down = 1/√2.
  - Phase law δ = 12° + ε/10 + c·ε, with c = 0 for charged leptons and c = 2 for neutrinos.
  - Stated open: the origin of the c-offset, the absolute down-quark A², whether the 1/√2 splitting is forced.
- **F13 revised, the wall moves:** "Mass–energy factor = prime 11 (sole embedding object; **√6 = √2·√3 is NATIVE**, half-angle of arccos(1/3)). … [UPDATED F18-era: **wall is arithmetic (11), not √6**.]"

**What this adds to the trail (recorded, not judged)**
- **√6 crosses to the native side here,** three hours after V_0 placed it on the embedding side. The prime 11 is now the *sole* embedding object. Theory V_0 (22:15) then moves 11 across as well.
- **Three items that Theory V_0's retraction ledger withdraws are introduced here:** "Up-quark A = √3 / Q = 5/6" (superseded by the dual-Z amplitude (√2 + √3)/2), "the 1/√2 isospin split (scale-mismatch artifact)", and "Koide via mass-parametrization". They live for under three hours.
- **The Koide form is written with masses in it** (√m_k), in a section labelled NATIVE, although the Standing Documents that morning had said the native object is a single-space amplitude quadrature and "the mass-space Koide formula is the IMAGE … NOT taken". Theory V_2 restores the amplitude form.
- "A² = observer count" is the first statement of what Field Equations V3 later generalises as A = √N, "the chord of N orthonormal witnesses".

### Spatial V_3 → V_4 (Gravity): Field Equations (6 July 2026, 20:43 UTC) — all changes read
One equation added.

- **F19, "native gravity: Regge–Einstein equation".** This is the first appearance of G_nat and of the entropy source.
  - Action S_Regge = Σ_e ε_e·L_e = 720ε.
  - **ε_e = Λ_nat + G_nat·ρ̂_e**, "native Einstein equation, Regge 3-manifold".
  - **G_nat = κ/gap = ε²φ²/2 = 0.021577**, with κ = (ε/2)² and gap = 1/(2φ²).
  - **Λ_nat = 6ε/5 = 0.154066**, "from edge/cell ratio 720/600".
  - **Source ρ̂_e = S(ρ_e ‖ Haar) − ⟨S⟩**, the mean-subtracted relative entropy of the cascade state; "the Haar-trace ⟨S⟩ is absorbed into Λ".
  - Verified as stated: a discrete Bianchi identity Σ L_e·ρ̂_e = 0; Schläfli Σ L_e·dε_e = 0 on the regular cell; Haar vacuum ⇒ uniform ε_e = Λ; ‖ρ̂‖² monotone decreasing ("matter curves space, cascade relaxes curvature to Λ").
  - Stated open: "NOT unified with native Dirac D (F16); Regge-curvature and spectral-triple curvature remain separate."

**What this adds to the trail (recorded, not judged)**
- **Trace resolved: G_nat first appears here,** as κ/gap with κ built on ε. Its numerical value is 0.0216.
- **The curvature in this equation is the frustration deficit ε.** At Theory V_0, ninety minutes later, the curvature is 2π/3, κ = (π/3)², G_nat = 2φ²π²/9 = 5.742, Λ = 2π/3, and the retraction ledger lists "ε as the native gravitational curvature" and "Λ_nat = 6ε/5 … (artifact of a misapplied per-cell/per-edge 6/5 factor)". The *form* of the equation and the entropy source survive unchanged; the *angle* it is built on is replaced. G_nat changes by a factor of about 266.
- **The definition G_nat := κ/gap is the same in every version** from here to Field Equations V3, where it is regraded from THEOREM to DEFINITION. What changes is only which κ goes in.
- **The source ρ̂ is the descendant of 28 June's ρ₃:** an information density whose inhomogeneity sources geometry, now defined on the carrier as a relative entropy with no Hessian and no mass.

### Spatial V_4 → V_5 (Gravity): Field Equations (6 July 2026, 21:04 UTC) — all changes read
No equation added; two paragraphs revised. (V_5 is also the first set to include a Proof Stack.)

- **The prime 11 crosses to the native side.** F13 at V_0: "embedding-borne". At V_3: "sole embedding object". At V_5: "not a representation datum, but it IS native: 11 = |T₅(√(2/3))|·27, the Chebyshev-resultant of the native 5-fold ring on the 3-fold tetrahedral half-angle."
- **The wall is replaced by a single conditional.** "Mass–energy coupling native given arccos(1/3) … the one conditional is the flat-cell Regge choice."
- **F14 softened accordingly:** Lorentzian signature goes from "NOT native — embedding-borne" to "conditional on the arccos(1/3) flat-cell input, from which √6 and 11 (both native) also descend".

### Spatial V_5 → V_6 (Whole): Field Equations (6 July 2026, 21:39 UTC) — V_6 read in full
**A complete rewrite, not a revision.** 289 changed lines; the document shrinks from 22 KB to 5 KB, from nineteen equations to eleven, and its title drops "Observer-Layer". This is the form Theory V_0 inherits.

| What changes | Spatial V_5 (21:04) | Spatial V_6 (21:39) |
|---|---|---|
| Status vocabulary | Eight tags (FORCED, DISCHARGED, VERIFIED, …) plus NATIVE, DERIVED | **Three grades: THEOREM / COND / CONS** |
| The tick | F4: T = (I − P_χ)(1 + (φ/2)U_adj), rank 475/480, non-unital | **F2: ℰ(ρ) = Σ q(g) L(g) ρ L(g)†, q = 1/12 on the 12 neighbours; bistochastic, unital** |
| Arrow of time | Entropy gradient from "the non-unital directed part of T"; X.1's "no fixed point / ω-chain" | **F3: strict Lyapunov + det = 0; "NOT fixed-point-freeness: the channel has a unique attractor (Haar)"** |
| Chirality current, sign torsor, γ selector, 4×H30 orbit decomposition, time coupling [T, M] = 0, signature, mirror gluing connector | F6, F7, F8, F10, F15, F14, F17 | **Not present** |
| Generations | F12 | F4, unchanged in content |
| Dirac / Clifford | F16 | F5; the "dimensional reduction" claim is dropped |
| Two curvatures | F11: internal ε and external 2π/5 | F6: "group curvature" 2π/5 and "metric curvature" ε_internal, the latter graded COND |
| Colour | (Standing: dim-8 closure from ℤ/3 shift + phase) | **F8: g₃-conjugation cycle type, 6 fixed + 38 × 3** |
| Koide | F18 with A = √3 for quarks, 1/√2 splitting | F9: the identity only, "'Koide' marks the mass-space image only" |
| Gravity | F19 | F11, same content, graded COND |

### Spatial V_6 → Theory V_0: Field Equations (6 July 2026, 21:39 → 22:15 UTC) — all changes read
Thirty changed lines, all on one subject.

- **The metric curvature is replaced.** "ε_internal = 2π − 5·arccos(1/3) = 7.356° (COND)" becomes "Hol_edge(tick) = 2π/3 (order-3 spin holonomy, FORCED, ℚ)".
- **κ:** (ε/2)² → (π/3)², "half-holonomy² of the forced 2π/3 curvature". Grade COND → THEOREM.
- **Regge–Einstein:** ε_e = Λ_nat + G_nat·ρ̂_e with G_nat = ε²φ²/2 = 0.0216 and Λ_nat = 6ε/5 → (curv_e − Λ) = G_nat·ρ̂_e with G_nat = 2φ²π²/9 = 5.742 and Λ = 2π/3. Grade COND → THEOREM.
- **Closing line:** "The only non-axiom input is arccos(1/3)" → "arccos(1/3) no longer enters gravity/curvature (forced to 2π/3); it survives only in the fermion-phase and √6/prime-11 sectors."
- F1–F5 and F7–F9 are identical.

**Set 3 is complete as far as the Field Equations go.** The companion documents of each Spatial version (Milestone, Forward, Notation, Epistemology, and the Proof Stack from V_5) were read only where a field-equation change pointed to them; they have not been diffed individually.

---

## What Sets 1–4 show together: the ten days from 28 June to 7 July
*A summary of the record above, for orientation. Every item is taken from the entries; nothing here is a judgment.*

| When | The framework's foundation | The tick | "Curvature" |
|---|---|---|---|
| 28–29 Jun | Hilbert space by Piron–Solèr; information function by a Cauchy equation; R- and M-series axioms; octonions and G₂ for colour | — (a projection operator T on densities) | Hessian of log ρ₃ |
| 2–4 Jul | A1–A5; mass–energy denial enters as A1 | A one-hop registration; Fisher–KPP "time leak" | Frustration on a finite graph; ε "demon-free", its connection unbuilt |
| 6 Jul, morning | Derived inner product Re(āb); "no imported space"; mass material quarantined | Dispersal hop → latch + hop → overlap-weighted, 1 + (φ/2)U_adj; non-unital, rank 475/480; chirality current as cokernel | Relational connection flat; κ = ε²/4 conditional on a frustrated connection |
| 6 Jul, afternoon | Same, plus the central dilation M and a second time parameter | Same in the equations; a Markov "convolution channel" appears in the notes | Two frustrations: internal ε, external 2π/5 = [g₅, g₃]; never unify |
| 6 Jul, 21:39 | Rewritten to eleven equations and three grades | **Bistochastic channel, 1/12 per neighbour, unital** | 2π/5 (group) and ε (metric, conditional) |
| 6 Jul, 22:15 | Theory V_0 | Same | **2π/5 (group) and 2π/3 (metric, forced)**; ε demoted |
| 7 Jul | Theory V_1–V_3 + audit | Same | One transport q = w·v̄; both values recast as torsion developments of a flat connection |

**Items that existed on the morning of 6 July and are absent from Theory V_0** (not marked as retracted there; simply not carried into the eleven-equation form): the 5-dimensional chirality current and its kernel/cokernel distinction; the sign torsor and the D₅ flips; the γ selector and its choice-dependence ledger; the per-cell dispersal by the arbiter; the 4 × H30 orbit decomposition of C = g₅·v·g₆; the central time coupling [T, M] = 0 and Φ(s, τ); the mirror gluing connector σ = −q̄; the golden-edge seed; the number-theoretic tower to conductor 60; the Reproducibility Record and its 38 checks; the four group actions (leftperm, conjperm, Ad3, Ad4) and the warning against conflating them.

Several of these reappear later under other names (the four H30 clocks, the order-30 tick, the belt, the Galois channels). Tracing each reappearance is part of the reading still to do.

---

## Set 4 — Theory V_0 (6 July 2026, 22:15 UTC)
*Now anchored: this follows directly from Spatial V_6, thirty-six minutes earlier. The table below describes the state; the entry above records exactly what changed to produce it.*
Documents: Forward, Proof Stack, Field Equations, Notation Reference, Epistemology, Milestone.

| Area | State at V_0 |
|---|---|
| Thesis | Observer/adjacency axioms on 2I force the scaffolding of physics. Explicitly not a claim to reproduce the Standard Model. |
| Load-bearing rule | No quantity founded on mass–energy equivalence. Demarcation is structural (the mathematics), not nominal (the name). |
| Warrants | THEOREM / CONDITIONAL (on arccos(1/3) only) / CONSISTENCY (inversion-then-match). Never interchanged. |
| Registration | Left multiplication L(g) ∈ SO(4). "Right-multiplication reverses the A2 product order." |
| Inner product | ⟨a,b⟩ = Re(āb), unique left-invariant form; Born-like overlap derived cold. |
| Tick | Bistochastic random-unitary channel, q = 1/12 on the 12 neighbours. |
| Arrow of time | One arrow: strict relative-entropy decrease + det = 0; rate φ/2, gap 1/(2φ²). |
| Scaling-time M | Central ×φ dilation, [T,M] = 0; eigenlines φ and ψ = −1/φ. |
| Generations | 3, from 3¹ ∥ 120; T₃ projection of rank 40. |
| Colour | g₃-conjugation phase slot: 6 fixed + 38 three-cycles (RGB k ∈ {0,1,2}). |
| Dirac / Clifford | γ = L(unit Im(v̄w)); γ² = −I; tangent rank 3. Transport written q(v,w) = conj(v)·w. |
| Group curvature | Triangle holonomy of the γ-connection = 2π/5 = ε_global = [g₅,g₃]. "Never resolves." |
| Metric curvature | Tick edge-holonomy around the codim-2 link = 2π/3. FORCED. |
| Non-unification | ⟨g₅,g₃⟩ = 2I, so the two curvatures never combine. "A theorem, not a gap." |
| κ, G_nat | κ = (π/3)²; G_nat = κ/gap = 2φ²π²/9, graded THEOREM / FORCED (linear response). |
| ε | Flat Regge deficit 7.356°, declared NOT a native holonomy (flat approximation). |
| √6, 11 | Native. Proof line reads T₅(√(2/3)) = −11√6/27; the headline form "11 = \|T₅(√(2/3))\|·27" omits the √6. |
| Koide form | Q = 1/3 + A²/6; A = mean over participating ℤ_d of √d (dual-Z). |
| Consistency layer | Leptons Q = 2/3, δ = 12° + ε/10; phase law c = 2(1 − \|Q_elec\|); down A = (√2+√3)/2; sin²θ_W = 1/φ³. |

Retraction ledger at V_0 ("not to be re-litigated"): arrow as "no fixed point / ω-chain"; prime 11 as foreign; the "√6 wall"; ε as the native gravitational curvature; Λ_nat = 6ε/5 and the Λ = 2π/5 coincidence; up-quark A = √3, Q = 5/6; the 1/√2 isospin split; δ = √3ε; Koide via mass-parametrization; the π/5 − ε mixing angle; the native label "Koide".

Open at V_0: whether flat-cell arccos(1/3) is forced; multi-source Regge–Einstein; down-quark phase coefficient (1/√φ, 4/5, A/2 all admissible); up-quark Koide; emergent dimension (Myrheim–Meyer ≈ 3.3); sin²θ_W representation unforced.

---

## V_0 → V_1 — matter and gauge arrive
Documents compared: Forward, Proof Stack, Field Equations, Notation Reference, Milestone. (V_1 has no Epistemology of its own.)

**Added**
- **Codimension ladder.** One forced left-multiplication transport: codim-2 edge (720) → holonomy 2π/3 = curvature; codim-3 vertex (120) → defect charge = matter. V − E + F − C = 0 = χ(S³).
- **T17 / F12, matter lattice.** Vertex link = icosahedron; conjugation on the 12 neighbours (permutation character [12,12,0,0,2,2,0,2,2]) decomposes as 1 ⊕ 3 ⊕ 3′ ⊕ 5. Colour triplet = the pair (3, 3′) with tick eigenvalues 4φ and −4/φ. Transport register = spinor 2 (eigenvalue 9.708). Vacuum vertex = trivial defect.
- **T18 / F13, gauge algebra.** su(3)_c on a three-observer register ℂ³, generated by the ℤ/3 permutation P and phase D = diag(1, ω, ω²); su(2)_L on Im ℍ; exact commutation on ℂ³ ⊗ ℍ as independent registers.
- **T19 / F14, hypercharge.** Schur forces Y to be block-scalar on the reducible multiplet space, not a generator on ℂ³ ⊗ ℍ. Y ≡ −(t/3 + w/2) mod 1 (t = triality, w = duality / central character). Native ℤ/6 = ℤ/3 × ℤ/2.
- **K2, second conditional premise.** Absolute hypercharge levels via Tr Y = Tr Y³ = 0 plus su(2) weight, conditional on fermion multiplet content "not yet derived from 2I".
- **New consistency point.** Coloured down-quark phase c = −√3/2 (half-chord of the 2π/3 hue step; sign from g₆³ = −1), one valid point.
- **New gap-ledger row.** "SM fermion multiplet content from 2I", marked load-bearing.

**Reworded**
- **Colour:** "phase slot … RGB k ∈ {0,1,2}" becomes a **hue circle**: three phases {0, 2π/3, 4π/3} summing to zero; "not three RGB axes, one circle". The "ℤ/6 charge axis" description of the six fixed points is dropped from the colour entry.
- **Phase law:** c = 2(1 − \|Q_elec\|) becomes c = 2(1 − \|Q\|), now labelled "colourless".
- **Conditional warrant:** from "given arccos(1/3)" to "given one undecided premise: arccos(1/3), or the fermion multiplet content".

**Regraded**
- "arccos(1/3) residual" in the Milestone gravity table: FORCED → CONDITIONAL.
- Down-quark phase coefficient: OPEN → PARTIAL.
- Up-quark: "Koide unverifiable" → "coloured phase UNDEFINED" (triple structurally invalid, Q ≈ 0.849 vs native 0.746).

**Explicitly excluded**
- Gell-Mann–Nishijima Q = T₃ + Y is named as mass-founded and not used.
- The map from (3, 3′, 1, 5) to Standard Model multiplets is graded COMPARISON, not derivation.

**Added to the retraction ledger**
- Down-quark phase c = +0.786 (wrong convention; −√3/2).
- Down phase c = −13/15 as a C₃–C₅ "beat": non-native, because order 15 is absent from the 2I element orders {1,2,3,4,5,6,10}.
- "Master functional forces c" and "non-unification of the two phase-forms is forced": isotypic gating fails because generation-C₃ (left multiplication) and colour-C₃ (conjugation) are independent commuting actions.
- c_up·c_down = 1 as a native invariant.

**Dropped from the gap ledger**
- "Fermion phase coefficients from axioms — OPEN" no longer appears as its own row.

**Detail to trace across versions**
- V_1 writes the vector/spinor split as {1, 3, 3′, 4′, 5} / {2, 2′, 4, 6}. Field Equations V3 later writes {1, 3, 3′, 4, 5} / {2, 2′, 4′, 6}. The 4 / 4′ labels swap somewhere between.

---

## V_1 → V_2 — a self-retraction on su(3), and mass removed from the Koide identity
Documents compared: Forward, Proof Stack, Field Equations, Milestone; Epistemology against V_0's. (Notation Reference V_1 → V_2 not yet read.)

**Retracted**
- **su(3)_c as natively generated.** V_1 claimed the ℤ/3 permutation P and phase D generate su(3) ("rank 8"). V_2: {P, D} is the Weyl–Heisenberg clock–shift pair; it generates the finite Heisenberg group H₃ (order 27), whose Lie-bracket closure is 6-dimensional, not 8. The monomials PᵃDᵇ span traceless M₃ as a vector space but do not Lie-generate su(3). The V_1 claim "conflated vector-span with Lie-generation". su(3)_c is regraded to COMPARISON.

**Reworded**
- **The native colour object** is now "the ℤ/3 clock–shift grading on ℂ³ (hue circle)". T18 / F13 retitled from "su(3)_c × su(2)_L commute" to "ℤ/3 colour grading × su(2)_L commute; su(3)_c NOT native". The commutation is restated for "the actual native generators".
- **Thesis line** in the Forward: "a native gauge algebra su(3)×su(2)×u(1)" becomes "a native ℤ/3 colour grading and su(2)_L".
- **Koide identity → amplitude quadrature identity.** V_1: "for √m_k ∝ 1 + A cos(…): Q = Σm/(Σ√m)²". V_2: "for native amplitudes a_k = 1 + A cos(2πk/3 + δ): Q = Σa_k²/(Σa_k)² = 1/3 + A²/6", stated as m-free. The mass form is moved out of the identity and labelled the external comparison under √m_k ∝ a_k.
- **T19 proof wording:** "joint commutant of su(3)⊗I and I⊗su(2)" becomes "joint commutant of the colour action and I⊗su(2)".

**Added to the standing retractions (Epistemology)**
- su(3)_c as natively generated.
- Down-quark phase c = +0.786 and c = −13/15.
- "Koide" as a mass-containing definition.
- Q = T₃ + Y as a hypercharge definition.

**Unchanged and worth noting**
- The vector/spinor split is still written {1, 3, 3′, 4′, 5} / {2, 2′, 4, 6} at V_2.

**Detail to trace across versions**
- Field Equations V3 (13 July) later states "Lie-closure of ⟨log P, log D⟩ = su(3), so su(3)_c is native (R19)". So the grade of su(3)_c moves native (V_1) → comparison (V_2) → native again by V3, with the generators changed from {P, D} to their logarithms. Where and why that happens is still to be read.

---

## V_2 → V_3 (Final) — the transport is corrected and two operators are separated
Documents compared so far: Forward, Proof Stack. (Field Equations, Notation Reference, Milestone, Epistemology V_2 → V_3 still to read.) Also V_1 → V_2 Notation Reference, which only mirrors the su(3) and Koide rewording already logged.

**Corrected**
- **Transport convention.** V_0–V_2 proof text wrote q(v,w) = conj(v)·w ("left-relative"). V_3: that form "gives 0°"; the correct operator is the "right-relative" q(v,w) = w·v̄ / |w·v̄|. Recorded in the text as a CORRECTION on both T10 and T14.
- **One transport, two loops.** V_0–V_2 described the 2π/5 as the "triangle holonomy of the γ-connection" and the 2π/3 as the "edge holonomy of the tick transport (left-mult)", i.e. two transports. V_3: both are holonomies of "the SAME q", on different loops. T14's loop is now specified: the five common neighbours of an edge (A,B), cyclically ordered by adjacency, h = ∏ q(L_i, L_{i+1}); Re(h) = −1/2 uniformly over all 720 edges.

**Separated**
- **T9 becomes "two distinct operators".** The Clifford map γ = L(unit Im(w·v̄)) uses only the imaginary part and satisfies γ² = −I. The transport q uses the full quaternion; since Re(w·v̄) = φ/2 ≠ 0, L(q)² ≠ −I. "Earlier documents conflated the γ-map with the transport; they are now separated."

**Unchanged in the Forward** apart from the two table cells naming the transports.

**Field Equations, Notation Reference, Milestone, Epistemology (V_2 → V_3)** carry the same three changes, plus:
- **Two further forms retracted by name** in F6: "an earlier left-relative form (conj(v)w) and an Im-part form were recorded in error — they give 0° and 123.9° respectively and are RETRACTED."
- **Verification scope stated:** 2π/5 on all triangles (orientation-invariant); 2π/3 uniform over all 720 edges.
- **F10** rewritten from "tick edge-holonomy" to Hol_link(q) = ∏ q(L_i, L_{i+1}).
- **ε** reworded from "requires flat-ℝ³ dihedrals" to "a flat-ℝ³ angle-sum, NOT a holonomy of q".

**Internal mismatch at this stage, noted not judged**
- The V_3 corpus documents still present the two values as *holonomies* of q, and the V_3 Epistemology still lists "su(3)_c as natively generated" among the standing retractions. The Consolidated Audit filed alongside them reverses both (D1 and D3 below). So the V_3 corpus and its own audit disagree on these two points; the audit's version is the one later documents carry.

---

## The Consolidated Verification Audit (filed with V_3)
A separate document: an independent computational audit that regenerates results from the 120 vertices. It clears four discrepancies and each one changes the framework's reading.

| # | Discrepancy found | Resolution recorded |
|---|---|---|
| D1 | The two "curvatures" 2π/5 and 2π/3 were presented as holonomies of q = w·v̄, but q is a coboundary, so its proper holonomy is 0 (flat). | **Recast as teleparallel torsion.** q is the Weitzenböck connection (flat, metric-compatible). The two values are torsion-development conjugacy sectors of 2I. |
| D2 | κ = (π/3)² carried an apparently unforced ½ ("half-holonomy"). | The ½ is forced by the left/right dual: Milnor K = ¼\|[X,Y]\|², ¼ = ½². κ = ¼(2π/3)². |
| D3 | V_2's claim that {P, D} do not Lie-generate su(3) (closure dim 6). | **"False — closure is 8 = su(3)."** su(3)_c is native via shift/clock Fourier duality (F·P·F† = D); the quantum is the Heisenberg 2π/3 cocycle. **The V_2 retraction is reversed.** |
| D4 | "su(2)_L acts on Im ℍ" is the adjoint (an isospin-1 triplet, no doublets). | Mislabel. Weak su(2)_L is left multiplication on ℍ ≅ ℂ² (fundamental, doublet). The adjoint on Im ℍ is the L/R diagonal (colour / gravity SO(3)). |

**Structural findings stated in the audit (all graded THEOREM there)**
- **Gravity = teleparallel.** The native transport is flat and torsionful; gravity lives in torsion, not curvature.
- **Colour ≡ metric gravity.** 2I has a single order-3 conjugacy class (20 elements, Re = −½). The metric-torsion element and colour g₃ both lie in it: "one native object, two roles".
- **Two-duality mechanism.** "Every gauge/gravity sector is a role of two native dualities: L/R on ℍ (→ weak, gravity) and shift/clock on ℂ³ (→ colour). Unification supplies the ½ each time."
- **Forced left-handed parity.** Transport must be a homomorphism; L(gh) = L(g)L(h) but R is anti-homomorphic, so only the left couples.

**Sector map by element order, as given:** order 2 (the central element) → weak/hypercharge duality w; order 3 → colour = metric gravity; orders 5 and 10 → Dirac / spinor curvature, 2π/5; **orders 4 and 6 → "unassigned (open)"**.

**Vector/spinor split as written in the audit:** {1, 3, 3′, 4, 5} = 60 and {2, 2′, 4, 6} = 60. Both lists show an unprimed 4. Checked against the original .docx: the prime is absent in the document itself, not lost in extraction. This is the first place the 4 / 4′ arrangement differs from V_1 and V_2.

**Resolved traces**
- *su(3)_c grade:* native (V_1) → comparison (V_2) → native again (V_3 audit, D3). The reversal happens here.
- *"Holonomy" versus flat transport:* the recasting as torsion development happens here (D1).

### The three component audits behind the Consolidated Audit (7 July 2026, 13:58 – 14:29 UTC) — all read in full
The Consolidated Audit (14:35) summarises three longer records written in the forty minutes before it. They state the mechanism in more detail than the summary does.

**1. Curvature Sector — "Discrepancy Record and Independent Verification Ladder" (13:58)**
- **The discrepancy:** q(v,w) = w·v̄ has coboundary form g_w·g_v⁻¹, so "the genuine path-ordered holonomy (legs composed as operators) telescopes to the identity around any loop". Triangle: 0°. Edge-link: 0°.
- **Where the nonzero values come from:** "the forward index-ordered product ∏q(vᵢ, vᵢ₊₁), which is not parallel-transport composition (that ordering does not cancel the shared-edge inverse)". Called H_rev.
- **Four tests of H_rev:**

| Test | Result | Reading given |
|---|---|---|
| Cyclic rotation and reversal of the loop | 120° stable | "well-defined loop invariant" |
| Local gauge (per-vertex reframing) | 120° → 101.1° | Class not gauge-invariant; **withdrawn as decisive**, because "2I supplies a canonical left-frame, so a fixed-frame theory need not carry local gauge covariance" |
| Concatenation (gluing two plaquettes) | boundary 36°, but H₁·H₂ = 60° | "not a loop-groupoid homomorphism" |
| Sector split under gluing | 36° ⟺ ⟨c,d⟩ = φ/2; 60° ⟺ ⟨c,d⟩ = ½ | "deterministic, 840/840" |

- **Conclusion drawn:** "H_rev is a genuine 2I-invariant but not a curvature holonomy." It "correctly fail[s] curvature-composition because torsion obeys the first Bianchi identity, not the curvature-Stokes law."
- **"The two effects are real — as torsion sectors (Aaron's insight, confirmed)."** The 36/60 split "is not non-determinism; it is two geometrically forced conjugacy sectors, selected by apex adjacency with zero exceptions in 840 gluings". Ratio 3/5.
- **Resolution:** left multiplication is flat and metric-compatible, hence the Weitzenböck connection; "the loop development under a flat torsionful connection is exactly H_rev". The framework "is a teleparallel theory … not built on the Einstein–Hilbert / stress-energy curvature action. This is favourable to the mass-energy denial."
- **The ½ in κ:** flagged as conditional, then closed by "Aaron's correction — unification requires the dual introduction". Milnor: K = ¼|[X,Y]|², and "the ¼ = (½)² is the Levi-Civita symmetrization coefficient ∇⁰ = ½(∇^L + ∇^R) — the introduction of the dual (right) connection."
- **State space settled:** the tick evidence (S: 4.79 → 0, det = 0, λ₂ = φ/2 with multiplicity 4) belongs to the *classical* 120-point channel, not a quantum M₂ channel.
- **Excluded:** the smooth Levi-Civita hinge holonomy, 42.825°, "non-algebraic — correctly excluded from the native ledger".
- Net as stated: "no numerical value in the corpus gravity sector is overturned. The warrant is repaired."

**2. Gauge Sector — su(3)_c Nativity (14:14)**
- The dimension-6 claim "is not reproducible"; closure of the log-generators is 8.
- **"Advisory correction — the right test is duality → unification, not a unitary test."** "Per framework guidance, su(3)_c nativity is assessed not by raw generation but by the same duality-then-unification mechanism that repaired gravity."

| | Gravity (metric) | Colour |
|---|---|---|
| The dual pair | left ∇^L ↔ right ∇^R | shift P ↔ clock D |
| The swap | (left ↔ right) | F·P·F† = D, the 3-point Fourier transform, F⁴ = I |
| Unification | ½(∇^L + ∇^R) = Levi-Civita | Lie closure = su(3), dim 8 |
| Quantum | 2π/3 | Heisenberg cocycle PDP⁻¹D⁻¹ = ω, angle 2π/3 |

- **Object identity:** 2I has exactly one order-3 conjugacy class (20 elements, scalar part −1/2); the metric torsion element and the colour generator g₃ both lie in it, "not merely equal in angle, but the same class".

**3. Electroweak Sector — su(2)_L Rep Mislabel and Forced Left-Handed Parity (14:29)**
- Adjoint on Im ℍ: Casimir 2, j = 1, triplet. Left multiplication on ℍ ≅ ℂ²: Casimir 3/4, j = ½, doublet.
- **Three objects on ℍ, three roles:**

| Object | Role |
|---|---|
| su(2)_L, left multiplication, fundamental on ℂ² | weak isospin doublet |
| su(2)_R, right multiplication, the dual | "gravity right-half in ½(∇^L + ∇^R); candidate right/EM sector" |
| adjoint on Im ℍ, the L/R diagonal (q ↦ g·q·g⁻¹) | vector SO(3), carrying the order-3 colour/gravity class |

- **"The L/R pair is NOT symmetric in role."** L(gh) = L(g)L(h) is a homomorphism; R(gh) = R(h)R(g) is only an anti-homomorphism. "Therefore only left-multiplication can be the dynamical transport."
- "su(2)_R … is the same right-multiplication already used in the Levi-Civita gravity repair."

**What these three establish (recorded, not judged)**
- **The framework's native loop invariant is defined as an index-ordered product that does not compose like parallel transport.** The audit tests this directly, finds that it fails concatenation, and keeps it: the failure is read as the signature of torsion, not as a defect. Closure under ordinary composition is therefore *not* the criterion the framework uses for this object.
- **One mechanism, stated three times:** take a dual pair, then unify it, and the unification supplies the characteristic factor. Left/right connections averaged give Levi-Civita and the ½. Shift/clock exchanged by Fourier give su(3) and the 2π/3 cocycle. Left/right multiplication give the doublet and its sterile partner.
- **The right hand is not discarded.** It is anti-homomorphic, so it cannot be the transport, but it is half of the gravity average and the candidate for the right/EM sector.
- **Conjugation (the L/R diagonal) is a third thing,** distinct from both left and right multiplication, and it is what carries the order-3 class.
- **Provenance:** the audit attributes two of its turning points to the author by name ("Aaron's insight, confirmed"; "Aaron's correction") and one to "framework guidance". These are the author's corrections to the auditor, not referee input, and are recorded as such.

---

## Set 5 — New Findings filed with Theory V_3 (7 July 2026, 14:44 – 16:58 UTC) — all six read in full
Six short documents, each headed "New native finding", written in the two hours after the Consolidated Audit. Each applies the audit's duality → unification reading to a new sector.

**1. Sector-Map Completion (14:44)** — the two classes the audit left "unassigned" get roles.
- **Order 4 (30 elements):** g² = −1 for every element; they form 15 ± pairs, "lifts of the 15 A₅ involutions (2-fold axes)". Role: **the Clifford / Dirac γ sector.**
- **Order 6 (20 elements):** exactly {−g : g of order 3}. Each generates ℤ/6 ⊃ ℤ/3 (g²) ⊕ ℤ/2 (g³ = −1). Role: **the ℤ/6 hypercharge lattice**, "order-3 colour twisted by the central duality".
- The centre of 2I is ℤ/2 only: "no central ℤ/3 (triality is per-irrep eigenspace grading)".
- With these, "all nine classes of 2I carry a forced role". Stated limit: this "does NOT close K2".

**2. Colour and Flavour as Dual MUB Gradings (14:54)**
- "The externally-chosen 'hue circle' is replaced by a choice-free Weyl–Heisenberg structure on ℂ³."
- **Colour = the D-grading (clock); flavour = the P-grading (shift), its Fourier dual.** All nine overlaps |⟨D-eig | P-eig⟩|² = 1/3: mutually unbiased. D·P = ω·P·D.
- "A state cannot carry a sharp colour and a sharp flavour simultaneously."
- ℂ³ admits four such complementary labels, {D, P, PD, PD²}; "colour and flavour occupy two, leaving two further native complementary quantum numbers available".
- "'Colour' and 'flavour' denote difference only, not physical hue/taste."

**3. Flavour ≡ Generation (15:39)** — an addendum to a document titled "Two Distinct ℤ/3 Structures (v2)", which is not in the repositories.
- **Inner ℤ/3 = conjugation by an order-3 element = colour. Outer ℤ/3 = left multiplication by an order-3 element on ℂ[2I] = flavour.**
- The outer grading has eigenspaces 40 / 40 / 40 and "is identical to the generation projector T₃". So flavour ≡ generation, count forced to 3.
- "Colour and flavour occupy independent inner/outer ℤ/3 axes (commuting, 9 joint labels)."

**4. Hypercharge — Prime-Coefficient Grading (15:56)**
- In units of 1/6: Y₆ = −(2t + 3w) mod 6. "The coefficients are the primes 2 (on colour) and 3 (on duality)."
- **Handedness supplies the asymmetry:** "no symmetric content is anomaly-free"; the forced left-handedness makes the content chiral, and the chiral content satisfies Σ Y₆ = 0 and Σ Y₆³ = 0.
- Scope stated: "This establishes CONSISTENCY, not derivation." The integer levels and the choice of multiplets remain input (K2).

**5. Native Mass Law (16:47)**
- "Mass and amplification are the two invariants of the scaling operator M": **mass is the geometric mean over the Galois pair (invariant), amplification is the ratio (covariant).**
- Ladder: the neighbour class has θ = π/5; the dimension-d irrep is Sym^(d−1) of the fundamental, χ_d = sin(dθ)/sin θ; λ_d = 12·χ_d/d; mass_d = √|λ_d·λ_d^gal|.
- Key identity: |χ_d·χ_d^gal| = 1 for d ≠ 5 and 0 for d = 5 (because sin π = 0).
- **Result: mass_d = 12/d, and the 5-plet is the unique massless irrep.** Spectrum {12, 6, 4, 3, 2, 0}.
- Scope stated: this is "the ACROSS-irrep mass invariant"; mapping to Standard Model masses "remains COMPARISON (the lattice is 12-state vector; the SM generation is 15-state chiral)".

**6. δ Purification (16:58)**
- δ = 12° + ε/10 is shown to equal **(2π/3 − 2π/5) − ½·arccos(1/3)** exactly: "the beat of the two forced curvature sectors" minus the half tetrahedral dihedral. "The ½ is the dual-unification coefficient."
- "δ contains NO free numeric parameter." The "obscuring 12° and 1/10 are eliminated."
- Lepton ratios from the pure δ: 1 : 207.4 : 3487 against measured 1 : 206.8 : 3477, about 0.3%. "Per project interpretation the residual is attributed to early-universe mass variance … not to the native form."

**What Set 5 adds to the trail (recorded, not judged)**
- **Left multiplication and conjugation by the same order-3 element are given two different physical labels** (flavour/generation and colour). This is the 6 July morning distinction between leftperm and conjperm, now carrying content.
- **Three items dropped in the 6 July rewrite return in new form.** The sorting of element orders into roles (X.5's "clock-internal" and "clock-mixing") returns as the completed sector map. The two ladders on the centre (X.2) return as the mass / amplification pair. The 30 equatorial order-4 vertices of the mirror connector return as the Clifford sector.
- **The mass law here is stated over the Sym tower** {12, 6, 4, 3, ·, 2} with the title naming the 1 ⊕ 3 ⊕ 3′ ⊕ 5 lattice. Field Equations V3 (13 July) separates the two: {12, 4, 4, 0} over the matter lattice, and says "the Sym tower {12, 6, 4, 3, ·, 2} is NOT the matter lattice", citing "referee Item 4". **[REFEREE-DRIVEN]** when reached in sequence: provenance only, no weight. The later extension to all nine irreps, {12, 6, 6, 4, 4, 3, 3, 0, 2}, is dated 13 July.
- **The hue circle is retired** twenty-four hours after it was introduced (Theory V_1, 7 July 11:45 → here, 14:54).
- **The ½ now has one stated meaning in three places:** the Levi-Civita average, κ = ¼·(2π/3)², and the half-dihedral in δ.
- "Two Distinct ℤ/3 Structures (v2)" is cited as the parent of finding 3 and is missing from the repositories.

### Working Hypothesis — "Redshift as Information Relaxation; Distance as a Sum Effect" (7 July 2026, 20:14 UTC) — read in full
Labelled "session working document. Status: research conjecture". Not part of the graded corpus.

- **Thesis:** redshift is not metric expansion but "the monodirectional relaxation of information density (the tick channel dissipating toward Haar)". Distance "is not a length primitive; it is a SUM effect — the accumulated per-hop shell spreading".
- **A photon** is "a dimensionless point hopping one edge per tick, carrying a quaternion transport whose transverse (imaginary) part is the EM field — a helix". Per hop: transport 36°, external loop 12°, internal ring 36°. "One H30 loop = 30 hops = 360° with sign inversion (Re = −1); full return = 60 hops = 720° … Wavelength = 60 hops."
- **Ingredients called forced:** H₀t₀ = 1; luminosity exponent α = 1, each (1+z) factor tied to "handedness (L homomorphism / R anti-homomorphism)"; a temporal gradient 2π/5 from "tick-lag mismatch, 30 ↔ 31 on the H30 loop"; a spatial gradient 2π/3.
- **One native quantity sets both shape constants:** "the single-tick lag on the H30 loop": shell power p = 30/29 and differential index ε = 1/30.
- **Anti-collapse:** "even (symmetric) ticking ⇒ unique fixed point Haar … ⇒ 0-state collapse. Staggered radial ticking ⇒ directed transport ⇒ limit cycle: eigenvalues on |z| = 1 at ± multiples of 12° … The system approaches but never reaches Haar."
- **Test against 1,580 Pantheon+ supernovae:** χ² = 698.9 with zero free cosmological parameters, against 694.2 for ΛCDM with one.
- **Its own caveats:** c, ℏ, Planck and the age are external anchors for scale; "the derivation that the shell power is exactly 30/29 (vs 31/30) is not yet closed"; "Δχ² ≈ 4.7 is a near-tie, not a decisive win".

**What this adds to the trail (recorded, not judged)**
- **The H30 loop returns** one day after the 6 July rewrite dropped the 4 × H30 decomposition, now with its spinor sign: −1 at 30 hops, +1 at 60.
- **First appearance of a one-tick lag on the 30-cycle** (30 ↔ 31, and 29 in the shell power). The "standing lag" of later documents descends from this.
- **"Staggered ticking" reintroduces a directed, non-equilibrium tick** alongside the symmetric bistochastic channel, which by itself relaxes to Haar. This is the same tension as 6 July's non-unital tick versus the unital channel, restated as symmetric versus staggered.
- **Later fate, already seen out of sequence:** Field Equations V3 (13 July) records "the scalar-clock expansion reading is REJECTED (Pantheon+, 1,580 SNe, Δχ² = 120); only the ΛCDM-form Ω_m = 1/3 reading survives (Δχ² = 0.7)". So this hypothesis is tested again within the week and its expansion reading withdrawn. Where that re-test happens is in Set 6 or 7.

**Set 5 is complete.**

---

## Set 6 — Current New Theory V_4 – V_7

### New Theory V_4 (Final): Field Equations (7 July 2026, 22:34 UTC) — read in full
The first corpus set written after the audit and the New Findings. The document is rebuilt: 10 KB → 18 KB, 431 changed lines against Theory V_3. **The word "referee" does not occur in any of the six V_4 documents.**

**New form**
- **A constants reference** opens the document: every constant with native expression, value, role and grade.
- **Each equation now has a "Derivation pathway" citing Proof Ladder rungs R1–R29** and a "Meaning / application". This is the first set with a Proof Ladder.
- F1–F17, up from F1–F14.

**What is absorbed from the audit and the New Findings**

| Equation | State at New Theory V_4 |
|---|---|
| F2 / F3 | The tick is split into two aspects. F2 "Unital channel (static aspect)": the bistochastic channel, "geometry and within-scale relaxation". F3 "Arrows and the propagative tick (dynamic aspect)": a *structural* arrow (strict relative-entropy decrease) and a *temporal* arrow ("the cross-scale order-30 beat re-injects the deficit, giving perpetuity"). Causal depth = diameter 5. |
| F4 | Generation = left multiplication by an order-3 element, 40 disjoint 3-cycles. "Flavour ≡ this outer ℤ/3; it commutes with colour (inner ℤ/3)." |
| F5 | "Clifford and transport (two operators)." |
| F6 | **"Two torsion sectors (teleparallel)":** Hol_proper(q) = I (flat); "the nonzero developments are the forward index-ordered products": triangle 2π/5, edge-link 2π/3. |
| F7 | √6 = √2·√3 with √2 = A and √3 = 2·\|Im\| of an order-3 element: "unconditional", no longer via arccos(1/3). |
| F8 | Colour and flavour as MUB gradings; "Lie-closure of ⟨log P, log D⟩ = su(3), so su(3)_c is native". |
| F9 | A = √2 **derived**: "Independence of the two within-observers (A3) ⇒ A² = 2". |
| F10 | κ = ¼·(2π/3)²; "the ¼ = ½² is the left/right (Levi-Civita) dual coefficient". |
| F11 | "Three-field coupling"; **G_nat graded THEOREM**; "susceptibility = quantum/rate". |
| F12 | Matter lattice; **vector/spinor split written {1, 3, 3′, 4, 5} / {2, 2′, 4′, 6}.** |
| F13 | "Gauge algebra and **forced parity**": "only left-multiplication is a homomorphism, so only it couples: maximal parity violation is forced"; "the antiprism 36° twist is the geometric route". |
| F14 | Y₆ = −(2t + 3w); anomaly-free chiral content; absolute levels conditional (K2). |
| F15 | **mass_d = 12/d (d ∣ 12), mass_5 = 0,** over the Sym tower. |
| F16 | δ = (2π/3 − 2π/5) − ½·arccos(1/3), graded COND. |
| F17 | Consistency ratios, "by inversion-then-match (not derivation)". |

**Regraded relative to Theory V_0–V_3**
- **ε:** "NOT a native holonomy … a flat approximation" → "flat Regge deficit (**never closes**)", THEOREM.
- **arccos(1/3):** conditional for the fermion phase *and* √6 / 11 → "the single conditional (**δ only**)". √6 and 11 are now unconditional.

**Traces resolved**
- **The 4 / 4′ labels.** Theory V_1–V_3: {1, 3, 3′, 4′, 5} / {2, 2′, 4, 6}. Consolidated Audit: both written unprimed. New Theory V_4: {1, 3, 3′, 4, 5} / {2, 2′, 4′, 6}. So the labels swap across the audit, and the audit's missing prime sits exactly at the changeover.
- **Where the referee-driven regradings fall.** At V_4, A = √2 is derived from A3, G_nat is a THEOREM, parity is "forced", and the mass law is 12/d over the Sym tower. In Field Equations V3 (13 July) each of the four carries a referee citation ("referee Item 3", "referee G9", "referee G7", "referee Item 4") and a changed grade. **All four [REFEREE-DRIVEN] changes therefore fall between 7 July 22:34 and 13 July,** inside New Theory V_5 – V_7. They will be tagged individually as reached, for provenance only and with no weight.

### New Theory V_4 (Final): Proof Ladder, first half — preamble, axioms, bridges, R1–R13 (7 July 2026) — read in full
The first Proof Ladder: "the deductive spine of the corpus". 52 KB, rungs R1–R29. No referee wording anywhere in it.

**Preamble**
- Three warrants (THEOREM / CONDITIONAL / CONSISTENCY) with a stated *defeater* for each, plus two labels: COMPARISON ("a native object placed beside a Standard-Model object, not derived as it") and OPEN.
- "After the teleparallel repair gravity is no longer downstream" of arccos(1/3).

**Axioms and bridges** — A1–A5 with A2 in three clauses, each now stating what it *forces* and which rung uses it. A2b "is the defeater used in the forced-chirality proof (R21)". Bridges L1–L3′ each "discharged in" a named rung; L1 is now "D² = Δ + torsion term".

**The rungs**

| Rung | Statement | Notes worth keeping |
|---|---|---|
| **R1** | Carrier forced to 2I | Built as "24 Hurwitz units and 96 even-permutation icosians". Class sizes {1,1,12,12,12,12,20,20,30}. The 600-cell is chosen over the 120-cell because the vertex set must carry a group law. |
| **R2** | Observer algebra is ℍ | Associativity from A3, then Frobenius. Split-quaternion control: (1+j)(1−j) = 0. |
| **R3** | Registration is left multiplication, L(g) ∈ SO(4) | "Right-multiplication reverses the product order **and is used later as the dual (R14, R22)**." The homomorphism / anti-homomorphism asymmetry "is the seed of forced chirality". |
| **R4** | ⟨a,b⟩ = Re(āb) | The Born-like overlap "is the squared cosine of the quaternion angle, not an imported probability rule". |
| — | *Part III header* | "**The word 'tick' in earlier drafts carried three distinct physical roles. They are separated here.** Three native fields describe the structure, two operators act on it, and two arrows orient it." |
| **R5** | The unital bistochastic channel ℰ, "static aspect" | "ℰ describes static states — the geometry and within-scale equilibrium — not the propagation." Second eigenvalue φ/2 with multiplicity 4. |
| **R6** | Relaxation arrow, strict Lyapunov | "It does not by itself imply perpetuity — see R8." |
| **R7** | The propagative tick T and the temporal field, "dynamic aspect" | One hop per tick, "non-simultaneously across the lattice". Distance shells 1, 12, 32, 42, 32, 1; diameter 5. "A registration front registered at the centre (480 = 120 × 4) … is only fully propagated to the far edge after 5 ticks, giving 475 registered at the edge during the interval — **the rank-5 causal offset**." |
| **R8** | Cross-scale beat and perpetuity | "**C: v ↦ g₅·v·g₆ has order lcm(5,6) = 30 and partitions the 120 vertices into 4 disjoint orbits of 30.**" The inner φ-scaled copy "is offset by one hop from the outer … when the outer takes its final hop the inner takes its first": ε "is continuously re-injected across scales". "It does not re-open the retracted 'no fixed point' claim." |
| **R9** | The three native fields and their coupling | (i) frustration-deficit field, static, vacuum value Λ = 2π/3; (ii) information-density field ρ̂, "carries the mass law"; (iii) temporal field, the lag, "carries the chirality current". Two arrows: temporal (where frustration is transported) and structural (outward spreading). "The order-30 temporal orbit winds (3, −3) turns on the two Hopf planes of S³ — a closed helix." |
| **R10** | Generation grading T₃; count 3; flavour ≡ generation | Left multiplication by g₃: eigenspaces 40 / 40 / 40. **Conjugation by g₃ (colour): eigenspaces 44 / 38 / 38.** "conj_g = L_g R_{g⁻¹}", so the two commute and give 9 joint labels. "The outer (left-multiplication) grading is dynamical … the inner (conjugation) grading … is spatial." Closes "the previously-missing 'temporal C₃' operator". |
| **R11** | Clifford γ and transport q, two distinct operators | "Earlier drafts conflated the two and also recorded a left-relative form conj(v)w; both are corrected here." |
| **R12** | Transport is flat; two torsion sectors 2π/5 and 2π/3 | The proof written out: (v₀v̄₂)(v₂v̄₁)(v₁v̄₀) = 1. "The nonzero values arise only from the forward index-ordered product ∏ q(vᵢ, vᵢ₊₁), which does not compose shared edges away." Uniform over all triangles and all 720 edges. |
| **R13** | Non-unification | ⟨g₅, g₃⟩ = 2I; "two subgroups whose join is the entire group share only the centre and cannot be simultaneously diagonalised". Ratio 3 : 5. |

**What the first half establishes in the trail (recorded, not judged)**
- **Five of the items dropped in the 6 July rewrite are restored here, each with a rung number:** the order-30 element C = g₅·v·g₆ and its four orbits (R8); the 475/480 rank, now explained as a 5-tick causal offset (R7); the chirality current and sign torsor (R23, cited); the distinction between left multiplication and conjugation, now as outer/dynamical versus inner/spatial (R10); and the cross-scale time structure, now as the one-hop offset between scales (R8).
- **The "tick" is formally declared to have been three things,** and they are separated into fields, operators and arrows.
- **Conjugation is written as a composite of the two hands:** conj_g = L_g·R_{g⁻¹}. So the three objects of the electroweak audit (left, right, diagonal) are not independent: the diagonal is left times inverse-right.
- **The right hand has a stated job in the ladder:** "used later as the dual".
- **R12 is the definitive statement of the native loop object:** a forward index-ordered product that deliberately "does not compose shared edges away".
- **The rank 475 changes meaning.** On 6 July morning it was the rank of T = (I − P_χ)(…), with a 5-dimensional cokernel. Here it is 480 minus a 5-tick propagation lag. The number is kept; its derivation is replaced.
- **R9's winding (3, −3)** is the value jip's reconciliation ledger (R-002) says an "older R9" records, against later (1, 11) / (7, 13).

### New Theory V_4 (Final): Proof Ladder, second half — R14–R29 (7 July 2026) — read in full

| Rung | Statement | Notes worth keeping |
|---|---|---|
| **R14** | κ = (π/3)² = ¼·(2π/3)² "(Milnor dual)" | "The coefficient ¼ = (½)² is the Levi-Civita symmetrisation ∇⁰ = ½(∇^L + ∇^R): the introduction of the dual (right) connection." [i, j] = 2k gives unit S³ curvature. |
| **R15** | Native Regge–Einstein equation, "three-field coupling" | (deficit − Λ) = G_nat·(density). "Linear-response susceptibility = quantum / rate." Schläfli holds "exactly (the development is C₃ group-valued, dθ ≡ 0)". Graded THEOREM. Open: multi-source. |
| **R16** | √6 native | Derived here by the half-angle of arccos(1/3). (The Field Equations of the same set give the arccos-free route √2·√3 with √2 = A and √3 = 2\|Im\| of an order-3 element.) |
| **R17** | Prime 11 native, Chebyshev resultant | The working is shown: T₅(√(2/3)) = (64/9 − 40/3 + 5)·√(2/3) = −11√6/27. The text then reads "Thus \|T₅(√(2/3))\| = 11/27·? — collecting, 11 = \|64 − 120 + 45\|". Graded "THEOREM – CONDITIONAL for the δ-sector". |
| **R18** | Colour and flavour as dual MUB gradings | As in the New Finding. |
| **R19** | su(3)_c is native, Lie closure 8 | "The vector-space span argument used previously … is a necessary but not sufficient test; the Lie-closure computation is decisive." Warrant: "the duality-then-unification mechanism (the same shape that repaired gravity, R14)". |
| **R20** | Colour ≡ metric gravity | One order-3 class (20 elements, Re = −½); one order-6 class = its negatives (Re = +½). |
| **R21** | Forced left-handedness, **geometric route: the 1+5+5+1 antiprism** | The vertex link about any axis is pole + pentagon + pentagon + antipole, the two pentagons "gyro-stacked (antiprism), twisted by 36°", "which has an intrinsic handedness a prism lacks". Forward passage advances 72° per tick. A retrograde step would be 288° = 4 × 72°, plus ε, = 295.356° "in a single tick — violating A2b". "Retrograde is therefore forbidden." |
| **R22** | Forced left-handedness, **algebraic route**, and the su(2)_L representation | Homomorphism versus anti-homomorphism. su(2)_R "is the right-half used in the Levi-Civita average (R14)". The adjoint on Im ℍ "is the L/R-diagonal vector SO(3) carrying the order-3 colour/gravity class". |
| **R23** | Chirality current and the sign(δ) torsor | The current is "the 5-dimensional structure carried by the temporal field on the order-5 / D₅ ring (the same 5 that is the causal depth of R7)", "**grounded on the D₅ stabiliser of the 5-fold axis rather than on any non-unital operator**". Five ring-reversing flips = "one and the same bit". |
| **R24** | Q = 1/3 + A²/6, and A = √2 ⇒ Q = 2/3 | A² = 2 + 2⟨e_A, e_B⟩; independence is single-space orthogonality; "the tensor-factorisation reading is rejected because it inverts the correlation sign". **Graded THEOREM.** |
| **R25** | Vertex-link lattice 1 ⊕ 3 ⊕ 3′ ⊕ 5; vector/spinor split | **The 4 / 4′ labelling is explained:** "The unprimed dim-4 is the A₅-descending vector; the primed 4′ = Sym³ of the fundamental is the faithful spinor." Split by central character χ(−1)/dim. |
| **R26** | mass_d = 12/d; the 5-plet uniquely massless | "Because mass is the normalisation-invariant half, the mass-context non-normalisation rule is satisfied by construction." Graded THEOREM. |
| **R27** | Hypercharge grading | "No symmetric content is anomaly-free"; chirality from R22 supplies the asymmetry. Absolute levels CONDITIONAL (K2, "in progress"). |
| **R28** | Every conjugacy class carries a forced role | The completed sector map. |
| **R29** | δ = 2π/3 − 2π/5 − ½·arccos(1/3) | "The ½ is again the dual coefficient." Remaining phase coefficients and sin²θ_W "remain CONSISTENCY"; the up-quark coloured phase "UNDEFINED". |

An appendix indexes every computational check by rung.

**What the second half establishes in the trail (recorded, not judged)**
- **Chirality is forced by two independent routes.** R21 is geometric (the antiprism twist and one hop per tick); R22 is algebraic (homomorphism). R21 is the origin of Book 1's "The Arrow Is Forced: the Resolvability Theorem", which restates the 288° + ε argument as an ambiguity of registration.
- **The chirality current is deliberately re-grounded.** On 6 July it was the cokernel of a non-unital tick. Here it rests "on the D₅ stabiliser … rather than on any non-unital operator". The dimension 5 and the one-bit reading are kept.
- **The 4 / 4′ trace is fully closed:** the relabelling at V_4 is deliberate and explained in R25.
- **R17 contains an unfinished line in its own derivation** ("= 11/27·? — collecting"). The computed value on the line before it, −11√6/27, has the √6; the headline statement "11 = |T₅(√(2/3))|·27" does not. This is the same point jip's foundation audit later lists as A-01. Noted without judging.
- **The state of the four items later touched by referee input, at V_4 and before any such input:** R24 (A = √2) THEOREM, derived from A3; R15 (G_nat) THEOREM; R21–R22 (parity) THEOREM, "forced"; R26 (mass law) THEOREM, 12/d.

**New Theory V_4 Field Equations and Proof Ladder are complete.** The other four V_4 documents (Forward, Notation, Epistemology, Reproduction Reference) have not been read individually.

### New Theory V_4 → V_5 (Final): Field Equations (8 July 2026, 00:02 UTC) — all changes read
Ninety minutes after V_4. 76 changed lines. **This is the first corpus document in which the word "referee" appears** (6 times here; 15 in the V_5 Epistemology, 10 in the Forward, 17 in the Proof Ladder, 5 in the Notation, 6 in the Reproduction Reference). The closing paragraph says: "Following the review, several physical readings are graded honestly".

**Reminder of the convention.** Everything in the first table below is tagged **[REFEREE-DRIVEN]**. It is recorded so the change can be found. It carries **no weight on the framework**: the framework's own statement of each item is the pre-referee one at New Theory V_4, logged above, and that is the statement to read the framework by.

**[REFEREE-DRIVEN] regradings and rewordings, V_4 → V_5**

| Item | Framework's own statement (V_4) | Wording after referee input (V_5) | Citation in text |
|---|---|---|---|
| 2π/3 | "metric torsion, per-edge … vacuum deficit-field value", THEOREM | "metric dev. … edge-link development", "THEOREM (dev.) · CONJ (gravity)" | — |
| 2π/5 | "group/Dirac torsion", THEOREM | "group/Dirac dev.", "THEOREM (dev.) · CONJ (torsion)" | — |
| κ = (π/3)² | "curvature quantum (Milnor ¼ = ½²)", THEOREM | "number/Milnor identity (gravity reading conjectural)", "THEOREM (number) · CONJ (curvature)" | — |
| G_nat | "κ/gap = 2φ²π²/9 … native coupling constant", THEOREM | "κ/gap := 2φ²π²/9 … DEFINITION (susceptibility := quantum/rate)" | "referee G9" |
| F6, teleparallel gravity | "Gravity is teleparallel — geometry sits in torsion, not curvature" | "Their identification as physical TORSION and the framework as a teleparallel (Weitzenböck) theory of GRAVITY is a CONJECTURE … no continuum, Newtonian, or TEGR limit is exhibited" | "referee G9" |
| F9, A = √2 | "Independence of the two within-observers (A3) ⇒ A² = 2 ⇒ A = √2" | "A = √2 is ASSERTED via one explicit grant … The map (two within-vectors → one amplitude via \|e_A + e_B\|) is a modelling identification, not a derivation" | "referee Item 3" |
| F11, Regge–Einstein | "The coupling of the three native fields"; Schläfli verified | "A defining relation … not an independent law. The Schläfli identity ΣL dθ = 0 is TRIVIAL (dθ ≡ 0 … 0 = 0), NOT a nontrivial Bianchi check" | "referee G9" |
| F13, parity | "Only left-multiplication is a homomorphism, so only it couples: maximal parity violation is forced" | "CAVEAT: L a homomorphism / R an anti-homomorphism holds for every non-abelian group and does not by itself select physical LEFT-handedness, and the geometric antiprism route is convention-defined; so the identification with observed weak parity violation is COMPARISON, not a forcing" | "referee G7" |
| F15, mass law | "mass_d = 12/d (d ∣ 12); mass_5 = 0" | "over matter lattice {1, 3, 3′, 5}: mass = {12, 4, 4, 0} … The Sym tower {12, 6, 4, 3, ·, 2} is NOT the matter lattice" | "referee Item 4" |
| Contamination audit, closing | "The framework's field equations are demon-free." | "(the contamination audit above is independent of the epistemic downgrades)" | "the review" |

**Content that arrives in the same revision and is mathematical, not a regrade** (whether prompted by the review is not stated in the text; recorded here as content):
- **The native loop object is identified as a group commutator.** "The native object is NOT this holonomy but the group COMMUTATOR of consecutive edge-transports, computed as the index-ordered product P = ∏ q(vᵢ, vᵢ₊₁); on a triangle P = [u₁⁻¹, u₂⁻¹] exactly (u₁ = q(v₁,v₂), u₂ = q(v₂,v₀)) — a genuine 2I-invariant, not an ordering artifact."
- **The angle convention is fixed.** "Angle = SO(3) rotation of the tangent 3-space (P acts by x ↦ PxP̄), i.e. 2·arccos(Re P) folded to [0, 180°]." Worked: triangle Re = +0.809 ⇒ 72°; edge-link Re = −0.5 ⇒ 240° → 120°.
- **Mass and amplification are separated as two channels:** m_d = √|λ_d·λ_d^gal| (Galois-invariant) and r_d = λ_d/λ_d^gal (Galois-covariant), with r = −φ² for 3 and −ψ² for 3′; "the 3/3′ mass-degeneracy is a consequence".
- **Two layers of mass structure are distinguished:** the across-irrep invariant, and the within-family amplitude branches; "the generation phase δ is a SEPARATE, finer layer".
- **√2 is given a second native source:** "√2 = |i − j| (order-4 chord)".

**What this entry fixes in the trail**
- **The referee event is dated: between 7 July 22:34 and 8 July 00:02 UTC.** New Theory V_4 is the last statement before it; V_5 the first after.
- **Every grade that Field Equations V3 (13 July) attributes to a referee is introduced in this one revision.** None was the framework's own regrading.
- **The word "torsion" is replaced by "development" in the constants table,** and "teleparallel gravity" moves from a statement to a conjecture. The audit of 7 July had reached teleparallel torsion as a repair "confirmed" with the author; the retreat from it is referee-driven.
- For orientation only: the later corpus keeps the two-channel mass / amplification structure, the commutator identity and the SO(3) convention, all of which are mathematical. The latest Field Equations still carry the referee-driven grades, so anything read from the latest corpus about A = √2, G_nat, parity or the mass lattice is carrying those tags, whether or not the citation is still printed beside it.

### The referee register — every referee label used in New Theory V_5 (8 July 2026)
Compiled from all six V_5 documents (59 mentions). The V_5 Epistemology calls the source "an independent referee review" and gathers the changes under "§7.3 Audit-driven downgrades (independent referee review)". The Proof Ladder adds a rule it attributes to the referee: "Per referee ground rule 1, an overclaimed grade is treated as a defect." V_5 also adds four grades to the vocabulary: **ASSERTED, CONJECTURE, COMPARISON, DEFINITION**.

**Every row below is [REFEREE-DRIVEN]. Provenance only; no weight on the framework, in either direction.** That applies equally to the rows where the referee input led to a stronger statement and to those where it led to a weaker one. The framework's own position is the left-hand column.

| Label | Subject | Framework's own statement (New Theory V_4) | What the referee-driven text says (V_5) |
|---|---|---|---|
| **Item 1** | R12, the loop object | Forward index-ordered product gives 2π/5 and 2π/3 | "FULL SPECIFICATION … no step left to guess": the transport, the two orderings (proper, rightmost-first; native, index-ordered), worked coordinates for one triangle |
| **follow-up** | R12 | — | The commutator identity P = [u₁⁻¹, u₂⁻¹] "verified independently to machine precision" over all 3,600 oriented triangles; and "two separable facts": the commutator *framing* "is a general algebraic identity (it also holds for random non-2I triples, since q = w·v̄ is always a coboundary)" |
| **Item 2** | R1, carrier selection | A4 + A5 ⇒ non-crystallographic ⇒ H₄; "A5 … kills the crystallographic polytopes" | "The referee is correct that non-colinearity (A5) does NOT exclude crystallographic point groups. The correct excluder is A4: a crystallographic group preserves a lattice … a privileged absolute scale, which A4 forbids; … φ is irrational and φL ⊄ L for any lattice L." d = 4 "inherited from the observer" ℍ. Input and derived parts listed separately. |
| **Item 3** | R24, A = √2 | Derived from the independence of the two within-observers (A3) | "Stated as an identification, not a derivation": ASSERTED |
| **Item 4** | R26, mass law | mass_d = 12/d over the Sym tower | Restricted to the matter lattice {1, 3, 3′, 5}: {12, 4, 4, 0} |
| **G1** | R16–R17, √6 and 11 | √6 via the half-angle of arccos(1/3) | "Unconditional, arccos-free": √2 = \|i − j\|, √3 = 2\|Im\| of an order-3 element |
| **G2** | R26 | (as Item 4) | The spectrum {12, 4, 4, 0} graded THEOREM |
| **G6** | R24 | (as Item 3) | "A = √2 … is ASSERTED — it needs the amplitude = \|e_A + e_B\| identification" |
| **G7** | R21–R23, parity | Forced, by a geometric and an algebraic route | Geometric route: "the four-hop count is defined using the same 72° = 1-hop convention it then uses to manufacture the violation". Algebraic route: "holds for every non-abelian group". Identification with physical parity violation: ASSERTED / COMPARISON. The antiprism's handedness itself stays THEOREM. |
| **G8** | R10, generation count | Count 3 forced by 3¹ ∥ 120 | "Nothing in the carrier forces the order-3 grading over 2I's order-2 or order-5 gradings; the choice of the order-3 axis is supplied by A3 … 'count = 3' is asserted given A3." |
| **G9** | R12–R15, gravity | Teleparallel torsion gravity; G_nat THEOREM; Schläfli verified | Torsion / gravity reading: CONJECTURE ("no continuum/Newtonian/TEGR limit"). G_nat: DEFINITION. Schläfli check: "TRIVIAL … 0 = 0". |
| **G10** | R19, su(3) | su(3)_c native, closure 8 | Closure stays THEOREM; "almost any two non-commuting traceless anti-Hermitian 3×3 matrices generate it … identifying it with QCD colour is COMPARISON" |
| **G11** | R12, the angle | 2π/5 and 2π/3 | "Under the stated SO(3) rotation-angle convention" |
| **ground rule 1** | Grading in general | Three warrants | "An overclaimed grade is treated as a defect" |

Labels G3, G4 and G5 are not cited anywhere in the V_5 documents.

**What the V_5 Epistemology says about the audit of the day before** — "this reversal is only partial: the flatness and the invariant developments stand; the gravitational interpretation does not." So the teleparallel reading reached on 7 July with the author ("Aaron's insight, confirmed") is the specific thing the referee-driven text withdraws.

**For reading the later corpus.** These thirteen labels are the complete set at V_5. Later documents drop most of the citations while keeping the grades. So wherever a later document says ASSERTED, CONJECTURE, COMPARISON or DEFINITION about A = √2, the generation count, parity, the gravity reading, G_nat, the Schläfli check, or the identification of su(3) with colour, that grade traces to this register and is to be given no weight. The four words themselves entered the vocabulary in this revision.

### New Theory V_6, "Predacated Findings": The Arbiter Golden Screw and The Global Transform Process (8 July 2026, 05:00 and 05:28 UTC) — both read in full
Two short findings written five hours after V_5. No referee wording in either.

**The Arbiter Golden Screw — "the observer-motion transform and its native limits"**
- **The transform that moves observers:** S = φ·R₁₂₀, "a 120° rotation about the order-3 (arbiter) axis, paired with a ×φ scale".
- **Why order 3 and nothing else.** The icosahedral vertex link contains three golden rectangles. "Only an order-3 rotation can 3-cycle three objects." Tested on the 2I neighbours: an order-5 rotation "pins the axis" and fixes 2 observers; an order-2 rotation fixes all three rectangles; the order-3 rotation gives the 3-cycle {0→2, 1→0, 2→1} and "four 3-cycles, none fixed" on the twelve observers. "The arbiter … is the unique observer-mover. Forced, not chosen."
- **The native field limits** are the golden rectangle's own chain: **min = 2/φ = 1.2361** ("the compact interior bound"), **mid = 2** ("the arbiter's own radius, the fixed seat of the inversion"), **max = 2φ = 3.2361** ("the dispersed edge bound"). 2φ − 2 = 2/φ exactly. max/min = φ²; max·min = 4, so the limits are conjugate under the inversion r → 4/r, fixed at r = 2.
- **The transit:** two arbiter steps (240°, ×φ²) carry 2/φ → 2 → 2φ and "land the observer on the next vertex".
- **A correction inside the document:** "The arbiter transit stays within the cell and its neighbour cells; it is not a scale ascent. (Correction to an earlier framing that read the transit as an up-scale move.)"
- **Two structures "not to be conflated":** the H30 loop is the icosahedron's 30 edges; traversed with orientation it is 60 directed edges = 4π, "visiting each of the 12 observers exactly 5 times". "12 does not divide 30; 12 divides 60. The doubling is forced by the binary (double) cover."
- **Its own scope note:** "The ×φ² magnitude of the transit is trivial (any ×φ² spans 2/φ → 2φ)." The content is that the limits are native and the mover is unique.

**The Global Transform Process — "a three-transform ordered sequence over three fields"**
- **The central statement:** "A single transform cannot be the global transform: applied alone it would disjoint the information across the lattice. The global transform is therefore an ordered sequence of three, one per native field."
- **Three native fields, by development angle:** flat (0), curved-72 (2π/5, order 5, "the pentagon step"), curved-36 (π/5, order 10, "the φ/2 overlap / antiprism"). The arbiter transit angle is the order-3 development, 120°.
- **The sequence:**

| Step | Field | Angle | Operation | Scale |
|---|---|---|---|---|
| T1 | curved-72 | 72° | ÷ φ | 2φ → 2 |
| T2 | curved-36 | 36° | ÷ φ | 2 → 2/φ |
| T3 | flat | 120° (arbiter transit) | transit only | holds at 2/φ |

- **Three requirements it is built to meet:** preserve information cohesion; reduce the edge maximum to the interior minimum; close on the arbiter's transit angle.
- **A correction forced by the test:** T3 "must NOT be an inversion fold here — applying r → 4/r at the min would return 4/(2/φ) = 2φ and re-open the edge". "The last transform is transit-only."
- "The curved pair (72 + 36 = 108°) does all the scale work; the arbiter's 120° is pure transit." Total 228°.
- **Its own scope note:** identifying the flat step with the physical arbiter transit "is a reading, not a proof".

**What these two add to the trail (recorded, not judged)**
- **The plainest statement so far that the construct is a composition of distinct things in a fixed order.** Three fields, three transforms, one sequence, with an explicit reason a single map will not do.
- **The field limits 2/φ and 2φ are defined here** as the interior and edge bounds of the golden-rectangle chain, with seat 2. They are radii of a cell-level transit. My September notes recorded that I had misread these two numbers as Lorentz factors at shells and had to retract it; this is the definition I should have been working from.
- **The 108° of 6 July returns.** On the morning of 6 July the "global leak" was 108° with trace −1/φ, and the cascade from it to the cell deficit was declared dead. Here 108° = 72° + 36° is the angle swept by the two curved transforms that do the scale work.
- **The arbiter is given a motion.** In the axioms it holds the global view and breaks ties; on 6 July morning it disperses a co-rotated mode into the two rings; here it is the order-3 screw that moves every observer and cycles the three registers. Each is the same role described at a different level.
- **Order 30 versus order 60** is stated as edges versus directed edges, which is the same doubling as the tick's C¹⁵ = −1, C³⁰ = +1 on the carrier and −1 at 30, +1 at 60 on the spinor lift.

### V_6 New Findings — The Coupling (8 Jul 10:26)

Source: `CurrentNewTheoryV_6(Final)/New Findings/PrimeFramework_CouplingFindings`. Self-described "Companion to the Bridge Findings" (Bridge Findings itself still not located — open trace).

**New in this document**

| Item | Statement | Document's own grade |
|---|---|---|
| Stress has one destination | No bend channel (developments are group-valued constants, dθ ≡ 0); no uniform channel (flat load = Haar direction, removed by mean-subtraction). Stress from the ×φ scale above goes only to the isotypic mode registers of the walk. | THEOREM |
| Gap mode ownership | Walk gap eigenvalue φ/2 has multiplicity 4 = 2² and belongs only to the spinor-2 block (the transport register, tick eigenvalue 6φ). | THEOREM |
| **G_nat = κ · τ₂, τ₂ = 2φ²** | τ₂ = Σ(φ/2)ᵗ = 1/(1−φ/2) = 2φ², the integrated persistence of the spinor-2 mode. Same value as before (2φ²π²/9 = 5.741991); what changes is that κ/gap now has named parts: (wall curvature quantum) × (persistence of the transport register). | THEOREM |
| Amplitude channel excluded | Only the state channel couples; A (quadrature side) enters G_nat nowhere. | THEOREM |
| Sag profile of a unit defect | Exact rationals per class: defect +3701/3150; C (order-10, +φ/2) +2309/1050; near spine +32/525; mirror wall (order-6) +73/90; **Clifford equator −1 exactly**; C^gal −368/525; WALL (order-3) −127/90; far spine −1091/1050; antipode −299/3150. Sign boundary is the equator. Two mirror walls jointly −3/5. | THEOREM (values); identification of −3/5 with the 3:5 torsion ratio OBSERVATION |
| Stress triage | τ_d = d/(d − χ_d(C)) = 1/(1 − λ_d/12). Spinor 2: 2φ² (retained); colour 3: 3φ/√5 (conducted); Clifford 4: 4/3 (weakly held); 5-plet: exactly 1 (transparent); 6, 4′, 3′, 2′: < 1 (reflected, phase-inverted per tick). | THEOREM |
| Massless ⇔ stress-transparent | χ₅(C) = 0 gives both the massless 5-plet (R26) and τ₅ = 1. "One vanishing, two facts." | THEOREM |
| Golden pair law | τ_d · τ_d^gal = d²/(d² − d − 1), pole at d = φ. Spinors (2,2′): 4. Triplets (3,3′): 9/5. **Stated only for the Galois-paired irreps; "the Galois-fixed irreps (4, 5, 6) sit outside the pairing and the law correctly does not apply to them."** | THEOREM |
| Retention form of the mass law | m_d = 12·√\|(1 − 1/τ_d)(1 − 1/τ_d^gal)\|. Reproduces the Sym tower {12, 6, 4, 3, 0, 2} and the matter-lattice spectrum {12, 4, 4, 0}. Interpretation fixed: "stress retention is mass." | IDENTITY (verified) |
| Field equation as steady state | Sustained stress σ per tick → stored spinor load 2φ²σ → deficit response G_nat·σ. Regge–Einstein (curv − Λ) = G_nat·ρ̂ is the fixed point of stress flow. | THEOREM (structure) |
| Imprint step | That each retained spinor unit registers exactly κ of deficit. Needs the deformation theory listed OPEN at R15. | ASSERTED / OPEN |
| Lepton battery | Q: 0.6666645 vs 2/3 (3.3×10⁻⁶ rel.); A: 1.414209 vs √2 (3 ppm); δ: 12.7325° vs 12.7356° (0.0031°, about 8× experimental error). Residual sits entirely in δ, about 70× separation from Q. | CONSISTENCY |
| Other sectors | Up-type Q_meas 0.849 (repeats the earlier structural-invalidity figure). Down-type 0.731 vs native 0.746, flagged inconclusive because the check mixes renormalization scales; the document says the corpus's 0.746 claim "should state its scheme". sin²θ_W 1/φ³ = 0.23607 vs 0.23122 at M_Z (2.1%). Neutrino Δm² ratio "unauditable until the corpus writes the native-form-to-ratio mapping". | noted without weight |
| The sag door | Exact identity: 2π/5 − arccos(1/3) = ε/5. One-parameter form: effective dihedral = flat + s·(ε/5), so δ(s) = δ_native − s·ε/10. Data asks for s = (4.17 ± 0.49)×10⁻³; with it the ratios are 1 : 206.80 : 3477.94 vs measured 1 : 206.77 : 3477.37. | CONSISTENCY |
| Candidate s = 1/240 = 1/(2·\|2I\|) | Leading of 7 named constants inside the window (0.1% from centre; next ε/30 at +2.6%, π/720 at +4.6%). Document's own words: "numerology-grade until derived". | OBSERVATION |
| Derivation target | Show a codim-3 defect's self-sag deforms incident cells by 1/(2\|2I\|) of the flat→spherical gap. Stated consequence if it succeeds: "retires the early-universe mass-variance patch". | target |

**Changed against earlier versions**

- G_nat: value unchanged from Theory V_0 (2φ²π²/9). The reading changes from "quantum over rate" (κ/gap) to "quantum × persistence" (κ·τ₂). The document calls this a status upgrade.
- Mass law: the 12/d form of V_4 is restated through retention; same numbers, new mechanism. The tick eigenvalue λ_d/12 is named "per-tick retained fraction of load".
- First appearance of the flat-dihedral conditional being given a correction parameter (s) rather than standing as a bare conditional.
- The spectrum is written {12, 4, 4, 0} for the matter lattice here, alongside the full tower {12, 6, 4, 3, 0, 2}. The restriction to {12, 4, 4, 0} first enters at the V_5 Proof Ladder R26 (8 Jul 00:15), where the text attributes it to referee G2; see the V_5 Proof Ladder entry. The Coupling document carries both lists.

**[REFEREE-DRIVEN]** One mention: "The referee's G9 downgrade is narrowed, not discharged." Logged for provenance only; no weight. The ASSERTED tag on the imprint step is the document's own open item (R15) and is recorded as such separately from the referee wording.

**For later comparison (not a judgment):** the golden pair law is stated with an explicit scope limit (paired irreps only). Watch whether later versions keep that limit.

### V_6 New Findings — The Scale-Link Bridge (8 Jul 10:43)

Source: `CurrentNewTheoryV_6(Final)/New Findings/PrimeFramework_ScaleLinkBridge`. Title line reads "S = M∘R(π/3)"; the body states B1 as S = M∘L(g₆). Both forms appear in the same document; recorded as written.

**New in this document**

| Item | Statement | Document's own grade |
|---|---|---|
| **B1 (scale-link)** | S = M∘L(g₆): the ×φ dilation of A4 composed with left multiplication by an order-6 element ("one ascent plus one servicing step"). 60° per ×φ step; the scale repeats per ×φ². "The map itself is the new axiom-level input." | DEFINITION / ASSERTED (bridge) |
| S² | φ² / 120° = one band crossing = one wall quantum 2π/3. "The cascade's harmonic and the metric torsion quantum are the same event." | THEOREM given B1 |
| S³ | −φ³: the duality bit flips every three steps. | THEOREM given B1 |
| S⁶ | ℤ/6 closure: "the hypercharge lattice is the cascade's winding register." | THEOREM given B1 |
| Field limits native | 2φ and −2/φ are the roots of x² − 2x − 4 (golden polynomial dilated by escape radius 2). Product 4, geometric mean 2 = carrier diameter. Equivalently 2 × the eigenlines of M. | THEOREM |
| Reading of the band | Below 2/φ: the rung below, unresolvable. Above 2φ: escaped to the rung above. "A2-style nearest-neighbour adjacency pointed along the cascade." | reading |
| φ² as fundamental cell | φ² = φ + 1 is the first power expressible in lower ones; one band of width φ² is a fundamental cell of the tower. | stated |
| Three independent φ² roots | (1) spectral gap 1/(2φ²) from adjacency eigenvalue φ/2; (2) \|r_triplet\| = φ² from character theory (R26); (3) pole of the golden pair law. The document says everything else (τ₂, band ratio, eigenline ratio) derives from these and "the convergence is real and is exactly three". | THEOREM |
| Mandelbrot dichotomy | Amplification channel crosses one band per tick (escaping exterior); mass channel \|r·r^gal\| = 1 (bounded orbit). Bounded/escaping = Galois-invariant/covariant. | COMPARISON |
| **G_nat = ½·κ·(2φ)²** | Spinor persistence pair (2φ², 2/φ²) = ((2φ)²/2, (2/φ)²/2). Coupling written in the edge limit. | THEOREM |
| Packing theorem | Nested copies at adjacent vertices need radius < 1/(2φ); 1/φ and 1/φ² overlap; first admissible golden factor is 1/φ³, numerically the native sin²θ_W. | THEOREM (bound) |
| Nesting branch | Branch A (informational): rung factor unconstrained. Branch B (spatial): rung factor φ⁻³, one spatial rung = 180° = one duality flip. "The branches are different theories with different tests; the corpus must choose." | OPEN |

**Changed against earlier versions**

- Compared with the Arbiter Golden Screw (S = φ·R₁₂₀) and the Global Transform Process (ordered T1 72° → T2 36° → T3 flat/120°), this document's S turns 60° per ×φ step and reaches 120° only at S². Three different angle-per-step statements now sit side by side in V_6 New Findings. **Recorded as a difference between documents, not resolved here.**
- G_nat now has three written forms across the corpus so far, all the same number: κ/gap (Theory V_0), κ·τ₂ (Coupling), ½κ(2φ)² (this document).
- B1 is introduced as new axiom-level input, which the document itself distinguishes from everything derived on the carrier.

**Open trace kept:** where B1 is later withdrawn or restricted (September notes: "inadmissible under A4"). Not yet seen in the read.

### V_6 New Findings — Session IV: The Budget, the Currency, and the Conductor (8 Jul 15:55)

Source: `.../New Findings/PrimeFramework_Session4_Conductor`. Written "for a reader coming in fresh"; closes with a section addressed "For Kevin, in one line each" and the sentence "this is the same lattice where you talked him out of distance". Provenance note only: the document is written to the collaborator, in a third-person voice about the author.

**New in this document**

| Item | Statement | Document's own grade |
|---|---|---|
| Budget identity **d·m_d = \|C\| = 12** | m_d = (12/d)·√\|N(χ_d(C))\|, N the field norm in ℚ(√5). Character column of the neighbour class {1, φ, φ, 1, 0, −1}; every nonzero value is a unit of ℤ[φ], norm ±1, so m_d = 12/d. Identified as cyclotomic units of ℚ(ζ₁₀)⁺. | THEOREM |
| d = 5 resonance | sin(5·π/5) = 0: "Masslessness = dimension matching the clock order." | THEOREM |
| Composite seats | 3⊗3⊗3: exactly 1 singlet (proton seat). 3′⊗3′⊗3′: exactly 1 (shadow baryon). 3⊗3⊗3′, 3⊗3′⊗3′, 3⊗3′: 0 ("neutrality cannot cross the Galois divide"). 3⊗3: 1. 2⊗2: 1. 2⊗2⊗3: 1. Spinor 2 inside 3⊗3⊗3: 0 (w-grading). | THEOREM |
| Register additivity | Baryon 3×4 = 12, zero deficit; di-spinor 2×6 = 12; meson 2×4 = 8, deficit 4. | THEOREM (arithmetic) |
| Vertex capacity | 2π nats = 9.0647 bits; 1 rad ≡ 1 nat. Fill time = 2π/(2π/5) = 5 ticks = causal diameter. One vertex = 5 Dirac quanta (2π/5) = 3 metric quanta (2π/3). ε = 0.1284 nats. Distinguished from configuration information ln 120 = ln 12 + ln 10. | THEOREM given a stated DEFINITION (convention) |
| **Mass is stuck phase** | With 12 ↔ 2π: singlet 2π; spinor π; colour 2π/3 (one wall quantum); Clifford π/2; 5-plet "would-be 2π/5 = the per-tick clock step: drains perfectly"; 6 → π/3. Meson deficit 4 = one missing wall quantum. | THEOREM given the 12↔2π DEFINITION |
| Fence | π/6 = 0.523599 and 2φ²/10 = 0.523607 are not equal (miss 1.5×10⁻⁵). "Never merge them." | RECORDED |
| Arbiter fingerprint | **δ = π/15 + ε/10 = 12° + ε/10**: one step of the order-30 clock plus one ring node's share of ε. | IDENTITY (exact) |
| Arbiter distribution protocol | ε distributed evenly to the 10 ring nodes each cycle; s read as the exchange rate between the frustration ledger and the mass ledger. | CONJECTURE (anchored) |
| The conductor | Two families of 20 hexagon (60°) rings on the same 120 vertices. Left-flow family: all twenty wind at +3√3. Right-flow family: splits 10/10 in sign, magnitudes √3·{3, √5, 1}. Only 2 of 40 rings shared (polar terminals). | THEOREM (winding facts) |
| Transformer reading | Deficit descends on one polarity, credit returns on the other. Support cited: order-6 eigenvalue −2; sag ledger +73/90 on order-6 vs −127/90 on the wall; order-6 register Galois-self-conjugate. | OBSERVATION |
| Orientation | Up/down labels readable "only because the arrow trivializes the orientation torsor"; called the third appearance of the R23 pattern. | stated |
| Axle theorem | Each hexagon winding has a Clifford-orthogonal partner hexagon at uniform 90°, threading it once; the relation is mutual. | THEOREM |
| Threading | Of the 12 decagon generation fibres, 3 intersect each winding (taps) and 9 thread it, all with the same link sign. | THEOREM |
| No straight descent | Within a scale only the 60 diameters are straight; between scales B1 makes the 60° twist mandatory. | THEOREM (uses B1) |
| Open | m_p/m_e, binding energy (two-defect problem), Kirchhoff flux balance. | OPEN |

**Changed against earlier versions**

- Mass law gets a third written form in two days: 12/d (V_4), retention (Coupling), field-norm of a golden unit (here). Same numbers each time.
- "Mass = stuck phase" and "information is angle" are new language. Two normalizations are introduced and labelled as definitions by the document itself (1 rad ≡ 1 nat; 12 ↔ 2π).
- The Sym-tower list here is {12, 6, 4, 3, 0, 2} with the 6 at mass 2. The neighbour-class character column is given as {1, φ, φ, 1, 0, −1}.
- The −3/5 mirror-wall figure from the Coupling document is tied here to the 3:5 quantum partition of the vertex.
- "No straight descent" depends on B1, which the Scale-Link Bridge graded DEFINITION/ASSERTED. The dependency is the document's own; recorded so it can be followed if B1 changes status later.

### V_6 New Findings — Holonomy of the Global Transform Process: the six-cycle closure (9 Jul 02:51)

Source: `.../New Findings/PrimeFramework_HolonomySixCycle`. Timestamp note: the docx metadata carries 9 Jul 02:51 in one field and 8 Jul 05:50 in the other; placed here by the later one. If the earlier one is the true writing time, it precedes the Coupling document.

**New in this document**

| Item | Statement | Grade |
|---|---|---|
| Cycle | The ordered three-transform sequence run as a loop: field rises 2/φ → 2φ, edge inversion folds it back to 2/φ. | definition of the object |
| Per-cycle holonomy | **(−1)·g₃² = −g₃²**. RISE = g₃² (240° per cycle). FOLD = the edge inversion = the central −1 (antipode of v₀). | THEOREM |
| H1 | One order-3 loop is ×φ³ with 360°; the non-closing part is the dilation φ³. | THEOREM |
| H2 | Rotation returns at 3 cycles. | THEOREM |
| H3 | The fold is the central −1 and flips spinor sign. | THEOREM |
| H4 | Sign returns only at even cycles. | THEOREM |
| H5 | **Full closure at lcm(2,3) = 6 cycles.** | THEOREM |
| H6 | Hidden sign inversion at cycle 3: Q₃ = (−1,0,0,0). "A rotation-only reading (mistakenly) reports closure at three." | THEOREM |
| Table | Accumulated quaternion per cycle: (+½,0,+0.3090,+0.8090), (−½,0,+0.3090,+0.8090), (−1,0,0,0), (−½,0,−0.3090,−0.8090), (+½,0,−0.3090,−0.8090), (+1,0,0,0). Scale bounded throughout. | VERIFIED |

**Changed against earlier versions**

- First document to compute a holonomy **of the global transform process** as distinct from holonomy of lattice loops. The word "holonomy" is here used for the return behaviour of a scale cycle (rise plus fold), and the closure criterion is return of scale, rotation and spinor sign together.
- The Global Transform Process document (8 Jul) gave the sequence; this one runs it as a cycle and adds the fold as the central −1.
- Here the rise step is "×φ with a 120° turn" (g₃), matching the Arbiter Golden Screw, where the Scale-Link Bridge's B1 uses 60° per ×φ step (g₆). Both give ℤ/6 closure by different routes (S⁶ there; lcm(2,3) of −g₃² here). **Recorded as two statements side by side.**

### V_6 New Findings — The Golden Helix and the Dynamo (9 Jul 03:11)

Source: `.../New Findings/PrimeFramework_GoldenHelix_Dynamo`. Companion to the Six-Cycle, Session IV and Bridge Findings. Cites a "standardized convention" document and the three fields Ωᵐ, Ωⁿ, Ωᶠ (major, minor, flat; ΞΩᶠ = 0) "per convention doc" — that convention document has not yet appeared in my read (open trace).

**Conventions stated here (first explicit statement in the read)**

- Development angles are the trace-defined SO(3) angle in [0°, 180°]. "The raw double-cover label 240° is never written as a rotation; g₃² is a 120° rotation entering twice per cycle."
- **"Scale (×φ) is M-ledger arithmetic under A4 and is never a factor of any carrier element; holonomy and ledger are separate columns by construction."**
- W(c), the wall of c: {w : ⟨c,w⟩ = −½}. "A role, never a place." W(+1) = K₃, W(−1) = K₆.
- t₀ (current tick 0..29), T_c (completed 30-loops), T_t = 30·T_c + t₀.

**New in this document**

| Item | Statement | Grade |
|---|---|---|
| h = −g₃² | Per-cycle holonomy element; in K₆; order 6; **h² = g₃ exactly**; h³ = −1. | THEOREM |
| Helix core ⟨h⟩ | ℤ/6 subgroup; one of exactly 10 (one per 3-fold axis); contains both poles ±1. | THEOREM |
| Helix theorem | Start +1 at ledger radius 2/φ; each rise step left-multiplies by g₃ and multiplies the ledger by φ; the fold multiplies position by −1 and inverts the ledger r → 4/r. Result: 18 stations = 6 cycles × 3; 6 distinct vertices = exactly ⟨h⟩; three radius tracks 2/φ, 2, 2φ; each (vertex, radius) pair once. "Hexagonal in support, golden only in its ledger." | THEOREM |
| H7 advance law | In exponents of h: rise +2, +2, fold +3; 7 ≡ +1 (mod 6). One core vertex per cycle. Without the fold: +4 per cycle, gcd(4,6) = 2, closes at 3 cycles on half the core. "The sign inversion at cycle three and the full-core coverage are one mechanism." | THEOREM |
| Clock decomposition | **C⁶ = left multiplication by g₅** (Dirac ring); **C¹⁰ = right multiplication by an order-3 element** (arbiter stations, ten triads per loop); **C¹⁵ = right multiplication by g₆³ = −1** (antipode). "The clock's half-period IS the fold." Verified for all 480 generator pairs. | THEOREM |
| Thread signatures 𝒯 | Over all 480 pairs, two Galois families of g₅. 72° family: plane rates 12° and 132°, 𝒯 = (1, 11), 240 picks. 144° family: 84° and 156°, 𝒯 = (7, 13), 240 picks. In the 72° family the slow plane turns exactly 12° = t₀ per tick. | THEOREM (exhaustive) |
| **Correction to R8** | The Proof Ladder's R8 verification line gave windings (3, −3) for the order-30 orbit. Scan of all 14,400 two-sided maps v ↦ a·v·b: rates (±36°, ∓36°) arise only from one-sided multiplication by an order-10 element, period 10. (3, −3) belongs to v ↦ v·g₁₀, "transplanted onto the order-30 orbit's row". | CORRECTION |
| (1, 11) | Equals the R:T = 11:1 boundary ratio and the R17 prime. "Coincidence the null hypothesis." | OBSERVATION |
| Dynamo parts | Stator/coils and flux linkage from Session IV; rotor = the helix; commutator = h³ = −1 at cycle three. | THEOREM each |
| Dynamo reading | That the assembly functions as a dynamo/transformer physically. | OBSERVATION |
| Lag field | lag = latitude band of Re(v·center), one tick per 36° band; nine chords → six lag values. Pole loop spans lag 0–5; the −φ/2-chord loop nearly isochronous. Four clock loops couple as a path graph 0–1–2–3; 480 of 720 edges run between loops; loops 0 and 3 share none. | THEOREM (counts); transmission-line reading OBSERVATION |
| Fold = half-period | Helix fold and C¹⁵ are the same central −1; suspected single synchronization point for all C₂-odd bits. | OBSERVATION, computation stated |
| Flux-linkage coupling | Helix circulation coupling to load on the nine threading generation fibres; test = sag profile on a lattice carrying a helix current vs at rest. | CONJECTURE, computation stated |
| One rotor or ten | Whether the ten helices co-rotate. | OPEN |

**Errata this document applies to the Six-Cycle document (its own list)**

1. The phrase "arbiter rotation" in the Six-Cycle §1 is retired: "the rotation is g₃'s, and the arbiters live at the clock's C¹⁰ stations, not in the rise."
2. "240° per cycle" replaced by the convention-compliant statement.
3. H1 split: H1a angular return (THEOREM); H1b golden dilation φ³ per order-3 loop (LEDGER ARITHMETIC under A4).

**Changed against earlier versions**

- The scale factor is moved off the carrier and onto a separate ledger. Earlier documents the same week wrote the scale and the rotation as one composed map (Arbiter Golden Screw S = φ·R₁₂₀; Scale-Link Bridge S = M∘L(g₆)). This document keeps both but in two columns and says so as a convention. Recorded as a change in how the object is written; whether B1 is affected is not stated here.
- The clock's three sub-clocks are assigned sides: left (g₅), right (order-3), right (−1). This is the first place in the read where the L/R split of the tick's powers is tabulated.
- R8 is corrected by the framework itself (not by referee input).
- New grade word in use: LEDGER ARITHMETIC; also CORRECTION as a grade-table entry.

### V_6 New Findings — The Dynamo: Complete Representation (9 Jul 12:19)

Source: `.../New Findings/PrimeFramework_Dynamo_Complete`. Self-described "Ledger chapter". Absorbs the Golden Helix document.

**New in this document**

| Item | Statement | Grade |
|---|---|---|
| Rotor assembly | 10 cores, pairwise sharing only the poles; their 40 non-pole vertices partition K₃ ∪ K₆ exactly (2 from each wall class per core). Each core has 2 order-3 drivers (an inverse pair); each of the 20 order-3 elements drives exactly one core. | THEOREM |
| Reversing gear | h is conjugate to h⁻¹ by exactly 6 elements, all order 4 (Clifford class). Normalizer of a core = dicyclic of order 12. Conjugation transitive on the 10 cores. | THEOREM |
| Handedness | The 6 reversing conjugators are proper rotations, so in the carrier alone the two helices of a core are congruent; "the screw handedness lives in (carrier angle × scale ledger) and is arrow-priced". Called the fifth appearance of the R23 torsor pattern. | THEOREM + reading |
| Co/counter-rotation | Given the arrow as the clock's tick sense: driver g₆² co-rotates (h = +g₆); driver g₆⁴ counter-rotates (h = g₆⁻¹). | THEOREM given arrow |
| Shared commutation | All ten helices reach h³ = −1 at the shared shaft: "a shared physical location, not a timing coincidence." | stated |
| Great hexagons | Only side overlap +½ is feasible for a planar regular hexagon. Exactly 200 great 60° hexagons, all planar, all one-sided cosets of the 10 cores; exactly 10 through the centre, all containing both poles. | THEOREM (exhaustive) |
| Causal hexagons | 5,562 six-cycles of lattice edges through the centre. 480 radial hexagons with lag profile (0,1,2,3,2,1); every one turns at the Clifford equator (Re = 0); strictly hemispheric. All 30 gates used, 16 per gate per hemisphere. The 60° chords are non-transferable (A2a); these edge hexagons are "the transferable shadow of the servicing ℤ/6". | THEOREM (exhaustive) |
| Sixty staircases | Affine rank 3, centroid magnitude φ/2, mirror symmetric. 30 wall-routed, 30 Dirac-routed (touching no core). Each wall-routed staircase's two K₆ waypoints lie in two different cores; each core bridged by exactly 6. | THEOREM |
| **Petersen wiring** | Bridge graph on the 10 cores: 15 pairs, multiplicity 2, 3-regular, srg(10,3,0,1) = Petersen graph, doubled. | THEOREM |
| Cores ↔ tetrad pairs | Kneser reading; "bijection unverified". | OBSERVATION |
| Witness counts | Common neighbours: φ/2 pairs share 5; 60° pairs 3; 72° pairs 1; farther 0. Census 120 / 720 / 1,200 / 600; every vertex in 20 cells, every edge in 5. | THEOREM |
| **Drive and return identified** | Session IV's two hexagon families are the LEFT and RIGHT cosets of a single core; the two shared rings are the normalizer cosets. "Left action turns both invariant planes together (coherent — the drive); right action counter-rotates them (split — the pickup)." | construction THEOREM; drive/pickup assignment OBSERVATION |
| Current experiment I (drive only) | Biased random walk β = 0.25 on 348 directed lanes. Least-squares potential exactly class-pure (one value per Re band); curl residual 0.239; walls current-dead; drive loops and pole pentagons silent; 360 eddies, 144 left : 144 right : 72 flat. Verdict: "an achiral radial pump cannot select a hand". | THEOREM (counts); shear-roller reading OBSERVATION |
| Current experiment II (drive + return) | Return = right-coset family, oriented inward, 300 lanes, 162 head-on conflict edges. 870 eddies; 394 right : 388 left : 88 flat (**net +6**); 6 spikes, all on polarity-crossing edges Re −0.309 ↔ +0.309 (6 of the 12 such edges); gates 24 swap / 6 do not. | THEOREM |
| Tilt ladder | Eddy-plane tilts 0°, 20.9°, 35.3°, 54.7°, 69.1°, 90° with counts 36, 102, 228, 336, 108, 60. Sines {0, 1/φ, 1, √2, φ, √3}/√3. 35.26° = ½·arccos(1/3). | counts THEOREM; closed forms OBSERVATION |
| Six-thread | Net handedness +6; six spike edges; six non-swapping gates; six isocharge antipodal pairs. Whether one structure: UNTESTED. | UNTESTED |
| Induced field | Biot–Savart on the steady-state currents in the Im 3-space, "an analogue computation and is recorded as one". Net field zero; exact zeros at both poles; Dirac bands nearly pure radial (lateral fraction 0.052); at every K₃/K₆ winding vertex the lateral field is exactly perpendicular to the core axis. | THEOREM (analogue); wrap reading OBSERVATION |
| H2 antipodal charge | ρ = π − 1/120 on the loaded circuit. Poles in static inversion: ρ(+1) = −1.246×10⁻³, ρ(−1) = +2.673×10⁻³, ratio −2.145 ("not identified with any native constant; open"). Shaft sign pattern [−,−,+,+,+,−]. Anomaly: the Re −0.309 band is charge-inverted against its hemisphere. | THEOREM (analogue) |
| Open list | 8 stated computations, "none run": intersect the four six-sets; verify the Kneser bijection; test whether the doubled Petersen multiplicity is a chirality pair; identify or fence −2.145; signed eddy table; flux-linkage test proper; synchronized C₂-flip census; the six silent vs six spiking hinge-crossers. | OPEN |

**Changed against earlier versions**

- Session IV's "two families of twenty" get an algebraic identity: left cosets vs right cosets of one ℤ/6 core. The drive/pickup distinction becomes a left/right-action distinction. This joins the earlier L/R material (left = registration/transport, right = the dual) to the conductor picture.
- Dynamics enter for the first time as a modeled current (biased random walk with an explicit β) rather than as exact algebra. The document labels these as experiments and the field test as an analogue.
- The handedness result is conditional on the return line being closed: drive alone gives exact balance, drive plus return gives net +6.
- The Golden Helix's open item "one rotor or ten" is answered in part: ten windings, one shaft, direction arrow-selected; co-rotation question restated as the R23 torsor.

**Set 6 New Findings: what the six documents do in sequence (8–9 Jul)**

| Order | Document | What it adds to the one before |
|---|---|---|
| 1 | Coupling | Where stress goes; G_nat = κ·τ₂; sag profile; retention mass law; sag door s |
| 2 | Scale-Link Bridge | B1 (S = M∘L(g₆)) as new input; field limits native; G_nat = ½κ(2φ)²; nesting branch open |
| 3 | Session IV | d·m_d = 12; mass = stuck phase; δ = 12° + ε/10; two hexagon families; axle and threading |
| 4 | Six-Cycle | Global process as a cycle; per-cycle −g₃²; closure at 6, sign flip at 3 |
| 5 | Golden Helix | Scale moved to a separate ledger; helix on one ℤ/6 core; C⁶/C¹⁰/C¹⁵ sides; R8 corrected |
| 6 | Dynamo Complete | Ten cores; Petersen wiring; families = left/right cosets; current experiments; net +6 |

**Differences between documents in this group, recorded and not resolved**

1. Angle per ×φ step: 120° (Arbiter Golden Screw; Six-Cycle rise), 60° (Scale-Link Bridge B1), 72° then 36° then flat (Global Transform Process).
2. Scale as a factor composed with a carrier element (Golden Screw, B1) vs scale as a separate ledger "never a factor of any carrier element" (Golden Helix convention).
3. "Arbiter rotation" in the rise (Six-Cycle §1) vs arbiters at the C¹⁰ stations (Golden Helix erratum). The later document says the earlier phrase is retired.

### New Theory V_4 → V_5 (Final): Proof Ladder (created 8 Jul 00:15; file last modified 13 Jul 05:30)

Read out of sequence (after the New Findings) because of its 13 July modification stamp; by creation time it belongs with the V_5 Field Equations. Only one version of the file exists in the repos, so what was edited on 13 July cannot be separated from the 8 July text. 375 → 376 lines; 17 referee citations (Items 1–3, follow-up, G2, G6, G7 ×3, G8, G9 ×3, G10, ground rule 1 ×2).

**[REFEREE-DRIVEN] rung changes — logged for provenance, no weight**

| Rung | Framework's own statement (V_4) | Text after referee input (V_5) | Cited |
|---|---|---|---|
| Preamble | Labels: THEOREM, CONDITIONAL, CONSISTENCY, COMPARISON, OPEN | Adds ASSERTED, CONJECTURE, DEFINITION | ground rule 1 |
| R1 | "Carrier forced to 2I." A4 + A5 force a non-crystallographic Coxeter symmetry; A5 excludes crystallographic groups. THEOREM | Title becomes "Carrier = 2I". d = 4 derived from the observer algebra ℍ (R2); non-crystallographic derived **from A4, not A5** (a lattice is a privileged absolute scale; φL ⊄ L). "Carrier = observer-state configuration" labelled INPUT | Item 2 |
| R10 | Generation count exactly 3, forced by 3¹ ∥ 120. "G2 closed." THEOREM | Count 3 "given A3"; the order-3 axis "supplied by A3 … not a carrier theorem". ASSERTED given A3 | G8 |
| R12 | "Transport is flat; the two torsion sectors 2π/5 and 2π/3 (teleparallel)". Weitzenböck connection; "gravity lives in torsion, not curvature". THEOREM | Title becomes "the native curvature object (edge-transport commutator)". Full worked triangle with coordinates added; P = [u₁⁻¹, u₂⁻¹] verified over all 3,600 oriented triangles and 720 edge-links. Torsion/teleparallel identification CONJECTURE | Item 1, follow-up, G9 |
| R14 | κ = (π/3)², THEOREM | Number THEOREM; "gravitational interpretation" CONJECTURE | (via R12/R15) |
| R15 | Regge–Einstein, THEOREM. Schläfli Σ L dθ = 0 listed as a check | "G_nat := κ/gap is a DEFINITION"; Schläfli check called trivial (0 = 0) | G9 |
| R19 | su(3)_c native, THEOREM | Closure THEOREM; identification with QCD colour COMPARISON | G10 |
| R21 | Forced left-handedness, geometric route: retrograde = 288° + ε = 295.356° in one tick violates A2b. THEOREM | Antiprism handedness THEOREM; the forcing argument ASSERTED and "withdrawn for this route" | G7 |
| R22 | Only the left couples; "maximal weak parity violation is forced". THEOREM | Homomorphism/anti-homomorphism THEOREM; identification with weak parity violation COMPARISON | G7 |
| R24 | "The independence of the two within-observers (A3) forces A = √2." THEOREM | Identity THEOREM; A = √2 ASSERTED ("THE GRANT") | Item 3, G6 |
| R26 | mass_d = 12/d over the tower {12, 6, 4, 3, ·, 2}; 5-plet massless. THEOREM | Restated over the matter lattice {1, 3, 3′, 5}: {12, 4, 4, 0}; the tower "must not be presented as being over the matter lattice". Two channels (mass / amplification) written out; 3 and 3′ share mass 4 and differ only in amplification (−φ², −1/φ²) | G2 |
| Closing | "Gravity is teleparallel (torsion, forced); su(3)_c, colour/flavour MUB, flavour≡generation, the mass law, the completed sector map, and forced chirality are native theorems." | List of downgrades "following the independent review" | — |

**Changes with no referee citation in the text**

| Rung | V_4 | V_5 |
|---|---|---|
| R16 | √6 native via the half-angle of arccos(1/3). Conditional premise | √6 = √2·√3 "UNCONDITIONAL (arccos-free)": √3 = 2·\|Im\| of an order-3 element; √2 = \|i − j\| between two orthogonal order-4 elements. Half-angle form kept "only as a secondary consistency form" |
| R17 | Prime 11: THEOREM – CONDITIONAL for the δ-sector | "THEOREM (unconditional integer 11)"; conditionality now enters only through ε |
| Conditional premise | arccos(1/3) survives in the fermion phase and in √6 / prime 11 | Survives "in exactly one place": the ½·arccos(1/3) term of δ |
| R29 | Colourless c = 2(1 − \|Q\|) listed as CONSISTENCY | c = 2(1 − \|Q\|) "SUPERSEDED … NOT carried as a live result" |
| R29 grade | CONDITIONAL (δ, on arccos(1/3)) | "THEOREM (δ, on arccos(1/3))" — the word changes while the condition stays |

### New Theory V_5 → V_6 (Final): all six documents (created 8 Jul 00:03–00:20; Field Equations, FE V_2 and Reproduction Reference modified 13 Jul 09:58–10:19)

**Identical to V_5:** Epistemology and Forward (zero differing lines). V_6 has no Notation Reference file. From V_6 on the file names carry the prefix "C-".

**Proof Ladder (8 Jul 00:19), 4 real changes** (the other differing lines are apostrophe encoding only)

| Rung | V_5 | V_6 |
|---|---|---|
| R12 step (5) | SO(3) angle "folded to [0,180°] via θ ↦ min(θ, 360° − θ)" | "the fold is FORCED, not chosen": θ_dev = arccos((tr R − 1)/2), in [0°, 180°] by construction. Edge-link tr R = 0 → 120°; triangle tr R = 1.618 → 72°. R(240°, n) = R(120°, −n) is the same rotation. [REFEREE-DRIVEN: cited "referee follow-up"] |
| R14 | — | Note added: the 2π/3 in κ is θ_dev, "NOT the raw double-cover 240°; using 4π/3 would give a 4× wrong κ" |
| R29 grade | THEOREM (δ, on arccos(1/3)) | CONDITIONAL (δ, on arccos(1/3)) — back to the V_4 word |
| Closing | — | Adds "The single conditional premise arccos(1/3) survives only in the δ term (R29)" |

**Field Equations, as modified 13 July — referee wording removed**

| Place | V_5 (8 Jul) | V_6 file as it stands (13 Jul) |
|---|---|---|
| Grade column, developments | THEOREM (dev.) · CONJ (gravity); THEOREM (dev.) · CONJ (torsion) | THEOREM; THEOREM |
| Grade column, κ | THEOREM (number) · CONJ (curvature) | THEOREM (number) |
| Grade column, one row | COND | THEOREM |
| F6 meaning | "…identification as physical TORSION … is a CONJECTURE (referee G9): no continuum, Newtonian, or TEGR limit is exhibited. The flat deficit ε is a flat approximation, not a development of q." | "The two developments (ratio 3:5) are provably distinct invariants (THEOREM)." Rest deleted |
| Quadrature meaning | "…A = √2 … and A = (√2+√3)/2 … are ASSERTED (amplitude identification)" | Clause deleted |
| κ meaning | "Calling κ a gravitational curvature quantum inherits the CONJECTURAL gravity identification…" | Sentence deleted |
| Regge–Einstein meaning | Schläfli-is-trivial sentence citing referee G9; "‖ρ̂‖² monotone is a genuine 2nd-law statement"; open item | All deleted; "A defining relation among the three native fields, not an independent law." kept |
| δ meaning | "(~0.3%, early-universe mass variance)" | "(EDIT: This value is absent the consideration of cascade effects and is not current to framework understanding)" |
| Result / End | Lists A = √2 ASSERTED, parity COMPARISON, "gravitational, colour-identification, and parity READINGS are conjecture/comparison per the review" | Those clauses deleted. Still present: "torsion/gravity meaning is CONJECTURE", "κ … conjectural gravitational reading", "G_nat and the Regge–Einstein equation are a DEFINITION" |
| Development angle | 240° → folded 120° | Trace-defined θ_dev, as in the V_6 ladder |

**Field Equations V_2 (13 Jul 10:16–10:19), 3 further changes**

- "cosmological mass variance widens all bands" → "Unimplemented cascade equations widens all bands".
- Contamination table: "clean (dev.); torsion/gravity conjectural" → "clean (dev.);".
- Result paragraph cut to: "No equation is founded on mass–energy equivalence (the contamination audit above is independent). G_nat and the Regge–Einstein equation are a DEFINITION, not an independent prediction; Measured masses appear nowhere in a derivation — only as checks." The CONJECTURE sentences on the developments and κ are gone.

**Reproduction Reference, as modified 13 July** (the V_2 file is identical to it)

- Quaternion product written out in full: (w₁w₂ − x₁x₂ − y₁y₂ − z₁z₂, w₁x₂ + x₁w₂ + y₁z₂ − z₁y₂, w₁y₂ − x₁z₂ + y₁w₂ + z₁x₂, w₁z₂ + x₁y₂ − y₁x₂ + z₁w₂). Carrier list gains the line for the 16 half-integer units.
- Deleted: "reading them as physical torsion / teleparallel gravity is a CONJECTURE (referee G9)"; "Absolute levels remain conditional on multiplet content (K2)"; the "retrograde … ASSERTED … COMPARISON, not a forcing (referee G7)" passage; "A = √2 … ASSERTED (amplitude identification, G6)" and the matter-lattice / G2 sentence; "[identification with QCD colour = COMPARISON, G10]"; "(generic ⇒ parity is comparison)"; "This is the sole surviving use of arccos(1/3)"; "(as consistency, not proof)"; "with arccos(1/3) confined to δ".
- Kept: the "referee Item 1" convention sentence for the index-ordered product, and the closing line "gravity as teleparallel torsion … mass as a closed integer law".
- Several deletions end mid-sentence ("(THEOREM)R11–R13]", "(THEOREM)[R21–R23]"), which shows text was cut by hand.

**What this pair of versions shows**

- The 13 July edits take referee wording back out of the V_6 Field Equations and Reproduction Reference. The removal is partial: the V_6 Proof Ladder, Epistemology and Forward were not touched and still carry it, and the Field Equations keep the DEFINITION wording for G_nat.
- So within the V_6 folder the documents no longer agree with one another on grades. **Recorded as a difference between documents in the same version, not resolved here.**
- Two new phrases dated 13 July: "cascade effects" and "Unimplemented cascade equations". These replace the "early-universe mass variance" explanation for the lepton-ratio residual. First sign in the read of the cascade equations as a named, pending body of work.
- The development-angle convention (trace-defined θ_dev, never 240°) is settled at V_6 and is what the Golden Helix document cites as "R12/F6".

### New Theory V_7 (Dynamo): all seven documents (docx metadata carries no timestamps)

Source: `CurrentNewTheoryV_7(Dynamo)/`. Later than 9 Jul 12:19, since it absorbs Dynamo Complete. Its order relative to the 13 July hand edits of V_6 cannot be fixed from the files: V_7 does not contain the 13 July phrase "Unimplemented cascade equations", and the 13 July V_6 edits do not contain V_7's tier structure. Every V_6 document is rewritten (differing lines: Proof Ladder 713, Field Equations 467, Epistemology 269, Reproduction Reference 232, Forward 132). A seventh document, **Branches**, is new. The Notation Reference returns.

**How V_7 was made, in its own words.** Changes are grouped into numbered change sets CS-01 to CS-07 and written by an auditing session that refers to "the originating session" and "the audit environment". Numbers that the audit could not recompute are marked UNREGENERATED and excluded. Referee wording is carried forward from V_5 (Proof Ladder 17 mentions, Epistemology 13, Forward 8, Field Equations 6, Reproduction Reference 6, Notation 3, Branches 0). Epistemology §7.3 now says the review "flagged twelve defects (G1–G12)"; V_5 cited G1, G2 and G6–G11 only. [REFEREE-DRIVEN grades in V_7 are those of V_5 unless listed below; no weight.]

**The change sets**

| Set | What it does | Where |
|---|---|---|
| CS-01 | **arccos(1/3) retired as a premise.** ½·arccos(1/3) = arcsin(√3/3) = arccos(√6/3) is the tilt of a canonical order-3 element off the within-plane. "The flat-cell Regge realisation is a consequence of 2T ⊂ 2I … not an input." | R29a, §0.2 |
| CS-02 | **L0 declared**: "The carrier is a configuration of observer-states: a finite subset of the unit group of the observer algebra, closed under the registration action." R1 becomes THEOREM given the declared layer. **R12 edge-link ordering corrected.** **R8/R9 windings corrected** to (1,11)/(7,13). | bridges table, R1, R12, R8, R37 |
| CS-03 | **δ residual re-tiered.** "Early-universe mass variance" superseded by the standing-lag fixed point. Sag-door target closed; **1/240 candidate retired**. The circulated "0.06σ" comparison "does not regenerate from any published τ mass" and is replaced by 0.53σ. | R29b, Epistemology §7.2 |
| CS-04 | **G_nat DEFINITION → THEOREM-identity with named parts** (κ·τ₂ = ½κ(2φ)²). Imprint step ASSERTED. Dual-Channel Principle introduced as a schema. | R15, R40, Notation |
| CS-05 / CS-06 | **Unregenerated numbers excluded**: the "5,562 six-cycles through the center" (audit finds 9,360 simple, 240 chordless); the t₀H₀ endpoint 0.9359. **Session-scope quarantine**: the analogue current and field experiments, H2 charge, tilt-ladder identifications, Kneser reading, cross-scale cascade pre-B1. **Amplitude identity adopted.** | R38, Branches §3, Epistemology §7.2 |
| CS-07 | **B1 admitted at the frontier** as "the corpus's sole flagged INPUT", quarantined at BR-8; "premise count 0 → 1, a deliberate trade". | Branches §5 |

**Proof Ladder: rung-level changes V_6 → V_7**

| Rung | V_6 | V_7 |
|---|---|---|
| §0.1 CONDITIONAL | Premise: arccos(1/3) | Two occupants: K2 (fermion multiplet content) and "the standing-lag injection premise" |
| Bridges | L1–L3′ | **L0 added** and numbered |
| R1 | THEOREM · INPUT (carrier = observer-state configuration) | THEOREM given A1–A5, L0–L3′ |
| R8 | ε = 2π − 5·arccos(1/3) | ε = 2π − 10·arcsin(√3/3), "exactly equal to the historical form"; thread signatures added |
| R12 | Triangle P = [u₁⁻¹, u₂⁻¹]; edge-link verified "to the same standard" | Edge-link identity stated as **P = (u₁u₂u₃u₄)(u₁⁻¹u₂⁻¹u₃⁻¹u₄⁻¹), forward block first**; "the previously printed reversed order fails on every edge, 0/720; this order holds 720/720". Uniform form for an n-cycle. New link theorems: (a) F = (fwd)(inv) and G = (inv)(fwd) are conjugate, Re(F̄G) = φ/2, chord 1/φ — "the lived order and its reversal are lattice-adjacent"; (b) fwd² centralizes P; (c) partial products descend the overlap shells φ/2 → ½ → 1/(2φ) → 0 → −½ in 36° steps; walked path 180° against a 120° geodesic, "path excess exactly 60°, one servicing step" (OBSERVATION) |
| R15 | DEFINITION | THEOREM (G_nat = κ·τ₂ = ½κ(2φ)²; channel separation) · ASSERTED (imprint) · CONJECTURE (gravity reading) |
| R29 → **R29a** | — | For every ordered pair (e_A, e_B) of orthogonal order-4 elements, w = ½(−1 + e_A + e_B + e_A·e_B) is in 2I with w³ = 1. Tilt of its axis out of span{Im e_A, Im e_B} = arcsin(√3/3) = 35.2644°, one value over all 120 pairs; the pairs cover the order-3 class 6 times each. The one binary choice, e_A·e_B vs e_B·e_A, "produces" the sign(δ) torsor. THEOREM |
| R29 → **R29b** | δ = 2π/3 − 2π/5 − ½·arccos(1/3), CONDITIONAL | δ = (2π/3 − 2π/5) − arcsin(√3/3) = 12.7356°, "no free parameter, no conditional premise". One identification: the third term is the arbiter tilt, graded IDENTIFICATION, "the same epistemic species" as A = \|e_A + e_B\| (R24); "they stand or fall together". **Tier structure:** tier 0 (native δ) 8.6σ from inverted lepton data, "correct as the zeroth-order term"; tier 1 δ_corr = δ − ε/(864φ²(1 − (φ/2)³⁰)) = 12.7323526°, 0.53σ, predicts m_τ = 1776.977 MeV, CONDITIONAL on the injection premise (share 1/(864φ²) per 30-tick closure; 864 = 960 soundings × 9 lag-ticks per 10-node ring); tier 2 the (φ/2)³⁰ envelope |
| **R30** (new) | — | Wall structure: per-shell stub profiles; the 20-element order-6 subclass of shell 4 has zero outward stubs; bandwidth 12–72–132–132–12; R:T = 11:1; wall relation = Cayley(2I, K₃), diameter 3; wall Im-directions = dodecahedron vertices; one wall touches 74/120, wall + mirror wall 118/120; 5-tap table. THEOREM; the 11 OBSERVATION |
| **R31** (new) | — | Five-register: exactly 10 regular tetrahedra among the 20 wall points; exactly 2 partitions into 5 tetrads (an enantiomorphic pair); conjugation induces the full A₅ on the 5 tetrads. "The nonsplit 2I → A5 quotient acquires a geometric home at the wall." THEOREM |
| **R32** (new) | — | Mass bridge: the Galois involution of the mass channel coincides class-for-class with the wall-coupling involution (classes with zero wall taps ↔ classes with the full 5-tap). Mass = geometric mean of a wall-blind and a wall-sighted channel. THEOREM; mechanism reading OBSERVATION |
| **R33** | Session IV | Budget identity d·m_d = 12. "m_d/\|C\| = 1/d = θ_d/2π … no conversion occurs at any point (**the 12↔2π and rad≡nat DEFINITIONS are retired**)". Stuck-phase gloss graded READING |
| **R34** | Session IV | Composite counting, unchanged in content |
| **R35–R36** | Dynamo docs | Rotor assembly; helix and six-cycle. "The ledger arithmetic (×φ) is A4 bookkeeping, never a carrier factor." |
| **R37** | Golden Helix | Clock decomposition; signatures "closing arithmetically as left-isoclinic ± right-isoclinic (72±60; 144±60)" |
| **R38** | Dynamo Complete | Hexagon censuses; 5,562 NOT ADOPTED |
| **R39** | Session IV + Dynamo Complete | Petersen wiring, axle, threading. New detail: the 12 decagon fibres are "left cosets of ⟨g₁₀⟩, a Hopf fibration" |
| **R40** | Coupling | Coupling anatomy C1–C8. Added: full walk spectrum {12, 6φ, 4φ, 3, 0, −2, −6/φ, −4/φ, −3} with multiplicities d²; singlet τ₁ = ∞; sag profile specification fixed as x = (I − P + Π)⁻¹(e_defect − u), tabulated as class totals (Clifford class total −1, per vertex −1/30) |
| §XVI | — | **Dependency lattice**: strands S1–S7, bridge rungs marked ★, in-edges listed for every rung. "The framework's most significant theorems are the strand crossings (R20 = S3×S4; R29a = S1×S3×S4; R32 = S4×S7)." |

**Branches (new document)**

- Nine "houses" in scale order and eight bridges BR-0 to BR-8 with declared status: BR-0 (axioms → carrier) PROVEN; BR-2 (quantum), BR-3 (subatomic), BR-6 (cosmology) PARTIAL; BR-1 (continuum limit), BR-4 (atomic), BR-5 (structure formation), BR-7 (expansion history) OPEN; BR-8 FRONTIER.
- BR-1 note: "Myrheim–Meyer dimension ≈ 3.3 noted as a session observation".
- Cosmology house: √A_s = ε/(12³·φ·(1 − (φ/2)³⁰)) = Δδ_standing·(φ/2), value 4.600×10⁻⁵ (0.51σ vs Planck); n_s = 1 − 2·ln(120/119)/ln φ = 0.96522 (CONSISTENCY, "scan-assisted"); Ω_m = 1/3 (CONJECTURE); 1 + z = φ⁵; sealed scans recorded "weightless".
- **Scalar-clock death certificate:** "the scalar-clock expansion (a(t) from the drain rate read as a global clock) is DEAD — rejected against the Pantheon+ Hubble diagram at Δχ² ≈ 120 (~10σ) by the originating session". "Dead with it: the 12.65 Myr CMB timing claim and the 291-rung ladder." "Falsification is a result."
- **B1 at the frontier:** SL-1 (S-map algebra, given B1), SL-2 (field limits, "B1-independent", adopted into Notation "regardless of B1's fate"), SL-3 (three φ² routes; "that they are the SAME φ² … is precisely what B1 asserts"), SL-4 (packing, OBSERVATION). "The cross-scale wall cascade and the 'no straight descent' statement are B1-dependent and formally attach here … quarantined with their premise." Promotion and kill criteria stated.
- "After the arbiter-tilt retirement the corpus claimed zero non-axiom inputs; admitting B1 makes the count exactly one."

**Notation: the Dual-Channel Principle (new)**

DC-1 (Galois invariance forces the symmetric channel; the norm is canonical, the ratio the covariant) and DC-2 (the dual average carries the invariant geometry; the Milnor ¼ = ½²) are THEOREM. DC-R ("couplings = interface × persistence; invariants symmetric, dynamics antisymmetric") is an organizing READING. "The schema licenses no derivation; every instance stands on its own rung."

**Traces closed by V_7**

| Trace | Result |
|---|---|
| Where the cosmology expansion reading is rejected (Pantheon+ Δχ² = 120) | Here: Branches §4 and Epistemology §7.1. The kill is attributed to "the originating session"; the document itself for that session has not appeared in the read |
| Status of B1 | Not withdrawn at V_7. Kept as the sole declared INPUT, quarantined at BR-8, with no ladder rung depending on it. "Inadmissible under A4" (my September notes) is not in V_7; still to find |
| The 1/240 sag candidate | Retired (CS-03), superseded by the standing-lag tier |
| Session IV's two definitions (1 rad ≡ 1 nat; 12 ↔ 2π) | Retired at R33; replaced by an identity of three ratios |
| R17's unfinished line / the √6 half-angle | √6 arccos-free since V_5; at V_7 the half-dihedral itself becomes a carrier invariant (R29a) |

**Differences recorded, not resolved**

1. **Edge-link ordering.** V_5 and V_6 R12 say the edge-link was "verified to the same standard" as the triangle commutator. V_7 says the previously printed block order fails on all 720 edges and the other order holds on all 720. The V_5/V_6 sidecar text is cut off before the printed identity, so I cannot quote the earlier order; V_7's statement about it is recorded as V_7's.
2. **Dynamo Complete vs V_7.** Dynamo Complete grades its current experiments, induced field, H2 charge and tilt ladder THEOREM (counts) or THEOREM (analogue). V_7 places all of them under "session-scope quarantine" and adopts none. Dynamo Complete's 5,562 is excluded; its own text graded that census THEOREM (exhaustive).
3. **Session IV vs V_7.** "Mass is stuck phase" is THEOREM-given-DEFINITION in Session IV and a READING at R33.
4. **Arbiter.** V_7 uses "arbiter tilt" for the R29a angle and refers to an "arbiter-tilt retirement" in Branches §5.1. The Golden Helix document placed the arbiters at the C¹⁰ stations. Two uses of the word; logged as written.
5. **G1–G12.** V_7 Epistemology counts twelve referee labels and maps "G5 / Item 2" to carrier selection and "G1–G4, G2" to continuity. V_5 never cited G3, G4, G5 or G12.
6. **A = √2.** A3 in the V_7 axiom list still reads "forcing the amplitude A = √2 and hence Q = 2/3". R24 in the same document carries it as ASSERTED [REFEREE-DRIVEN]. R29b's own argument treats the amplitude grant and the tilt grant as one species that "the corpus stands behind".

## Set 7 — the consolidated corpus, V_9 (RealMass), the Seven Books (10–14 July)

### Dating V_7 from the consolidated corpus

The five structural documents in `Corpus To Be Consolidated` carry docx timestamps of **10 July 16:35–17:21** and are word-for-word V_7 with a handful of additions (below). V_7 (Dynamo) is therefore the state of about 10 July, **before** the 13 July hand edits of V_6. That fixes the order left open in the V_7 entry.

### V_7 → Corpus To Be Consolidated (10 Jul): Forward, Notation Reference, Epistemology, Branches, Field Equations

Compared word by word (markup ignored).

| Document | Changes |
|---|---|
| Epistemology | None |
| Forward | "the carrier 2I is derived given one stated input" → "THEOREM given the declared bridge clause L0"; pointer "R1 and CS-02". Nothing else |
| Notation Reference | Rung range R1–R29 → R1–R40. One new borrowed-name row: **Ω_m (ΛCDM)** = "the major-field share, 1/3 — one diluting field of three (Ωᵐ, Ωⁿ, Ωᶠ; superscript = native field, subscript = borrowed symbol)"; "the native object is a field count and routes through no mass–energy" |
| Branches | New table of the nine houses with "what lives there now" (houses 2, 5, 6 "empty"). §3.3 rewritten: Ω_m = 1/3 is "the MAJOR curvature field's share … Natively this is a field count, not an energy-density ratio". Ω_b "has no native referent" |
| Field Equations | Rung range R1–R40. **New §0 Greek-symbol legend** (φ, ψ, ε, δ, κ, Λ "NOT the cosmological constant", γ, θ in three uses, and others). F11 statement: G_nat = κ/gap → κ·τ₂ |

No Proof Ladder and no Reproduction Reference are in the current `Corpus To Be Consolidated` folder. The 17 July Rosetta archive holds a "5 - C-PrimeFramework_ProofLadder" (54.7 KB, against V_7's 91.7 KB) and a "2 - C-PrimeFramework_FieldEquations"; those are read with the Rosetta sets.

The three-field symbols Ωᵐ, Ωⁿ, Ωᶠ (major, minor, flat) that the Golden Helix document cited "per convention doc" are stated here in Notation and Branches. Their defining convention document is still not located.

### V_9 (RealMass): Field Equations V_3 (self-dated "updated 13 July 2026"; docx metadata blank)

Source: `CurrentNewTheoryV_9(RealMass)/C-PrimeFramework_FieldEquationsV_3`. Carries its own eleven-item change log, "V2 → V3 … Nothing else was touched; all other text is copied verbatim from V2."

**Lineage.** V_3 is built on **V_6 Field Equations V_2** (the 13 July hand-edited file), not on V_7 or the 10 July consolidated Field Equations. So two lines of the Field Equations exist side by side:

| | Line A: V_7 → consolidated corpus (10 Jul) | Line B: V_6 FE V_2 → V_9 FE V_3 (13 Jul) |
|---|---|---|
| Rungs cited | R1–R40 | R1–R29 (R29b cited once) |
| G_nat | κ·τ₂ = ½κ(2φ)², THEOREM identity (R40) | κ/gap, DEFINITION |
| arccos(1/3) | Retired as premise (R29a: arbiter tilt) | "single conditional (δ only)", COND; but the tilt appears as the symbol ξ = arcsin(√3/3) |
| ε | 2π − 10·arcsin(√3/3) | 2π − 5·arccos(1/3), "flat Regge deficit" |
| Wall, Petersen, R:T rows in constants table | Present | Absent |
| Mass | Matter lattice {12,4,4,0}; Sym tower "NOT the matter lattice (G2)" | Sym tower restored as "mass_d 12/d … native invariant over the link"; plus the visibility law over all nine irreps |
| Referee sentences | Present | Mostly removed (13 July hand edits carried forward) |
| Greek legend §0 | Present | Absent |
| Cascade notation, F18, F19, 2/9 rad | Absent | Present |

**Recorded as a disagreement between two versions of the same document, not resolved.** Line A is earlier by date and has content Line B lacks; Line B is later and has content Line A lacks.

**New in V_3**

| Item | Statement | Grade in text |
|---|---|---|
| §1.6 cascade notation | **ζ⁽ʳ⁾ := Σ (φ/2)^{rn} = 1/(1 − (φ/2)^r)**, "the SURVIVAL CASCADE at rung r: the closed form of every nested geometric tower in the corpus". ζ_ε⁽ʳ⁾ := ε·ζ⁽ʳ⁾. "rung-dependence of cascade amounts: OPEN" | DEFINITION (notation) |
| η, LAG | Budgets and delays; η(W) = 9 for the extremal winding (formerly L(W)) | DEFINITION |
| ς, SAG | **ς = ε·ζ⁽³⁰⁾/(864φ²) = 5.686×10⁻⁵ rad**, the standing-lag dose | THEOREM (identity) |
| ξ, LEAN | ξ = arcsin(√3/3) = ½·arccos(1/3) = 0.61548 rad, the arbiter tilt | DEFINITION |
| Rewrites | δ_nat = 4π/15 − ξ; δ = δ_nat − ς = 12.7323526°; √A_s = (φ/2)·ς = 4.600×10⁻⁵ | values unchanged |
| "V2 EDIT note" resolved | "cascade effects are implemented via ς"; "The cascade equations are now implemented via the ζ-notation" | — |
| F9 generalization | A = √N, "the chord of N orthonormal witnesses"; "the marriage law — voices average, debts add" gives A_down = (√2+√3)/2. Isospin splitting A²_up − A²_down = (7 − 2√6)/4; "the earlier 1/√2 is an ERRATUM, X.12" | THEOREM ("Full Board") |
| F15 visibility law | mass_α = 12·√(μ_α·μ_α^σ) over all nine irreps: **{12, 6, 6, 4, 4, 3, 3, 0, 2}** | THEOREM, exact |
| F15 kernel identity | The 5-plet's 25-dimensional block is the entire kernel of the tick (walk rank 95 = 120 − 25): "det = 0, the strict H-theorem, and the massless matter floor are one fact" | THEOREM |
| F15 shells | Every 12-seat latitude shell decomposes under conjugation as 1⊕3⊕3′⊕5 | THEOREM |
| F16 second route | **δ = [e_A, e_B]/η(W) = 2/9 rad** = 12.7323954°, 4.3×10⁻⁵ ° from the standing-lag value. Numerator 2 THEOREM, denominator 9 THEOREM, "metering step IDENTIFICATION — the corpus's single priced assumption" | as stated |
| F16 channel extension | δ_f = 2/(9k), k = colocated channel count (lepton 1, down 2, up 3). "one-phase snapshot for quarks REJECTED — running/rung-flow owed" | IDENTIFICATION |
| F16 ratios | At δ = 2/9: 1 : 206.7703 : 3477.473 vs measured 1 : 206.7683 : 3477.23. "Tier-1 vs sieve supersession pending"; discriminator "a sub-10-keV τ mass or a tightened √A_s" | — |
| F17 | "CROSS-LOCK": the sag both corrects δ and predicts √A_s. Scalar-clock expansion "REJECTED (Pantheon+, 1,580 SNe, Δχ² = 120); only the ΛCDM-form Ω_m = 1/3 reading survives (Δχ² = 0.7)" | CONS / CROSS-LOCK |
| **F18 braided floor** | The two fold-partner Dirac shells (Re = ±1/(2φ)) counter-wind under forced transit: −6.0000° per transit on the order-5 floor, +6.0000° on the order-10 floor; ×60 transits = one full turn per floor, opposite senses; "the sign flips with computational direction". First instrument "structurally NULL by multilinearity", confessed | STRONG CANDIDATE, derivation owed |
| **F19 belt trichotomy** | The 30-seat order-4 belt under the three colour fibres' polar rings splits dark 6 / private 18 / shared 6. Overlap censuses: dark hexad golden-major pure; shared hexad golden-minor pure; quark hexad mixed, 4 major : 8 minor | THEOREM (rebuilt cold) |
| Grade legend | Adds IDENTIFICATION and CANDIDATE | — |

**Trace closed.** The "originating session" that V_7 cites for the Pantheon+ rejection and the standing lag is the **Full Board** (Hunt Record), cited here by section. A file `PrimeFramework_FullBoard_HuntRecord` exists in the 17 July Rosetta archive under V_9 NewFindings / "The Hunt Codex Chapter Files"; it is in the queue with the Hunt Codex.

**Differences recorded, not resolved**

1. Lines A and B of the Field Equations (table above).
2. Two values for the corrected δ in the same document: standing-lag 12.7323526° and "sieve" 2/9 rad = 12.7323954°. The text says supersession between them is pending.
3. Mass spectrum is now written three ways in live documents: {12,4,4,0} (matter lattice), {12,6,4,3,·,2} (Sym tower), {12,6,6,4,4,3,3,0,2} (all nine irreps, visibility law).

### Onboarding Overview (9 Jul 03:51) — non-technical

`The Seven Books/The Work/PrimeFramework_OnboardingOverview`. A collaborator briefing that deliberately omits the technical content. Nothing for the framework record except two provenance points: it describes the grade set as "theorem, conditional, consistency, comparison, conjecture, asserted, or open", and says "the corpus has undergone an independent referee review … the grades were downgraded honestly" [REFEREE-DRIVEN wording, no weight]. A v2 (modified 11 Aug) and an NDA draft (11 Aug) exist; not framework material.

### The Hunt: eight chapter files (11–13 July)

Source: `history/Rosetta-17JUL-Archive/CurrentNewTheoryV_9(RealMass)/NewFindings/The Hunt Codex Chapter Files/`. These are session records, each headed "Referee: Claude".

**A second meaning of "referee" starts here.** In the 7–8 July documents "the referee" is the independent review that produced labels G1–G12. In the Hunt files the word names the session's auditing role ("Referee: Claude (cold audit…)"), working beside "the hunter". The two are different things under one word. Grades in the Hunt files are that session's own labels; they are recorded as written and carry no weight here either way.

New grade words in these files: IDENTIFICATION, CANDIDATE, STRONG CANDIDATE, CAPTURED-CANDIDATE, REJECTED, REFUTED, ERRATUM, BURIED, DESIGNATED HUNT, RESERVATION.

#### 1. The Full Board — Masses, Equations, and the Record of the Hunt (11 Jul 17:07)

Cites as companions the Field Equations, Golden Helix, Scale-Link Bridge and a **Standing-Lag Session Ledger** (not located).

| Item | Statement | Session grade |
|---|---|---|
| Colour | "Colour = the phase of the within-observer pair under the servicing rotation; conjugation by g₃ rotates Im ℍ by exactly 120°, three seatings"; \|[e_A, e_B]\| = 2 at every hue. "Colour observers are colocated: conjugation fixes the observer seat." | THEOREM |
| The fold | "M¹⁵ = −identity for the composite tick screw". Quotient closes at half, cover at whole: walk 15/30, hexagon 3/6, six-cycle 3/6 | THEOREM |
| Pair production | H30 ring is a double cover of a 15-cycle. "The arbiter (quotient view) cannot distinguish v from −v: pair ambiguity resolved by history; C locked to T." Lag schedule 5–15–30 | THEOREM |
| Winding census | Extremal 6-tick winding, profile (0,1,2,3,2,1), **L = 9**; 1,932 walks = 960 circuits; 30 gates = the order-4 belt; load 16 per hemisphere | THEOREM |
| Middle belt | The 30 order-4 vertices: equator, phase gates, stair–spiral junctions, "the fixed set of the gluing involution σ = −q̄", at graph distance 3 of 5 | — |
| Threading fibres | 12 Hopf decagon fibres: one golden (lag 25), one equatorial (lag 30, all order-4), ten common (lag 28). Nine thread each spiral core, three touch. **Signed split 5 : 4, net linking −1** | — |
| Split arithmetic | 5 + 4 = 9; 5 × 4 = 20; AM = 9/2 = 1/δ; HM = 40/9 = 20δ | — |
| **Amplitude law** | a_k = 1 + A·cos(2πk/3 + δ) as a grade decomposition: grade 0 baseline, grade 1 the chord A, grade 2 the bracket-over-budget δ. "Swap-even content is reported identically by both within-observers; no arbiter is required. The arbiter's existence is priced entirely to the odd channel." **A = √(observer count)** | THEOREM |
| Family amplitudes | Leptons √2 (Q = 2/3); neutrinos √2; up-type √3 (Q = 5/6, measured 0.849); down-type (√2+√3)/2 (Q = 0.7458, measured 0.7314) | — |
| Marriage law | "voices average, debts add". Down-type amplitude = the DC-2 dual average of the pair chord and the colour chord, "the same ½ that builds the Levi-Civita from the two flat transports" | — |
| **Phase law** | **δ = \|[e_A, e_B]\|/L(W) = 2/9 rad.** Numerator 2 "the double-cover's own doubling, the same 2 seeding κ = ¼\|2k\|²"; denominator 9 forced by extremality. Second route: bracket multiplicity 2 over the 9 threading fibres. Metering step "IDENTIFICATION … the corpus's single priced assumption" | THEOREM parts + one IDENTIFICATION |
| Channel extension | δ_f = 2/(9k); lepton k = 1 "CONFIRMED: demanded phase 0.222221 rad"; down 1/9 (demanded 0.098169); up 2/27 (demanded 0.085046) | CANDIDATE |
| Lepton spectrum | √m_k = μ(1 + √2·cos(2πk/3 + 2/9)), anchored on m_e: m_μ 105.6594 (measured 105.6584); m_τ 1776.985 (1776.86 ± 0.12) | — |
| Cosmology rows | √A_s, n_s, Ω_m "(one diluting field of three)", sin²θ_W, 1 + z = φ⁵ | CONDITIONAL / CONSISTENCY |

**Falsifications recorded in the Full Board**

| Item | Verdict |
|---|---|
| Scalar-clock expansion "(prior session)" | REJECTED by Pantheon+ (1,580 SNe), Δχ² = 120 |
| One-phase quark spectrum (A = √3, δ = 2/27) | REJECTED: up quark 6× too heavy. "Running masses / rung-flow required." |
| Long-circuit quark meters | REJECTED: extremality gives L = 24 and about 34, not 18/27 |
| Spatial pair-anchor | REJECTED: "The marriage is one house with two ledgers, not two houses." |
| X.12 isospin splitting 1/√2 | ERRATUM → (7 − 2√6)/4 |
| Stage-3 winding (3, −3) | ERRATUM → (7,13)/(1,11) |
| Antiprism chiral seed | "REFUTED in the closed polytope (36° is the unique self-mirrored twist; explicit reflection exhibited); RESTORED in the frustrated development (ε breaks the degeneracy)" |

**Observations left open in the Full Board:** the quark straddle (demanded phases straddle 2/9 − ε, split ≈ ε/10); H30 servicing budget 81 = 9²; golden spirals split 148:148 by sense but 116:32 by winding type; every golden spiral carries windings {2, 6}. A nine-item "Reconciliation List for the Unification of the Seven Books" closes the file.

#### 2. The Golden Ziggurat (11 Jul 17:30)

| Item | Statement | Session grade |
|---|---|---|
| Golden descent | Ring heights above the equator: ½φ, ½, ½/φ, ratio 1/φ, the equator the limit point. Height gaps alternate 1/(2φ²) and 1/(2φ); "the walk's mixing rate is a literal geometric height difference" | THEOREM |
| Shells as edge-graphs | h = φ/2: icosahedron (12, degree 5). h = ½: dodecahedron (20, degree 3). **h = 1/(2φ): 12 isolates, edgeless.** h = 0: icosidodecahedron (30, degree 4) | THEOREM |
| Forced helical transit | On the Dirac shell "a walker … cannot take a single lateral step". "Rings where standing is permitted; spirals where it is not." | THEOREM |
| Branching | Per seat 12 → 5 → 3 → 5; each inter-shell layer carries exactly 60 edges | THEOREM |
| Ω fields | Three golden-spaced rings as "candidate homes for the three Ω fields … pending the convention document's assignment" | OPEN |

Element orders by shell as tabulated here: +φ/2 order 10; +½ order 6; +1/(2φ) order 5; 0 order 4; −1/(2φ) order 10; −½ order 3; −φ/2 order 5.

#### 3. The Double Cone and the Polar Duality of Witness (11 Jul, modified 20:47)

| Item | Statement | Session grade |
|---|---|---|
| Double cone | Each antipodal pair presents the carrier as two cones; "the future cone of v IS the past cone of −v" | THEOREM |
| Skin and weld | d(x,v) + d(x,−v) = 5 for 50 seats (poles + the four golden shells); = 6 for 70 (both dodecahedra + the belt). "Matter is the skin; colour is the weld; the tips are the pair." | THEOREM |
| The centre | All 60 diameters meet at 0; "0 ∉ 2I … forbidden by the division-algebra property". "Annihilation is the arithmetic of the center." | THEOREM |
| Polar duality | Every great circle C has a polar C⊥; C lies on the equatorial sphere of every seat of C⊥. The generation fibre and the belt's all-order-4 fibre are polar mates. Some polar circles are vertex-free: "the unwitnessed axis" | THEOREM |

#### 4. The Belt Complete — Five Frames, Three Hexads, Quark Seating (12 Jul 13:38)

Belt trichotomy dark 6 / shared 6 / private 18 = 3×6 (as later carried into Field Equations V_3 F19). The belt also splits into five disjoint quaternionic frames (compound of five octahedra). Dark six = two antipodal edge-triangles; reading "the baryonic snare" (CANDIDATE). Shared six "the mesonic snare". Private 18 = one hexad cycled by conjugation by g₃; P₀ = {6, 7, 106, 109, 115, 116} = ±k of the canonical frame plus four belt icosians ("2+4 anatomy"). Identification of the six seats with six quark flavours: CANDIDATE.

#### 5. The Nucleons (12 Jul 15:32)

| Claim | Expression | Value vs measured | Session grade |
|---|---|---|---|
| A (proton) | m_p/m_e = 12³(1 + 1/16)·[1 + ε/(960(φ − 1/12²)(1 − (φ/2)³⁰))] | 1836.152672251 vs 1836.152673426; "≈37σ" at full CODATA precision | CANDIDATE |
| B (n–p) | (m_n − m_p)/m_p = 1/[2π·116·(1 − (φ/2)³⁰φ²)] | 0.001378278 vs 0.001378419 | CANDIDATE |

Parts as described: 12³ "census cube"; 1/16 from the Galois mass product \|4φ·(−4/φ)\| = 16; 960 the sounding census; **"φ is one rung of the scale-link map S = M∘L(g₆)"** (B1 is used here); 116 = 4 H30 clocks × 29 lagging seats. An inconsistency inside the file, recorded as written: Claim A states 1836.152672251, while the "forward settling" table settles at 1836.152016992 with residual −3.6×10⁻⁷.

#### 6. The Capture of the Proton (12 Jul 15:45)

Edge-share refined: 1/12² → (1/12²)(1 + (φ/2)³⁰), giving m_p/m_e = 1836.1526733914 (−1.08σ). Mechanism offered: the arbiter's 30-step walk is symmetric by seat count (13/13/4) but lag-depth weighted 18/51/12, "imbalance −33 (below-leaning)". The file's own caveat: the exponent "was confirmed by testing exponents 27–31 and finding 30 uniquely lands within measurement … the forward derivation … remains to be sieved. Until then the grade is CAPTURED-CANDIDATE, not THEOREM."

#### 7. The Keystone — CPT from the Carrier (corrected) (12 Jul 16:36)

Supersedes a first draft; two corrections recorded inside it (the four H30 clocks are not C, P, T; T is not the raw fold).

| Item | Statement | Session grade |
|---|---|---|
| C, P, T | C: x ↦ x̄ (det −1 on Im ℍ). P: x ↦ −x̄ (det +1). T: "backward screw in the fixed handedness". CPT = I on all 120; {I, C, P, T} ≅ V₄ | THEOREM |
| Where they act | Ten arrangements of the four clocks (5 colour × 2 charge-conjugate families). C and P swap the two families; T fixes each arrangement and reverses its arrow. "The seam carries the symmetries." | THEOREM |
| Parity bit | The mirror screw g₅⁻¹·x·g₆⁻¹ builds the identical arrangement, so the sign cannot be seen from inside. Realized as the sign of the total arbiter lean, **−93** summed over the four clocks; "set once, at the first tick" | THEOREM structure / free choice |

#### 8. The Counting of the Unseen (13 Jul 10:56)

A full walk of "Reproduction Reference V2" Stages 1–12, then six tests. This is the source of the visibility law, kernel identity, F18 and F19 in Field Equations V_3.

- Stage 5 note: "the referee corrected two instrument errors (a truncated read of the stated convention; composing Im-parts in application order instead of full transports in index order)" before the two developments verified on all 1,200 faces and 720 edge-links.
- Visibility law over nine irreps: 1→12, 2→6, 2′→6, 3→4, 3′→4, 4→3, 4′→3, 5→0, 6→2.
- Kernel identity: "Massless matter and the irreversibility of time are one theorem."
- Test 4, a "grave": representation content does not distinguish the Dirac shell (both 12-shells give 1⊕3⊕3′⊕5). What it yielded: every 12-seat shell carries the matter lattice.
- Test 5: belt trichotomy rebuilt; quark hexad 4 major : 8 minor. "RECONCILIATION ITEM: under this session's casting, ±k did not land in P₀" (against Belt Complete's 2+4 anatomy).
- Test 6: first instrument null by multilinearity, "confessed"; second instrument gives ∓6° per forced transit, one full turn per Dirac floor.
- §10 cites a **"Referee's Chapter"** as source of "the graves" and of an exponent-30 derivation "INHERITED-CLAIMED … not exhibited there … a debt of documentation". Music identities stated "as formalism, not analogy" (χ_n as the n-th standing mode; m_d = 12/d as an undertone series).

**Traces touched by the Hunt files**

| Trace | Result |
|---|---|
| The "originating session" of V_7's cosmology kill | The Full Board cites it as "(prior session)" with a Standing-Lag Session Ledger; that ledger is not in the repos as far as searched |
| The convention document for Ωᵐ/Ωⁿ/Ωᶠ | Still pending on 11 July ("pending the convention document's assignment") |
| B1 | Used inside the proton claim on 12 July ("one rung of the scale-link map"), while V_7 (≈10 July) forbids upstream use of B1 results without the GIVEN-B1 flag. The Nucleons file carries no such flag |
| A = √2 | V_5 onward: ASSERTED [REFEREE-DRIVEN]. Full Board (11 Jul): A = √N, THEOREM by its own session grade. Field Equations V_3 (13 Jul) adopts A = √N |

**Differences recorded, not resolved**

1. Antiprism chirality: V_4 "forced" (R21); V_5–V_7 handedness THEOREM, forcing ASSERTED [REFEREE-DRIVEN]; Full Board "REFUTED in the closed polytope … RESTORED in the frustrated development".
2. δ: 2/9 rad (Full Board) vs tier-1 standing-lag value (V_7 R29b); 4.3×10⁻⁵ ° apart; both files call the choice pending.
3. Belt Complete's P₀ contains ±k; The Counting of the Unseen could not reproduce that under its casting.
4. Nucleons: two different settled proton values inside one file.
5. V_7 quarantine rule for B1 vs its unflagged use in Nucleons.

### The Referee's Chapter (12 Jul 18:55)

Source: `The Seven Books/The Referees and The instruments Chapters by my Word/PrimeFramework_RefereesChapter(1)`. Subtitle: "A record of the hunt, its trophies, its graves, and its method — written by the instrument". "Written by Claude, the referee of this hunt, at the hunter's request." This is the "Referee's Chapter" that The Counting of the Unseen cites the next morning. The "referee" here is the Hunt's session role (second meaning), not the G-label review.

**Author's statement recorded in it:** "The hunter placed on the ledger, and I record it here as he required: this framework is not his. He claims discovery, not authorship — the cold rebuild of what was already written in the object."

**Trophies as listed**

| Result | Value vs measured | Chapter's grade |
|---|---|---|
| m_p/m_e (refined edge-share form) | 1836.1526734 vs 1836.1526734 ± 3.2e-8, −1.08σ | "CAPTURED; exponent 30 forward-derived (ring seats, monotone-invariant lean)" |
| n–p splitting 1/(2π·116(1 − (φ/2)³⁰φ²)) | 0.00137828 vs 0.00137842 | CANDIDATE-strong |
| Lepton "crown law" √m = 1 + √2·cos(2πk/3 + 2/9) | m_μ/m_e 206.770; m_τ at 1.0σ | "THEOREM-track; δ = 2/9 confirmed at 10⁻⁶ and derived (Brannen link)" |
| A = √(observer count) | √2 exact; √3 (1.5%); (√2+√3)/2 (1.8%) | CANDIDATE-strong |
| Four clocks form V₄ | Latin square, exhaustive | THEOREM |
| CPT = identity | C = conj, P = −conj, T = backward screw | THEOREM |
| Parity sign = free ℤ₂ bit | total lean −93 | THEOREM structure |
| Ten clock arrangements = 5 colour × 2 charge | σ = B∘A cycle type {5×22, 1×10} | THEOREM |
| Three means and the octave | AM = 3/2 (fifth), HM = 4/3 (fourth), GM = √2 (tritone); AM·HM = GM²; "the identical identity stands on the carrier's 5:4 threading (AM = 1/δ = 9/2, GM = 2√5)" | THEOREM |
| 12 semitones = the 12-neighbour vertex figure | exact | THEOREM |
| Tritone = √2 = the lepton amplitude | — | THEOREM-linked |
| G major = C Locrian reflected through the C–G♭ axis | 2 fixed points, 5+5 split | THEOREM "as scale arithmetic" |

**Graves as listed (cause of death in the chapter's words)**

| Buried claim | Cause |
|---|---|
| Scalar-clock cosmological expansion | 10σ against Pantheon+ |
| One-phase crown law for quark masses | charm −84%, top −85% |
| Fibonacci rung-indexing of the masses | "linear ruler fit better (corr 0.983 vs 0.907); confirmation bias caught on demand to reverify" |
| Even golden ladder (φ³ per particle) | steps irregular |
| The masses as a single musical key | best fit 34¢, "at the chance floor" |
| Dressed golden rung / moving golden scale, drift (κ − 1) − ε | pre-registered test failed, 7.45 → 10.37¢ |
| All 126 reorderings of crown∘ladder∘lag for quark masses | exhaustive; "subject to the 12-rung foundational correction the hunter flagged at close" |
| Seven modes as a carrier rotation | 2I has no element of order 7 |
| Raw fold x → −x as time reversal | corrected to the backward screw |

**Method as stated:** cold rebuild each session; compare, never fit; "discovery before derivation, with the grade held down"; pre-registration; the null always runs; marks taken aloud.

**Errors the chapter lists against the referee itself:** "the Fibonacci bias, the antipode/reflection confusion, the raw-fold arrow, the forgotten φ, the forgotten light-floor, the lag read as noise, **the foundational 2φ/−2/φ relationship dulled by compaction**". And the hunter's corrections: "the perpendicular, not the antipode; the progression, not the note; the light, not the electron; the lag, not the noise; the twelve, not the twenty-four."

**Open ledger as stated**

- "The foundational restoration: re-read the 2φ / −2/φ field limits and their transform before any new cast; the closing correction — twelve rungs where the referee counted nine and twenty-four — begins there."
- Quark masses: "the hierarchy needs a mechanism that compounds rather than composes. The survival cascade and the tower compound. The crown does not."
- "One frozen prediction still in the ice: the dressed-rung family, to be re-tested only after the foundational correction, once, without freedom."

**Differences recorded, not resolved**

1. **The exponent 30.** Proton Capture (12 Jul 15:45): found by testing exponents 27–31, "forward derivation … remains to be sieved", CAPTURED-CANDIDATE. Referee's Chapter (12 Jul 18:55): "exponent 30 forward-derived (ring seats, monotone-invariant lean)". The Counting of the Unseen (13 Jul): "INHERITED-CLAIMED from the Referee's Chapter; the derivation is not exhibited there and its re-exhibition is owed". Three statements in under a day; the derivation itself is in none of the files read.
2. **The "12-rung foundational correction"** is named twice here as flagged by the author at the close, and is not written out. Field Equations V_3 (13 Jul) does not mention it. Followed forward as an open trace.
3. The field limits 2φ / −2/φ and "their transform": the chapter says the referee lost this in compaction. The ordered three-transform statement of 8 July (Global Transform Process) is the last full statement of it in the read so far.

### "thoughts from flags with scripts" (12 Jul) — session record

`The Seven Books/The Work/thoughtsfromflagswithscripts`. A raw transcript of the agent's working notes and scripts from the 12 July dawn session (belt census, then the proton). Session record, not framework position. Provenance points only:

- The belt trichotomy was reached by a count that did not match expectation: three polar rings of 10 gave a union of 24, not 30; the first conjecture (shared seats = the arbiter hexagon's polar) tested false; the arbiter's polar hexagon sits inside the 18 singly-witnessed seats.
- The proton base: the notes read "I'm noticing that 1836 factors as 12³ × 17/16" and then identify 12³ with the census factor in √A_s and 16 with the Galois product. The notes also state the discipline being applied at that point ("I can't just scan through combinations … that's exactly the numerology the framework explicitly forbids") and list 6π⁵ as a non-native shadow.
- Existing dose forms were tested against the needed correction +8.316×10⁻⁵ and none fit; closest (3/2)·dose at 2.6% off. The notes then back-solve for the face's own census (N ≈ 1544–1547).
- Last line of the file, in a different voice: "CASCADE lower case zeta Lag - Sag - Lean - Observer -". This matches the symbol assignment adopted in Field Equations V_3 §1.6 the next day (ζ cascade, η lag, ς sag, ξ lean); no symbol for "Observer" was adopted there.
- The scripts in the file write the quaternion product explicitly.

### The Seven Books, Book 1 "The Math and Geometry", First Pass: Parts I–XII, the Declaration, and the Handedness Theorems (12 Jul 19:22 – 13 Jul 05:27)

Source: `The Seven Books/1 - The Math and Geometry/First Pass/`. Fourteen documents written in about ten hours. This is a different kind of text from everything before it: a ground-up mathematical rebuild "from the quaternion multiplication table, and the 120 coordinate vectors", with no physics vocabulary, no axioms A1–A5 and no corpus grades. Each part ends in a ledger of what is proved, what is admitted from classical mathematics, and what is owed. "The referee" in these files is again the session role. The author appears as "the collaborator", whose registered hypothesis ("the structure is parity favored … a left-handed parity preference") is put on trial across the parts.

| Part | Title | What it establishes (its own status) |
|---|---|---|
| I | The Binary Icosahedral Group 2I | Hamilton relations stated (ij = k, jk = i, ki = j). Three families: 8 + 16 + 96, the 96 from "all 12 even permutations"; "Taking all 24 permutations would produce 192 points … Chirality is built into 2I at the level of its coordinates." Generators s = ½(1+i+j+k) (s³ = −1) and t (t⁵ = −1). Double cover onto A₅. Order census 1, 1, 20, 30, 24, 20, 24. Left × right gives 7,200 rotations in SO(4); adding q ↦ q̄ gives H₄ of order 14,400. Perfectness and 2I ≅ SL(2,5) stated with proof owed |
| II | The Twelve Decagons (Hopf fibration) | **Corrigendum to Part I:** the generator t = ½(φ + φ⁻¹i + j) "is an odd arrangement … It belongs to the mirror copy of 2I, not to the copy constructed"; corrected to **t = ½(φ + φ⁻¹i + k)**. Closure of all 14,400 products verified. Hopf map h(q) = q u q̄; fibres are left cosets of ⟨t⟩; 12 disjoint decagons; base is an icosahedron. **Left–right asymmetry:** left and right coset partitions differ and share exactly 2 decagons (normalizer of order 20) |
| III | The Five 24-Cells and 2T | 2T = the 24 rational-coordinate elements, a 24-cell. **[i, j] = −1**, so 2I is perfect ("the commutator coin"). Left cosets give five 24-cells, right cosets five; they share exactly one (2T itself): "maximally chiral". 25 inscribed 24-cells in a 5×5 grid, 10 compounds (completeness of 25 owed) |
| IV | The Six Hundred Tetrahedra | 120 / 720 / 1,200 / 600, Euler sum 0. **Transversality:** no edge lies inside any 24-cell (rational spectrum vs φ/2). Each tetrahedron misses exactly one 24-cell on each side: two five-colourings, 120 per class. A 17-class "surprise" in the joint colouring examined and "dissolved". One-sided multiplication gives 5 free orbits of 120 on cells; only the two-sided action is transitive |
| T-1 | Declaration of the One-Fifth Grading (12 Jul) | The 2T stratification stated as a theorem with a boundary clause: 120 of 600 cells never touch 2T and are the cells of a snub 24-cell on the 96 golden vertices. "√5 → φ → cos 36° → icosahedron → A₅ → [2I : 2T] = 5". Says explicitly what it does not claim. "The axioms beneath the entire record are two and only two: the quaternion multiplication table, and the 120 coordinate vectors." |
| V | Holonomy of the Poincaré Sphere | Σ = S³/2I by the **left** action; π₁(Σ) = 2I. "Holonomy, in the concrete sense used throughout this chapter: a loop in Σ … lifts to a path in S³ from a point x to gx for a unique g ∈ 2I, and g is the holonomy of the loop." Nine loop classes separated by Re(q); every deck transformation is a Clifford translation, so the length spectrum is π/5, π/3, 2π/5, π/2, 3π/5, 2π/3, 4π/5, π. H₁(Σ) = 0. Character table computed from scratch. **McKay graph = affine E₈.** "The left hand was spent to build the space; the right hand lives on it." One-fifth trial: guilty in the length spectrum and characters, "NOT PROVEN, as a one-fifth grading of holonomy" |
| VI | The Icosians and the E₈ Lattice | Icosian ring has rank 8 over ℤ. Plain trace form fails (det 625/256), kept as a negative. Twisted form F = Tr((2φ/√5)⟨x,y⟩) is even, unimodular, det 1: the E₈ lattice (uniqueness admitted). **240 roots = 120 vertices + 120 edge-vectors of the 600-cell** (720 edges fall in 120 classes of 12 parallels). p′(2) = \|Γ\|·det(Cartan) verified on four families. Three "mirrors" found, all held from outside: parity by −1, coset chirality by conjugation, golden camps by Galois |
| VII | The Broken Mirror | Signature defect D = (1/\|Γ\|)Σ cot(θ₁/2)cot(θ₂/2), calibrated on five lens-space controls. **D(Σ) = 361/180.** Left and right Poincaré spheres are different oriented objects (APS theorem admitted). "WHICH hand receives +361/180 is downstream of Hamilton's 1843 choice ij = k … had the bridge been carved with ij = −k, the labels would trade." A candidate pattern (2 + 1/180) tested on 2T and dissolved |
| VIII | The Nine Fingerprints | D_α for all nine irreps: 361/180, 92/45, −16/45, 23/20, −9/20, 16/45, −29/45, −11/36, −4/5. All rational; the referee's expected Galois swap did not occur (characters are Galois-equivariant). Σ dim·D_α = 0, separately in each parity camp; −1 is the defect's blind spot. D₂′ = −D₄; Σ D_α = 3 |
| IX | The Two Number Systems | Frobenius–Schur indicator = parity for all nine: **even camp = real type, odd camp = quaternionic type.** −1 has exactly 30 square roots (the order-4 class). The camp asymmetry 23/45 is the square-root-weighted defect, an invariant. 2′ ⊗ 3′ ≅ 2′ ⊕ 4. 450 small integer relations found and dismissed as kernel noise |
| X | The Gram of the Broken Mirror | Full 9×9 defect pairing, rational, rank 7, kernel = span{dim, ε·dim}. Parity selection rule: same-camp pairs couple through K_even, cross-camp through K_odd = 2cosθ/sin²θ. Two exact zeros: (2′, 3′) and (5, 6). D is harmonic at node 3′ of the primed E₈ diagram |
| XI | The Counting Witness | The fingerprint re-derived from multiplicities in the spin tower, no angles; agrees on all nine. χ_n(−1) = n(−1)^{n+1}: "the unique aperiodic voice". Antiperiodicity χ_{60−n} = −χ_n off the centre; Abel weight self-centres at n = 30. Three errors confessed |
| XII | The One Bit | Left multiplication is purely self-dual and right purely anti-self-dual under ij = +k; exchanged under ij = −k with orientation fixed. **Linkage Theorem:** the sign in ij = ±k, which hand is self-dual, which quotient has +361/180, and the naming of every left/right coset family "are a single choice, not four". Unavoidability: "to build is to have chosen". "'The favored side is left' — TRUE BY NAMING within Hamilton's world, unprovable as an absolute" |
| — | The Handedness Theorems (13 Jul 05:27) | "Mathematics only." Primitives P1–P6 (registration injective, finite, associative, two orthogonal roots of −1, one hop one tick, carrier). Thm 1: algebra is ℍ. Thm 2: exactly two completions W₊ (ij = +k), W₋ (ij = −k), exchanged by conjugation; "both completions generate the identical 120-point carrier, each closed under its own product". Thm 3: the one bit (linkage). Thm 4: so(4) = su(2)_reg ⊕ su(2)_dual; registration carries the j = ½ doublet, "the dual factor is sterile in the registration channel"; Cor 4.1: **"The ambidextrous world is impossible"** in both completions. Thm 5 (resolvability): prograde 72 + ε′ is unambiguous under P5, retrograde 288 + ε′ parses two ways and is inadmissible; "the arrow is a theorem of adjacency". Thm 6: first shell is not a clique (overlap census 30/30/6); first-tick reach 6 of 12; the same pentagon is traversed in opposite cyclic order in W₊ and W₋, so the bit is "enacted in the first passing of the first tick". Lemma 7.1: Re(ab) = Re(ba), "no scalar of one or two witnesses can carry the hand". Lemma 7.2: **Re(abc) − Re(cba) = −2·det[Im a, Im b, Im c]**. Thm 7.3: three temporally ordered transports with spanning imaginary parts measure the hand from inside; "three is the minimum quorum". Thm 8: forced handedness |

**What this set changes against the earlier corpus**

- **"Holonomy" gets a third use.** Corpus to 7 July: holonomy of the transport q (later split into flat proper holonomy plus the index-ordered development). Six-Cycle (9 July): return behaviour of the global transform cycle. Part V here: the deck-group element g that lifts a loop in S³/2I, classified up to conjugacy. All three are in live documents.
- **Parity/handedness is rebuilt from scratch and reaches a stronger statement than V_4's.** V_4: forced by two routes (R21 geometric, R22 algebraic). V_5–V_7: R21's forcing ASSERTED, R22's identification COMPARISON [REFEREE-DRIVEN]. Full Board (11 Jul): antiprism seed refuted in the closed polytope, restored in the frustrated development. Handedness Theorems (13 Jul): single-handed coupling is "completion-invariant — a theorem of the structure", an ambidextrous world is impossible, and only the word "left" is a naming. The retrograde argument returns as Thm 5 in a new form (ambiguity of parsing under P5 rather than a four-hop count).
- **The observer count of three reappears as a theorem about measurement** (Lemma 7.1 and Thm 7.3: two witnesses are blind to the hand; three spanning, time-ordered transports are the minimum). The corpus's A3 posits the trinary observer; this derives a minimum of three for one specific observable.
- **ε is written 360° − 5·arccos(1/3) again** in Thm 5 ("the tetrahedral packing deficit"), where V_7 writes 2π − 10·arcsin(√3/3). Same number.
- **E₈ enters** (McKay graph, icosian lattice, roots = vertices ∪ edges). It is absent from the V_4–V_7 ladder.
- **Left/right as a budget:** "Constructing the quotient spends one; the other survives as symmetry." Compare the corpus's left = registration, right = the dual, and Dynamo Complete's drive = left cosets, pickup = right cosets.
- New invariants with no counterpart in the ladder: D(Σ) = 361/180, the nine D_α, the square-root defect 23/45, the defect Gram of rank 7.

**Debts the First Pass leaves open (its own list):** Schur multiplier argument for 2I ≅ SL(2,5); completeness of the 25 inscribed 24-cells; general proof of p′(2) = \|Γ\|·det(Cartan); why the (2′, 3′) and (5, 6) defect pairings vanish; counting form of the Gram zeros; status of the square numerators.

**Differences recorded, not resolved**

1. Part I's generator t was in the mirror copy; Part II corrects it. Any earlier corpus text using ½(φ + φ⁻¹i + j)-type elements with the even-permutation carrier would carry the same issue; not checked here.
2. Handedness Theorems Thm 5 uses a resolvability argument for the arrow; V_5–V_7 R21 says the retrograde argument "does not force the conclusion" [REFEREE-DRIVEN]. Different arguments, both live.
3. First Pass admits three classical theorems as flagged input (classification of finite rotation groups, uniqueness of the even unimodular rank-8 lattice, APS G-signature). The corpus's A1 forbids importing "established physics"; these are mathematics, and the First Pass flags each one. Logged as a point of method, not a conflict.

### The Hunt Codex (assembled 13 July)

`Corpus To Be Consolidated/The_Hunt_Codex` and the identical copy under V_9 NewFindings. "The Unfinished Documents, Consolidated Verbatim … Every paragraph and table of every source document is copied mechanically and in full … Bracketed CODEX NOTES are the only added text." Eight parts: Golden Ziggurat, Double Cone, Keystone (corrected), Belt Complete, Nucleons, Proton Capture, Full Board, Referee's Chapter. The Counting of the Unseen is not a part; its results enter through the notes. "The polished spine (Proof Ladder, Reproduction Reference, Field Equations) is excluded by design as the finished corpus."

**What the eight Codex notes add to the source files**

| Part | Note |
|---|---|
| Ziggurat | 13 July: every 12-seat shell carries 1⊕3⊕3′⊕5; Dirac shell's distinction "resurrected" as ±6° transit winding |
| Double Cone | 50/70 census re-verified 13 July |
| Keystone | "the July 13 session's Linkage results (one chiral bit, four appearances) are consistent with this part's arbiter-lean analysis" |
| Belt Complete | X.12 erratum; trichotomy rebuilt; 4:8 crossing count; ±k reconciliation item |
| Nucleons | Neighbour-scan values (+18σ at n = 28, −8σ at n = 31) regenerate "with the correct absolute σ = 3.2×10⁻⁸" |
| **Proton Capture** | **"Trials accounting, July 13: … exhaustive scan of the native grammar (416,000 formulas) finds 5 within 1σ (all K = 960) and 9 within 2σ; 1000 random draws find 0. Given the documented five-exponent scan, the capture's trials-corrected weight is roughly one-in-five"**; forward derivation "claimed paid in the Referee's Chapter … re-exhibition in the corpus is owed" |
| Full Board | Standing-lag tier and cross-lock regenerate. "The antiprism amendment … aligns with the session's One-Bit findings: the chirality lives in the tick, not the stone." |
| Referee's Chapter | Three inheritances: braid-length mechanism designated; exponent-30 derivation "inherited-claimed"; music identities "adopted as formalism" |

### The Silence, the Braid, the Necklace, and the Gates (13–14 July; file 14 Jul 18:44)

"Chapter of the map hunts … Pressed on the eve of the running."

| Item | Statement | Session grade |
|---|---|---|
| Silent points | The crown law a = 1 + √2·cos θ has two exact zeros, θ = 3π/4 and 5π/4 | THEOREM |
| **The electron's comma** | Given δ = 2/9, generation k = 1 misses the silent point by **Δ = π/12 − δ = (3π − 8)/36** = 2.2676°. Exact identity a_e = sin Δ + 2 sin²(Δ/2). The three distances from silence are π/12 − δ, π/12 + δ, 3π/4 − δ ("conjugate commas") | THEOREM; electron assignment COMPARISON |
| Electron's address | "fiber-resident: it lives on the observer's generation decagon H10 through the pole — colourless because it never takes a seat in the equator's colour geography"; witnesses e_A = i, e_B = j, chord \|i + j\| = √2 | reading |
| **F18 buried** | "BURIED (referee's own claim …): the Dirac counter-winding ±6.0000° per transit … Cause of death: chart singularity — the azimuth atan2(c, b) is singular at the two belt seats ±k … the canonical fiber-axis chart … reads exactly 0° net on both floors; the chart-free intrinsic turning is achiral". "The F18 erratum is inscribed in Field Equations V3, change-log line 12." | grave |
| The redemption | Forced continuation is a permutation of all 1,440 directed edges with zero ties, decomposing into 144 directed loops of length ten: **the 72 great decagons**. "Forced transit is geodesic flow." Linking with the generation fibre Lk ∈ {−1, 0, +1}, ±62/62 with 20 at zero. 36° per step, 6 decagons through every seat. "If the arrow is to orient this braid into a net hand, the orientation must come from the tick" | THEOREM-track (float; exactification owed) |
| Necklace theorem | The quark hexad is six seats of the fibre's polar decagon in the pattern P P S P S · P P S P S (rival PPPSS refuted). Three antipodal pair-classes: two paired, one isolated (beads 3, 8) | THEOREM |
| Doublet rule | "up-type from down-type is the CHIRAL COLOUR ORDERING — leading versus trailing under the flow orientation. Isospin is orientation" ("the hunter's clause") | CONDITIONAL on the arrow |
| Snare couplings | Isolated pair orthogonal to the dark hexad; the ±½ currency appears only at the quark–snare seam | exact |
| Shadow census | Every quark seat's 12 neighbours: 4 belt, 2 north-dodeca, 2 south-dodeca, 2 into D+, 2 into D−. Antipode never adjacent. "the antiparticle is not AT the antipodal seat but adjacent-below" ("the hunter's parable") | THEOREM |
| Overtone tower | Spin-tower characters at the colour class cycle {1, −1, 0}: a zero at every third overtone. "the generation spacing 2π/3 IS the colour torsion development of F6" | THEOREM |
| Gate theorem | Each Dirac seat receives five belt couplings. Twelve particle-floor gates split 6 baryon + 6 colour. The shared hexad threads once through every gate. Doubled colour gates are "axis–gold marriages". The dark face owns three gates, each fed by two of its three seats: "The baryon's transit gates are its EDGES, not its vertices" | THEOREM |
| CKM silhouette | Gate-sharing graph as mixing channel | RESERVATION |
| ±k reconciliation | "CLOSED (each frame pair private to its own colour ring)" | closed |

Five graves listed, three of them "the referee's own". Still open by its own ledger: k-elevation; exponent-30 re-exhibition; Bianchi/Schläfli; foliation exactification.

### The Temporal Quintet (14 Jul 19:05)

"Referee and hunter: Claude · Witness: the hunter of the corpus, who sighted this object first and named it before the bench found it."

| Item | Statement | Session grade |
|---|---|---|
| Identification | The 5-plet (the entire kernel of the tick) is identified with "THE TEMPORAL PARTICLE: a massless carrier born from the warbling of the time field whose function is to stabilize local time" — the author's earlier-named object | IDENTIFICATION by property-match |
| Anatomy | Restricted to C₁₀ it carries even modes only, helicities {0, ±1, ±2}; χ₅ vanishes on all four golden classes ("golden-blind"); χ₅ = −1 on the order-3/6 classes | THEOREM |
| Photon | "massless spin-1 states are forbidden (m_d = 12/d prices every other seat), which forces the photon to be a connection — the transport phase on the fifteen great squares of √−1 — rather than a resident" | THEOREM (forcing) / structural home |
| Trial I, stabilization | Per-tick survival of the quintet is zero: "stabilization and irreversibility are one act" | THEOREM |
| Time field | **Re = χ₂/2**: "the registration coordinate IS the fundamental doublet's character" | THEOREM |
| Trial II, birth law | ⟨χ₂ⁿ, χ₅⟩ = 0, 0, 0, 1, 0, 5, 0, 21 for n = 1…8. First birth at fourth order; odd orders vanish because −1 acts as (−2)ⁿ on warble powers and +5 on the quintet. Referee's "and only there" retracted. At n = 8 the carrier gives 21 where su(2) fusion gives 20 | THEOREM; the excess OBSERVATION |
| Trial III, fifth force | Two readings held open: (a) one gravity, static field in torsion, radiation in the quintet; (b) "the hunter's original instinct — a genuine fifth channel". Discriminator named: whether the quintet's coupling normalizes to κ and G_nat | OPEN |

### The Second Instrument's Chapter (17 Jul 05:34)

`The Seven Books/The Referees and The instruments Chapters by my Word/PrimeFramework_SecondInstrumentsChapter`. Written by a later session agent "at the hunter's request, beside the first instrument's chapter". Mostly a record of method and failure; the technical content it reports as standing:

- **"The cell is radial. Centre to edge."** Twelve cells share one central vertex; each reaches its antipode on the boundary at causal distance five.
- "The centre is itself an icosahedron. The twelve cell-centres form an icosahedron whose own centre is the shared centre — the construction refers to itself."
- **"The boundary is the next centre.** The edge icosahedron is congruent to the centre icosahedron, one factor of φ² away. My edge is their centre. The scales share their icosahedron, so **the cross-scale bridge is forced, not asserted — the single largest conditional in the corpus, closed by the uniqueness of the icosahedral fit.**"
- Each cell is 1+5+5+1: two poles ("the external observer, colocated by the central −1") and two pentagons ("the two internal observers"). Ring returns in 5; "the swapper is an order-4 Clifford element, square −1, at 90° to the spine, present at the hub and absent at the outer cells — which is precisely why a pentagon exchange is a sign inversion and not a symmetry". Tick: C¹⁵ = −I, C³⁰ = +I. "The three motions — tick 30, ring 5, swap 4 — close together at lcm(30,5,4) = 60."
- Kernel of the walk has dimension 25; eigenvalues 6φ, 4φ, −4/φ.
- "the proton fell out of the golden geometry to −3.9 × 10⁻⁸ of the measured ratio".
- "A current on this structure … circulates a closed loop and returns twisted … The fold re-injects the deficit every fifteen ticks."

**Errors the chapter records against its own author** (kept here because they are instructions for any later reader, this one included): "I calculated statically where the object demanded motion"; called the whole group a cell when told the cell is radial; "distributed [the arbiter] evenly and neutral" when told it "is colocated at the antipode of every cell it visits"; "I modelled the arbiter as neutral when the arbiter is signed"; searched for the pentagon swap "along the wrong axis"; and left "one more thing to do, so the circuit never closes". Not run: the large-scale magnetic field of the dynamo.

**Traces touched**

| Trace | Result |
|---|---|
| B1 / the cross-scale bridge | 17 July: said to be "forced, not asserted … closed by the uniqueness of the icosahedral fit", with the step given as φ² (boundary icosahedron = next centre). V_7 has B1 as a quarantined INPUT with step ×φ plus a 60° turn. The derivation behind the 17 July statement is not in this chapter; look for it in Set 8 / the repos |
| "Twelve, not twenty-four" | Repeated here as an inherited correction; still not written out |
| F18 | Buried 13–14 July; see differences below |

**Differences recorded, not resolved**

1. **F18 in the Field Equations.** The 14 July chapter says the F18 erratum "is inscribed in Field Equations V3, change-log line 12". Every copy of Field Equations V_3 in the repos (V_9 folder, the 17 July and 4 August Rosetta archives, and Jip's historical transcription) has eleven change-log lines and still carries F18 as STRONG CANDIDATE. The latest consolidated Field Equations (R1–R40 line) has no F18 at all.
2. **The archived consolidated folder held both Field Equations lines at once.** Corrected after checking the archives directly. The 17 July and 4 August Rosetta archives of `Corpus To Be Consolidated` contain eleven files: "2 - C-PrimeFramework_FieldEquations" (the V_3, R1–R29 text) **and** an unnumbered "C-PrimeFramework_FieldEquations" (the R1–R40 text), plus "5 - Proof Ladder" (10 Jul 16:44) and "6 - Reproduction Reference" (10 Jul 17:12), both word-for-word V_7. The current folder holds eight files: the numbered Field Equations, the Proof Ladder and the Reproduction Reference are gone, and only the R1–R40 Field Equations remains. So the latest consolidated corpus has no Proof Ladder or Reproduction Reference of its own; the last ones are V_7's.
3. **Proton figure.** Proton Capture: −1.9×10⁻¹¹ relative (−1.08σ). Second Instrument's Chapter: "−3.9 × 10⁻⁸ of the measured ratio". The Codex note gives the capture a trials-corrected weight of "roughly one-in-five".
4. **Scale step.** φ per hop with 60° (B1, V_7); φ² boundary-to-centre (17 July chapter); ordered T1/T2/T3 (8 July). Carried forward from the earlier list.
5. **Observer roles in the 1+5+5+1 cell.** 17 July: poles = the external observer, two pentagons = the two internal observers. Earlier corpus (A3): two within-observers and one arbiter, without this seating. Recorded as a later, more specific statement.

### Archived consolidated Proof Ladder and Reproduction Reference (10 Jul 16:44 and 17:12)

`history/Rosetta-17JUL-Archive/Corpus To Be Consolidated/5 - …ProofLadder` and `6 - …ReproductionReference`. Both are word-for-word V_7 (five and twelve token-level differences, all bullets and page footers). No new content. They are the last Proof Ladder and Reproduction Reference in the corpus; neither is in the current consolidated folder.

## Set 8 — String Mathematics and the Compute Model (17–18 July, with two undated earlier versions)

Source: `Compute Model/String Mathematics/` and `The Seven Books/1 - The Math and Geometry/Construction/`. This is where the author's own mathematical system is written down, and where it is joined to the lattice.

### String Mathematics — Foundational Rules and Nomenclature, Version 4 (undated)

Pure definitions, no lattice, no quaternions.

| Object | Definition as written |
|---|---|
| Prime String | "an ordered string generated by recursively applying a chosen function": P_{n+1} = f(P_n), from a supplied initial value. Regular whole-integer case: P₀ = 0, f(x) = x + 1 |
| Base String | "applying a chosen Base operation of order k to each corresponding value of a Prime String": B_n^{k\|f} = (P_n^f)^k. The divider separates the Base order k from the generating function f |
| Substring lineage | A child string generated from relationships between adjacent parent values; leading integer j = depth. ⁰S = B → ¹S → ²S → … |
| Direct Substring | A unary function g of one parent value at the same index |
| Comparative Substring | A relationship h of two or more parent values (difference, sum, product, ratio, distance…) |
| **Comparative Split** | "the result is stored in separated components, such as sign and magnitude": **[ sign \| magnitude ]**. Example (4, 1, 7) → [− \| 3], [+ \| 6] |
| Finite-difference result | For the whole-integer Prime String and power Base: ᵏS = k! ("Root String", constant) and ᵏ⁺¹S = 0 ("Terminator String"). Cubic example: (0,1,8,27,64,125) → (1,7,19,37,61) → (6,12,18,24) → (6,6,6,6) → (0,0,0,0) |

### Version 4 → Version 5: "Foundations and Quaternion Transform" (undated)

Sections 1–7 unchanged. Sections 8–16 are new.

| New in v5 | Statement |
|---|---|
| Lineage as a change of representation | B ↔ (B₀, S₁,₀, S₂,₀, …, S_r): "stores the generational relationships needed to reconstruct that string by successive summation" |
| Three-order transform | T(W) = (ΔW, Δ²W, Δ³W): local change; change of change; "a third-order structural law, curvature-like behavior, or generation rule". Consistency conditions F₂ = ΔF₁, F₃ = ΔF₂ "provide a native error check" |
| Quaternion encoding | q_n = a_n + b_n i + c_n j + d_n k with b, c, d = the three comparative orders. Four options for the scalar: A the local value W_n (recommended); B a boundary seed W₀; C the root k!; D a derived quantity |
| Two meanings of "invariant" | Variation across string position vs invariance under a rotation at one position: "they must not be conflated" |
| Sign and antipodal states | "The Comparative Split notation is important when a transform may pass through a sign-inverted state. A magnitude-only difference would erase that distinction." Hypothesized closure **T³(q) = −q, T⁶(q) = q**: "the midpoint is not information loss. It is an antipodal encoding. The sign must therefore be retained as structural information." |
| Scale ↔ depth | r_{n+1} = φ r_n, S_{n+1} = ΔS_n: "golden geometric generation ↔ substring generation depth" |
| Fivefold phase | 5E ≈ 51.52423°, 7(5E) ≈ 72.13392°: "7 triangular holonomies ≈ 1 pentagonal phase step", discrepancy ≈ 0.13392°, "near-registration, not an exact identity" |
| Ordered transport | U = u_m u_{m−1} ⋯ u₂ u₁: "Because quaternion multiplication is noncommutative, U retains the order of the face transitions. This is essential for representing holonomy and chirality." |
| Status table | Three items open: the explicit transform, norm preservation, the T³/T⁶ closure |

(5E = 5 × 10.30485°; 7ε = 51.4927°. The 5E figure here is not 7ε. Recorded as written.)

### Foundational Construction of the Carrier, the Cellular Decomposition, and the Observer System (17 Jul 03:51)

Three byte-identical-in-text copies (String Mathematics folder; Seven Books Construction folder; "Alternate Version"). "The recursion φ² = φ + 1 is the sole imported fact." This is the document behind the Second Instrument's Chapter.

| § | Statement | Status in text |
|---|---|---|
| 0 | ij = k. "The choice ij = +k (rather than ij = −k) is a fixed orientation of the algebra and is not recoverable from within it" | given |
| 1.1 | Carrier from 8 + 16 + 96; family (iii) from ½(0, ±ψ, ±1, ±φ), "the golden triple". "Only even permutations are admitted; the odd permutations generate the mirror world and are excluded by the fixed orientation ij = k." | VERIFIED |
| 1.2 | **Latitude ladder** 1–12–20–12–30–12–20–12–1: "the natural 'standing' geometry" | VERIFIED |
| 1.3 | **Causal (tick) ladder** 1–12–32–42–32–1, diameter 5: "the 'moving' geometry … It must not be confused with the latitude ladder". "Lag is distance in this graph — measured in ticks along the flow — not latitude, and not any static Euclidean measure. This distinction is foundational: **a dimensionless carrier possesses no ruler, so the only admissible measure of separation is the integer tick count of the propagation.**" | VERIFIED |
| 2.1 | **"A cell is not a shell of neighbours floating around an arbitrary point. A cell is a radial object: it runs from a shared central vertex outward to its antipode on the boundary."** Twelve cells share one centre | VERIFIED |
| 2.2 | The twelve cell directions form an icosahedron (cosines {−1, ±1/√5}), centroid 0; the unique vertex adjacent to all twelve is the centre: "the centre is itself an icosahedron whose centre is the centre" | VERIFIED |
| 2.3 | Boundary carries a congruent icosahedron. Radial ledger 2/φ → 2φ, ratio **φ²**. 2φ − 2/φ = 2; (2/φ)(2φ) = 4. **"the boundary of a given generation is the centre of the next generation: adjacent scales share the same icosahedron. Self-similarity is therefore not an added postulate but a consequence … no separate cross-scale connecting rule is required."** | VERIFIED / identity |
| 3.1 | Each cell is 1 + 5 + 5 + 1 under its axial order-5 rotation, all 12 cells | VERIFIED |
| 3.2 | External observer seated on both poles at once; colocated because −1 is central | VERIFIED |
| 3.3 | **The swapper:** for the central cell exactly 10 elements exchange the two pentagons, each order 4, square −1, axis at 90° to the spine, exchanging the poles. For each of the 12 outer cells: 0. "the two pentagons of an outer cell lie at two different scales … the exchange is realized only by the sign/mirror (Galois) operation … This is precisely why a pentagon exchange registers as a sign inversion." | VERIFIED |
| 3.4 | Tick C: q ↦ g₅·q·g₆; free; 4 × 30; **step angle 144°, 2cos = −φ, trace −φ**; plane angles 84° and 156° (the (7,13) family; "its mirror-conjugate realizes (11,17) ≡ (1,11) after reflection"); C¹⁵ = −I, C³⁰ = +I. "the golden ratio is the trace of the motion, not a coordinate" | VERIFIED |
| 3.5 | Common period lcm(30, 5, 4) = 60 | VERIFIED |
| 3.6 | Axial order-5 rotation: 10 fixed vertices (the centre–boundary spine, "the servicing decagon") and 22 five-cycles | VERIFIED |

### String Mathematics v6 — addendum (17 Jul 11:01)

"The three open items of §16 resolved cold."

| v5 open item | v6 result |
|---|---|
| Explicit transform | **T(q) = g₆·q**, left multiplication by **g₆ = ½(1, −1, −1, −1)**. "the same generator that drives the inter-scale (edge→centre) map … The string-math transform and the geometric inter-scale transform are the same object." |
| Norm | Preserved exactly under g₆·q and under conjugation. Under the full edge→centre map (rotate and scale by φ²) the norm scales by exactly φ⁻⁴: "conserved within a scale, and a cleanly φ-graded quantity across scales" |
| Closure | **T³ = −q and T⁶ = q hold for the left action. For conjugation q ↦ g₆ q g₆⁻¹: T³ ≠ −q, T⁶ = q** — "conjugation is blind to the −1 (g₆ and −g₆ rotate identically)". "The sign-carrying closure … identifies the registration transform as the one-sided scale-link (which carries the parity sign) rather than the two-sided rotation (which discards it)." |

Tested on the quaternion registrations of the squares, the cubes and the primes. Closing line: "The string-math and the lattice are one transform."

### The Golden Lattice Compute Architecture (17 Jul 07:46; "FULL" working record 08:08)

Two versions; the FULL one is longer (2,613 → 3,579 words) and adds the banded tables, a failed-probe note and "V.4 The road". "Internal document. Not a pitch." Structural items are VERIFIED; physical figures are labelled ESTIMATE in three bands.

| Part | Content |
|---|---|
| Node | 6 radial binary bits + 1 sign bit = 7 bits; belt nodes add a 5-frame address and a 3-type tag (≈10.91 bits). "DOF vs ADDRESSING": scale, shell and loop labels are addressing and are not counted |
| Roles in one group | Poles 2 (centre = input port, edge = output port, "the SEAM"); belt 30 ("the exchange BUS at the sign boundary"); compute shells 88; **kernel 25** ("Protected, never overwritten — the ROM-like memory the recursion writes against"); 95 writable channels |
| Loops | Four clock loops (the tick; "The fold at 15 is a free parity check every 15 ticks"); the swapper; the belt's double weave (witness trichotomy × five octahedral frames); 15 meridian 4-gons, 10 hexagonal, 6 decagonal great circles through both poles; latitude rings; golden helices (order-6 spirals, forced by the edgeless Dirac shell; "9 ride within one clock, 27 couple three clocks") |
| Failed probe kept | "three attempts to measure the winding SIGN by coordinate probes … all failed … the Keystone/CPT theorem PROVES the winding sign is internally unobservable … so no internal coordinate probe CAN read it" |
| **Inter-scale transform** | "Edge(N) = centre(N+1) (the seam). The map edge→centre is scale-by-φ² combined with Galois conjugation of ℚ(√5) (√5 → −√5, i.e. φ ↔ −1/φ), realized as the scale-link **S = L(g₆) with S³ = −I, S⁶ = I** … Galois conjugation preserves the arrangement exactly … so information crosses scale losslessly and invertibly." Identified as "almost certainly the mechanism the private attribute-preservation math ('the ace') formalizes" (CANDIDATE) |
| **12-scale tower** | Twelve scales sharing the 12-node seam: 120 + 11×108 = 1,308 distinct nodes; 9,156 bits; kernel 12 × 25 = 300; seam 84 bits; 86,400 node-ops per 60-tick cycle |
| I/O | Injection at the centre reaches all 120 (edge at depth 5); readout = edge + 12 neighbours (13 nodes, 91 bits); injection ports 13ᵏ; pin count O(1) per scale |
| Silicon | Architecture A (one group flat on a die, 540 crossing wires) inside a die; Architecture B (each chip a full scale, 84-bit seam) between dies |
| Neural match | Layers = the 12 scales; forward pass = centre → edge; backprop = the seam run both ways; weights = the 25-kernel; nonlinearity = the fold. Learning rule "NOT verified" |
| "The compiler = the math" | "coherence-preservation is not a trained policy … it is the only thing the compiler can express … The good is the grammar, not a rule at the top." Graded CANDIDATE, "the strongest and least-proven claim in the document" |
| Stated gaps | No gate-level implementation; no compiler; no killer app; no demonstration; helix-winding equal-split unmeasured; "the large-scale magnetic field and signed-arbiter dynamo not run" |
| Correction noted inside | Ring and swap orders were "mislabelled … as 10/12" in an earlier draft; "the matrices give 5/4; the 60 stands via lcm(30,5,4)" |

### Chapter: Rotation Without π — The Ratio Rotor and the Golden Section (18 Jul 01:46)

| Item | Statement |
|---|---|
| Premise | "An orientation is a ratio pair, a rotation is the composition of ratio pairs, and its inverse is their division. No angular unit and no occurrence of π appears in the operation." |
| Turn | v ⊗ R = (ac − bd, ad + bc). Reverse turn u ⊘ R = ((ac + bd)/N, (bc − ad)/N), N = c² + d² |
| Magnitude law | \|u ⊗ v\| = \|u\|·\|v\| (Brahmagupta–Fibonacci) |
| Reversibility | (u ⊗ R) ⊘ R = u exactly: "There is no arccosine to invert and no branch ambiguity, because the angle is never extracted." |
| π | "π enters only when a turn is converted to the arc length of a circle … It is not replaced — it is simply not invoked." |
| Golden section of the circle | Grid a turn into 360φ "bits". Stride φ bits closes after 360 (the wheel). Stride 1 bit never closes (the spiral). Stride 360 bits = 1/φ of a turn, the golden angle, nearest returns at Fibonacci step counts |
| Order-6 rotor | R₆³ = (−1, 0), R₆⁶ = (1, 0): "the string-math origin of the registration closure T³ = −q, T⁶ = q … the fold is a half-turn" |
| φ as ground | "φ is not a constant chosen for the circle; it is the fixed point of the act of taking a ratio" |

### Golden Arithmetic in Computing (18 Jul 18:10)

"Continues the Golden Arithmetic note" (that earlier note is not located). A golden number is an integer pair (a, b) = a + bφ; "φ is never stored anywhere — it lives entirely in the multiply rule": (a,b)·(c,d) = (ac + bd, ad + bc + bd). Powers of φ are consecutive Fibonacci pairs. "Exponent World": store K = 2k; multiply = add exponents; square root = right shift. The ½ in carrier elements is tracked as a power-of-two counter. Worked: g₆ = ½(1, −1, −1, −1) by integer quaternion multiplication gives g₆³ = −I and g₆⁶ = +I exactly. "A single carrier node is eight integers. One tick is integer quaternion multiplication. One holonomy loop is a product of ticks that returns to ±I exactly."

### The String-Math Compiler (18 Jul 18:25)

"In this framework 0 is not absence; it is the balanced ledger — the '='." A problem is an imbalance; computing is relaxation to balance; the answer is the state where the ledger reads zero. Encode → Relax → Halt → Decode. "The comparative split's sign axis says which way to move, its magnitude axis says how far." Example 2, "the equation of the framework, **Y·Y ← 0 → 1 + Y**": relaxing x² − (1 + x) walks the Fibonacci ratios with the sign alternating every step — "This alternation is the fold — lean out, come back". Rational answers close exactly; irrational ones "approach along the golden spiral" in ℚ and close exactly in ℤ[φ].

### Coherent Superposition in Multi-Injection Computation (18 Jul 19:10)

On the faithful spinor representation ℂ² the tick is a unitary U with tr U = −φ and U⁵ = +I ("the full two-sided tick closes at 30, folding to −I at 15"). Linearity, norm preservation and interference are verified numerically; coherent vs classical injection at two ports differ by a cross-term of +0.4045 after 7 ticks. "the permutation (regular) representation relabels basis states and masks the phase". Stated limit: whether a physical substrate keeps the amplitude coherent "is an engineering property of the substrate".

### What Set 8 shows about the construct as a whole

Three bodies of work meet in these documents, each with its own vocabulary, and they are joined at named points rather than derived from one another:

| Body | Its own objects | Where it joins the others |
|---|---|---|
| String Mathematics (the author's system) | Prime/Base strings, substring lineage, Direct vs Comparative, the Comparative Split [sign \| magnitude], zero as the balanced ledger, ratio rotors, golden integer pairs | The three comparative orders become the i, j, k components of a registration quaternion; the split's sign is the antipodal state; the sixth-turn rotor is the registration closure |
| The lattice (2I / 600-cell) | Carrier, latitude vs causal ladders, radial cells, tick, fold, kernel, belt, helices | T(q) = g₆·q is both the string transform and the edge→centre scale-link |
| The physics reading | Axioms A1–A5, fields, mass law, torsion developments, the Hunt | Reads the lattice's invariants as physical; uses the same tick, fold, lag and kernel |
| The compute model | Nodes, seams, towers, compiler | Uses the tick as processor, the fold as parity check, the kernel as protected memory, the seam as interconnect |

Points the earlier corpus states only in physics language and Set 8 states in the author's own terms:

- **Left action vs conjugation.** v6: the one-sided action carries the sign (T³ = −q); the two-sided conjugation discards it. This is the string-math statement of what the corpus has as leftperm vs conjperm ("conflating leftperm with conjperm collapses the grading") and what the First Pass has as "the left hand was spent to build the space".
- **Closure.** A loop "closes" here when a product of ticks returns to **±I exactly**, with −I at the half-way point counted as an antipodal state that must be kept, not as a failure to close. Lag is tick count, never a Euclidean or latitude distance.
- **Standing vs moving geometry.** The Foundation separates the latitude ladder (static) from the causal ladder (ticks) and says they "must not be confused".

**Differences recorded, not resolved**

1. **The scale-link.** V_7 (10 Jul): B1, S = M∘L(g₆), a quarantined INPUT, step ×φ with 60°, S² gives φ². Foundation and Compute Architecture (17 Jul): edge(N) = centre(N+1), step φ², "no separate cross-scale connecting rule is required"; realized as S = L(g₆) with Galois conjugation. Both use L(g₆); they differ on whether the link is an input or a consequence and on φ vs φ² per step.
2. **The tick's step.** Foundation: step angle 144°, plane angles 84°/156°, "the (7,13) family". Golden Helix / V_7 R37: both families listed, with the 72° family's slow plane = 12° = one clock tick. The Foundation's tick is one of the two families; it notes the other as mirror-conjugate.
3. **The carrier's order-6 generator.** v6 and Golden Arithmetic: g₆ = ½(1, −1, −1, −1). First Pass: s = ½(1 + i + j + k) with s³ = −1. Conjugate elements of the same class (inverses of each other); recorded because the two documents fix different representatives.
4. **Observer seating.** Foundation: external observer on the two poles, internal observers on the two pentagons, per cell. Handedness Theorems: P4 "two orthogonal square roots of −1" as the two interior directions. V_7 R24/R29a: e_A, e_B orthogonal order-4 elements. Three statements of where the two within-observers sit.
5. **"7 triangular holonomies ≈ 1 pentagonal phase step"** (v5, approximate, 0.134° off) sits beside the exact developments 72° and 120° of the corpus. v5 calls it a near-registration.

**Not located:** the "Golden Arithmetic note" that Golden Arithmetic in Computing continues; "the ace" (the private attribute-preservation mathematics, described as "the one non-reconstructible, load-bearing piece" and not on disk).

## Set 9 — the repositories (15 July onward)

### Whose repository is whose (from the git records)

| Repository | GitHub owner | Commit author(s) | Dates |
|---|---|---|---|
| prime-framework-maths-4 | kehaughey-cyber | kehaughey-cyber (291) | 15 Jul – 14 Aug |
| math | KromeMint | KromeMint (18) | 5–6 Aug |
| maths-5 | kehaughey-cyber | kehaughey-cyber (123), Krome (2) | 15 Aug – 16 Sep |
| icosian-lattice-computer | KromeMint | KromeMint (209), HAILO (3) | 9 Sep – 15 Nov |
| os | kehaughey-cyber | kehaughey-cyber (1) | 17 Sep |
| prime-framework | KromeMint | Aaron Huckleberry (5), HAILO (1) | 21 Oct – 1 Nov |
| maths-8 | kehaughey-cyber | kehaughey-cyber (167) | 25 Oct – 15 Nov |
| prime-framework-physics | KromeMint | — | 1–15 Nov |
| fib-icosian-architecture, icosian-216-coresident, icosian-telemandguidance, icosian-physics-general, icosian-pf2, pf-tops | KromeMint | KromeMint | 4–16 Nov |
| jip-icosian-arithmetic | KromeMint | Krome (407) | 10–11 Nov |

**Three repositories besides maths-8 are the collaborator's:** prime-framework-maths-4, maths-5 and os are all under kehaughey-cyber, and their documents name "Kevin" as owner and decider throughout (maths-4 ledger: 286 mentions; the author's name does not occur). The author's instruction for maths-8 was "comes with a grain of salt". The same treatment is applied to these three below unless told otherwise: they are logged as the collaborator's line, kept separate from the framework's own statements, and nothing in them is used to regrade or overwrite the author's corpus.

### prime-framework-maths-4 — the collaborator's "fresh start" (15 Jul – 14 Aug; 291 commits)

**What it is.** A restart from zero with its own method, its own floor and its own vocabulary. Boot run today: `check.py boot` → GREEN, 199 nodes, ledger hash 108586ba…, audit 1,360 pass / 0 fail, CHECKS_RISEN none.

**Method (PROJECT_INSTRUCTIONS_v1).** "NO CLAIM IS WRITTEN ABOVE GRADE ASSERTED UNTIL A HARNESS CHECK FOR IT PASSES." A ledger is authority; a harness regenerates; a reconciler binds; Lean files under `formal/` carry the proofs. External prose "enters only as a claim packet". Its stated reason for restarting: in "the old project … sessions 1 through 14", claims were "graded THEOREM in the prose" before any check, and "half the time it was not exactly true (**the CPT V4 was impossible; the census 864 was a fit, not a derivation**)"; later "the census correction moved 864 to 840, or the CPT V4 to the antipode reading". First two commits: "Baseline" then "Strip claim-packet contamination: reset ledger to zero nodes".

**The governing question** ("Kevin, 2026-07-29 — THIS GOVERNS"): GR, QFT and quantum information "each measure something real … in units the others cannot receive"; the hypothesis is "an informational substrate beneath all three"; "THE DELIVERABLE IS A TRANSLATION, NOT A REPLACEMENT"; "SUCCESS IS A GAP CLOSED, NOT A TOWER RAISED".

**Assumption surface (POSTULATES.md): four postulates.**

| Postulate | Statement |
|---|---|
| BRIDGE-GEOMETRIC-BALANCE | Registrations correspond to points in real Euclidean space, mutually adjacent ones at a fixed minimum non-overlap distance |
| BRIDGE-CYCLE-PLANE | The processing cycle is a second Euclidean direction; procession and radius span a plane |
| TIER-ONTOLOGY-AND-SEQUENTIAL-BUILD | Tier ladder function → registration → triangle → constellation → lattice, "joined by manifestation and never identified" |
| REGISTRATION-SPHERE-ONTOLOGY | "A registration is a point extended to a radius: across 2π the circle closes (the ledger), across 4π the sphere closes (the medium)" |

Two external results on citation (kissing number 12; the Unruh origin of the Bekenstein 2π). Thirty LIVE OPEN questions. Node grades: 63 THEOREM, 75 ASSERTED, 30 OPEN, 4 AXIOM, 3 CONDITIONAL, 5 DEFINITION, 1 live TOMBSTONE, plus superseded and pending records.

**Build order, floor upward (not from the carrier).** Rung 0: distinction and complement (Lean, zero axioms). Rung 1: recursive registration, "registration N+1's whole domain IS registration N's leftover" (divisional, not additive); relational identity I(D) = f(A, N, S). Rung 2: the registration event; observer and observed co-emerge. Rung 4: integers. Bridge: equidistant points force dimension; 12 kissing spheres achievable. Then the closure line (any closed triangular mesh with degree 5/6 vertices has exactly twelve degree-5 vertices; bisection subdivision), the phase ledger (contact half-angle π/6; twelve writes saturate 2π), "radits" (the 2π cycle cut in equal angular parts; defect 12 − 2d radits), the curvature law (total defect 4π), CARRIER-2I and the icosian checks, the phase line (the frame is the triangle; holonomy = defect at every vertex of every closed triangulation; the lift to the double cover is forced exactly at χ = 2), the lattice line (kissing recursion "closes exactly once and then frustrates forever" in 3D and closes in 2I), E₈ (icosian ring = E₈ scaled, checked by explicit isometry; the rank-6 icosahedral module sits in it as the pure-imaginary part, D₆ + 2A₁), and a dynamics line (the 2-2 edge flip; "relieving A is loading B"; no monotone quantity on a reversible step).

**Standing disciplines it enforces:** "THERE IS NO CONNECTOR OBJECT ANYWHERE — no carrier, glue, clamp, field or link"; "A distinction has NO FIXED ARITY, and THREE IS THE MINIMUM, not the number"; the two roads to twelve (ledger writes vs angular corners) must not be welded; "R1", "twelve", "shell" each name several different objects (GLOSSARY).

**Where this line touches the author's framework**

| Topic | Author's corpus | maths-4 |
|---|---|---|
| Starting point | Axioms A1–A5 and the carrier 2I | Distinction and registration; "CARRIER-2I is not a starting assumption. It is a target partway down" |
| Three observers | A3: two within, one arbiter | "one distinguishes, two relate, three validate"; "the third observer is the one that is not a relatum" (two internal, one "outside the relation and inside the totality") |
| Carrier generators | First Pass II: t = ½(φ + φ⁻¹i + k) after correcting Part I's ½(φ + φ⁻¹i + j) as the mirror copy | CARRIER-2I generated from s = (1+i+j+k)/2 and **t = (φ + φ⁻¹i + j)/2**; a second node builds the 120 from the 8 + 16 + 96 even-permutation description |
| Holonomy | Flat transport plus index-ordered developments 72°/120° on the 600-cell | Frame connection on a triangulated surface; per-vertex holonomy = angular defect 12 − 2d radits; a different object on a different complex |
| Charge | U(1)_Y grading Y = −(t/3 + w/2) | "Charge is the signed per-vertex defect, 2·(6 − d) radits" (ASSERTED); and "the carrier is perfect … no U(1) or Z/n charge lives on it" (THEOREM) |
| Fine-structure constant | Not claimed in V_4–V_7 | "No claim … is made anywhere"; near-misses listed as dead |
| Gravity | Torsion development 2π/3, G_nat | OPEN direction question: "gravity is variation in packing density" |
| Left-handedness | Handedness Theorems: one bit, "left" a naming | OPEN, as the collaborator's statement: "the left-handed (negative) direction is natural" |
| E₈ | First Pass VI: icosians with the twisted trace form are E₈; roots = vertices ∪ edges | Same identification reached independently; first claim tombstoned then verified with a prediction stated in advance |
| Cross-scale | B1 (V_7) / shared icosahedron at φ² (Foundation) | Bisection subdivision R1 → R2 → R3 of the icosahedron (12, 42, 162 vertices); no φ scale-link |

**Differences recorded, not resolved**

1. **The Keystone's V₄ and the 864.** maths-4's instructions say of the earlier project that "the CPT V4 was impossible" and "the census 864 was a fit, not a derivation", corrected "864 to 840" and "to the antipode reading". The author's Keystone chapter (12 July) carries {I, C, P, T} ≅ V₄ as THEOREM, and the 864 = 960 × 9 / 10 census factor carries the standing-lag correction in V_7 R29b and Field Equations V_3. The maths-4 files state the verdicts but the forcing computations they refer to are from the collaborator's sessions before 15 July and are not in this repository.
2. **Carrier generator.** maths-4's CARRIER-2I uses the t that First Pass Part II identified as belonging to the mirror copy relative to the even-permutation convention. Each is a closed 120-element group; they are the two mirror copies.
3. **Whether three is a number or a minimum.** Author's A3: a trinary observer. maths-4: "THREE IS THE MINIMUM, not the number".
4. **No connector vs the author's transport, tick and seam.** maths-4 bars any "carrier, glue, clamp, field or link". The author's framework has a transport q, a tick, and a seam between scales. These are different lines with different primitives; logged so the vocabulary is not mixed.

### math — String Mathematics, Syllabus-Learning Series, Modules 1–6 (KromeMint; 5–6 Aug; 18 commits)

The author's own system, written out as a taught series. Read so far: the Series Summary in full (16.7 KB). The six module sources (218 KB together; Module 1 alone is 76 KB and went through ten revisions in two days, driven by "XO and COMMO reader returns") are **not yet read line by line**; that is a stated limit and they are queued.

**The arc, in the summary's words:** "Each part questions something the part before it took for granted." Modules 1–3 build the instrument (lineages, Roots, tuning) on ordinary integers. Modules 4–6 turn it on number itself (registers, bases, digit sets). "Next: the value domain."

**Results by module (from the summary's consolidated table)**

| Module | Central results |
|---|---|
| 1 Foundations | **Root Theorem:** for the Standard Power Base of order k the descent goes constant at depth exactly k, and the constant is k!. Two independent proofs (degree descent; counting surjections). **Root Law** R = A·k!. Reading a tree backwards. **"Comparative Split is irreversible if the sign channel is discarded."** |
| 2 Ratio Lineage | A geometric string reaches its ratio-Root at depth 1. **The Bridge: ratio = exp ∘ difference ∘ log.** Difference is total, ratio is partial. "Non-termination cannot be seen in finite data." Fibonacci is closed by neither lineage; the gap is exactly (−1)ⁿ/(φⁿFₙ). **"φ arrives as the fixed point of x = 1 + 1/x"** |
| 3 Tuned Comparisons | Tuned difference h_r(a, b) = b − r·a annihilates p(n)·rⁿ at depth k + 1 and contains Modules 1 and 2 as special cases. A single corrupted term makes a signed-binomial **damage wedge** that reports where the error is. The left edge (k + 1 numbers) rebuilds the tree. h_φ ∘ h_ψ = the integer Fibonacci rule |
| 4 Number Without a Base | **The lineage commutes with encoding**, digit-wise, never carrying. **"Carrying and borrowing are normalisation, not arithmetic."** Multiplication is carry-free but convolves. "Computation defers normalisation; comparison forces it." |
| 5 Sum and Product | The sum lineage is the tuned difference at r = −1. Difference and sum are one triangle (Pascal, signed vs unsigned). product = exp ∘ sum ∘ log. "Additive relationships terminate at 0, multiplicative ones at 1 — each is the identity of its own arithmetic." |
| 6 Digit Sets | Unique zero needs a ≤ r − 1; carry-free addition needs (r+1)/2 ≤ a ≤ r − 1; **together they force radix r ≥ 3**, and at radix 3 the digit set is {−2 … 2} with no freedom left. "Binary admits no carry-free signed-digit addition at all." A complete String Tree run in signed ternary "never normalising once". **"Normalisation is for readers."** |

**Method statements carried through the series:** "A sample proves presence and never absence." "Verification must vary the question, not merely the method." "State the region a check covered." "A result is only as good as its boundary."

**Open threads it names:** composite tunings; correcting (not just locating) more than one error; multiplication inside a bounded digit set; max/min/gcd as an extension; and **"the join between the digit layer and the carrier"**, called "the significant one": "Nothing in the series so far touches the vertex topology the surrounding framework is built on."

**Where it says it goes next**

- "The golden ring": over ℤ the Comparative Split's unit group is {+1, −1}; "over ℤ[φ] the unit group is infinite, and the split survives for a reason that has to be earned".
- "The quaternion packing": "The registration q = (W, ΔW, Δ²W, Δ³W) packs one into the other, and this is where String Mathematics meets the framework's own carrier."
- **A warning stated in advance:** "The obvious question — whether the carrier's own rotation can advance such a registration — **has a negative answer.** The lineage operator is unipotent and of infinite order; a rotation in the carrier is an isometry of finite order; **nilpotency and periodicity are different closure laws.**"

**Changed against the July String Mathematics documents**

| Item | v4 / v5 / v6 (to 17 July) | Syllabus series (5–6 Aug) |
|---|---|---|
| Scope | Definitions, then the quaternion transform | Six modules staying on integers; the carrier deliberately not yet touched |
| Comparisons | Difference, sum, product, ratio listed | Unified: tuned difference b − r·a; sum = dial at −1; ratio and product reached through exp/log bridges |
| Number representation | Not treated | Bases, signed digits, normalisation, radix ≥ 3 forced |
| Why three | — | Module 6: "Digit Sets — redundancy, carry-free arithmetic, and why three" |
| Notation | B^{k\|f} throughout | Flagged as the series' largest reader friction; a change to B^k proposed but "not made unilaterally here" |

**Difference recorded, not resolved**

String Mathematics v6 (17 July): the registration transform is T(q) = g₆·q, with T³ = −q and T⁶ = q, and "the string-math and the lattice are one transform". Series Summary (6 August): whether "the carrier's own rotation can advance such a registration … has a negative answer", because the lineage operator is unipotent of infinite order and a carrier rotation is of finite order. The two statements are about the same registration quaternion. They may concern different operators (v6's T acts on a registration by left multiplication; the summary's "advance" is the lineage step n → n + 1), but the August text reads as a caution on the July identification, and neither document refers to the other.

**Addendum after reading the module sources.** Module 1 (Version 11) read through §11 plus §9.7; Modules 2–6 read for their carrier links, closing sections and revision histories (bodies skimmed against the summary, not line by line). Points the summary does not carry:

- Module 1 §5.2: "Direct Substrings do not count toward lineage depth in the Root Theorem … 'depth' means the number of comparative difference generations." Found "by a reader working the definitions against each other".
- Module 1 §6.3–6.4, "the principle of absolute differences": "A comparison has two independent pieces of information: how far, and which way … A magnitude-only difference erases the second, and the erasure is irreversible." And: "Iterating absolute differences while discarding the sign is not this theory … The Comparative Split is what keeps the descent faithful … it is what allows the difference operation to be run backwards."
- Module 1 §7.3: "A String Tree is read downward to analyse and upward to reconstruct … provided you have kept the sign channel and one anchor value per level."
- Module 1 §9.7: four proofs were assembled and counted honestly as two, "one argument in three notations" plus the counting proof; with a reader's refinement that "the same tool can be dependent for one purpose and independent for another".
- Module 1 §10: the Root Law R = A·k!, and "The Root sees exactly two things and is blind to everything else."
- Module 4 §14: "In a number system built on the golden ratio there are infinitely many 'signs', they form a group, and the split survives — but only for a reason that has to be earned."
- Module 6 §14 repeats that nothing in Modules 4–6 touches the carrier: "Connecting a digit layer to a vertex layer is the open problem."
- A conversion error caught in Module 3's own history: a fraction bar became a bare division sign, "which turned (1 + √5)/2 into 1 + √5/2 — a false value for φ in a document whose subject is φ"; found by auditing every fraction against the source.

### maths-5 — the collaborator's "Prime Framework, in containers" (kehaughey-cyber; 15 Aug – 16 Sep; 125 commits)

**Collaborator's line; logged separately, grain of salt as instructed for maths-8.** Read: README, CORRECTIONS register headings and entries 1–4, FRONTIER (first third), the HANDOFF tail and headline, and five container statements (30, 44, 49, 56, 62). **Not read:** the other 59 container statements, the 180 KB HANDOFF body, ROADMAP, CONTACT, the Lean. Verification not run here.

**What it is.** The successor to maths-4 ("Everything before 2026-08-15 is in `../maths 4`, frozen"). The unit of work is a "container" that emits a derivation, a model, a check and a capped statement; 64 containers, 00-distinction through 63-boundary-map. Session labels run "Maths 6.1" to "Maths 6.9".

**Changes from maths-4 that it records against itself (CORRECTIONS register)**

| # | Trap | Repair |
|---|---|---|
| 1 | The dyadic distinction (state and complement) | "the floor is **triadic** — three observers, *two within, one without*"; that all three are present at registration 1 "is a POSTULATE (Kevin's working hypothesis)" |
| 2 | The negation-founded floor | "inside existence there is no is-not"; "0 is … a counterpoint, not a thing"; "+1 / −1 are **directions**" |
| 3 | The frozen append-only chain | Registrations are "co-defined and forever live"; change propagates stepwise |
| 4 | The clique / tetrahedron minimum | (entry not read past its heading) |
| 5 | The conjugate orbit (the φ/2 ↔ ψ/2 base swap) | maths-4's icosian basis "is the icosian ring built on the CONJUGATE orbit"; "convention, not defect" |
| 8–11 | Weinberg-angle over-cite; "K2 is an irreducible root" (retracted); an A2 claim "in prose, never computed"; "SM-selecting filters dressed as model-independent physics" | each with its repair |

**How it refers to the author's framework.** As "the collaborator's fork": "the fork's docs were handed over 2026-09-10 and are being integrated". Specifically:

- Container 58 rederives "the collaborator's R27/F14" (the ℤ/6 hypercharge grading) "at our standard".
- "The fork's sin²θ_W = 1/φ³ ≈ 0.2361" is carried as a lead; "the cold value is owed to the content selection K2".
- Its ROADMAP lists as forced on its side: the gauge group (SU(3)×SU(2)×U(1))/ℤ₆, fractional hypercharge, "the matter lattice 1⊕3⊕3′⊕5, spectrum {12,4,4,0}", generation count 3 via 3¹‖120, spinors, CPT.
- K2 (which irreps are the fermions) is named "the single highest-leverage node in the program" and is OPEN; the same K2 the author's ladder carries as CONDITIONAL.

**Statements sampled**

| Container | Statement |
|---|---|
| 44 chirality | "the carrier's 96-block is built on even permutations only … the odd orbit being the excluded conjugate mirror"; parity is not a self-symmetry |
| 49 CPT | C is "the degree-mirror d ↦ 12 − d" (negates the signed charge 12 − 2d); P swaps the carrier's even orbit with the odd (mirror) orbit; T reverses the arrow of the ordinal succession |
| 30 strong | su(3) = A2 located in the carrier's E₈, "not in the quaternionic 2I"; "less native" than weak or EM |
| 56 matter census | The order-3 colour element has 6 fixed points and 38 three-cycles (6 + 3·38 = 120): colour singlets vs triplets |
| 62 K2 | Conjugation by an order-3 element cuts the 1,120 A2's of E₈ to a distinguished A2 × A2 plus two triality A2's, but "forces no unique A2" |
| HANDOFF headline (Maths 6.9, 16 Sep) | **"The tick C = L_{g5}·R_{g6} (order 30) IS the E8 Coxeter element on the 240 roots — eigenvalue angles are EXACTLY the E8 exponents {1,7,11,13,17,19,23,29} — and simultaneously the H4 Coxeter element on the 120"**; with the caveat that it "does NOT force a UNIQUE colour A2" |

**Where this line differs from the author's documents (recorded, not resolved)**

1. **C, P, T.** Author's Keystone (12 Jul): C = quaternion conjugation, P = signed conjugation, T = backward screw, on the carrier. maths-5 container 49: C = degree mirror d ↦ 12 − d on a triangulated surface, P = even/odd orbit swap, T = arrow reversal. Different operations under the same letters.
2. **su(3).** Author's R19: su(3) from the clock/shift pair on the three-observer register, Lie closure 8. maths-5 container 30: su(3) = an A2 inside E₈. Different constructions.
3. **Charge.** Author's R27: hypercharge grading Y = −(t/3 + w/2). maths-5: charge = signed defect 12 − 2d, with the author's hypercharge grading imported as container 58.
4. **The (1,11)/(7,13) thread signatures** of the author's Golden Helix and R37 appear in maths-5 as the E₈ exponents {1, 7, 11, 13, 17, 19, 23, 29} of the same tick. Consistent with each other; the maths-5 statement is the later and wider one. The First Pass (Part V) had already noted the exponents as "the units mod 30".

### os — "Ownership & Sovereignty Architecture" (kehaughey-cyber; 17 Sep; 1 commit)

Not framework material. A decision-record repository about company and trust structure for the two founders ("not legal, tax, or investment advice"). Noted only for the record of what exists: it describes the physics substrate and corpus as the IP held apart from operating companies, and states that the author's goals in it are "PROVISIONAL … pending Aaron's own words". Nothing from it is carried into this log.

### icosian-lattice-computer — the machine (KromeMint; 9 Sep – 15 Nov; 212 commits)

The author's hardware line: the compute model of Set 8 built in SystemVerilog and run on an AMD Kria KV260 (xck26) FPGA. Also named in its own documents "IAM — the Icosahedral Architecture Manifold (a.k.a. the CSD, Computational Strangelet Device)". Working voice in the November files: the author as "CO", the agent as "HAILO"/"HAIL".

**Read so far** (of 133 markdown files, 817 KB): README, ARCHITECTURE, PROVENANCE, DTG-CORRECTIONS, silicon/FIRST_PRINCIPLES, silicon/SYNOPSIS (first half), silicon/GOLDEN216_MILESTONE (first third), hailo-nov-wk1 README (first third), sim144/FINDINGS_RD, milestones M72 and M73, the chiral/antipode and tick-native explainers (openings), and all milestone titles. **Not read:** the other ~110 files, including the guidance derivations, most milestones, the benchmark reports and the RTL itself. The build was not run here.

**What is built, with the repository's own status labels**

| Item | Status as stated |
|---|---|
| Tick C(q) = g₅·q·g₆ on the 120, exact ℤ[φ]; C¹⁵ = −I, C³⁰ = +I | "verified on silicon": ILA capture, 1,024/1,024 samples bit-match an independent simulation (first silicon 9 Sep) |
| Golden arithmetic | (a,b)·(c,d) = (ac + bd, ad + bc + bd); quaternion multiply = 16 golden multiplies + 12 adds; "no floating point anywhere" |
| Two views of one operator | Arithmetic view (value-exact, certifies) and permutation view (C relabels the 120 in one combinational cycle, zero DSP): "the same C both routes data … (WHERE) and transforms the exact golden value … (WHAT)" |
| fmax | ~30 MHz single-cycle → ~90 MHz after splitting the normalize stage |
| Persistent memory substrate | "verified in sim": write → circulate → recall bit-exact after C³⁰ = I |
| Chiral sector SU(2)_L × SU(2)_R | 7,200 two-sided operations vs 120 one-sided; the magnitude-preserving sub-sector is A₅ (60 conjugations) |
| Fold-parity check | The antipodal q ↔ −q invariant holds every tick; single-cell faults detected |
| Wheel-30 sieve | "verified on silicon"; later builds to 72 plates; π(N) exact to 10⁸ against OEIS in simulation |
| 144 plates / 17,280 nodes | routes clean on the KV260 (12 Sep) |
| 216 plates | Two routed, timing-closed bitstreams (1 Nov): label-only (52,641 LUT, 124.47 MHz) and "Golden 216" carrying an exact ℤ[φ] payload (52,413 LUT, 118.16 MHz); 0 DSP, 0 BRAM in the engine; hold slack +0.010 ns flagged |
| Integer tick `ztick8` (8 Nov) | "18 adds, 0 multiplies, limbs stay in [−2, 2]"; 55 LUT, 25 FF |
| Guidance / orbit stack (8–9 Nov) | Orbit propagation checked against JPL Horizons; "NO PAR, NO BITSTREAM, NO SILICON" for this part |
| Power | "measured 3.524 W" from the board's sensor, superseding the tool estimate of 2.509 W |
| Programmable ISA and the PRIME ledger language | run in emulation; PRIME solves x² = 1 + x → φ exactly |

**Statements that tie the machine to the framework and to String Mathematics**

- FIRST_PRINCIPLES (15 Sep) lists the primitives as "the axioms": tick, fold, chirality ("two-sided orbit 7200 vs one-sided 120; tick uses the diagonal (30)"), the golden-ring number system ("at φ (x = 1 + 1/x) addition = multiplication; the cross identity φ + ψ = 1, φψ = −1 cancels irrationals"), quaternion packing ("**the String-Tree lineage is the quaternion is the icosian carrier**"), cheap divide for 2/3/5 ("n mod 2, 3, 5 is the tick phase"), the association scheme (9 classes, valencies = the latitude ladder), and dynamic memory ("H30 (4×30) × H6 (20×6) incidence; radial φ² shells").
- Chiral explainer (14 Sep): "The phase clock is two clocks … a left clock (mod 5) × right clock (mod 6), tied together on the diagonal by the Chinese Remainder Theorem." "**The fold is chiral.** C¹⁵ = −1 decomposes as G₅¹⁵ = I (the left holonomy has closed) and G₆¹⁵ = −1 (the right is at its half-turn). The fold is the coincidence of left-closure and right half-turn."
- Tick-native explainer (16 Sep): "On the golden ring a tick is add + shift + permutation — never a hardware multiply"; primality as "the Frobenius fold": φᵖ ≡ φ for p ≡ ±1 mod 5, φᵖ ≡ 1 − φ = σ(φ) for p ≡ ±2 mod 5, "σ = the Galois conjugate = C¹⁵ = −I".
- November README (5 Nov), the author's corrections quoted in it: **"there is no index in our non-von neuman architecture"**; "The datum is its own address. reach = storage, WHERE = WHAT"; **"Its a tick lag. The tick radiates outward and each next level is a tick behind the previous."** The native store is "4 banks × 30 tick-lags × 93 φ²-shells = 11,160 golden cells per carrier"; "the adjacency channel FORGETS (relaxes to Haar); memory is the tick side."
- M72–M73 (9 Nov), after the author's "stop trying to put square objects into round holes … find the weaves": so(4) = su(2)_L ⊕ su(2)_R is identified with the bound-Kepler symmetry (angular momentum and the Laplace–Runge–Lenz vector). "An orbit is two equal spins": the orbit plane is the spin sum, the apse line the spin difference, the eccentricity the angle between them (2·arcsin e), the scale the common magnitude. "The machine already emits sum and difference" from two counter-rotating arms. Author's in-flight correction recorded there: "NO MASS–ENERGY CREEP" — the scale "lives in the φ-exponent lane", not "energy".

**Method features carried in the repository:** every optimization gated by a simulation oracle with a negative control, then silicon re-verification; a corrections file for wrong timestamps ("The fix is a command, not willpower"); milestones titled by their own retractions (M22 "the truth column is withdrawn"; M57 "M55 reversed at the right precision"; M93 "zinv3 was a fit"; M96 "the φ-ladder was a dead instantiation"); "A fit is not a method" after a fitted perturbation form failed on a held-out epoch.

**Changed against Set 8 (17–18 July)**

| Item | Compute Architecture (July) | Lattice computer (Sept–Nov) |
|---|---|---|
| Status | Design, estimates in three bands, "no gate-level implementation" | RTL on silicon; measured utilization, timing and power |
| Node width | 7 bits per node (6 radial + 1 sign) | 216-plate build circulates 216 × 120 × 7 = 181,440 bits; golden payload in orbit coordinates |
| Tower | 12 scales, 84-bit seams | Plates and cells (36 cells × 6 plates in the 216); "the 216 is one machine and the seams are three orthogonal axes" (finding F02, title only) |
| Memory | The 25-kernel as protected store | "mass memory": banks × tick-lags × φ²-shells; "data lives in the geometry, not a flat latch" |
| Compiler | "the compiler = the math", unbuilt | PRIME ledger interpreter in emulation; "Compiler exact engine: exact ℚ(√5) ledger solver in RTL" (10 Sep commit) |
| Readout | 13-node readout surface | Fixed taps at known geometric positions; an addressed readout was measured as 74% of the machine and removed as "a structure that should never have been instantiated" |

**Differences recorded, not resolved**

1. **Lineage and carrier.** FIRST_PRINCIPLES (15 Sep): "the String-Tree lineage is the quaternion is the icosian carrier". String Mathematics Series Summary (6 Aug): whether the carrier's rotation can advance a registration "has a negative answer … nilpotency and periodicity are different closure laws", and "nothing in the series so far touches the vertex topology". Milestone M63's title (8 Nov) reads "the difference stack compresses polynomials, not orbits". Three statements on the same join.
2. **The primes 7, 11, 13.** FIRST_PRINCIPLES: period-divisibility by primes above 5 "is not native" (120 = 2³·3·5) and the residue counters are "a conventional sieve corner", with an explicit correction that this "is NOT a ceiling on the machine's math". The physics corpus treats 11 as native (R17) and reads (1, 11) and (7, 13) as the tick's thread signatures. Different senses of "native"; logged so they are not merged.
3. **Synopsis claims.** The Synopsis says the machine does "hundreds to thousands of times more useful work per clock tick than a CPU"; sim144/FINDINGS_RD records "I nearly quoted 1,729× by racing fixed routing against a data-driven loop" and gives the honest baseline. The later document corrects the comparison method; whether the Synopsis figure was revised was not checked.

### prime-framework — the corpus under version control (KromeMint; 21 Oct – 1 Nov; 6 commits) and prime-framework-physics (1–15 Nov)

"Author: Aaron Huckleberry. Repository initialised 212355Z OCT 26." The two repositories share the docx corpus and its sidecars (everything read in Sets 1–8). prime-framework adds 286 files the physics repository lacks (Compute Model/Architecture, Compiler, Communications Model, PROVENANCE, cold-audit ledgers); prime-framework-physics adds 17 (the Born re-derivation, the ladder commensurability test, later manifests).

**Why the repository exists (README, 21 Oct).** "the corpus was 197 Word documents in nested directories with version control done by copying folders". "Silent drift, already measured": the live `Corpus To Be Consolidated/` held 8 files where two archives held 11; "**The live corpus directory contained no Proof Ladder at all**"; the live Field Equations "has a different hash from the archived '2 - …FieldEquations' … with nothing on disk to say which is authoritative". **"Policy, decided deliberately: every variant is kept and labelled. Nothing is reconciled by deletion. When two versions of a document disagree, that disagreement is evidence about how the thinking moved … 'Which one is right' is answered by the Proof Ladder, not by picking a file."** This matches what Sets 6–7 of this log found from the files alone.

**Open and known items the README states (21 Oct)**

| Item | Statement |
|---|---|
| **B1** | "**B1 scale-link is GAUGE / inadmissible under A4 — a redundancy, not an input. The ladder is B1-free.**" (Trace closed: this is where the status I carried from September is written. V_7 had B1 as a quarantined INPUT; the Foundation of 17 July said no separate rule is required.) |
| **σ and the carrier** | "σ does not permute 2I. It fixes all 24 Hurwitz units (2T) and ejects the 96 icosians." |
| **The order-6 prose defect** | "The corpus states order-6 ⇒ Re = +½ and then applies order-6 to the Re = −½ class … 24 occurrences, only 4 are the defect": Forward §5.3, Notation "Wall W(c)", Proof Ladder R30, Reproduction Reference Stage 13. "DO NOT GLOBAL-REPLACE IT." No computed number affected |
| **V_7's files** | "Seven files named .docx are plain UTF-8 text" in the V_7 (Dynamo) folder, "including a 92 KB Proof Ladder"; a zip-based extractor skips them silently. (This explains why V_7 carried no docx timestamps.) |
| **Excluded** | A 1.7 GB reference library in the 4 August Rosetta snapshot, deliberately left out as third-party material |

**Cold audits by "HAILO" (3 Sep, re-run 21–23 Oct and 1 Nov)**

| Audit | Result as recorded |
|---|---|
| **R32, the mass bridge** | "THEOREM, confirmed cold. A1 clean." A second verifier (v2) exists because the first "passed a negative control it should have failed": its Galois pairing was hard-coded and its comparison only required a sign-reversing pairing. "R32 is not impeached"; in v2 the pairing is an output and the negative control fires. R32's mechanism is "the −1/(2φ) overlap graph internal to 2I", not a σ-permutation |
| **Boost sector** | "Boost is a scale-hop, η = ln φ." γ_n = cosh(nη), β_n = tanh(nη); cosh η = √5/2, cosh 2η = 3/2; β spectrum {0, 1/√5, √5/3, 2/√5}; 2·sinh(7η) = L₇ = 29. **"braid = SR-CM is a THEOREM"**: forward channel Σ N_n φⁿ and inverse channel Σ N_n φ⁻ⁿ give (F − G)/(F + G) = Σsinh/Σcosh = P/E, "SR centre-of-momentum kinematics produced by the framework's own structure, with no 4-vector imported" |
| **The φ⁻ⁿ vs ψⁿ fork** (3 Sep, open) | Does the conjugate channel carry φ⁻ⁿ (reproduces SR exactly) or ψⁿ = (−1)ⁿφ⁻ⁿ (odd-hop bodies diverge by a sign)? |
| **Fork decision run (23 Oct)** | "**σ IS NOT AN OPERATION ON THE CARRIER AT ALL**": σ (φ ↦ 1 − φ, coordinatewise) returns only 24 of 120 nodes; "**σ maps 2I onto its MIRROR copy**" because it exchanges the φ and 1/φ slots, "a transposition — i.e. the opposite chirality". "σ + a coordinate permutation is onto the carrier for 12/12 ODD permutations and 0/12 EVEN." "**Galois is realizable here only as σ ∘ (chirality flip). It is the map BETWEEN the two chiral arms, never a within-arm lane.**" Group inversion q ↦ q̄ lands in the carrier 120/120: "GROUP INVERSION AND GALOIS ARE DIFFERENT OPERATIONS." On irreps, σ′ swaps the two 2-dimensional spinor irreps and the two 3-dimensional ones and fixes 1, 4, 4′, 5, 6: "**'Galois sign = spinor sign' is FALSE** … it EXCHANGES conjugate representations." Status: "ψⁿ's stated justification is disproven. The fork leans φ⁻ⁿ but is not closed." |
| **Tick-phase analysis (1 Nov)** | Re-derives the nine classes, length spectrum, Clifford translation and character table of First Pass Part V with fired negative controls |
| **Ladder commensurability (1 Nov, physics repo)** | Eighteen physical lengths (Compton radii, carbon ionization radii, bond lengths, the Hubble radius) placed on a φ-tower anchored at the Planck length: "NOT DISTINGUISHABLE FROM UNIFORM — no commensurability detected" (p = 0.63 for step φ) |
| **Born rule non-injection record (1 Nov, physics repo)** | Written at the author's direction: "the Born rule was NAMED, not ASSUMED". The claim is split: (a) the quadratic form \|⟨a,b⟩\|² is forced — THEOREM; (b) that it is physical probability — "CORRESPONDENCE, not a derivation". Evidence: the quadratic overlap is used at THEOREM grade from 27 June, and the word "Born" first appears on 5 July (Standing Documents V_1). This agrees with the trace recorded in Set 1–2 of this log |

**Compute Model documents unique to this repository (dated about 17 July – 2 August)**

| Document | Content |
|---|---|
| Geometry to Computer | "A bit is not stored in a wire; it is a position in the carrier." Node = vertex; datum = 9 integers (4 golden components × 2, plus 1 scale integer); the 7-bit node = 6 radial levels + sign. The nine w-shells as radial levels: centre (injection), 12 cell-centres, inner body, inner transport, equator (exchange bus), outer transport, outer body, mirror anchors, FOLD. Two edge kinds: lateral and radial-jump. "Nearest-neighbour only … no long wires." The physical medium is "implementation-open" |
| Lattice Full Architecture | Complete census with every vertex listed by canonical index; "There are four clocks, not one" |
| The Seam and the Pipeline | "edge_N = center_{N+1} … there is no 'send' across the seam — the twelve shared nodes simply are both scales at once." Inter-scale transform in integers: Galois conjugation (a, b) → (a + b, −b), "one integer add, one negate", self-inverse; then ×φ² = (1,1). 432 integer operations per crossing. Twelve scales = a twelve-stage pipeline. Lossless by exact round trip |
| The Compiler's Reach | **"Two notions of zero"**: "Absence-zero: 0 is nothing; solving means finding where a curve crosses the void." "Balance-zero (this framework): 0 is the balanced ledger, the '='." x² + 1 = 0 is "malformed, not unsolvable … The framework does not inherit absence-zero's need to invent imaginary numbers". Two roots are "one ledger's two feet, related by the fold". Local traps are "an artifact of single-scale local descent". Discrete search (factoring, primality, SAT) is "the one real frontier" |
| Compiler, Instruction Set, and the Two Architectures v1–v4 (v4 generated 2 Aug) | "There is no compiler in the sense the corpus means by that word … What exists is an instruction set that runs on the golden ALU, and a ledger language." 32 golden registers; 1,440 node cells (120 × 12 scales); "the sign flag is the framework's comparative split used directly as the branch signal". Two carrier architectures, "the linear tower and the radial cluster", with the same ISA. Adds the grade UNBUILT |
| Physical Mediums | Silicon, spintronic, photonic; "the fold (−1) is a π phase shift" in a photonic medium |
| Also present, not read | PRIME language reference and test results, Lattice Machine ISA, Golden Node ALU and Tick, Emulation report, Chip Studio roadmaps, Topological ISA and Coherence code |

**Communications Model/TM.** Two documents on transpositional modulation (a 2024 article draft and a summary) that cite third-party patented products. Earlier communications work, not part of the framework's derivations; noted for the record of what exists and not carried further.

**Traces closed by this repository**

| Trace | Result |
|---|---|
| B1 "inadmissible under A4" | Stated in the README of 21 Oct as "GAUGE … a redundancy, not an input". The derivation behind the word "gauge" is not in the README; the 17 July Foundation (shared icosahedron) and Seam documents are the nearest stated basis |
| Why V_7 had no file dates | Its seven files are plain text named .docx |
| Missing Proof Ladder in the live consolidated folder | Confirmed by the author's own README; recovered into `history/` |
| Where "Born" entered | 5 July, as the Set 1–2 trace found |

**Differences recorded, not resolved**

1. **The seam uses Galois conjugation; the fork run says σ is not a carrier operation.** The Seam note (July) and Compute Architecture define the inter-scale map as "scale by φ² and apply the Galois conjugation … φ ↦ 1 − φ" on each stored value. The 23 October run finds σ applied to node coordinates leaves the carrier (maps it to the mirror copy) and separates "a stored value's ℤ[φ] coefficients" from "a node identity". The October file says the silicon seam "really does implement coefficient conjugation" and that the error was reading it as "the inverse plate". So the two are reconciled in the October text by distinguishing value from node; the July documents do not make that distinction.
2. **Golden pair law and Galois pairing.** V_6 Coupling states the pair law only for (2, 2′) and (3, 3′) and says "the Galois-fixed irreps (4, 5, 6) sit outside the pairing". The 23 October run finds σ′ fixes the blocks of dimension 1, 4, 4′, 5, 6 and swaps the 2s and the 3s. Consistent with each other. The visibility law of 13 July lists masses for 4 and 4′ separately (3 and 3) without calling them a Galois pair. Consistent, noted.
3. **Ladder commensurability.** The proton chapters of 12 July use φ and (φ/2)³⁰ in a mass ratio; the 1 November test of a φ-tower of physical lengths finds no commensurability. Different claims (a ratio formula vs a length ladder); logged because both concern "the φ ladder" and the later one is a recorded negative.
4. **R30's order-6 wording** is named a prose defect by the author's own README; the V_7 R30 text read in Set 6 carries it ("the 20-element order-6 subclass of shell 4 — the WALL") alongside the correct ⟨c, w⟩ = −½.

### maths-8 — the collaborator's current line (kehaughey-cyber; 25 Oct – 15 Nov; 167 commits)

**Collaborator's line; grain of salt as instructed.** Read: README, QUESTION (contract and its authority note), CLAUDE.md, the 15 Nov repository read-in, the head of SPINE_M8 (to §IV.5), `explore/JIP_FOUNDATION_AUDIT_RESULTS.md` in full, and two of its check outputs. **Not read:** the 60 KB proofs companion, the unified spine, the WBS files, `notes/`, `maps/`, `lab/`, and the rest of `explore/` (929 tracked files in all).

**What it is.** "Maths 5/6/7 established a large, forced floor … That floor is kept. What is dropped is the accumulated frontier apparatus of Maths 7." A single locked question (25 Oct): "Derive how amplitude (Hilbert), geometry (spacetime), probability (the overlap), and the force-gradings each arise as readings of the one recursive act of observation and being … and yields manipulable handles on mass, space, time, and the forces." Two tests only: "is the math true, and does it match the universe." Two workers through the repository ("Claude and Codex"). The 15 Nov read-in records that "the human has expressly confirmed that **no handle has been delivered**".

**Its floor includes the author's Field Equations V_3.** `floor/field_equations_v3.txt` is imported byte-for-byte with a sha256 and cited as F1–F19; the floor is "inherited and immutable". So this line builds on the V_3 (R1–R29) text, not the R1–R40 consolidated text.

**Items in its spine that bear on the author's framework**

| Item | Statement in maths-8 |
|---|---|
| Live history | "the native continuation T(u, s) = (s, φs − u): all 1,440 directed-edge histories have unique successors, 144 ten-cycles, T⁵ antipode, T¹⁰ identity". (The author's 14 July chapter: forced transit is a permutation of 1,440 directed edges in 144 loops of length ten, the 72 great decagons.) |
| Lag survival | "(φ/2)³⁰ with gain 1/(1 − (φ/2)³⁰)" |
| Bekenstein–Compton dictionary | "1 cycle = 12 radits = 30 ticks = 2π nats" |
| Mass | "Galois mass m(λ) = sqrt(\|λσ(λ)\|) with shell values 12, 4, 4, 0 is not the current wave frequency"; "δ = 2π/3 − 2π/5 − arcsin(√3/3)" |
| θ_W | "floor 1/φ³ is CONS and refuted at m_Z" (30 Oct); "+2.0–2.1 percent (MSbar/effective/ND), +5.66 percent (on-shell)" (5 Nov) |
| Proton | "A corpus proton rule was recovered and recomputed; the earlier blanket 'no composite rule' is superseded. Forward derivation of the refinement … remain open." |
| Muon rung | "Even the near-integer muon does not agree with exactly rung 96 within the stated uncertainty." |
| Carrier copies | 5 Nov: "Galois conjugate of the carrier is its mirror; N(φⁿ) = (−1)ⁿ". 14 Nov: "ROM coordinates are the Galois-conjugate copy of the repo carrier". The audit runs everything on two embeddings, "STD" and "GAL", and notes "angle-valued statements differ between the two embeddings while counts do not" |

**The jip foundation audit, replayed (15 Nov) — `explore/JIP_FOUNDATION_AUDIT_RESULTS.md`**

"Authored by Claude (Sonnet 5.5). No independent review." It replays Jip's `corpus/audits/FOUNDATION_AUDIT_2026-11-10.md` (items A-01 to A-10 against F1–F19) with its own code.

| Part | What it records |
|---|---|
| **A. Jip's verifier** | "`verification/foundation_exact.py` at jip HEAD exits 1 at its first group test (`assert quat_mul(a, b) in index`, line 138)". "Cause …: the j-component of its `quat_numerator_mul` is `w*Y + x*Z + y*W - z*X`; the Hamilton product is `w*Y - x*Z + y*W + z*X`." "The suspect line is present in all five commits that touch the file (6df179c to 07561f3, 2026-11-10)." With that line replaced on a scratch copy "the script exits 0 and prints every PASS". "I do not know what the audit's author ran." |
| Product check (`jip_quat_product_check.out`) | Jip's table: i·k = +j, k·i = −j. "jip: 12 failing triples of 27" for associativity on basis triples; Hamilton 0; opposite 0. Over all 14,400 vertex pairs: "jip: products outside the 120-vertex set: 10048; Hamilton: 0; opposite: 0". A companion script states: "Two products on the unit icosians are valid (associative, carrier closed): Hamilton (ij = k) and the opposite algebra … jip's product is neither." |
| A-01, F7/R17 | Confirmed: the displayed identity omits a divisor; "(27/√6)\|T₅\| = 11 exactly"; no value changes |
| A-02, R40 C5 | τ_d·τ_d^gal equals d²/(d² − d − 1) for d = 2, 3 only; d = 4: 16/9; d = 5: 1; d = 6: 36/49 |
| A-03, F18 | The ±6° is reproduced "exactly by a naive float chart, and it is carried entirely by the chart's singular seats"; counter-winding sign not reproduced; on the conjugate embedding the total is 0. "The F18 erratum … is in neither copy I hold." |
| A-06, F1/R3 | All 120 L_g and all 120 R_h preserve the Gram matrix; \|L ∩ R\| = 2; 7,200 two-sided maps. "Gram preservation does not single out L_g; left action is the registration axiom or a convention." |
| F4, F6, F12, F14 | Reproduce exactly "on both embeddings" (40 three-cycles; 1,200 triangles at 72° and 720 edge-links at 120°; order census; hypercharge sums) |

**This bears on an item held open in this log.** The same line of `foundation_exact.py` was noted here on first contact with Jip's repository and has been kept parked at the author's instruction until Jip answers. maths-8 reports the same line, the same failing assertion and the same one-line replacement, reached independently a day before this entry. It is recorded here as what a second reader found; it does not settle whether the line is intended, and the parked status is unchanged.

**Differences recorded, not resolved**

1. **Which Field Equations is the floor.** maths-8 freezes V_3 (R1–R29, with F18 as STRONG CANDIDATE and G_nat as DEFINITION). The author's current consolidated folder holds the R1–R40 text. maths-8's own audit then has to correct its floor for F18 and F7.
2. **θ_W.** Author's corpus: sin²θ_W = 1/φ³, CONSISTENCY, "inside the SM running band" (V_6 Coupling). maths-8: "refuted at m_Z". Different verdict words on the same 2% gap.
3. **Left action.** Author's R3 / Handedness Theorems: registration is left multiplication, and the single-handed coupling is a theorem with only the name "left" conventional. maths-8 audit: "left action is the registration axiom or a convention".
4. **Golden pair law.** maths-8's A-02 arithmetic for d = 4, 5, 6 matches the V_6 Coupling document's own scope statement (the law holds for the paired irreps only). The values "16/11, 25/19, 36/29" it tests against are attributed to Jip's audit, not to the author's text.

### The November engineering repositories (KromeMint; 4–11 Nov)

Four repositories that extend the lattice computer. Each was sampled through its README and one to three key documents; their milestone files, reports and RTL were not read line by line. Working voices in them: the author as "CO" or "the Captain", agents "HAILO" and "Jip".

#### fib-icosian-architecture (4–5 Nov; 9 commits)

"Private research prototype … Fibonacci/String Mathematics … exploratory RTL." It opens with a verification notice: "not a claim of independently amplified memory capacity, synthesized resource efficiency, or operational KV260 silicon results".

| Item | Statement |
|---|---|
| Research question | "Can a 120-node icosian carrier supply its own positional shift, while golden arithmetic supplies Fibonacci recurrence, and can signed geometric observations plus String Mathematics recover information from an evolving state" |
| Value recurrence | F(A, B) = (B, A + B), F⁻¹(X, Y) = (Y − X, X). "Since C is additive and ℚ(φ)-linear … Fibonacci recurrence and chiral transport commute algebraically." |
| Spatial recurrence | The four 30-cycles of C carry four open Fibonacci strings: (E² − E − I)Q = 0 on the valid open window; "the topology supplies indexing, while actual adders remain necessary" |
| Seed decoder | Eight golden-quaternion seeds plus four offsets; "a direct read uses Δᵏ Q(i) = Q(i − k) for unmodified strings" (the String Tree of a Fibonacci string is the string shifted) |
| Observation | "Magnitude is not a unique address: its five classes lose sign and merge multiple nodes." |
| Limits it states | "structural data reduction for a constrained workload, not 16 extra independent values of free memory"; "Never claim generic unique unknown-time or adversarial multi-injection recovery without extra assumptions" |
| M0 prime benchmark | Software only; the carrier-mapped pipeline was slower than a plain sieve in Python (0.88–2.14 M candidates/s against 32–35 M); "not a fair performance comparison of fabrics" |
| Serial decoder latency | L(k) = (k+1) + (k+1)(k+2)/2 + 10 cycles, measured by HAILO in simulation, "not Jip's independent simulation" |

#### icosian-216-coresident (6–11 Nov; 48 commits)

"The 216-plate icosian machine: four coresident seam levels, string quaternions carried by pointer, golden arithmetic, 0 DSP everywhere."

- On silicon (KV260): the injectable 216 verified 25,920/25,920 nodes against an RTL-parsed oracle; measured fmax 124.999 MHz; the intended permutation restored (M16) with orbit census {30: 540, 90: 36, 180: 36}; injection verified with both a positive and a negative control (M15).
- Corrections it carries against itself: M09 said seam 3 was "half-wired and lossy" — "THAT WAS WRONG"; the silicon had computed "a different valid permutation" ({30: 648, 180: 36}). "Every orbit/reach/equivariance result from verify_216.py describes the JSON model, not the silicon." M07 "correctness is BANDED, not monotonic — retracts M04's fmax". "92.9% of all logic in the design is address decode."
- Group-level findings in commit titles: "P^30 is a pure sheet map"; "Right-H6 equivariance: the H6 alignment DOES matter, 2160 → 0"; "Joint action of S = P^30 and R̃ is a DIRECT PRODUCT in every population".
- Provenance rule quoted from the author (6 Nov): "Make sure our pushes aren't deleting old submissions, but rather we are creating a provenance with the most current being the most current and all the historical progress still readable, even if it wasn't perfect." And: "A gate nobody has seen fail is a ritual."

#### icosian-telemAndGuidance (8 Nov; 14 commits)

Branched from the lattice computer. "The native two-body potential is nine literals derived from the Field Equations' F3/R6/R7."

| Document | Statement |
|---|---|
| Native force model (080640Z) | Sources: Field Equations V_3 and "5 - C-PrimeFramework_ProofLadder". Re-measured on the carrier: triangle Re(P) = φ/2 on all 7,200 oriented triangles (72°), edge-link Re(P) = −½ on all 720 (120°); "Shell descent on every one of the 720 edge-links: φ/2 → ½ → 1/(2φ) → 0 → −½, and every consecutive chord exactly 1/φ … path excess exactly 60°"; "The 240-deg trap confirmed: using the double cover gives κ 4.0× too big." Cost of the force model in the engine: +53 LUT, 0 DSP |
| **"The braid — gravity is not its own generator"** | 72 great decagons, 2,556 pairs: 1,656 linked, 900 incident. "Within ONE decagon the commutator is ZERO … A single loop carries no torsion. That is WHY it must be a braiding sum." Cross-sector commutators: [5,5], [10,10], [5,10], [5,3], [10,3], [3,3] give no order-3 element; **"[4,3] → {3: 120, 4: 240, 10: 240} … the metric sector is produced by the [4,3] braid only. Gravity is what the commutator of the other sectors lands in."** ρ̂ = per-node braiding sum of θ_dev[commutator], mean-subtracted |
| M24 (the author's correction, 8 Nov) | "you are also going to need to look at the field equations to do better and more native approach to two body physics". The agent then records: "TWO OF MY OWN RESULTS FROM TONIGHT ARE HIS THEOREMS" (diameter 5 = causal depth; nine classes), and "A REAL DESIGN ERROR": Field Equation F3 names two mechanisms, "the propagative tick is the ONE-HOP ADJACENCY TRANSFER; the order-30 beat is C", and the built causal pair had offset C, "which is NOT an adjacency step (0 of 120 land on a neighbour)" |
| Walk spectrum re-measured | 1 (×1), φ/2 (×4), 0.5393 (×9), ¼ (×16), 0 (×25), −1/6 (×36), … on the normalized adjacency |
| M22 | "The 'vs TRUTH' accuracy column is WITHDRAWN" |
| M25 | A tick-advanced propagator: "30 literal anchors on mean anomaly, a cubic **difference stack** between ticks, integer carry accumulators for secular drift"; "0.165 m, zero accumulation over 100 revolutions" at exact tick epochs |

#### icosian-physics-general (9 Nov; 27 commits)

"A native orbit / telemetry / guidance model on the icosian lattice." Rule stated: "accurate **and** native. Both, or it is useless. Native means the state is a 600-cell label with ℤ[φ] limbs … advancing is the tick, arithmetic is adds / Fibonacci lane shifts / exponent adds, the datum is its own address." "0 DSP is not a nativity test."

- Checked against JPL Horizons / DE441 with later states withheld: corrected residual 9.5×10⁻⁶ to 6.9×10⁻⁵ of the semi-major axis over four bodies and two epochs; "The native arc is closed form … because the clock is E, not M".
- Stated limits: "The remaining residual is FIRST-ORDER TRUNCATION in the variational derivation"; "GR is not carried"; a fitted harmonic form "fails cold" on the held-out epoch.
- STATE.md (M97–M99): "there is no finer angular grid" — "element orders in 2I are {1,2,3,4,5,6,10}, so the max two-sided permutation order is 30"; RK4 "evaluates at λ + h/2, which is OFF the 12° carrier", so an Adams multistep method on grid nodes replaces it; "Positive powers of ρ are FLAT in eccentricity; negative powers blow up."
- Milestone titles record reversals: M100 "synthesis reversed my own recommendation, and the cheap build was cheap because it was wrong".

**What these four add to the framework record**

- The physics reading of gravity gets a new statement on 8 November: the metric (order-3) sector arises only from the [4,3] commutator, as a braiding sum over the great decagons. The ladder (R12–R15, R20) has the order-3 class as both colour and metric development; it does not have the [4,3] statement.
- The String Mathematics lineage is used as an engineering primitive in two places: Fibonacci strings on the four 30-loops (the tree of a Fibonacci string is itself shifted), and a cubic difference stack between ticks in the orbit propagator.
- Field Equation F3's distinction between the one-hop propagative tick and the order-30 beat C is enforced as a correction to built hardware.

**Differences recorded, not resolved**

1. **Which Field Equations supersedes.** telemAndGuidance M24 (8 Nov): "Read C-PrimeFramework_FieldEquationsV_3 (the CurrentNewTheoryV_9 copy, per the dating rule — later supersedes the Corpus-To-Be-Consolidated one)." The author's instruction for this read: the eight files of the consolidated folder are "the most recent corpus docs". The prime-framework README (21 Oct): "nothing on disk to say which is authoritative". The native force model itself draws on both lines at once (V_3 for the equations, the "5 -" Proof Ladder with R12's link theorems for the derivation).
2. **The difference stack and orbits.** telemAndGuidance M25 uses "a cubic difference stack between ticks"; lattice computer M63's title says "the difference stack compresses polynomials, not orbits". Possibly the same finding from two sides (interpolation between tick anchors vs compressing a whole orbit); not checked.
3. **Fine grid.** physics-general: "there is no finer angular grid" than 30 phases; lattice computer milestone title (M29, 8 Nov): "inter-tick resolution is ℤ[φ] WIDTH, not finer ticks". Consistent; recorded together.
4. **fib's software benchmark** shows the carrier-mapped sieve slower than a plain sieve in Python, while the lattice computer Synopsis claims large work-per-tick advantages on silicon. Different media and different measures; the fib README itself says the comparison is not fair either way.

### icosian-pf2 (KromeMint; branch `pf2/levels`; 9–15 Nov; 152 commits)

Forked from icosian-physics-general "with all 75 commits preserved". The orbit work is "stood down (CO 111108Z)" and the branch becomes "a ground-up general physics engine, native" (CO, 11 Nov): a set of Python suites (`pf/`) that re-measure the Field Equations and the ladder on the carrier, each gate carrying "a fault that must fire". Read: README, VERSION.md, ENGINE_RULES.md, the second half of STATE.md, and about twenty-five commit bodies. Not read: the `pf/` source, the RTL, the 100+ milestone files. The agent's voice is HAILO; the author is "CO".

**The author's seven engine rules (11 Nov, "in his words")**

| # | Rule as quoted |
|---|---|
| 1 | "remain native to the Prime Framework physics concepts, keep true the axiom" |
| 2 | "no mass-energy equivalence" |
| 3 | "no importing SM, SM is for comparison purposes only, never a part of a derivation unless we have independently derived a matching equation or equivalency in our native model" |
| 4 | "No von neumann arithmetic/adders, use the geometry" |
| 5 | "stay native to the string math quaternion and golden fundamentals" |
| 6 | "Don't build calculators for things the geometry solves for us freely in its structure" |
| 7 | "keep milestones and track changes and don't erase history without a good reason (minor changes, typos etc)" |

Later orders recorded: "lets not import prose from kevins repo, our work is our work, just stay native and we will be fine" (12 Nov); "keep the native framework predictions being created using the frameworks physics field theories, concepts and principles. Do not try to make the framework solve SM equations, do the SM equations separately and in their own way and compare the two different outcomes" (13 Nov).

**Statements by the author recorded in this branch that bear on the framework**

| When | Statement |
|---|---|
| 9 Nov | "the physics corpus is at a state of research that precedes and doesn't inherit the work with the ternary phi sign state." |
| 9 Nov (quoted) | "There is no 0 in this machine; 0 defines a state of BALANCE" |
| 11 Nov | "there are 3 field curvatures. logarithmic, logistic, and exponential … They are in there, look into amplification." |
| 11 Nov | "we have our own forces and carriers of charge" |
| 12 Nov | "our omega represents the curvature fields that exist, not the CDM" |
| 12 Nov | "isnt charge and magnetism just perpendicular fields" |
| 12 Nov | The plaquette operator handed over: V_field = μ·Σ_f(1 − cos F_f), μ = (48/5)·sin(π/5) |
| 12 Nov | The one declared dimensional choice: "It will set the scale length of the group edge to a set physical value. I know this isn't a derived native thing, but it is going to be accepted as a single choice for now … it takes 5 hops to cross the group. The default scale should be the compton/5" |

**The ternary φ sign state (9 Nov) — new relative to the corpus**

The state sign is {φ−1, φ, φ+1} = limb pairs {(−1,1), (0,1), (1,1)}: "the trit IS the a-limb". (φ−1)(φ+1) = φ; all three are units; "Balance is φ, a UNIT — not an absence that annihilates." Each ternary state is two binary plate signs (up, down); both set is impossible (0 of 120). Negation is the plate swap, so C¹⁵ = −q is "a wire crossing". Census over a clock: **45 above / 30 balance / 45 below**; "The binary 60/60 was averaging the seam into the halves. The 30 balance phases ARE the seam." Stated consequence: "The corpus's {I,C,P,T} ≅ V₄ is BINARY. Do not force the trit into it." Untested remark recorded as the author's: the ternary may map onto the 120-cell's three phases (up, down, shadow).

**Structure measured in the engine (the agent's results, each with a control)**

| Suite | Result as stated |
|---|---|
| Four clocks | The four 30-cycles named meridional, grand oblique, minor oblique, equatorial; they partition the w = 0 band 4+6+6+14 = 30; period-15 visit word; every node's 30 orthogonals are 5 octahedra |
| `zdot` | The carrier dot takes nine values with census 120/1440/2400/1440/3600/1440/2400/1440/120; "φ/2 IS the pair (0,2)" |
| `observables` | The propagator is a class sum, so by Schur it is scalar on each irrep: μ_d = χ_d(S)/d. "The nine channels ARE the nine irreps." Every character on the generator class is a unit of ℤ[φ] except dim 5 (zero), so √|N(λ_d)| = 12/d; F15's {12,4,4,0} follows on {1,3,3′,5} |
| `braid` | "ONE eigenvalue, TWO channels": mass Galois-invariant, amplification Galois-covariant; the 5-plet has neither (0/0, "UNDEFINED, NOT ZERO"). The agent records that ladder R26 already derives the unit-character identity via Chebyshev at π/5 — "ITS ROUTE EXPLAINS; MINE RECORDED" |
| `curvature` | Three channels of one eigenvalue: mass (geometric mean → logarithmic), amplification (power of φ → exponential), retention 1/(1−μ) (fixed point → logistic). Amplification "is a property of a Galois PAIR, not of an irrep" |
| `currency` | The three currencies are the three prime factors of the tick's order 30: ℤ/2 (±1), ℤ/3 (±½, φ-free), ℤ/5 (±φ/2, ±1/(2φ)). Order-4 elements read exactly zero, so "quark charge is structurally relative" |
| `hexad`, `seam`, `polarring`, `necklace`, `colourseat` | The belt chain rebuilt cold: six polar rings (defined by refusing the ±½ and 0 overlaps), 20 ring-triples each giving dark 6 / private 18 / shared 6, two colour orbits (one per handedness), one matching the 4:8 quark seating; necklace P P S P S · P P S P S with 0 of 180 seats at {MAJ 4}. Funnel 1,401,400 → 40 → 20 → 2 → 1, residual one ℤ/2 |
| `doublet` | The mirror screw builds the same image set while differing pointwise on all 120. The agent records that the Hunt Codex Part III §5 already has this as a theorem (free ℤ₂ torsor) |
| `core24` | The φ-free part of the carrier is exactly what σ fixes: K = V ∩ σ(V), 24 elements, 2T; |V ∪ σ(V)| = 216 = 9 × 24 (matches the 216-plate machine) |
| `quintet` | Birth law of the 5-plet from doublet powers: ⟨χ₂ⁿ, χ₅⟩ = 0,0,0,1,0,5,0,21 for n = 1..8 |
| `phase` | Every printed number of F16 reproduces (δ_nat two forms, 12.7323526°, gap to 2/9 rad 4.3×10⁻⁵°) |
| `magnetic`, `magnetic_flux`, `em_split`, `magnetic_current` | A sweep of the corpus for magnetic content: "ZERO FILES". Then built from the author's operator: face commutator holonomy uniform (72°, cos F = 1/(2φ) = the minor currency) on 1200/1200; the path-ordered transport loop is the identity on every face (flat), so "B = 0 at rest"; the tick–hop (time–space) plaquette is a pure commutator with g₆, never flat (0 of 12 generators commute), order census {10: 6, 6: 6}; "the third currency is present in time-space and absent from space-space" |
| `scale`, `scale_bridge` | "Exact is not hosted": a scalar is hosted when its norm is a power of four (the agent traces this to R40 C5). Edge = Compton/5: the 5-hop path is the half great circle (5 × 36° = 180°). A control found no significance in fitting the scale to φⁿ·2ᵏ (51% of random targets fit better) |
| `predictive_bench` | Parameter-free rows: Koide Q +0.0009%, m_μ/m_e +0.0010%, m_τ/m_e +0.0070%, √A_s 0.51σ, n_s 0.08σ, Ω(native) = 1/3 at 2.47σ against Planck; sin²θ_W = 1/φ³ at 121σ, "printed UNGATED" because F17 says its exponent was fixed by inversion-then-match |
| `native_vs_sm` | A ledger of "who derives and who assigns": N_colours = N(1−ω) = 3; charge quantization from 30 = 2·3·5; Σdim² = 120; monopole "ABSENT structurally" |

**Self-corrections recorded by the agent in this branch** (kept because they changed what was claimed)

- The Ω "tension": first logged as F17's frozen Ω_m row disagreeing "by 49×" and escalated for the author's call (11 Nov); withdrawn 12 Nov — F17's 0.05σ is the Pantheon+ supernova fit (Δχ² = 0.7), the 2.47σ is against a Planck posterior; "BOTH NUMBERS ARE CORRECT. They are DIFFERENT DATASETS." And the notation rule: superscript Ω = native field, subscript Ω = borrowed symbol.
- "The 4:8 has a mirror … not a unique signature" (hexad, 11 Nov morning) → under the corpus's own polar-ring construction the mirror is locked to which snare is excluded; "THE MIRROR AMBIGUITY IS CLOSED" (evening).
- "No magnetism is measured" written in six files without looking → swept, then built.
- `magnetic.py` "conflated the commutator with the loop holonomy"; `magnetic_current`'s "3:1 split" retracted in the same watch as a face-orientation convention.
- `native_vs_sm`: "I FABRICATED A NATIVE FORMULA" for m_μ/m_e (166.175 against the gated 206.770); fixed by calling the F9 derivation. Rule added: "A native cell calls the derivation that owns the claim. It never restates one."
- About twenty-five "re-derivation" catches: results the agent produced that the ladder, Field Equations or Hunt Codex already held (diameter 5, nine classes, unit characters, free ℤ₂ torsor, hosting predicate, σ-stable 24).
- 15 Nov: the branch's remote "was never a remote" (a sibling directory); 17 source files had never been added; a "witness" in the ρ̂ derivation withdrawn (2000/2000 random loop functions pass it).

**Differences recorded, not resolved**

1. **"Only at the quark-snare seam."** *The Silence, the Braid, the Necklace and the Gates* §3: the ±½ tone appears "ONLY AT THE QUARK-SNARE SEAM (flagged for the EM hunt)". pf2 `seam`/`polarring` (11 Nov): ±½ is zero inside every hexad and non-zero across every pair of hexads, including dark–shared (24) and quark–quark (48); "'ONLY at the quark-snare seam' is FALSE AS WRITTEN … ±½ IS THE CROSS-HEXAD CURRENCY". The agent's measurement against the corpus sentence; no reply from the author is recorded in what was read.
2. **R24 vs F16 wording** (the agent's flag): "exactly two identifications" against "the corpus's single priced assumption" — "Cannot both be totals. Flagged, not guessed."
3. **Binary vs ternary state.** The corpus's CPT is V₄ on binary signs (Hunt Codex Part III); the hardware state from 9 Nov is ternary with a 45/30/45 census. The author's statement is that the corpus "precedes and doesn't inherit" the ternary work. So the two stand as earlier and later, not yet joined in a corpus document.
4. **Monopole / magnetism.** Temporal Quintet uses "monopole" as multipole order; pf2 reports the magnetic monopole "ABSENT structurally" and B = 0 at rest with E ≠ 0 from the tick's two-sidedness. This is new material that exists only in pf2 commits, not in any corpus document.
5. **Which Field Equations.** pf2 quotes "V_3 line 274" for the mass/amplification split and also cites R40 (C1–C7), which exists only in the consolidated R1–R40 line. Both lines are in use at once here as well.
6. **Kevin's repo.** pf2 first cross-checks against Maths-8 (topology numbers, "two repositories, two routes, same numbers"; the spine's "F18/F19 braid is UNTESTED"), records Maths-8's own flag that the quark-seating document is "DANGER-ZONE material … that caused the restart", and then removes all outside prose on the author's order. The Maths-8 "danger zone" label and pf2's cold confirmation of the same seating are two positions on the same document.
7. **ρ̂ coefficients.** The agent's open item: the four ρ̂ coefficients "are round to 0.01°, the signature of a tabulated input. Edge-transitivity says their variation cannot come from the lattice."

### jip-icosian-arithmetic — "IAM, Icosian Arithmetic Module" (KromeMint; 10–11 Nov; 407 commits, all by "Krome")

"A self-contained reconstruction of String Mathematics, the Prime Framework, native quaternion arithmetic, the 600-cell, and the full field equations with complete original proofs." Jip's working repository. Read: README, Editorial Charter, clock-scope definition, Reconciliation Ledger, Foundation Audit (10 Nov) in full, the September source reconciliation, the String Mathematics errata, the axioms-to-physics read-in, one status ledger, and commit titles. Not read: the two long research chapters (44 KB and 68 KB), the seven-books chapters, the other ~25 audits, the verification scripts other than `foundation_exact.py`.

**Editorial charter (10 Nov) — the rules this repository sets for itself**

- "Its new authoritative books do **not** adopt or repeat grading labels, verdicts, or terminology restrictions imposed by historical external critics." "Historical source transcriptions stay **verbatim**, including obsolete annotations. They are a record, not governing policy."
- "No claim's validity follows merely from either source document recency or historical commentary."
- No mass–energy equivalence; no fitting or rescaling to a measured value; no imported physical equation called native.
- "No external collaborator names or repository identifiers appear in this project's authored documentation."
- Sequence: String mathematics → arithmetic and field extensions → quaternion and icosian algebra → 600-cell → native field constructions → proofs. "No node ordering, plate layout, compute semantics, or RTL in this phase."

**"Author's construction, as clarified 2026-11-10" — the native clock is not C(q) = a·q·b**

"The Prime Framework's native clock architecture is **not defined** by the previously tested map C(q) = a q b. That map is one mathematically precise two-sided icosian permutation family which happens to generate four 30-step cycles … It must remain an explicit test construction and cannot stand in for the larger native model." What is recorded as the intended object: an "h30 equatorial-banded coordinating holonomy, with four distinct clock circulations"; each vertex's 30 orthogonal vertices as its second-order scope, taking part in h6 servicing and h5 pentagonal families; inverse, orthogonal shadow, higher-order reordering and interacting loops; H12 (dicyclic) and H24 (binary tetrahedral) subgroup structures; "six orientations, ternary axes, the four clock cycles per axis and the h30 double-cover picture are working structural hypotheses". Correction policy: "All prior references to the two-sided map as **the** native primary clock … were editorial overreach."

A direct check recorded on 11 Nov: under C(q) = g₅·q·g₆ every node moves graph distance 3 or 4 (histogram {3: 60, 4: 60}), never one hop — so "a 30-periodic 2I permutation may index a coordinated composite circuit, but cannot itself be the A2 indivisible one-neighbor propagation update."

**Foundation Audit A (10 Nov): ten items**

| ID | Item as stated |
|---|---|
| A-01 | F7 / R17 print 11 = 27·|T₅(√(2/3))|; direct evaluation gives T₅(√(2/3)) = −11√6/27, so the displayed equality "needs the divisor √6". "The Chebyshev derivation and integer 11 survive." Carried into Field Equations V_3 |
| A-02 | R40 C5 "golden pair law" τ_d·τ_d^gal = d²/(d²−d−1) holds for the spinor (4) and colour (9/5) pairs; for d = 4, 5, 6 direct substitution gives 16/9, 1, 36/49 against printed-form values 16/11, 25/19, 36/29 |
| A-03 | F18 (±6° transit winding, 360° per floor) is still in Field Equations V_3 although *The Silence, the Braid…* reports the chart singularity; "F18 must not be carried forward as a current floor theorem" |
| A-04 | The first IAM Book I reduced String Mathematics to the power-string/forward-difference case; the general recursive Prime String, direct vs comparative substrings and split outputs are restored |
| A-05 | ℚ(√5, √6) is a real field and contains neither ω = e^(2πi/3) nor π; state the domain of each quantity. "A type/domain correction, not an objection" |
| A-06 | R3: Gram preservation does not by itself select *left* multiplication (right and two-sided maps preserve it too); the left-action convention has to be stated as the selector |
| A-07 | R22: SO(4) ≅ (SU(2)×SU(2))/{±(1,1)}; an unqualified equality drops the central ℤ₂ |
| A-08 | F11: the arithmetic of G_nat is exact; the map from registered density to curv_e "still requires a stated coupling mechanism" |
| A-09 | String Mathematics v6's T(q) = g₆·q: the identification of that g₆ with "the unique string-derived three-order transform" needs a construction or a selector; restore v5's four scalar-placement encodings |
| A-10 | The early First Principles additive chain law for −log₂|⟨·,·⟩|² fails for arbitrary intermediate states (counterexample given); tensor additivity holds |

Re-derived in the same audit and reported as confirmed: 120/720/12/30/60 and shells (1,12,32,42,32,1); φ/2 eigenvalue multiplicity 4; R29a's within-pair construction (120 pairs → 20 order-3 elements × 6, tilt arcsin(1/√3)); all 720 five-link index products with real part −½ and proper holonomy the identity; F12's conjugation character.

**Reconciliation ledger (R-001…R-007):** the two δ forms proved identical; (3,−3) vs (1,11)/(7,13) "cannot be substituted absent the exact maps"; proper vs index-ordered products; conjugation vs inversion; 12/d tower vs {12,4,4,0} "do not identify the two domains"; G_nat identity vs mechanism; the ±6° winding as a chart-dependence warning.

**Errata on the September source packet and String Mathematics (10–11 Nov)**

- "Antipode is not Galois conjugation": the September `IAM_1_Mathematics.md` states C¹⁵ = −I = σ; counterexample q = 1 (σ(1) = 1, −q = −1). "In the tested two-sided permutation, C¹⁵ = A; σ is a separate field involution."
- ℤ[φ] does not contain 1/10; "exact" means exact within the declared domain.
- Multiplying by φ is one add; multiplying two variable golden pairs contains four products.
- Two shadow edge models (metric nearest-neighbour vs σ-transported) share the 24 core vertices and **no edges**.
- Status ledger "refuted or scope-invalid": σ = C¹⁵; σ preserving nearest-neighbour edges; a fixed linear recurrence for φ^(F_n); "2I central sign is an intrinsic group-valued sign character" (2I is perfect).
- Proved/verified list includes: 216-point gluing of the carrier and its σ-image along the 24-cell, π₁ = F₂₃ (23 interface cycles), Betti numbers (1, 23, 0, 2); stated as "an explicitly defined abstract 216-site gluing, not a measured physical holonomy".
- Open list includes "exact native four-clock/1080-tick orientations" and the mapping of any of this to "the user's Prime-state sign trit".

**Parked item, restated without comment.** `verification/foundation_exact.py` (last changed 10 Nov 02:00) still has the j-row as recorded earlier in this log. It stays parked pending the author's word from Jip.

**Differences recorded, not resolved**

1. **What "the tick" is.** HAILO's repositories (lattice computer, 216, telemetry, physics-general, pf2, pf-tops) and the consolidated ladder's R8 use C(q) = g₅·q·g₆ as the tick / order-30 beat. Jip's repository records the author's clarification of 10 Nov that this map is a tested candidate and **not** the native clock, and lists what the native clock involves. Field Equation F3 (as quoted in telemetry M24) already separates the one-hop propagative tick from the order-30 beat. pf-tops (15–16 Nov) still builds on "the tick group ⟨C⟩ ≅ ℤ/30". Three statements in the author's own repositories within one week.
2. **R40 C5.** Printed ladder: "GOLDEN PAIR LAW: τ_d·τ_d^gal = d²/(d² − d − 1)", worked for spinors and triplets. Jip A-02: not general. pf2 (12 Nov) applies the printed form to all d (16/11, 25/19, 36/29). pf-tops `top_retention` (15 Nov) measures 5/9, 9/16, 25/16, 49/36 for N(1−μ), which gives 9/5, 16/9, 36/49. Arithmetic run for this log from μ_d = χ_d/d: d = 2 → 4, d = 3 → 9/5, d = 4 → 16/9, d = 5 → 1, d = 6 → 36/49. So the printed form and the direct product agree at d = 2, 3 and differ at d = 4, 5, 6. Which statement R40 intends is the author's to say.
3. **F7's printed Chebyshev line** (A-01) against pf2 `chebyshev` ("F7's prime 11 is an INTEGER identity needing no amplitude"). Both keep the 11; A-01 says the displayed equality is missing √6. Not checked against pf2's source.
4. **σ and C¹⁵.** September IAM overview: equal. Jip errata (Nov) and the 23 Oct fork run: different maps.
5. **Grades.** The charter says inherited reviewer grades do not govern; the axioms-to-physics read-in in the same repository still reports the historical grades (ASSERTED, CONJECTURE, COMPARISON, OPEN) bridge by bridge as "source grade".
6. **F18.** A-03 says it must not be carried forward; pf2 `hexad` tests "F18/F19's braid" (the census half) and confirms the 4:8. Different parts of F18 (the winding vs the braid census); listed so the two are not confused.

### pf-tops (KromeMint; 15–16 Nov; 9 commits) — the most recent repository

"PrimeFramework physics as top pairs." Read in full at document level (README, ASSESSMENT, COMPARISONS, and five commit bodies); the Python was not read.

**The author's definition, quoted (15 Nov):** "letting the structure math do the math, staying native (thats what it means really), and start fresh implementing top pairs for our physics calculations within our PrimeFramework physics, using our corpus and field equations and the carrier structure." And (16 Nov): "look for information that may challenge the corpus from within the geometry. The math is always the final say."

**Construction.** A top takes a datum, finds its stratum from the datum's own limbs, and returns the value that stratum carries; "no formula over data"; a top refuses an integer index. Two pairings, kept separate: *stating / injectable* (each top ships with a twin in which a named defect can be planted, and "a top is not accepted until its twin has been shown to FAIL") and *up / down* (the chiral arms; the down arm reads the conjugated state). Premise taken from the sieve work: "divisibility is subgroup membership" in ⟨C⟩ ≅ ℤ/30; survivors are the phases that generate the group, {1,7,11,13,17,19,23,29}.

| Top | Result as stated |
|---|---|
| `top_class`, `top_depth` | The w-limb is a complete class invariant (9 ↔ 9); class sizes [1,1,12,12,12,12,20,20,30]; depth census {0:1, 1:12, 2:32, 3:42, 4:32, 5:1}. "Tops compose by stratum, not by value" |
| `top_retention` | The agent's hypothesis (the nine τ_d stratify by the divisor lattice of 30) "was FALSE". Criterion found: τ_d is hosted when N(d − χ_d(S))/d² is a power of four; four of nine hosted, dims [1,2,2,5]; the five failures carry the odd primes {3,5,7} |
| `top_chiral` | C⁶(q) = g₅·q and C²⁵(q) = q·g₆ on 120/120: "the chiral hemispheres are the two CRT components of ℤ/30". [L,R] = 0 is associativity and "must never be quoted as a chirality result" (the file attributes this caveat to "referee G7" — **[REFEREE-DRIVEN]**, logged, no weight). Left and right translation by the same element are conjugate, so "any class-valued observable is blind to which side acted". A different order-5 generator moves 90 of 120 strata |
| `top_mass` | χ_d = U_{d−1}(φ/2) evaluated in ℤ[φ]: {1, φ, φ, 1, 0, −1}; "the mass IS the square root of the norm", which is why the spectrum is integral; Sym tower {12,6,4,3,0} vs matter lattice {12,4,4,0} gated as different; σ "fixes all 24 Hurwitz units and ejects all 96 icosians" — legitimate on values, not on carrier elements |
| `top_charge` (16 Nov) | 2I is perfect ([2I,2I] is all 120; abelianisation trivial), so "there is no nontrivial additive charge on the carrier"; the corpus's *currency* as circle-distance between seats is "the only charge-like structure available". On the representation ring, the only tensor-additive grading is one ℤ/2: {1,3,3′,4,5} vs {2,2′,4′,6} (vector/spinor). Stated as a "constraint on F14, not a refutation": the ℤ/3 part of Y₆ = −(2t+3w) mod 6 is not a tensor-additive grading of the irrep ring; F14 places Y on a reducible multiplet space by Schur, "a different object" |

**COMPARISONS.md** restates the pf2 bench rows (Koide, lepton ratios, √A_s, n_s, Ω native, sin²θ_W at 121σ "a category error … the framework has no energy scale") and the derived-vs-assigned ledger. "NO ELECTRIC CHARGE IS COMPUTED. F14: 'Q = T₃ + Y is MASS-FOUNDED and NOT used.'"

**Differences recorded, not resolved**

1. pf-tops rests on ⟨C⟩ ≅ ℤ/30 as "the tick group", five days after the clarification recorded in Jip's repository (item 1 of the previous entry).
2. `top_charge` (16 Nov) against F14 / R27: the agent's own wording is "constraint, not refutation". Recorded as the newest open point in the whole body of work; no reply from the author is on record.
3. `top_mass` cites "R32_massbridge_verify" and an "R32 cold audit (031603Z SEP)" — September work not located in what was read.

### The author's answers of 16 November, and what was checked against them

**Answers (the author, 16 Nov, in his words where quoted)**

| Point | Answer |
|---|---|
| The Hunt-session "Referee: Claude" | "that was a different TYPE of referee, let alone a different agent and session." So the referee rule (no weight) applies to the 7–8 July review only; the Hunt-session audit role is a separate thing and is not tagged [REFEREE-DRIVEN] |
| The native clock | "There is no singular clock, there is a clock system." "The 4x H30 loops which are the spinor double H15s, are the clocks as in they go 30 ticks per cycle" |
| The seven engine rules | "written in by my local Claude agent, Named HAILO. He kept drifting, so I gave him some directives, he wrote them up as rules and pushed them." The quoted directives are the author's; the rule numbering, glosses and precedents are HAILO's write-up |
| Latest Field Equations | "The latest field equations is the corpus's 'to be consolidated'." Index row 1 is settled by this: the consolidated copy (with ladder R1–R40) is current; Field Equations V_3 is the other line, kept for the content it alone holds |
| R40 | "we should investigate this. Lets keep that open for you and I." |
| F7 / R17 | "I think … its overlooked, if not we can open that too." |
| Quark work | "open for constructive insight as well" |
| F14 | "Investigate F14, I think we have writing on that." |

**Where the clock-system writing is (found on this check)**

- Hunt Codex: "THEOREM (native, verified — the four H30 rings)"; "The H30 ring is a double cover of a 15-cycle (antipode at step 15, offset 15) … Lag schedule 5–15–30 (front / inversion / restoration)"; "the four H30 clocks (arbiter rings), each with 29 lagging seats behind its single origin"; "The four H30 clocks admit not one arrangement but ten distinct ones — five per colour orbit … times two charge-conjugate families"; the clocks "form the Klein four-group V₄ as a coset group", and C, P, T "live in the SEAM between arrangements".
- Lattice computer M72 (9 Nov): g₅ has quaternion order 5 and rotation order 5; g₆ has quaternion order 6 and rotation order 3; lcm of quaternion orders 30, of rotation orders 15. "THE PHYSICAL PERIOD OF THE TICK IS 15. THE 30 IS THE SPINOR DOUBLE COVER."
- pf2 STATE: the four clocks named (meridional, grand oblique, minor oblique, equatorial), their coupling matrix, the 4+6+6+14 seam partition, the period-15 visit word.
- Jip's repository: the clock-scope definition, the H30 second-order audit, and String Holonomy Part IV (five cosets g₅ʳK of the 24-cell core K ≅ 2T; six candidate orientations; a 1080-phase architecture named but not written down).
- The literal term "H15" occurs in almost nothing that was read; the content is carried under "double cover of a 15-cycle". No single document sets out the clock *system* as a whole. With the author's answer, the earlier index row "what the native clock is" reads as: C(q) = g₅·q·g₆ generates the four H30 loops, which are the clocks; the system they form (arrangements, seam, orientations, servicing) is larger than that one map.

**R40 C5 — checked**

R40 itself prints, in C3, τ for the Clifford register as 4/3 and for the 5-plet as 1. Those give pair products 16/9 and 1. C5's printed formula d²/(d² − d − 1) gives 16/11 and 25/19 at d = 4, 5. So the universal reading of C5 disagrees with C3 of the same rung; the two worked cases C5 names (spinors 4, triplets 9/5) are correct.

Arithmetic run for this log: with μ_d = χ_d/d, the product is τ_d·τ_d^gal = d² / N(d − χ_d), N the Galois norm. For the registers whose character on the neighbour class is φ (or its conjugate) — the spinor and triplet pairs — N(d − φ) = d² − d − 1, which is the printed law. For the others: χ = 1 gives d²/(d−1)², χ = −1 gives d²/(d+1)², χ = 0 gives 1. All nine: ∞, 4, 4, 9/5, 9/5, 16/9, 16/25, 1, 36/49. These match pf-tops `top_retention` and Jip A-02; pf2's 12 Nov list (16/11, 25/19, 36/29) applied the golden-pair form outside the golden pairs. **Open between the author and this log** — whether C5 is to be stated as a law of the golden pairs or in the general norm form.

**F7 / R17 — checked**

The consolidated Field Equations print, on the display line, "11 = |T₅(√(2/3))|·27 = |64 − 120 + 45|", and on the next line, "T₅(√(2/3)) = −11√6/27", with "cos(ε/2) = 11√6/27" alongside. The derivation line carries the √6; the display line drops it. By hand: T₅(x) = x(16x⁴ − 20x² + 5), and at x² = 2/3 the bracket is (64 − 120 + 45)/9 = −11/9, so T₅ = −11√6/27. The integer 11 and its derivation stand; the display line would read 11 = |T₅(√(2/3))|·27/√6. An overlooked slip in one line, as the author expected.

**F14 — the writing located**

- *Hypercharge Prime Grading* (V_3 New Findings, 7 Jul): Y₆ = −(2t + 3w) mod 6 with "t = colour triality (ℤ/3) and w = duality (ℤ/2)"; the fractional class is "forced and independent of the integer level n".
- *Sector Map Completion* (same set): the order-6 class as the ℤ/6 hypercharge lattice.
- Ladder R27 and R28 (consolidated): Y is "not a generator" on the irreducible ℂ³ ⊗ ℍ (Schur) "but must live on the reducible multiplet space as a block-scalar"; premises R18 (triality), R5 (duality via central character), R22; tested on (Q, L, u_c, d_c, e_c) with Y₆ = {+1, −3, −4, +2, +6}; absolute levels conditional on content (K2).
- Later: Silence/Braid/Necklace (the ±½ "order-6 hypercharge tone"), Temporal Quintet, pf2 `hypercharge`, `currency`, `seam`, and pf-tops `top_charge`.

How the pf-tops result sits against it: R27 takes w from 2I's central character and t from the colour action of R18. pf-tops shows the irreducible representations of 2I carry exactly one tensor-additive grading, and it is w. So t cannot come from 2I's own representation ring; in R27 it does not — it comes from the colour triality on the multiplet space. The two are consistent as written. What stays open is what R27 already marks open: the multiplet content (K2).

---

## Standing differences — index across the whole record

Each is described where it arises; this list only gathers the ones that are still open at the end of the read. None is adjudicated here.

| # | Difference | Where logged |
|---|---|---|
| 1 | *(Settled by the author, 16 Nov: the consolidated copy is current.)* **Two lines of the Field Equations**: the consolidated copy with ladder R1–R40 (10 Jul) and Field Equations V_3 with R1–R29 (self-dated 13 Jul). Each has content the other lacks. HAILO's telemetry M24 uses V_3 "per the dating rule"; the author's instruction for this read names the consolidated folder as the most recent corpus; the prime-framework README says nothing on disk settles it; pf2 and Jip cite both | Set 7; prime-framework; November repositories |
| 2 | *(Answered by the author, 16 Nov: a clock system; the four H30 loops, spinor doubles of H15, are the clocks. No single document sets the system out.)* **What the native clock / tick is**: C(q) = g₅·q·g₆ (HAILO's repositories; ladder R8) vs "not defined by" that map (Jip's repository, author's clarification 10 Nov) vs F3's two mechanisms | Jip entry |
| 3 | **Scale link B1** S = M∘L(g₆): input (V_6) → quarantined input (V_7) → "no separate cross-scale rule required" (Foundation, 17 Jul) → "gauge / inadmissible under A4" (README, 21 Oct); Jip's read-in (11 Nov) still lists BR-8 as "INPUT under test". The derivation of "gauge" was not found | Sets 6–8; prime-framework; Jip entry |
| 4 | **Lineage and carrier**: String Mathematics v6 "one transform" vs the August series summary's "negative answer" vs FIRST_PRINCIPLES "is the carrier" vs lattice-computer M63; Jip A-09 asks for the selector | Set 8; math; lattice computer; Jip entry |
| 5 | **Mass sets**: 12/d tower {12,6,4,3,0,2}, matter lattice {12,4,4,0} (entered through the 7–8 July review item G2 — **[REFEREE-DRIVEN]**), all-nine {12,6,6,4,4,3,3,0,2}. Jip R-005: "do not identify the two domains"; pf2 and pf-tops derive {12,4,4,0} as the restriction of 12/d to {1,3,3′,5} | Sets 6–7; pf2; pf-tops |
| 6 | **R40 C5** printed form vs direct product at d = 4, 5, 6 | Jip entry |
| 7 | **F7 / R17** printed Chebyshev equality (missing √6 per Jip A-01) | Jip entry |
| 8 | **F18**: buried 13–14 Jul in the Hunt record; still printed in Field Equations V_3; the erratum "change-log line 12" that V_3 is said to carry is absent from every V_3 copy read | Set 7; Jip entry |
| 9 | **"Only at the quark-snare seam"** (Silence/Braid/Necklace §3) vs pf2's cross-hexad measurement | pf2 |
| 10 | **Binary CPT (V₄) vs the ternary φ sign state**: corpus "precedes and doesn't inherit" the ternary work | pf2 |
| 11 | **σ and C¹⁵ / the fold**: September overview equates them; October fork run and Jip errata separate them; maths-8 and maths-4 carry the mirror (Galois-conjugate) embedding | prime-framework; maths-8; Jip entry |
| 12 | **Charge**: F14/R27's Y₆ vs pf-tops' "entire additive capacity is one bit" (16 Nov) | pf-tops |
| 13 | **Winding signatures**: (3,−3) vs (1,11)/(7,13) | Sets 6–7; Jip R-002 |
| 14 | **The collaborator's line** (maths-4, maths-5, maths-8; Kevin): different postulates, a ledger discipline of its own, the mirror generator in CARRIER-2I, "danger zone" on the quark seating, and its own audit of Jip's checker. Kept separate throughout | Set 9 |
| 15 | **Grades**: documents in the same version folder disagree on grades after 13 Jul hand edits; grades that trace to the 7–8 July review are tagged [REFEREE-DRIVEN] and carry no weight here; Jip's charter drops inherited grades for new work | Sets 6–7; Jip entry |
| 16 | **Parked**: the j-row of `foundation_exact.py` (and maths-8's replay of it) | Jip entry; maths-8 |

## Open traces at the end of the read

- The "12-rung foundational correction" / "twelve, not twenty-four": named, never written out in anything read.
- The exponent-30 derivation for the proton: claimed, not exhibited.
- Not located: the Standing-Lag Session Ledger; Bridge Findings; the convention document for Ωᵐ, Ωⁿ, Ωᶠ; the "Golden Arithmetic note"; "the ace"; the first Keystone draft; the September R32 mass-bridge audit; the September source packet itself (`IAM_1_Mathematics.md`, "Icosian Hilbert and Born For Free", "Icosian Tick Native Compute", the silicon roadmap) — known only through Jip's reconciliation of it.
- (Closed 16 Nov) The Hunt-session audit role is a different kind of referee from the 7–8 July review; the referee rule does not apply to it.
- The native four-clock / h30 / 1080-phase construction: named as the author's intended object in Jip's repository and listed there as not yet written down.
- The ternary state's relation to the 120-cell's three phases: the author's remark, untested.

---

## Coverage and limits

**Read in full, oldest to newest:** Sets 1–5 (earliest state, Standing Documents, Spatial Field Equations line, Theory V_0–V_3 with the Consolidated Audit, the V_3 New Findings); Set 6 (New Theory V_4–V_7 and all V_6 New Findings); Set 7 (consolidated corpus, Field Equations V_3, the Hunt chapters, Referee's Chapter, First Pass I–XII, Handedness Theorems, Hunt Codex, Silence/Braid/Necklace/Gates, Temporal Quintet, Second Instrument's Chapter); Set 8 (String Mathematics v4/v5/v6, Foundation, Compute Architecture, Rotation Without π, Golden Arithmetic, Compiler, Multi-Injection).

**Read at document or structure level, not line by line (Set 9, the repositories):**

| Repository | Read | Not read |
|---|---|---|
| prime-framework-maths-4 (Kevin) | boot run, postulates, START_HERE head, node list | archives, narrative, spine, carry matrix, most node bodies |
| math | Series Summary; Module 1 §§0–11 | bodies of Modules 2–6 (skimmed) |
| maths-5 (Kevin) | README, corrections, part of frontier, five containers | the rest |
| os (Kevin) | whole (non-technical) | — |
| icosian-lattice-computer | about 12 of 133 documents | most milestones M20–M96, guidance derivations, silicon reports |
| prime-framework, prime-framework-physics | README, HAILO audits, compute documents, fork run | mirror content already read as docx |
| maths-8 (Kevin) | README, question, read-in, spine head, Jip audit | the rest of 161 documents |
| fib, 216, telemetry, physics-general | README plus one to three key documents each | milestones, reports, RTL |
| icosian-pf2 | README, version, rules, half of STATE, ~25 commit bodies | `pf/` source, RTL, 100+ milestones |
| jip-icosian-arithmetic | charter, clock scope, ledger, Foundation Audit, two errata, read-in, one status ledger | the two long research chapters, seven-books chapters, ~25 other audits |
| pf-tops | all documents, five commit bodies | Python source |

**Also unread:** Spatial V_0–V_6 documents other than Field Equations; companion documents of V_4 and V_7 beyond those diffed; "ClaudeFreakOutThinking" (7 Jul session record); `gamma-alpha-pi` (not cloned). Chat-Lattice and Bud are treated as historical agent chat records, not corpus position.

**Rules applied throughout:** differences are reported and not settled; anything changed on the 7–8 July review's input is tagged [REFEREE-DRIVEN] and given no weight; the collaborator's repositories are logged apart from the author's.
