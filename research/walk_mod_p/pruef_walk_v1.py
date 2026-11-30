#!/usr/bin/env python3
"""Numerische Gegenprobe zu paper/rstation-walk-v1.md (Pruefauftrag P1-P8).

Aufruf:  python3 research/walk_mod_p/pruef_walk_v1.py [--quick] > verification/walk_pruef_vorabmessung.txt

Alles hier ist Gleitkomma bzw. exakte endliche Rechnung und ersetzt keinen Beweis.
Jeder Block endet mit PASS oder FAIL; Exit-Code 1, falls irgendein FAIL auftritt.
"""
import itertools
import math
import sys

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import LinearOperator, svds
from sympy import primerange

QUICK = "--quick" in sys.argv
FAILS = []


def verdict(name, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}".rstrip())
    if not ok:
        FAILS.append(name)


def inv(a, p):
    return pow(a, -1, p)


def m_of(p):
    m = 0
    while 4 ** m < p:
        m += 1
    return m  # kleinstes m mit 4^m >= p, also ceil(log_4 p)


def theta0(theta):
    alpha = 2 * theta * (1 - theta)
    return 1 - alpha * (1 - math.cos(math.pi / 16))


def centered(x, p):
    x %= p
    return x - p if x > p // 2 else x


# ---------------------------------------------------------------- P1
def block_P1():
    print("\n== P1  Lemma 1 und Spaltenformel (exakt, Matrix im chi-Basissystem) ==")
    rng = np.random.default_rng(1)
    worst = 0.0
    for p in [5, 7, 11, 13, 101, 1009]:
        i2, i3, i4 = inv(2, p), inv(3, p), inv(4, p)
        f = rng.normal(size=p) + 1j * rng.normal(size=p)
        x = np.arange(p)
        U0 = lambda g: g[(x * i2) % p]
        U1 = lambda g: g[((3 * x + 1) * i2) % p]
        T = lambda g: g[(x + i4) % p]
        lhs = U0(U1(f))
        rhs = U1(U0(T(f)))
        worst = max(worst, float(np.max(np.abs(lhs - rhs))))
    verdict("Lemma 1: U0 U1 = U1 U0 T_{1/4}", worst < 1e-12, f"(max Abweichung {worst:.2e})")

    # P chi_xi = (1-th) chi_{xi/2} + th e^{it} e_p(xi/2) chi_{3xi/2}
    worst = 0.0
    for p in [5, 7, 13, 101]:
        i2 = inv(2, p)
        x = np.arange(p)
        for th, t in [(0.3, 0.0), (0.5, 1.1), (0.9, 3.0)]:
            for xi in range(p):
                chi = lambda k: np.exp(2j * np.pi * ((k % p) * x) / p) / math.sqrt(p)
                Pchi = (1 - th) * chi(xi)[(x * i2) % p] + th * np.exp(1j * t) * chi(xi)[((3 * x + 1) * i2) % p]
                pred = (1 - th) * chi(xi * i2) + th * np.exp(1j * t) * np.exp(2j * np.pi * xi * i2 / p) * chi(3 * xi * i2)
                worst = max(worst, float(np.max(np.abs(Pchi - pred))))
    verdict("Spaltenformel fuer P chi_xi", worst < 1e-12, f"(max Abweichung {worst:.2e})")


# ---------------------------------------------------------------- Matrizen
def P_matrix(d, theta, t):
    """P in der chi-Basis, Index xi in Z/d, als dünn besetzte Matrix (Zeile = Ziel, Spalte = Quelle)."""
    i2 = inv(2, d)
    rows, cols, vals = [], [], []
    for xi in range(d):
        rows.append(xi * i2 % d); cols.append(xi); vals.append(1 - theta)
        rows.append(3 * xi * i2 % d); cols.append(xi)
        vals.append(theta * np.exp(1j * t) * np.exp(2j * np.pi * (xi * i2 % d) / d))
    return sp.csc_matrix((vals, (rows, cols)), shape=(d, d))


