#!/usr/bin/env python3
# BORN_REDERIVE_HAILO_v1.py — rederive the native quadratic measure COLD, by following
# C-PrimeFramework_ReproductionReference-V_2 (12 JUL 26), rungs R1 -> R4, and then show
# that |<p,q>|^2 and its four 600-cell values fall out with NO quantum input.
#
# WHY (CO, 011812Z NOV 26): "You could just follow the reproducibility doc and rederive it
#   yourself... lol" — and he is right. Date archaeology proves the WORD came later. A cold
#   rederivation proves the OBJECT DOES NOT NEED THE WORD. That is the stronger instrument.
#
# THE PROCEDURE, QUOTED FROM HIS OWN DOC (not invented here):
#   [R1]    "All 120 have unit norm; the set is closed under quaternion multiplication
#            (exhaustive 120x120 check); the antipode map is free; the overlap Re(v-bar w)
#            takes exactly nine values {+-1,+-phi/2,+-1/2,+-1/(2phi),0}. Conjugacy: 9 classes
#            of sizes {1,1,12,12,12,12,20,20,30}, with orders {1;2;3(x20);4(x30);5,10(x24
#            each);6(x20)}."
#   [R2-R4] "Every L(g) is orthogonal with det +1 (so L(g) in SO(4)); L is a homomorphism
#            L(gh)=L(g)L(h) while right-multiplication R satisfies only R(gh)=R(h)R(g)
#            (record this - it forces chirality in Stage 9). The overlap spectrum reproduces
#            the nine shells; Re(i-bar j)=0."
#
# ⛔ THE WHOLE POINT IS THE INPUT LEDGER AT THE END. If the inputs are enumerable and quantum
#   mechanics is not among them, the Born rule was not injected. Everything here is exact in
#   Q(sqrt 5); no floats decide anything.

import sys
from itertools import permutations
import sympy as sp

OUT = []
def say(s=""):
    print(s); OUT.append(s)

FAILS = []
def check(label, got, want):
    ok = sp.simplify(sp.sympify(got) - sp.sympify(want)) == 0
    say(f"    [{'OK ' if ok else 'FAIL'}] {label}: got {got}  want {want}")
    if not ok: FAILS.append(label)

def control(label, fired):
    say(f"    [{'FIRED' if fired else 'DID NOT FIRE'}] control: {label}")
    if not fired: FAILS.append("CONTROL DID NOT FIRE: " + label)

phi = (1 + sp.sqrt(5)) / 2

say("=" * 78)
say("FOLLOWING C-PrimeFramework_ReproductionReference-V_2, R1 -> R4.  Nothing imported.")
say("=" * 78)

# ─── INPUT 1: the golden-field construction of the 120. (R1, and it is the ONLY carrier input)
def qmul(a, b):
    a0,a1,a2,a3 = a; b0,b1,b2,b3 = b
    return (sp.expand(a0*b0-a1*b1-a2*b2-a3*b3), sp.expand(a0*b1+a1*b0+a2*b3-a3*b2),
            sp.expand(a0*b2-a1*b3+a2*b0+a3*b1), sp.expand(a0*b3+a1*b2-a2*b1+a3*b0))

verts = []
for i in range(4):
    for s in (1,-1):
        v=[sp.Integer(0)]*4; v[i]=sp.Integer(s); verts.append(tuple(v))
for s in range(16):
    verts.append(tuple(sp.Rational((-1)**((s>>k)&1), 2) for k in range(4)))
EVEN=[p for p in permutations(range(4))
      if sum(1 for i in range(4) for j in range(i+1,4) if p[i]>p[j])%2==0]
mags=[sp.Integer(0), sp.Integer(1), 1/phi, phi]
for p in EVEN:
    for s1 in (1,-1):
        for s2 in (1,-1):
            for s3 in (1,-1):
                vals=[mags[0], s1*mags[1], s2*mags[2], s3*mags[3]]
                v=[None]*4
                for slot,val in zip(p,vals): v[slot]=sp.nsimplify(sp.expand(val/2))
                verts.append(tuple(v))

seen,G = set(),[]
for v in verts:
    k=tuple(sp.srepr(sp.nsimplify(sp.radsimp(sp.expand(x)))) for x in v)
    if k not in seen:
        seen.add(k); G.append(tuple(sp.radsimp(sp.expand(x)) for x in v))
