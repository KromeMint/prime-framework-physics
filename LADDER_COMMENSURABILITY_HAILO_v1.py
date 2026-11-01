#!/usr/bin/env python3
# LADDER_COMMENSURABILITY_HAILO_v1.py
#
# THE CO's CLAIM UNDER TEST (011845Z NOV 26): "there are scale periodicities that produce
#   physics, and intermediate ones that almost have it, but are lacking key braids...
#   the intermediate rungs don't produce the full ladder"
#
# ⇒ OPERATIONALISED: if certain rungs of the phi tower "produce the ladder" and intermediate
#   ones do not, then the LADDER'S OWN SCALES should sit at or near INTEGER rungs above the
#   anchor. If instead the fractional parts of k = log(R/lP)/log(phi) are uniformly spread,
#   the physical ladder is INCOMMENSURATE with the tower and no rung is distinguished by it.
#
# ⚑ WHY THIS IS NOT CIRCULAR: the 18 rung radii are EXTERNAL MEASURED PHYSICAL SCALES (lepton
#   Compton lengths, the proton charge radius, the 12C charge radius, carbon ionization radii,
#   CO and C2 bond lengths, the diamond bond and lattice constants, the gram, c/H0). They are
#   not products of the framework. Data source: the 18 RUNGS rows baked into Kevin's
#   spine_lab.html (built 01 NOV 26 from maps/size_vs_energy_filled.csv).
#
# ⚠ Kevin already has a related NEGATIVE: maps/lattice_physical_map.md, cited in his README as
#   "no common offset in the tower", and the lab declares the rung circles' positions relative
#   to the lattice copies "carry no claim". This test either reproduces that or refines it.
#
# ⛔ THE ANCHOR IS A DECLARED ASSUMPTION, NOT A RESULT: tower copy k=0 at lP, step phi per copy
#   (Kevin's lab: edge = lP*phi^k, S^3 radius phi^(k+1)*lP; spine nodes 17/18/33, declared
#   non-discriminating). The test is conditional on it, and the phase-only variant below is
#   anchor-free precisely because the anchor is not earned.

import math, random

PHI = (1 + 5 ** 0.5) / 2
LP  = 1.616255e-35          # the declared anchor

# name, R (metres), class  — transcribed from spine_lab.html RUNGS
RUNGS = [
    ("tau Compton",              1.1105e-16,            "lepton"),
    ("nucleon (proton r_p)",     8.4075e-16,            "hadron"),
    ("muon Compton",             1.8676e-15,            "lepton"),
    ("12C nucleus",              2.4702e-15,            "nuclear"),
    ("electron Compton",         3.8616e-13,            "lepton"),
    ("C5+ 1s (IE6)",             8.81794044258257e-12,  "atomic"),
    ("C4+ 1s2 (IE5)",            9.857532229669519e-12, "atomic"),
    ("C3+ (IE4)",                4.861079010916486e-11, "atomic"),
    ("C2+ (IE3)",                5.641279592538503e-11, "molecule"),
    ("C+ (IE2)",                 7.905814526117004e-11, "atomic"),
    ("CO molecule r_e",          1.128e-10,             "molecule"),
    ("C valence (IE1)",          1.1633669318042334e-10,"atomic"),
    ("C2 molecule r_e",          1.243e-10,             "molecule"),
    ("diamond C-C bond",         1.544482695490224e-10, "lattice"),
    ("diamond lattice const",    3.56683e-10,           "lattice"),
    ("the gram (eq-vol sphere)", 0.0040808074,          "bulk"),
    ("proton Compton",           2.1030891e-16,         "hadron"),
    ("Hubble radius c/H0",       1.372497e+26,          "cosmic"),
]

def rayleigh(phases):
    """mean resultant length of unit vectors at the given phases"""
    n = len(phases)
    c = sum(math.cos(p) for p in phases) / n
    s = sum(math.sin(p) for p in phases) / n
    return math.hypot(c, s)

def mc_pvalue(obs_R, n, trials=200000, seed=20261101):
    rng = random.Random(seed)
    hits = 0
    for _ in range(trials):
        if rayleigh([rng.uniform(0, 2*math.pi) for _ in range(n)]) >= obs_R:
            hits += 1
    return (hits + 1) / (trials + 1)

print("=" * 78)
print("LADDER vs phi-TOWER COMMENSURABILITY  —  anchor lP = %.6e m, step phi" % LP)
print("=" * 78)