def Q_matrix(d, theta):
    """Majorante Q aus Lemma 2: Spalte xi hat Eintraege (1-th)^2 bei xi/4, th^2 bei 9xi/4,
    2 th(1-th)|cos(pi r/d)| bei 3xi/4, r = zentrierter Vertreter von xi/4. Index 0 entfaellt."""
    i4 = inv(4, d)
    rows, cols, vals = [], [], []
    for xi in range(1, d):
        r = centered(xi * i4, d)
        rows += [xi * i4 % d, 9 * xi * i4 % d, 3 * xi * i4 % d]
        cols += [xi, xi, xi]
        vals += [(1 - theta) ** 2, theta ** 2, 2 * theta * (1 - theta) * abs(math.cos(math.pi * r / d))]
    return sp.csc_matrix((vals, (rows, cols)), shape=(d, d))


# ---------------------------------------------------------------- P2
def block_P2():
    print("\n== P2  Lemma 2: P^2-Eintraege gegen die Schranken, Zeilen-/Spaltensummen von Q ==")
    worst_entry, worst_sum = 0.0, 0.0
    for d in [5, 7, 11, 13, 17, 101, 211]:
        for th, t in [(0.2, 0.0), (0.5, 0.7), (0.5, math.pi), (0.85, 2.0)]:
            P2 = (P_matrix(d, th, t) @ P_matrix(d, th, t)).toarray()
            Q = Q_matrix(d, th).toarray()
            # Spalte 0 und Zeile 0 sind entkoppelt (Q hat dort nichts)
            A = np.abs(P2[1:, 1:])
            B = Q[1:, 1:]
            worst_entry = max(worst_entry, float(np.max(A - B)))
            # Nonzeros genau drei pro Spalte und gleich der Schranke (Gleichheit, siehe Beweis)
            assert np.all((A > 1e-14).sum(axis=0) <= 3)
            worst_sum = max(worst_sum, float(B.sum(axis=0).max()), float(B.sum(axis=1).max()))
    verdict("Lemma 2: |P^2| <= Q eintragsweise (Gleichheit erwartet)", worst_entry < 1e-12, f"(max A-B {worst_entry:.2e})")
    verdict("Lemma 2: Spalten-/Zeilensummen von Q <= 1", worst_sum <= 1 + 1e-12, f"(max {worst_sum:.12f})")
    # zusammengesetzte d, teilerfremd zu 6, nur Verteilung der drei Frequenzen
    bad = 0
    for d in [25, 35, 49, 55, 77, 121, 143, 245]:
        for xi in range(1, d):
            i4 = inv(4, d)
            if len({xi * i4 % d, 9 * xi * i4 % d, 3 * xi * i4 % d}) < 3:
                bad += 1
    verdict("drei Zielfrequenzen paarweise verschieden (d teilerfremd zu 6, xi != 0)", bad == 0, f"(Verletzungen {bad})")


# ---------------------------------------------------------------- P3
def block_P3():
    print("\n== P3  Lemma 3 (Escape) per Vollenumeration ==")
    limit = 400 if QUICK else 1200
    checked = 0
    worst = 1.0
    for p in primerange(5, limit):
        m = m_of(p)
        i4 = inv(4, p)
        for r0 in range(1, p):
            r0c = centered(r0, p)
            # DFS ueber alle K-Folgen: es muss ein j<=m mit |r_j|>=p/16 geben
            stack = [(r0c, 0, abs(r0c) >= p / 16)]
            while stack:
                r, j, esc = stack.pop()
                if esc:
                    continue  # dieser Zweig ist erledigt
                if j == m:
                    verdict("Lemma 3", False, f"Gegenbeispiel p={p}, r0={r0c}")
                    return
                for K in (0, 1, 2):
                    rn = centered(pow(3, K, p) * r * i4, p)
                    stack.append((rn, j + 1, abs(rn) >= p / 16))
        checked += 1
        # Schaerfe: kleinste erreichte maximale |r_j|/p entlang des ungünstigsten Pfads wird hier nicht gemessen
    verdict("Lemma 3 (alle Primzahlen 5 <= p < %d, alle Starts, alle K-Folgen)" % limit, True, f"({checked} Primzahlen)")
    # Notwendigkeit von m: bei m-1 Paaren gibt es Gegenbeispiele (Schaerfetest, nur Information)
    tight = 0
    for p in primerange(5, 400):
        m = m_of(p)
        if m < 1:
            continue
        i4 = inv(4, p)
        found = False
        for r0 in range(1, p):
            r0c = centered(r0, p)
            stack = [(r0c, 0)]
            while stack and not found:
                r, j = stack.pop()
                if abs(r) >= p / 16:
                    continue
                if j == m - 1:
                    found = True
                    break
                for K in (0, 1, 2):
                    stack.append((centered(pow(3, K, p) * r * i4, p), j + 1))
            if found:
                break
        tight += found
    print(f"[INFO] Primzahlen < 400, bei denen m-1 statt m Paare nicht mehr reichen: {tight}")


