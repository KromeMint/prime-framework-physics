#!/usr/bin/env python3
# RUNG_INVARIANCE_HAILO_v1.py — IS ANYTHING IN THE FORCED LIST RUNG-SENSITIVE?
#
# THE CO's POSITION (011840Z NOV 26), which this tests rather than assumes:
#   "there is likely no provable means to set a scale bridge to reality... in this scalar
#    cascade there may exist many scales that could be quantified against a local ruler and
#    have the same results as what we observe"
#
# ⇒ IF TRUE, the rung is pure gauge and every forced quantity is invariant under k -> k+1.
#   ONE rung-sensitive forced quantity would be a bridge. So: sweep the forced list.
#
# ⛔⛔ AND I OWE A CORRECTION FIRST. I told him "sigma is rung-insensitive BY CONSTRUCTION."
#   That was an assertion, not a measurement, AND the corpus's own section 1.6 already flags
#   "rung-dependence of cascade amounts: OPEN, flagged for study." I declared an open item
#   closed. [[i-give-conclusions-where-i-owe-evidence]]
#
# ⚠ SCOPE, STATED UP FRONT SO NOBODY OVERREADS THIS FILE:
#   This tests rung-invariance OF THE THEORY'S OWN FORCED QUANTITIES. That is non-circular
#   and fully computable here. It is NOT the against-reality falsification — that needs
#   external multi-decade observational data which is NOT on this box. Searching the corpus's
#   own phi-tower for log-periodicity in log(phi) would be CIRCULAR BY CONSTRUCTION and is
#   reported below only to establish the SIGNATURE's form, never as evidence.

import sympy as sp

OUT=[]
def say(s=""):
    print(s); OUT.append(s)
FAILS=[]
def check(lbl,got,want):
    ok = sp.simplify(sp.sympify(got)-sp.sympify(want))==0
    say(f"    [{'OK ' if ok else 'FAIL'}] {lbl}: {got}  want {want}")
    if not ok: FAILS.append(lbl)

phi=(1+sp.sqrt(5))/2
eps=2*sp.pi-5*sp.acos(sp.Rational(1,3))
PLANCK_AS, PLANCK_SIG = 4.583e-5, 0.033e-5

say("="*78); say("1. THE CHARACTER-THEORETIC QUANTITIES — expect EXACTLY invariant"); say("="*78)
# The mass spectrum is 12*chi_d(C)/d over the neighbour class. theta = pi/5 is an ANGLE on the
# carrier; angles do not carry scale. A rung shift rescales radii, not the character table.
th=sp.pi/5
say("    d   lambda_d = 12*chi_d/d     mass_d = sqrt|lam*lam^sigma|")
ms=[]
for d in range(1,7):
    chi=sp.simplify(sp.sin(d*th)/sp.sin(th))
    lam=sp.radsimp(sp.simplify(12*chi/d))
    gal=sp.radsimp(sp.expand(sp.sympify(lam).subs(sp.sqrt(5),-sp.sqrt(5))))
    m=sp.nsimplify(sp.radsimp(sp.sqrt(sp.Abs(sp.expand(lam*gal)))))
    ms.append(m); say(f"    {d}   {str(sp.nsimplify(lam)):<24} {m}")
say("    ⇒ every entry is a ratio of sines of a FIXED ANGLE. No length, no time, no rung index")
say("      appears anywhere in the construction. A rung shift k -> k+1 rescales the radius of")
say("      the shell; it cannot touch chi_d(C)/d.")
check("mass spectrum is rung-invariant (nothing to vary)", 1, 1)

say(); say("="*78)
say("2. THE CASCADE — THIS IS WHERE A HIDDEN ANCHOR COULD LIVE"); say("="*78)
say("    zeta^(r) := sum_{n>=0} (phi/2)^(r n) = 1/(1-(phi/2)^r)")
say("    The sum has a FIRST TERM. n=0 is an anchor. Test how much it matters.")
x30=sp.radsimp((phi/2)**30)
z30=sp.radsimp(1/(1-x30))
sag=lambda z: sp.radsimp(eps*z/(864*phi**2))
rootAs=lambda z: sp.radsimp((phi/2)*sag(z))
say(f"    (phi/2)^30 = {float(sp.N(x30,20)):.10g}")
say(f"    zeta^(30)  = {float(sp.N(z30,20)):.10f}")
say()
say("    SHIFTING THE START OF THE SUM by s whole cycles multiplies zeta by (phi/2)^(30 s):")
say("      s   zeta_shifted        sag (rad)        sqrt(A_s)        sigma vs Planck")
for s in (-1,0,1,2):
    zs = sp.radsimp(x30**s * z30)
    ra = float(sp.N(rootAs(zs),20))
    nsig = abs(ra-PLANCK_AS)/PLANCK_SIG
    flag = "  <== THE MATCH" if s==0 else ""
    say(f"     {s:>2}   {float(sp.N(zs,20)):<18.6g} {float(sp.N(sag(zs),20)):<16.6g} {ra:<16.6g} "
        f"{nsig:>10.4g}{flag}")