for step_name, step in (("phi", PHI), ("phi^2", PHI**2)):
    lg = math.log(step)
    print()
    print("-" * 78)
    print("STEP = %s   (one rung = x%.6f, %.6f decades)" % (step_name, step, lg/math.log(10)))
    print("-" * 78)
    print("    %-26s %-13s %-12s %s" % ("rung", "R (m)", "k", "frac(k)  distance to integer"))
    ks, fr = [], []
    for name, R, cls in RUNGS:
        k = math.log(R / LP) / lg
        f = k - math.floor(k)
        d = min(f, 1 - f)
        ks.append(k); fr.append(f)
        print("    %-26s %-13.4e %-12.4f %.4f    %.4f" % (name, R, k, f, d))
    n = len(fr)
    mean_d = sum(min(f, 1-f) for f in fr) / n
    Rbar = rayleigh([2*math.pi*f for f in fr])
    p = mc_pvalue(Rbar, n)
    print()
    print("    mean |distance to nearest integer rung| = %.4f   (uniform expectation 0.2500)" % mean_d)
    print("    Rayleigh mean resultant R = %.4f   (uniform expectation ~%.4f for n=%d)"
          % (Rbar, math.sqrt(math.pi)/2/math.sqrt(n), n))
    print("    Monte-Carlo p (200k draws, H0 = phases uniform) = %.4f" % p)
    verdict = ("CLUSTERED — commensurate with the tower" if p < 0.05 else
               "NOT DISTINGUISHABLE FROM UNIFORM — no commensurability detected")
    print("    => %s" % verdict)

print()
print("=" * 78)
print("CONTROLS — a test that cannot fail proves nothing")
print("=" * 78)
rng = random.Random(7)

# NEGATIVE CONTROL: scales drawn at random across the same span must look uniform.
lo, hi = math.log10(min(r[1] for r in RUNGS)), math.log10(max(r[1] for r in RUNGS))
rand_f = []
for _ in range(len(RUNGS)):
    R = 10 ** rng.uniform(lo, hi)
    k = math.log(R / LP) / math.log(PHI)
    rand_f.append(k - math.floor(k))
Rr = rayleigh([2*math.pi*f for f in rand_f]); pr = mc_pvalue(Rr, len(rand_f))
print("  [NEG] random scales over the same span: R = %.4f, p = %.4f  -> %s"
      % (Rr, pr, "uniform, as required" if pr > 0.05 else "⛔ CONTROL MISFIRED"))

# POSITIVE CONTROL: scales PLACED on integer rungs must be detected.
pos_f = []
for _ in range(len(RUNGS)):
    kk = rng.randint(10, 200)
    R = LP * PHI ** kk * (1 + rng.gauss(0, 0.01))      # 1% jitter
    k = math.log(R / LP) / math.log(PHI)
    pos_f.append(k - math.floor(k))
Rp = rayleigh([2*math.pi*f for f in pos_f]); pp = mc_pvalue(Rp, len(pos_f))
print("  [POS] scales planted ON integer rungs (1%% jitter): R = %.4f, p = %.5f  -> %s"
      % (Rp, pp, "DETECTED, so the test can succeed" if pp < 0.05 else "⛔ CONTROL MISFIRED"))

print()
print("=" * 78)
print("ANCHOR-FREE VARIANT — because the lP anchor is a declared assumption")
print("=" * 78)
print("  Commensurability of the LADDER WITH ITSELF needs no anchor: if consecutive ladder")
print("  ratios are powers of phi, then log_phi(R_i/R_j) is near-integer for ALL pairs,")
print("  independent of where k=0 sits. Shifting the anchor shifts every k by a constant and")
print("  cannot change a DIFFERENCE. So this is the anchor-free form of the same question.")
Rs = sorted(r[1] for r in RUNGS)
diffs = []
for i in range(len(Rs)):
    for j in range(i+1, len(Rs)):
        d = math.log(Rs[j]/Rs[i]) / math.log(PHI)
        diffs.append(d - math.floor(d))
Rd = rayleigh([2*math.pi*f for f in diffs]); pd = mc_pvalue(Rd, len(diffs))
mean_dd = sum(min(f,1-f) for f in diffs)/len(diffs)
print("  all %d pairwise log_phi ratios: mean |dist to integer| = %.4f (uniform 0.2500)"
      % (len(diffs), mean_dd))
print("  Rayleigh R = %.4f, p = %.4f" % (Rd, pd))
print("  => %s" % ("CLUSTERED" if pd < 0.05 else "NOT DISTINGUISHABLE FROM UNIFORM"))
print()
print("  ⚠ pairwise differences are NOT independent (n(n-1)/2 from n points), so this p-value")
print("    is indicative only and is NOT a licence to claim significance. Reported because the")
print("    anchor-free framing matters, flagged because the statistics are correlated.")
print("=" * 78)