# ---------------------------------------------------------------- P4
def column_row_sums(d, theta, m):
    Q = Q_matrix(d, theta)
    one = np.ones(d); one[0] = 0.0
    cs = one.copy(); rs = one.copy()
    for _ in range(m + 1):
        cs = Q.T @ cs
        rs = Q @ rs
    # Spalte/Zeile 0 ignorieren
    return float(cs[1:].max()), float(rs[1:].max())


def block_P4_sums():
    print("\n== P4a  Spalten-/Zeilensummen von Q^(m+1) gegen theta0 ==")
    top = 3000 if QUICK else 20000
    worst_ratio, worst_row = 0.0, 0.0
    cnt = 0
    for p in primerange(5, top):
        m = m_of(p)
        for th in (0.05, 0.25, 0.5, 0.75, 0.95):
            c, r = column_row_sums(p, th, m)
            worst_ratio = max(worst_ratio, c / theta0(th))
            worst_row = max(worst_row, r)
        cnt += 1
    verdict("Spaltensummen von Q^(m+1) <= theta0 (Primzahlen < %d, 5 theta-Werte)" % top, worst_ratio <= 1 + 1e-12,
            f"(max Spaltensumme/theta0 = {worst_ratio:.6f}, {cnt} Primzahlen)")
    verdict("Zeilensummen von Q^(m+1) <= 1", worst_row <= 1 + 1e-12, f"(max {worst_row:.12f})")
    # Zusammengesetzte d teilerfremd zu 6 (Information: Aussage gilt dort laut Beweisskizze ebenfalls)
    worst_c = 0.0
    for d in range(5, 3000):
        if math.gcd(d, 6) != 1:
            continue
        m = m_of(d)
        for th in (0.25, 0.5, 0.9):
            c, r = column_row_sums(d, th, m)
            worst_c = max(worst_c, c / theta0(th))
            if r > 1 + 1e-12:
                verdict("Zeilensumme zusammengesetztes d", False, f"d={d}")
                return
    print(f"[INFO] d < 3000 teilerfremd zu 6 (auch zusammengesetzt): max Spaltensumme/theta0 = {worst_c:.6f}")


def spectral_norm_Pb(d, theta, t, b):
    P = P_matrix(d, theta, t)[1:, 1:].tocsr()
    PH = P.conj().T.tocsr()

    def mv(x):
        y = x.astype(complex)
        for _ in range(b):
            y = P @ y
        return y

    def rmv(x):
        y = x.astype(complex)
        for _ in range(b):
            y = PH @ y
        return y

    n = d - 1
    if n <= 700:
        M = np.eye(n, dtype=complex)
        Pd = P.toarray()
        for _ in range(b):
            M = Pd @ M
        return float(np.linalg.norm(M, 2))
    A = LinearOperator((n, n), matvec=mv, rmatvec=rmv, dtype=complex)
    s = svds(A, k=1, return_singular_vectors=False, tol=1e-9, maxiter=5000)
    return float(s[0])


def block_P4_norm():
    print("\n== P4b  ||P^b|H0|| gegen sqrt(theta0), b = 2(m+1) ==")
    plist = [5, 7, 11, 13, 17, 31, 61, 127, 257, 521]
    slow = [2699, 4993, 8609]  # langsame Primzahlen aus der Zensus-Auswertung
    if not QUICK:
        plist += [1009, 2003]
    plist += slow
    worst = 0.0
    for p in plist:
        m = m_of(p); b = 2 * (m + 1)
        line = []
        for th in (0.1, 0.5, 0.9):
            for t in (0.0, 1.0, math.pi):
                nrm = spectral_norm_Pb(p, th, t, b)
                bound = math.sqrt(theta0(th))
                worst = max(worst, nrm / bound)
                line.append(nrm)
        print(f"   p={p:>5} b={b:>2}: max Norm = {max(line):.6f}, min Norm = {min(line):.6f}, sqrt(theta0)(th=.5) = {math.sqrt(theta0(.5)):.6f}")
    verdict("||P^b|H0|| <= sqrt(theta0) fuer alle getesteten p, theta, t", worst <= 1 + 1e-9, f"(max Norm/Schranke {worst:.6f})")