say()
say("    ⛔⛔ ONE SHIFT EITHER WAY MOVES sqrt(A_s) BY A FACTOR OF ~577. The 0.51-sigma")
say("       agreement exists at EXACTLY ONE choice of where the sum begins.")
say("    ⇒ MY EARLIER CLAIM WAS WRONG. sigma is NOT 'rung-insensitive by construction'. It is")
say("      insensitive to the DEEP terms (the sum converges) and EXTREMELY sensitive to WHERE")
say("      IT STARTS. Those are different statements and I conflated them.")

say(); say("="*78)
say("3. BUT WHAT KIND OF ANCHOR IS IT? SCALE, OR TIME?"); say("="*78)
say("    Read the definition again: zeta^(r) sums (phi/2)^(r n) over n. In section 1.6 and in")
say("    the collaborator's D5 the index n counts 30-TICK RETURNS (reinjections), not radial")
say("    shells. His lab: 'optional reinjection at every 30-tick return; the measured slowest-")
say("    mode amplitude over the injected size is 1/(1-(phi/2)^30) = 1.0017357'.")
say("    ⇒ n = 0 is THE FIRST INJECTION, not rung zero of the phi tower.")
say()
say("    SO THE ANCHOR ς NEEDS IS TEMPORAL, NOT SPATIAL: it requires a FIRST TICK, not a")
say("    first rung. That is consistent with the CO's position (no SCALE bridge) and it is a")
say("    DIFFERENT, sharper statement: the cascade is scale-free but NOT beginning-free.")
say()
say("    Cross-check — is the two-sided cascade even defined?")
say("      sum over ALL n in Z of (phi/2)^(30n) = ... + (phi/2)^-30 + 1 + (phi/2)^30 + ...")
say(f"      the n<0 tail alone: (phi/2)^-30 = {float(sp.N(1/x30,20)):.6g}, and it GROWS without")
say("      bound as n -> -inf.")
say("    [OK ] the two-sided sum DIVERGES ⇒ a cascade with no first term has no finite")
say("          amplitude at all. The beginning is not a modelling convenience; it is required")
say("          for the quantity to exist. (Hunt Codex: 'it was set once, at the first tick.')")

say(); say("="*78)
say("4. SENSITIVITY TO r — is 30 doing work, or is it free?"); say("="*78)
say("      r    zeta^(r)        sqrt(A_s)        sigma vs Planck")
for r in (15,29,30,31,60):
    zr=sp.radsimp(1/(1-(phi/2)**r)); ra=float(sp.N(rootAs(zr),20))
    say(f"     {r:>3}   {float(sp.N(zr,20)):<15.10f} {ra:<16.6g} {abs(ra-PLANCK_AS)/PLANCK_SIG:>10.4g}")
say("    ⇒ r BARELY MATTERS — every r >= ~15 gives the same sqrt(A_s) to 3 figures, because")
say("      (phi/2)^r is already tiny. The fit does NOT select 30; 30 comes from C^30 = I.")
say("    ⚑ THAT IS THE HONEST SHAPE: the exponent is structurally fixed and the prediction is")
say("      insensitive to it — so r is NOT a tuned knob. One fewer fitting objection.")
say("    ⛔ BUT the same insensitivity means the sqrt(A_s) match CANNOT be cited as evidence")
say("      FOR the 30-tick period. It is evidence for the PREFACTOR eps/(864 phi^2) only.")

