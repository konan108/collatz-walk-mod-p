# Brute-force check of Lemma 5: max over words w of length n and weight k of
#   beta(w) = sum_{i : w_i = 1} 3^{(number of ones after position i)} * 2^{i-1}
# equals 2^(n-k) * (3^k - 2^k), and the growth exponent log2(max beta)/n
# approaches kappa(k/n) = 1 + (k/n) * (log2(3) - 1).
# Usage: python check_beta_max.py          (runs n = 8, 12, 16, 20; takes under a minute)
import itertools, math

def beta(w):
    s = 0
    for j, b in enumerate(w):          # j = i - 1 (0-indexed position)
        if b:
            s += 3 ** sum(w[j + 1:]) * 2 ** j
    return s

for n in (8, 12, 16, 20):
    for k in (n // 4, n // 2, 3 * n // 4):
        best = 0
        for pos in itertools.combinations(range(n), k):
            w = [0] * n
            for p in pos:
                w[p] = 1
            best = max(best, beta(w))
        formula = 2 ** (n - k) * (3 ** k - 2 ** k)
        g = k / n
        print(n, k, best == formula,
              "measured:", round(math.log2(best) / n, 4),
              "kappa:", round(1 + g * (math.log2(3) - 1), 4),
              "old v2 exponent:", round(max(1, g * math.log2(3)), 4))
