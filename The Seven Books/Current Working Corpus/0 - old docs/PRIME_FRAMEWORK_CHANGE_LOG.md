# Prime Framework — version-to-version change log

Compiled by reading the corpus oldest to newest. Each entry records what was added, reworded, regraded, retracted or dropped between one version and the next. It records changes; it does not judge them.

**Convention for referee input (set by the author, 16 Nov 2026).** Wherever a grade, wording or status was changed because of a "referee note", a "referee grading" or any referee input, the change is recorded here and tagged **[REFEREE-DRIVEN]** so it can be found. That tag marks provenance only. A referee-driven change carries **no weight on the framework itself**: it is not treated as evidence for or against any result, and the framework's own derivations and gradings are read on their own terms.

**Status: in progress.** Coverage so far is listed at the end.

Sources are the documents in `prime-framework-physics` and `prime-framework`.

**Order.** Taken from the creation/modification timestamps stored inside each Word document (`CORPUS_DOC_DATES.tsv`), not from folder names. The true sequence of the corpus is:

| # | When (UTC) | Set | Status in this log |
|---|---|---|---|
| 1 | 28 Jun – 6 Jul | Loose early documents: Progress Milestone 15 (**logged**), Milestone "Final Needs Parsing" (**logged**), Full First Principals V_1_0 – V_1_2 and Claim Proofs (**logged**), Normalization To Lepton To Quark (**logged**), Milestones 2 (**logged**), The Five Structural Axioms (**logged**); Chat-Lattice and Bud (session records, **scanned**) | **complete** |
| 2 | 6 Jul, 09:49 – 11:19 | Current Standing Documents V_1, V_2, V_3 | **complete** |
| 3 | 6 Jul, 16:48 – 21:45 | Current Spatial Documents V_0, V_0_1, V_1 – V_6 (Spacetime, Mass, Gravity, Whole) | not yet read |
| 4 | 6 Jul 22:15 – 7 Jul 14:35 | Current Full Theory V_0, V_1, V_2, V_3 (Final), Consolidated Audit | **logged below** |
| 5 | 7 Jul 14:44 – 16:58 | V_3 New Findings; Working Hypothesis | not yet read |
| 6 | 7 Jul 22:34 – 13 Jul | Current New Theory V_4, V_5, V_6 and their New Findings; V_7 (Dynamo), undated | not yet read |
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

## Set 4 — Theory V_0 (the first state this log recorded; formerly headed "Baseline")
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

---

## Coverage so far
- Theory V_0: all six documents, in full.
- Theory V_0 → V_1: all five shared documents, as full diffs.
- Theory V_1 → V_2: Forward, Proof Stack, Field Equations, Milestone, Epistemology, as full diffs.
- Theory V_1 → V_2 Notation Reference; V_2 → V_3 Forward and Proof Stack; the Consolidated Audit in full.
- Theory V_2 → V_3: all six documents.
- Not yet covered: V_3 (Final) and the Consolidated Audit; Standing Documents V_1–V_3; the Seven Books; Field Equations V3; the Rosetta sets; the latest corpus; and everything outside the corpus.