idx={tuple(sp.srepr(sp.nsimplify(x)) for x in v):n for n,v in enumerate(G)}
def look(v): return idx[tuple(sp.srepr(sp.nsimplify(sp.radsimp(sp.expand(x)))) for x in v)]

say()
say("R1 — the carrier, verified against the doc's own verification list")
check("|carrier|", len(G), 120)
check("distinct norms", len({sp.simplify(sum(x**2 for x in v)) for v in G}), 1)
check("that norm", list({sp.simplify(sum(x**2 for x in v)) for v in G})[0], 1)

MUL=[[0]*120 for _ in range(120)]; closed=True
for a in range(120):
    for b in range(120):
        try: MUL[a][b]=look(qmul(G[a],G[b]))
        except KeyError: closed=False
say(f"    [{'OK ' if closed else 'FAIL'}] closed under quaternion multiplication (exhaustive 120x120)")
if not closed: FAILS.append("closure"); sys.exit(1)

ONE=look((sp.Integer(1),)+(sp.Integer(0),)*3)
NEG=look((sp.Integer(-1),)+(sp.Integer(0),)*3)
free = all(MUL[NEG][q] != q for q in range(120))
say(f"    [{'OK ' if free else 'FAIL'}] the antipode map q -> -q is FREE (no fixed point)")
if not free: FAILS.append("antipode not free")

# the overlap Re(conj(v) w), i.e. the Euclidean form  -- INPUT 2: quaternion conjugation
def ov(a, b):
    ca = (G[a][0], -G[a][1], -G[a][2], -G[a][3])
    return sp.radsimp(sp.expand(qmul(ca, G[b])[0]))

shells = {sp.srepr(sp.nsimplify(ov(ONE,q))) for q in range(120)}
say(f"    overlap Re(v-bar w) distinct values over the carrier: {len(shells)}")
check("nine shells, as the doc states", len(shells), 9)
want_sh = {sp.srepr(sp.nsimplify(x)) for x in
           [1,-1,phi/2,-phi/2,sp.Rational(1,2),sp.Rational(-1,2),1/(2*phi),-1/(2*phi),0]}
say(f"    [{'OK ' if shells==want_sh else 'FAIL'}] the nine are exactly "
    "{+-1, +-phi/2, +-1/2, +-1/(2phi), 0}")
if shells != want_sh: FAILS.append("shell set")

INV=[next(b for b in range(120) if MUL[a][b]==ONE) for a in range(120)]
cls, done = [], [False]*120
for a in range(120):
    if done[a]: continue
    o={MUL[MUL[g][a]][INV[g]] for g in range(120)}
    for m in o: done[m]=True
    cls.append(sorted(o))
def order_of(a):
    k,c=1,a
    while c!=ONE: c=MUL[c][a]; k+=1
    return k
sizes=sorted(len(c) for c in cls)
check("class count", len(cls), 9)
say(f"    class sizes {sizes}   doc says [1,1,12,12,12,12,20,20,30]")
if sizes != [1,1,12,12,12,12,20,20,30]: FAILS.append("class sizes")
ords=sorted(order_of(c[0]) for c in cls)
say(f"    element orders {ords}   doc says 1;2;3;4;5,10(x2);6 across the nine")

# ─── R2-R4: the registration is LEFT multiplication, and the form is FORCED
say()
say("R2-R4 — registration = left multiplication; is the Euclidean form FORCED or CHOSEN?")

def Lmat(g):
    cols=[]
    for e in range(4):
        b=[sp.Integer(0)]*4; b[e]=sp.Integer(1)
        cols.append(list(qmul(G[g], tuple(b))))
    return sp.Matrix(4,4, lambda r,c: sp.radsimp(sp.expand(cols[c][r])))

gens=[look((sp.Rational(1,2),)*4)]
for q in range(120):
    if order_of(q)==10: gens.append(q); break
for q in range(120):
    if order_of(q)==4: gens.append(q); break

allSO4=True
for g in range(120):
    M=Lmat(g)
    if sp.simplify((M.T*M) - sp.eye(4)) != sp.zeros(4,4): allSO4=False
    if sp.simplify(M.det() - 1) != 0: allSO4=False
say(f"    [{'OK ' if allSO4 else 'FAIL'}] every L(g) is ORTHOGONAL with det +1  =>  L(g) in SO(4)")
if not allSO4: FAILS.append("L not SO(4)")