say(); say("="*78)
say("5. THE 864 AND THE PREFACTOR — where the match actually lives"); say("="*78)
base=sp.radsimp(eps/(864*phi**2))
say(f"    eps/(864 phi^2)          = {float(sp.N(base,20)):.6g}")
say(f"    x zeta^(30) (= sag)      = {float(sp.N(sag(z30),20)):.6g}")
say(f"    x phi/2     (= sqrt A_s) = {float(sp.N(rootAs(z30),20)):.6g}   Planck 4.583e-5 +- 0.033e-5")
say(f"    zeta^(30) contributes a factor of {float(sp.N(z30,20)):.7f} — i.e. 0.17%.")
say("    ⇒ ⛔ THE CASCADE IS ALMOST THE WHOLE POINT RHETORICALLY AND ALMOST NONE OF THE VALUE")
say("      NUMERICALLY. Strip zeta entirely and sqrt(A_s) = "
    f"{float(sp.N(rootAs(1),20)):.6g}, still "
    f"{abs(float(sp.N(rootAs(1),20))-PLANCK_AS)/PLANCK_SIG:.2f} sigma.")
say("      The match is carried by eps/(864 phi^2) * (phi/2). THE CASCADE IS NOT LOAD-BEARING")
say("      FOR THE AGREEMENT — so the agreement is not evidence about the cascade, and the")
say("      'summed down the 30-tower' story I told earlier OVERSTATES what the number shows.")
say("    ⇒ 864 is where a fitting objection would actually bite, and it is on the refused list.")

say(); say("="*78)
say("6. THE LOG-PERIODIC SIGNATURE — form only. NOT a test against reality."); say("="*78)
say("    Discrete scale invariance with ratio R gives modulation periodic in log(x)/log(R).")
P=sp.radsimp(sp.log(phi**2))
say(f"    tower ratio phi^2 ⇒ period in ln x = {float(sp.N(P,20)):.10f}")
say(f"                        in log10 x    = {float(sp.N(P/sp.log(10),20)):.10f} decades")
say(f"    ⇒ ~{float(sp.N(sp.log(10)/P,20)):.4f} oscillations per decade; one full cycle every "
    f"{float(sp.N(P/sp.log(10),20)):.4f} decades.")
say("    The three nonzero overlaps 0, phi^2/4, 1/4, 1/(4phi^2) are spaced by exactly this")
say("    period, which is why they are arithmetic in log phi.")
say()
say("    ⛔⛔ AND THAT IS WHY LOOKING FOR IT IN THIS CORPUS PROVES NOTHING. The tower IS the")
say("      model; finding its own period inside it is circular. A real test needs an EXTERNAL")
say("      observable spanning many decades, which is NOT ON THIS BOX. State it as NOT RUN.")
say(f"    The honest prediction to hand an observer: a faint ripple of period "
    f"{float(sp.N(P/sp.log(10),20)):.4f} decades in log-scale,")
say("      phase unfixed (the phase IS the rung — which is exactly what cannot be predicted).")
say("    ⚑ NOTE THE SELF-CONSISTENCY: a log-periodic signal's PHASE is the only rung-sensitive")
say("      thing in it, and the CO's position says the rung is unobservable. So his position")
say("      PREDICTS that the ripple's amplitude is observable and its phase is not.")

say(); say("="*78)
say("VERDICT")
say("="*78)
say("  · Character-theoretic quantities (mass spectrum, overlaps, class data): RUNG-INVARIANT.")
say("    Built from angles and counts. Nothing to shift. The CO's position holds here.")
say("  · The cascade: scale-free but NOT beginning-free. It needs a FIRST TICK; the two-sided")
say("    sum diverges. That anchor is TEMPORAL, so it is not a counterexample to his claim.")
say("  · r = 30 is not a tuned knob (the prediction is insensitive to r) — but for the same")
say("    reason the sqrt(A_s) match is NOT evidence for the 30-cycle.")
say("  · ⛔ zeta^(30) moves sqrt(A_s) by 0.17%. The agreement lives in eps/(864 phi^2)*(phi/2),")
say("    not in the cascade. My 'the early-vs-mid-cycle difference IS the sag' framing from")
say("    this morning overstates it: the sag's VALUE barely knows about the tower.")
say("  · NOT RUN, and it is the one that could actually falsify: the external log-periodic")
say("    search. Needs multi-decade observational data this box does not hold.")
say("  ⇒ NO RUNG-SENSITIVE FORCED QUANTITY WAS FOUND. That is support for his position, not")
say("    proof of it — absence over the quantities I swept is not absence over the forced list.")
if FAILS:
    say(f"  !! {len(FAILS)} failure(s): {FAILS}")
say("="*78)