# ---------------------------------------------------------------- P5
def beta_of(bits):
    n = len(bits)
    S = list(itertools.accumulate(bits))
    Sn = S[-1] if n else 0
    return sum(3 ** (Sn - S[i]) * 2 ** i for i in range(n) if bits[i])


def block_P5():
    print("\n== P5  Injektivitaet von beta bei festem Gewicht, E beta, Fair-Start ==")
    for n in range(1, 17):
        seen = {}
        for bits in itertools.product((0, 1), repeat=n):
            key = (sum(bits), beta_of(bits))
            if key in seen:
                verdict("beta injektiv bei festem Gewicht", False, f"n={n}")
                return
            seen[key] = bits
        # Rekursion beta(b w) = 2 beta(w) + b 3^{|w|_1}
        for bits in itertools.product((0, 1), repeat=min(n, 8)):
            w = bits[1:]
            assert beta_of(bits) == 2 * beta_of(w) + bits[0] * 3 ** sum(w)
    verdict("beta injektiv bei festem Gewicht (n <= 16) und Rekursion beta(bw)=2beta(w)+b 3^|w|", True)
    ok = True
    for n in range(1, 17):
        s = sum(beta_of(b) for b in itertools.product((0, 1), repeat=n))
        mean = s / 2 ** n
        ok &= abs(mean - n * 2 ** n / 4) <= 1e-6 * max(1, mean) or abs(mean - n * 2 ** n / 4) < 1e-9
        if abs(mean - n * 2 ** n / 4) > 1e-6 * mean:
            print(f"   n={n}: E beta = {mean}, Behauptung n 2^n/4 = {n * 2 ** n / 4}")
    verdict("E beta_n = n 2^n / 4 bei gamma = 1/2 (exakt, n <= 16)", ok)

    # Fair Start: p * max_x mu(x) / (log p)^2
    eta = 0.1
    rows = []
    for p in ([31, 61, 127, 251, 509, 1021, 2039, 4093, 8191] + ([] if QUICK else [16381, 32749])):
        n0 = int(math.floor(math.log2(p)))
        vals = np.zeros(1 << n0, dtype=object)
        # beta aller Woerter der Laenge n0 per Rekursion (vektorisiert ueber Python-int)
        betas = {(): 0}
        # iterativ: Woerter als (bits-Laenge, weight, beta) Listen
        cur = [(0, 0)]  # (beta, weight) fuer Laenge 0
        for _ in range(n0):
            nxt = []
            for beta, k in cur:
                nxt.append((2 * beta, k))             # fuehrendes Bit 0
                nxt.append((2 * beta + 3 ** k, k + 1))  # fuehrendes Bit 1
            cur = nxt
        cutoff = n0 * 2 ** n0 / (4 * eta)
        adm = [b for b, k in cur if b <= cutoff]
        mass = len(adm) / 2 ** n0
        counts = {}
        for b in adm:
            counts[b % p] = counts.get(b % p, 0) + 1
        mx = max(counts.values()) / len(adm)
        rows.append((p, mass, p * mx, p * mx / math.log(p) ** 2))
    for p, mass, pm, rat in rows:
        print(f"   p={p:>6}: zugelassene Masse {mass:.4f}, p*max mu = {pm:8.2f}, durch (ln p)^2 = {rat:.3f}")
    verdict("Fair Start: zugelassene Masse >= 1-eta", all(r[1] >= 1 - eta - 1e-9 for r in rows))
    verdict("Fair Start: p*max mu = O((log p)^2) (Quotient beschraenkt, keine Zunahme)", rows[-1][3] <= 2 * max(r[3] for r in rows[:3]) + 1.0)