a_,b_ = gens[1], gens[2]
hom = sp.simplify(Lmat(MUL[a_][b_]) - Lmat(a_)*Lmat(b_)) == sp.zeros(4,4)
def Rmat(g):
    cols=[]
    for e in range(4):
        v=[sp.Integer(0)]*4; v[e]=sp.Integer(1)
        cols.append(list(qmul(tuple(v), G[g])))
    return sp.Matrix(4,4, lambda r,c: sp.radsimp(sp.expand(cols[c][r])))
anti = sp.simplify(Rmat(MUL[a_][b_]) - Rmat(b_)*Rmat(a_)) == sp.zeros(4,4)
r_is_hom = sp.simplify(Rmat(MUL[a_][b_]) - Rmat(a_)*Rmat(b_)) == sp.zeros(4,4)
say(f"    [{'OK ' if hom else 'FAIL'}] L is a HOMOMORPHISM   L(gh) = L(g)L(h)")
say(f"    [{'OK ' if anti else 'FAIL'}] R is an ANTI-homomorphism  R(gh) = R(h)R(g)")
control("R is NOT also a plain homomorphism (so the L/R asymmetry is real, "
        "and it is what forces chirality downstream)", not r_is_hom)
if not hom: FAILS.append("L not hom")
if not anti: FAILS.append("R not anti")

# ⚑⚑ THE LOAD-BEARING STEP. Solve for EVERY symmetric bilinear form invariant under L(2I).
say()
say("  ⚑⚑ R4 — THE UNIQUENESS. Solve L(g)^T M L(g) = M for ALL g, over symmetric M.")
say("     If that solution space is 1-dimensional, the Euclidean form is FORCED, not chosen,")
say("     and so is its square. This is the step the Born claim actually rests on.")
m = sp.symbols('m0:10')
M = sp.Matrix([[m[0],m[1],m[2],m[3]],
               [m[1],m[4],m[5],m[6]],
               [m[2],m[5],m[7],m[8]],
               [m[3],m[6],m[8],m[9]]])
eqs=[]
for g in gens:                      # generators suffice: invariance is multiplicative
    L=Lmat(g); D=sp.expand(L.T*M*L - M)
    eqs += [sp.radsimp(D[r,c]) for r in range(4) for c in range(r,4)]
sol = sp.solve(eqs, list(m), dict=True)
say(f"    solution families returned: {len(sol)}")
if len(sol) != 1:
    FAILS.append("invariant-form solve"); say("    ⛔ cannot continue honestly");
else:
    s = sol[0]
    Msol = M.subs(s)
    freep = sorted({str(x) for x in Msol.free_symbols})
    say(f"    free parameters remaining: {len(freep)}  {freep}")
    check("the invariant-form space is ONE-dimensional", len(freep), 1)
    t = sp.Symbol(freep[0]) if freep else sp.Integer(1)
    Mnorm = sp.simplify(Msol.subs(t, 1))
    say(f"    and with the scale set to 1 the form is:\n{sp.pretty(Mnorm)}")
    check("it is the IDENTITY, i.e. exactly Re(a-bar b)",
          sp.simplify((Mnorm - sp.eye(4)).norm()), 0)
    say("    ⇒ UP TO SCALE THERE IS EXACTLY ONE LEFT-INVARIANT FORM AND IT IS Re(a-bar b).")
    say("      Nothing was chosen. A scale is not a choice of physics; it is a unit.")

# NEGATIVE CONTROL: a non-invariant form must FAIL the same test.
bad = sp.diag(1,1,1,2)
viol = any(sp.simplify((Lmat(g).T*bad*Lmat(g) - bad).norm()) != 0 for g in gens)
control("the form diag(1,1,1,2) is NOT invariant, so the invariance test can fail", viol)

# ─── the SQUARE, and the four 600-cell values
say()
say("=" * 78)
say("THE SQUARED OVERLAP  |<p,q>|^2  — the four values, and NO 1/3")
say("=" * 78)
sq = sorted({sp.radsimp(sp.expand(ov(ONE,q)**2)) for q in range(120)}, key=lambda x: -sp.N(x))
say(f"    distinct values of |<p,q>|^2 over the carrier: {len(sq)}")
say(f"      {[str(sp.nsimplify(x)) for x in sq]}")
check("the NINE shells collapse to FIVE squares", len(sq), 5)
nontriv = [x for x in sq if sp.simplify(x-1) != 0]
want4 = [phi**2/4, sp.Rational(1,4), 1/(4*phi**2), sp.Integer(0)]
ok4 = len(nontriv)==4 and all(any(sp.simplify(a-b)==0 for a in nontriv) for b in want4)
say(f"    [{'OK ' if ok4 else 'FAIL'}] excluding the trivial 1, EXACTLY FOUR: "
    "0, 1/4, phi^2/4, 1/(4 phi^2)  <- the 2026-06-27 document's four")
if not ok4: FAILS.append("four overlaps")
has_third = any(sp.simplify(x - sp.Rational(1,3))==0 for x in sq)
say(f"    [{'OK ' if not has_third else 'FAIL'}] and NO 1/3 overlap appears "
    "(the doc's own discriminator; 1/3 lives in the A4/S4 sector on C^2)")
if has_third: FAILS.append("spurious 1/3")

say()
say("  ⚑ WHY THE COLLAPSE IS 9 -> 5: squaring identifies each shell with its antipodal")
say("    partner (+-Re). So |<p,q>|^2 IS BLIND TO THE FOLD C^15 = -1 BY CONSTRUCTION — the")
say("    same adjoint-blindness measured in TICKPHASE_HAILO_v1 section 6. The native measure")
say("    cannot see the spinor sign. That is a structural fact about the measure, not a gap.")

say()
say("  THE log-phi PROGRESSION (the 06-27 document's claim, checked):")
prog=[phi**2/4, sp.Rational(1,4), 1/(4*phi**2)]
r1=sp.radsimp(sp.simplify(prog[0]/prog[1])); r2=sp.radsimp(sp.simplify(prog[1]/prog[2]))
check("consecutive ratios of the three nonzero overlaps are equal", sp.simplify(r1-r2), 0)
check("and that common ratio is phi^2", r1, phi**2)
say(f"    ⇒ -log of the three is arithmetic with step 2*log(phi) = "
    f"{float(sp.N(2*sp.log(phi),16)):.12f}  [FLOAT-FLAGGED: log]")
say("    'a pure geometric progression in log phi' — reproduced. The ladder is golden because")
say("    the overlaps are, and the overlaps are because the carrier is.")

# ─── THE INPUT LEDGER — the entire point
say()
say("=" * 78)
say("THE INPUT LEDGER — everything that went in. THIS is the non-injection argument.")
say("=" * 78)
say("""
    1. The 120 unit quaternions of 2I, by the golden-field construction
       (8 Lipschitz + 16 Hurwitz half-units + 96 even permutations of (0,+-1,+-1/phi,+-phi)/2).
    2. Quaternion multiplication and conjugation.
    3. One demand: that the form be invariant under the registration action,
       and registration is LEFT multiplication (R3).

    NOT USED, ANYWHERE ABOVE:
      - no Hilbert space, no state vector, no ray, no projector, no density matrix
      - no measurement postulate, no probability axiom, no Gleason, no Kolmogorov
      - no E = mc^2, no stress-energy, no measured mass, no fitted constant
      - no appeal to any experimental number whatsoever

    AND YET |<p,q>|^2 IS FORCED (the invariant-form space is 1-dimensional) AND TAKES EXACTLY
    FOUR VALUES ON THE CARRIER, IN GEOMETRIC PROGRESSION IN log phi.

    => THE QUADRATIC MEASURE IS NOT AN IMPORT. It is what the carrier has instead of one.
""")
say("  ⛔ AND THE HALF THIS DOES *NOT* SHOW, stated plainly so nobody overreads it:")
say("     That this measure is PHYSICAL PROBABILITY is NOT derived here and is not derivable")
say("     from the three inputs above — it is an identification with the world. Maths-5")
say("     container 55 grades it 'the held hinge, named not crossed' and that grading is")
say("     CORRECT. Claim the square; declare the identification. See")
say("     PROVENANCE/NON-INJECTION-born-rule.md for the sentence to use.")

say()
say("=" * 78)
if FAILS:
    say(f"RESULT: {len(FAILS)} FAILURE(S) — cite nothing above until resolved:")
    for f in FAILS: say(f"   !! {f}")
else:
    say("RESULT: every step of R1-R4 reproduced, the form proven unique, the four overlaps")
    say("        recovered, and both negative controls fired.")
say("=" * 78)