# ---------------------------------------------------------------- P6
def block_P6():
    print("\n== P6  Untere Schranke und Schwellen ==")
    # Wurzeln: 2H(g)=D(g)
    H = lambda g: -(g * math.log2(g) + (1 - g) * math.log2(1 - g))
    D = lambda g: max(1.0, g * math.log2(3))
    f = lambda g: 2 * H(g) - D(g)

    def bis(lo, hi):
        for _ in range(200):
            mid = (lo + hi) / 2
            if f(lo) * f(mid) <= 0:
                hi = mid
            else:
                lo = mid
        return (lo + hi) / 2

    g1, g2 = bis(0.01, 0.5), bis(0.7, 0.99)
    print(f"   Wurzeln von 2H = D: {g1:.6f} und {g2:.6f}")
    # Behauptet: 2H > D fuer alle gamma in (0.1101, 0.8299); Wurzeln muessen innerhalb liegen
    verdict("Zahlenwerte 0.1101 < gamma < 0.8299 liegen innerhalb von {2H > D}", g1 <= 0.1101 and g2 >= 0.8299,
            f"(Wurzeln {g1:.6f}, {g2:.6f})")
    # exakte Gewichtsverteilung: Gegenstueck der Chebyshev-Rechnung (Information)
    g = 0.5
    print("   Untere Schranke: keine numerische Pruefung noetig (reine Zaehlung); siehe Prueffrage P6.")


# ---------------------------------------------------------------- P7
def block_P7():
    print("\n== P7  Ungleichung (1) des grossen Siebs fuer kleine P (exakt) ==")
    rng = np.random.default_rng(2)
    worst = 0.0
    for (P, n, gamma) in [(30, 10, 0.5), (60, 12, 0.5), (100, 14, 0.4), (150, 15, 0.7)]:
        primes = list(primerange(P + 1, 2 * P + 1))
        # Gesetz von beta_n (ganzzahlig) per Enumeration
        law = {}
        for bits in itertools.product((0, 1), repeat=n):
            k = sum(bits)
            pr = gamma ** k * (1 - gamma) ** (n - k)
            b = beta_of(bits)
            law[b] = law.get(b, 0.0) + pr
        R = max(law)
        a = sum(law.values())
        sq = sum(v * v for v in law.values())
        lhs = 0.0
        for p in primes:
            nu = np.zeros(p)
            for b, v in law.items():
                nu[b % p] += v
            lhs += (0.5 * np.abs(nu - a / p).sum()) ** 2
        lhs /= len(primes)
        rhs = (R + 1 + 4 * P * P) / (4 * len(primes)) * sq
        worst = max(worst, lhs / rhs)
        print(f"   P={P:>4}, n={n}: LHS={lhs:.3e}, RHS={rhs:.3e}, Verhaeltnis {lhs / rhs:.4f}")
    verdict("Ungleichung (1)", worst <= 1.0, f"(max LHS/RHS {worst:.4f})")


# ---------------------------------------------------------------- P8
def block_P8():
    print("\n== P8  Festgewichts-Formel (Satz 3): exakter TV gegen die Schranke ==")
    ok = True
    for p in [5, 7, 11, 13, 31]:
        i2 = inv(2, p)
        for gamma in (0.5,):
            for n in (8, 16, 24):
                # Dynamik ueber (Position, Gewicht)
                dist = np.zeros((p, n + 1)); dist[0, 0] = 1.0
                for _ in range(n):
                    new = np.zeros_like(dist)
                    for x in range(p):
                        a = x * i2 % p
                        bb = (3 * x + 1) * i2 % p
                        new[a, :] += (1 - gamma) * dist[x, :]
                        new[bb, 1:] += gamma * dist[x, :-1]
                    dist = new
                m = m_of(p); b = 2 * (m + 1)
                th0 = theta0(gamma)
                for k in range(1, n):
                    bk = dist[:, k].sum()
                    cond = dist[:, k] / bk
                    tv = 0.5 * np.abs(cond - 1 / p).sum()
                    bound = math.sqrt(p - 1) * th0 ** ((n // b) / 2) / (2 * bk)
                    if tv > bound + 1e-12:
                        ok = False
                        print(f"   Verletzung p={p} n={n} k={k}: TV={tv:.4f} > {bound:.4f}")
    verdict("TV(Law(X_n | S_n=k), U) <= sqrt(p-1) theta0^(floor(n/b)/2) / (2 b_k)", ok,
            "(Bedingung ist fuer kleine n/b leer; nur Gueltigkeit, keine Schaerfe)")


def main():
    block_P1()
    block_P2()
    block_P3()
    block_P4_sums()
    block_P4_norm()
    block_P5()
    block_P6()
    block_P7()
    block_P8()
    print("\nGESAMT:", "ALLE PASS" if not FAILS else "FAIL in: " + ", ".join(FAILS))
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
