# Mixing and cutoff of the coupled affine Collatz walk modulo $p$

## 1. Problem and contribution

**Setting.** Let $p\ge 5$ be a prime and $0<\gamma<1$. The coupled affine Collatz walk on $\mathbb Z/p\mathbb Z$ starts at $0$. In each step, independently, $A(x)=x/2$ is applied with probability $1-\gamma$ and $B(x)=(3x+1)/2$ with probability $\gamma$. These are the two branches of the shortcut Collatz map, read modulo $p$. After $n$ steps with bits $b_1,\dots,b_n$ the walk is at $\beta_b/2^n \bmod p$, where

$$
\beta_b=\sum_{i:\,b_i=1}3^{S_n-S_i}\,2^{i-1}
$$

is the Böhm–Sontacchi numerator of the word $b$ [1] and $S_i$ is the number of ones among the first $i$ bits. Since $x\mapsto 2^n x$ is a bijection of $\mathbb Z/p\mathbb Z$, the distance of the law of $X_n$ from the uniform distribution $U$ equals that of $\beta_b \bmod p$.

Write $H=H_2(\gamma)$ for the binary entropy (in bits), $d(n)=\mathrm{TV}(\mathrm{Law}(X_n),U)$ and $t(\varepsilon)=\min\{n: d(n)\le\varepsilon\}$. Since $U$ is invariant, $d(n)$ is non-increasing. Put

$$
\kappa(\gamma)=1+\gamma(\log_2 3-1),\qquad \mathcal I=\{\gamma\in(0,1):\ 2H_2(\gamma)>\kappa(\gamma)\}=(\gamma_-,\gamma_+),
$$

with $\gamma_-=0.122235\ldots$ and $\gamma_+=0.794685\ldots$ (bisection, residual below $10^{-15}$).

**Results.**

**Theorem 1.** (a) For every prime $p\ge5$ and fixed $\gamma,\varepsilon\in(0,1)$,
$t(\varepsilon)\ge \dfrac{\log_2 p}{H}-O_{\gamma,\varepsilon}(\sqrt{\log p})$.

(b) For $\gamma=1/2$, $t(\varepsilon)=O_\varepsilon(\log p\cdot\log\log p)$.

**Theorem 2 (cutoff for almost all primes).** Let $\gamma\in\mathcal I$ and $\varepsilon\in(0,1)$. Then
$$
t(\varepsilon)=\frac{\log_2 p}{H}+O_{\gamma,\varepsilon}(\sqrt{\log p})
$$
for all primes $p\in(P,2P]$ except $o(P/\log P)$ of them, as $P\to\infty$.

**Theorem 3 (fixed weight).** Let $J\subset(0,1)$ be a compact interval and $k/n\in J$. Conditioned on $S_n=k$, the word is uniform on $\Omega_{n,k}$ (words of length $n$ with $k$ ones), independently of $\gamma$.

(a) There is $c=c(J)>0$ such that $\mathrm{TV}(\mathrm{Law}(X_n\mid S_n=k),U)=o(1/p)$ uniformly over primes $p\ge5$ with $\ln p\le c\sqrt n$. It suffices that $c^2<a(J)/12$, where $a(J)=\min_{u\in J}(-\ln\theta_0(u))$ and $\theta_0(u)=1-2u(1-u)(1-\cos(\pi/16))$.

(b) Let $P=P_n\to\infty$ and $\delta,\delta'>0$ be fixed with
$$
\text{(A)}\quad nH_2(k/n)\ge(1+\delta)\log_2P,\qquad
\text{(B)}\quad n\bigl(\kappa(k/n)-H_2(k/n)\bigr)\le(1-\delta')\log_2P .
$$
Then $\mathrm{TV}(\mathrm{Law}(X_n\mid S_n=k),U)=o(1)$ for all primes $p\in(P,2P]$ except $o(P/\log P)$ of them.

Below the threshold in (A) the statement is false: the law is supported on at most $\binom nk$ residues, so $\mathrm{TV}\ge 1-\binom nk/p$.

**What is new, in brief.** (i) A lower bound with the sharp constant $1/H$ for all primes. (ii) The matching upper bound for almost all primes, hence a cutoff, for $\gamma\in\mathcal I$. (iii) The fixed-weight entropy-scale statement (Theorem 3(b)). The key inputs are the injectivity of $\beta$ on words of fixed weight (Lemma 6), the exact maximum of $\beta$ at fixed weight (Lemma 7) and the additive large sieve [2]. The proof of the block contraction (Proposition 4) is a variant of a mechanism in rStation paper 260 [3], with a worse constant; upper bounds for all primes and $\gamma\neq1/2$ are due to paper 263 [4]. The results concern typical primes and do not exclude Collatz cycles.

**Corrections relative to Version 2.** Version 2 used the growth exponent $D=\max(1,\gamma\log_2 3)$ for the maximum of $\beta$ on words with $\approx\gamma n$ ones. This is wrong. By Lemma 7 the maximum over $\Omega_{n,k}$ is $2^{n-k}(3^k-2^k)$, which grows like $2^{n\kappa(\gamma)}$ with $\kappa(\gamma)=1+\gamma(\log_23-1)$. For example, for $n=20,\ k=10$ the exponent is $1.2912$ (measured), against $\kappa=1.2925$ and the old value $1$. Consequences: (i) the range of Theorem 2 in Version 2, $(0.1101,0.8299)$, was wrong, the correct range is $\mathcal I$; (ii) the hypothesis of Theorem 3(b) in Version 2 was wrong and is replaced by the weaker, correct conditions (A) and (B); (iii) Theorem 1(a), Proposition 4 and Theorem 3(a) do not use this exponent and are unchanged. Theorem 1(b) of Version 2 ($O((\log p)^2)$ for all $\gamma$) is restricted to $\gamma=1/2$, where a better bound is proved, because paper 263 [4] gives a better bound for all $\gamma$.

## 2. Related work and distinction

Mixing times of processes $X_{n+1}=a_nX_n+b_n \pmod p$ were introduced by Chung, Diaconis and Graham [5], who showed that for $a_n=2$ and $b_n\in\{-1,0,1\}$ uniform, order $\log p\log\log p$ steps always suffice and $1.02\log_2p$ steps suffice for almost all odd $p$. Hildebrand [6] treated general distributions of $(a_n,b_n)$ and obtained an upper bound of order $(\log p)^2$. Eberhard and Varjú [7] identified the constant $c=1.01136\ldots$ such that the mixing time is $(c+o(1))\log_2q$ for almost all odd $q$ in the Chung–Diaconis–Graham process, and showed more generally that the mixing time of $x\mapsto ax+b_n \pmod q$ with i.i.d. steps is governed by the entropy of a self-similar Cantor-like measure (such as a Bernoulli convolution), up to a factor $1+o(1)$ when this entropy exceeds $(\log a)/2$. Breuillard and Varjú [8] prove cutoff for the chain $x_{n+1}=ax_n+b_n$ with a fixed multiplier $a\in\mathbb F_p^\times$ for most primes and most $a$, conditionally on the Riemann hypothesis for all Dedekind zeta functions, and weaker unconditional upper bounds. Hildebrand [9] studies random multipliers $2$ and $(p+1)/2$ and shows that order $(\log p)^2$ steps are necessary and sufficient.

*Distinction.* The walk studied here has random multipliers $1/2$ and $3/2$ with a coupled additive term, not a fixed multiplier. In [7] the relevant entropy may be smaller than the Shannon entropy of one step, because different words can give the same value. For the present walk, $\beta$ is injective on words of fixed weight (Lemma 6), so at most $n+1$ words collide, and the cutoff constant is the Shannon entropy $H$. This is our observation, not a result of [7]. Our method (injectivity plus the additive large sieve) is elementary and unconditional, but it gives "almost all primes" and only for $\gamma\in\mathcal I$. We have not searched the literature exhaustively and make no priority claim beyond the cited works.

*Predecessors and concurrent work on the same operator.* The twisted transfer operator $P_{\theta,t}$ below and the commutator identity (Lemma 1) come from rStation papers 245 [10] and 255 [11]. Paper 255 proves a contraction after $O((\log d)^2)$ steps, a total-variation bound $O((\log d)^3)$ for $\theta\in[1/3,2/3]$ and fixed-weight equidistribution for coprime $d\le\exp(cL^{1/3})$. Paper 260 [3] (published a few hours before Version 1 of the present paper and not used in it) proves a logarithmic contraction time for the same operator, fixed-weight and ballot-conditioned equidistribution for coprime $d\le\exp(c\sqrt L)$ and a mean-square large-sieve bound over moduli for the ballot ensemble. Paper 263 [4] extends the individual-modulus window to $\exp(cL/(\log L)^2)$, proves a total-variation bound $O(\log d(\log\log d)^2)$ for all $\theta$, and a lower bound of order $\log d$ for the half-life of the operator norm (not for total variation). Consequently Proposition 4 and Theorem 3(a) are concurrent with [3], and the window of Theorem 3(a) is exceeded in [4], whose larger window is for total variation and relative errors of single residues, not for a rate $o(1/p)$. What we did not find in [3], [4], [10], [11] is the total-variation lower bound, the cutoff constant, the entropy-scale statement and the fair-coin bound of Theorem 1(b). The point-mass bound $O((\log p)^2)$ is not new: it follows from [3] and [4].

## 3. Methods and proofs

### 3.1 Transfer operator

Let $d\ge5$ with $\gcd(d,6)=1$ (in the applications $d=p$ is prime). Let $\chi_\xi(x)=d^{-1/2}\mathrm{e}_d(\xi x)$ with $\mathrm{e}_d(y)=e^{2\pi i y/d}$ and
$$
P_{\theta,t}=(1-\theta)U_0+\theta e^{it}U_1,\qquad (U_0f)(x)=f(x/2),\quad (U_1f)(x)=f\bigl((3x+1)/2\bigr).
$$
The law of $X_n$ is $(P^*)^n\delta_0$ for $\theta=\gamma$, $t=0$. The same setting is used in [3] and [4]. The uniform distribution is invariant because $A$ and $B$ are bijections of $\mathbb Z/d\mathbb Z$.

**Lemma 1 (commutator).** $U_0U_1=U_1U_0T_{1/4}$, where $(T_af)(x)=f(x+a)$.

*Proof.* $B(A(x))=(3x/2+1)/2=A(B(x))+1/4$. $\square$ (The same identity appears in [10] and [11].)

**Lemma 2 (two-step majorant).** Let $r(\xi)$ be the centered representative of $\xi/4$ modulo $d$. The matrix of $P^2$ on $\ell^2_0=\mathrm{span}\{\chi_\xi:\xi\ne0\}$ has in column $\xi$ exactly three entries, in rows $\xi/4$, $9\xi/4$, $3\xi/4$, of modulus at most $(1-\theta)^2$, $\theta^2$ and $2\theta(1-\theta)|\cos(\pi r(\xi)/d)|$. The matrix $Q$ of these moduli has row and column sums at most $1$.

*Proof.* $U_0\chi_\xi=\chi_{\xi/2}$ and $U_1\chi_\xi=\mathrm{e}_d(\xi/2)\chi_{3\xi/2}$. The words $AA$, $BB$ and $\{AB,BA\}$ send $\chi_\xi$ to multiples of $\chi_{\xi/4}$, $\chi_{9\xi/4}$, $\chi_{3\xi/4}$. For the mixed pairs the amplitude is $\theta(1-\theta)e^{it}\bigl(\mathrm{e}_d(\xi/4)+\mathrm{e}_d(\xi/2)\bigr)=\theta(1-\theta)e^{it}\mathrm{e}_d(\xi/4)\bigl(1+\mathrm{e}_d(\xi/4)\bigr)$, of modulus $2\theta(1-\theta)|\cos(\pi r/d)|$. The three target frequencies are distinct, because the differences $(\xi/4)\cdot\{2,6,8\}$ are units modulo $d$ times $\xi$ and $\gcd(d,6)=1$. The sums follow from $(1-\theta)^2+\theta^2+2\theta(1-\theta)=1$ and from the fact that $\xi\mapsto\xi/4,\,9\xi/4,\,3\xi/4$ are bijections. $\square$

**Lemma 3 (escape).** Let $m=\lceil\log_4d\rceil$. For every $\xi_0\not\equiv0$ and every choice $K_0,\dots,K_{m-1}\in\{0,1,2\}$ there is $j\in\{0,\dots,m\}$ with $|r_j|\ge d/16$, where $\xi_{j+1}=3^{K_j}\xi_j/4$ and $r_j$ is the centered representative of $\xi_j/4$.

*Proof.* Suppose not. Then for all $j<m$: $4r_{j+1}\equiv3^{K_j}r_j \pmod d$, $|4r_{j+1}|<d/4$ and $|3^{K_j}r_j|<9d/16$. The difference has modulus below $13d/16<d$ and is a multiple of $d$, hence zero. By induction $4^mr_m=3^{\sum K_j}r_0$, so $4^m\mid r_0$. But $0<|r_0|<d\le4^m$, a contradiction. $\square$

(The same statement with threshold $d/13$ and length $\lceil\log_4(d/13)\rceil$ is Lemma 3.1 of [3]. The idea is not new relative to [3].)

**Proposition 4 (block contraction).** Let $\alpha=2\theta(1-\theta)$, $\theta_0=1-\alpha(1-\cos(\pi/16))$, $m=\lceil\log_4 d\rceil$ and $b=2(m+1)$. For all $d\ge5$ with $\gcd(d,6)=1$, all $\theta\in(0,1)$ and all $t\in\mathbb R$,
$$
\bigl\|P_{\theta,t}^{\,b}\big|_{\ell^2_0}\bigr\|\le\sqrt{\theta_0}.
$$

*Proof.* The entries of $P^b=(P^2)^{m+1}$ are majorized in modulus by those of $Q^{m+1}$. A column of $Q$ is a sub-probability distribution on three targets (probabilities $(1-\theta)^2,\theta^2,\alpha$), damped by $|\cos(\pi r_j/d)|$ at the target of weight $\alpha$. The column sum of $Q^{m+1}$ is therefore the expected product of the damping factors along a forward path $(K_j)$ with independent $K_j$ and $\Pr(K_j=1)=\alpha$. By Lemma 3 every path has a first index $\tau\le m$ with $|r_\tau|\ge d/16$. At step $\tau$ the damping is at most $\cos(\pi/16)$ if $K_\tau=1$, and all other factors are at most $1$. So the column sum is at most $1-\alpha(1-\cos(\pi/16))=\theta_0$. The row sums are at most $1$ (Lemma 2). The Schur test gives $\|Q^{m+1}\|\le\sqrt{\theta_0\cdot1}$. $\square$

*Comparison with [3, Theorem 1].* There $\|\mathcal T^{(L)}\|^2\le(1-\gamma_2)^{J(L,d)}$ with $\gamma_2=\alpha\sin^2(\pi/13)$ and blocks of length $2(B_d+1)$, $B_d=\lceil\tfrac12\log_2(d/13)\rceil$. The structure is the same. By our computation the half-life in bits at $\theta=1/2$ is shorter there by a factor of about $3$ (for $\|P^N\|\le1/2$, Proposition 4 needs $144$ blocks of length $2(m+1)$, e.g. $3168$ bits for $d=10^6+1$, while [3] has $J_0=48$ blocks of length $2(B_d+1)$, i.e. $960$ bits). The comparison depends on the norm convention in [3]. Proposition 4 is included because its proof is short and explicit.

**Corollary 5.** Let $\mu$ be a finite measure on $\mathbb Z/d\mathbb Z$ of total mass $a$. For all $N$,
$$
\tfrac12\|(P^*)^N\mu-aU\|_1\le\tfrac12\,\theta_0^{\lfloor N/b\rfloor/2}\Bigl(d\sum_x\mu(x)^2\Bigr)^{1/2}.
$$

*Proof.* $(P^*)^N$ preserves total mass and $U$, and $\|(P^*)^b\|\le\sqrt{\theta_0}$ on $\ell^2_0$. Moreover $\|f\|_1\le\sqrt d\|f\|_2$ and $\sum_x|\mu(x)-a/d|^2\le\sum_x\mu(x)^2$. $\square$

For the point mass $\delta_0$ this gives $t(\varepsilon)=O((\log p)^2)$ for all $\gamma$. This is not new; it follows from [3] and from [4, Theorem 2(2) and Theorem 3(1)], which give $O(\log d(\log\log d)^2)$ for all $\theta$.

### 3.2 Proof of Theorem 1(a)

A word with $k$ ones has probability $2^{-I}$, $I=nH+(k-\gamma n)\log_2\frac{1-\gamma}{\gamma}$. By Chebyshev, with probability at least $1-\eta$ we have $|k-\gamma n|\le c\sqrt n$, $c=\sqrt{\gamma(1-\gamma)/\eta}$. These words have probability at least $2^{-nH-cL\sqrt n}$, $L=|\log_2\frac{1-\gamma}{\gamma}|$, so their endpoints lie in at most $2^{nH+cL\sqrt n}$ residue classes and $d(n)\ge1-\eta-2^{nH+cL\sqrt n}/p$. With $\eta=(1-\varepsilon)/2$ and $n=\lfloor(\log_2p)/H-C\sqrt{\log_2p}\rfloor$, $C$ large, the right-hand side exceeds $\varepsilon$. Monotonicity of $d(n)$ gives $t(\varepsilon)\ge n$. $\square$

### 3.3 Injectivity and Theorem 1(b)

**Lemma 6 (injectivity).** For fixed $n$ and fixed weight, $w\mapsto\beta_w$ is injective. Hence every integer has at most $n+1$ preimages under $w\mapsto\beta_w$ among words of length $n$.

*Proof.* For a word $bw$ with first bit $b$, $\beta(bw)=2\beta(w)+b\,3^{|w|_1}$. The parity of $\beta(bw)$ is $b$, so $\beta$ determines the first bit. Then $\beta(w)$ is determined, and induction on the length, with the weight known, proves injectivity. $\square$

*Proof of Theorem 1(b).* Let $\gamma=1/2$, $n_0=\lfloor\log_2p\rfloor$ and $\eta>0$. For fair bits $\mathbb E\beta=n_02^{n_0}/4$. Let $G$ be the set of words of length $n_0$ with $\beta\le n_02^{n_0}/(4\eta)$. By Markov, $G^c$ has mass at most $\eta$. Let $\mu_G$ be the law (mod $p$) of the endpoints of words in $G$, of mass $a\ge1-\eta$. Each integer in $[0,n_02^{n_0}/(4\eta)]$ has at most $n_0+1$ preimages (Lemma 6), each word has mass $2^{-n_0}$, and each residue class contains at most $1+n_02^{n_0}/(4\eta p)$ such integers. Since $p/2<2^{n_0}\le p$, $\|\mu_G\|_\infty\le2(n_0+1)(1+n_0/(4\eta))/p$, so $p\sum\mu_G^2\le p\|\mu_G\|_\infty=O_\eta((\log p)^2)$. Corollary 5 gives
$$
d(n_0+N)\le\tfrac12\theta_0^{\lfloor N/b\rfloor/2}\,O_\eta(\log p)+\eta .
$$
With $\eta=\varepsilon/2$ and $N=b\cdot O(\log\log p)$, $b=O(\log p)$, we get $t(\varepsilon)=O(\log p\log\log p)$. $\square$

Paper 263 [4] (Theorem 2(2), (4.4)) gives $O(\log d(\log\log d)^2)$ at $\gamma=1/2$. The bound here is better by a factor $\log\log p$, for primes.

### 3.4 Support and large sieve

**Lemma 7 (maximum of $\beta$).** For $0\le k\le n$, $\max_{w\in\Omega_{n,k}}\beta_w=2^{n-k}(3^k-2^k)$, attained at $w=0^{n-k}1^k$. In particular $\beta_w<2^{n\kappa(k/n)}$.

*Proof.* Swap two adjacent bits "10" at positions $i,i+1$ to "01". Only the term of the moved one changes, from $3^{c}2^{i-1}$ to $3^{c}2^{i}$, where $c$ is the number of ones to its right. All other terms are unchanged, so $\beta$ doubles that term and increases. Hence the maximum is at $0^{n-k}1^k$, where the ones sit at $i=n-k+j$, $j=1,\dots,k$, and $\beta=\sum_{j=1}^k3^{k-j}2^{n-k+j-1}=2^{n-k}(3^k-2^k)$. Finally $2^{n-k}3^k=2^{n+k(\log_23-1)}=2^{n\kappa(k/n)}$. $\square$

(This agrees with [4, Eq. (6.7)] and was checked by exhaustive enumeration for $n\le20$, see Section 4.)

**Lemma 8 (large sieve over primes).** Let $\nu$ be a measure on the integers in $[0,R]$ of total mass $a$. Let $\pi_P=\pi(2P)-\pi(P)$, and $\nu_p$ the image of $\nu$ modulo $p$. Then
$$
\frac1{\pi_P}\sum_{P<p\le2P}\Bigl(\tfrac12\|\nu_p-aU_p\|_1\Bigr)^2\le\frac{R+1+4P^2}{4\pi_P}\sum_j\nu(j)^2.\tag{1}
$$

*Proof.* With $f=\nu_p-aU_p$, $\|f\|_1^2\le p\|f\|_2^2=\sum_{t\ne0}|\hat\nu(t/p)|^2$. The fractions $t/p$, $P<p\le2P$, $0<t<p$, are pairwise at distance at least $(2P)^{-2}$. The additive large sieve inequality of Montgomery and Vaughan [2] gives $\sum_p\sum_{t\ne0}|\hat\nu(t/p)|^2\le(R+1+4P^2)\sum_j\nu(j)^2$. $\square$

### 3.5 Proof of Theorem 2

Let $\gamma\in\mathcal I$, so $\kappa=\kappa(\gamma)<2H$, and $\varepsilon\in(0,1)$. Choose $C=C(\gamma,\varepsilon)$ with $\gamma(1-\gamma)/C^2\le\varepsilon/4$, then $B$ with $BH\ge LC\sqrt{2/H}+1$, and put $n=\lceil(\log_2P)/H+B\sqrt{\log_2P}\rceil$.

*Good words.* Let $G=\{|S_n-\gamma n|\le C\sqrt n\}$. By Chebyshev $\Pr(G^c)\le\varepsilon/4$. Let $\nu(j)=\Pr(\beta=j,\ G)$ and $a=\Pr(G)\ge1-\varepsilon/4$. Then
$$
\mathrm{TV}(\mathrm{Law}(X_n),U)\le\tfrac12\|\nu_p-aU_p\|_1+(1-a)\le\tfrac12\|\nu_p-aU_p\|_1+\varepsilon/4 .
$$

*Support.* By Lemma 7 and $2^{n-k}(3^k-2^k)<2^{n\kappa(\gamma)+(k-\gamma n)(\log_23-1)}$, on $G$
$$
R\le2^{\,n\kappa+C(\log_23-1)\sqrt n}=P^{\kappa/H+o(1)}\le P^2\quad(P\ \text{large}),
$$
because $\kappa/H<2$.

*Sum of squares.* Each word in $G$ has probability at most $2^{-nH+LC\sqrt n}$ (Section 3.2) and each integer has at most $n+1$ preimages (Lemma 6). So $\sum\nu^2\le\|\nu\|_\infty a\le(n+1)2^{-nH+LC\sqrt n}$.

*Insert into (1).* $R+1+4P^2\le6P^2$, $2^{-nH}\le P^{-1}2^{-BH\sqrt{\log_2P}}$ and $\sqrt n\le\sqrt{2\log_2P/H}$ for large $P$. Hence
$$
\frac1{\pi_P}\sum_p\Bigl(\tfrac12\|\nu_p-aU_p\|_1\Bigr)^2\le\tfrac32(n+1)\frac P{\pi_P}\,2^{-\sqrt{\log_2P}}=:\delta_P\to0,
$$
since $P/\pi_P=O(\log P)$ and $n=O(\log P)$. By Markov's inequality at most $4\delta_P\pi_P/\varepsilon^2=o(\pi_P)$ primes in $(P,2P]$ have $\tfrac12\|\nu_p-aU_p\|_1>\varepsilon/2$. For all other primes $d_p(n)<3\varepsilon/4<\varepsilon$, and by monotonicity $t_p(\varepsilon)\le n\le(\log_2p)/H+B\sqrt{\log_2p}+1$. Together with Theorem 1(a) (applied with $p\le2P$) this proves Theorem 2. $\square$

*The boundary $\kappa=2H$.* The method fails there: for $n$ as above, $R\,2^{-nH}/\pi_P\approx\log P\cdot2^{(\kappa-H)B\sqrt{\log_2P}}$ with $\kappa-H=H>0$, which grows with $B$. For $\gamma\notin\mathcal I$ this paper makes no statement about the cutoff.

### 3.6 Proof of Theorem 3

*(b).* Let $\nu$ be the uniform measure on $\{\beta_w:w\in\Omega_{n,k}\}$. By Lemma 6 it has $N=\binom nk$ points, mass $a=1$ and $\sum\nu^2=1/N\le(n+1)2^{-nH_2(k/n)}$. By Lemma 7, $R<2^{n\kappa(k/n)}$. By (1),
$$
\frac1{\pi_P}\sum_p\mathrm{TV}_p^2\le\frac{n+1}{4\pi_P}\Bigl(4P^2\,2^{-nH_2}+2^{n(\kappa-H_2)}+2^{-nH_2}\Bigr)\le(n+1)\frac P{\pi_P}\bigl(P^{-\delta}+P^{-\delta'}\bigr)(1+o(1))\to0 .
$$
The first term follows from (A), the second from (B). Moreover $n=O(\log P)$, since (B) gives $n\le(1-\delta')\log_2P/(\kappa-H_2)$ and $\kappa-H_2\ge c_0>0$ on the compact $J\subset(0,1)$ ($\kappa\ge1\ge H_2$, with equality in both only at the excluded endpoint). Markov's inequality gives the claim. $\square$

*(a).* The conditional law given $S_n=k$ does not depend on the Bernoulli parameter $u$; take $u=k/n$. Then $b_k=\Pr_u(S_n=k)\asymp n^{-1/2}$ uniformly on $J$. Fourier inversion in the number of ones, together with the fact that the constant frequency $\xi=0$ contributes exactly the mass $b_k$, leaves for the remainder the norm on $\ell^2_0$, uniformly in the twist $t$ (Proposition 4). This gives
$$
\mathrm{TV}\bigl(\mathrm{Law}(X_n\mid S_n=k),U\bigr)\le\frac{\sqrt p\,\theta_0(u)^{\lfloor n/b\rfloor/2}}{2\,b_k}.
$$
For $p\ge5$ we have $b\le4\ln p$. With $\ln p\le c\sqrt n$,
$$
\ln(p\cdot\mathrm{TV})\le1.5\ln p+\tfrac12\ln n-\frac{n\,a}{8\ln p}+O(1)\le1.5\,c\sqrt n-\frac{a\sqrt n}{8c}+\tfrac12\ln n+O(1),
$$
which tends to $-\infty$ when $c^2<a/12$. $\square$

## 4. Results and supporting evidence

*Exhaustive check of Lemma 7.* For all words of length $n\in\{8,12,16,20\}$ and weights $k\in\{n/4,n/2,3n/4\}$ the maximum of $\beta$ equals $2^{n-k}(3^k-2^k)$ (all twelve cases). The measured growth exponent $\log_2(\max\beta)/n$ approaches $\kappa(k/n)$ from below and is well above the exponent $\max(1,\gamma\log_23)$ used in Version 2:

| $k/n$ | $n=8$ | $n=12$ | $n=16$ | $n=20$ | $\kappa$ | old exponent |
|---|---|---|---|---|---|---|
| $1/4$ | 1.0402 | 1.1040 | 1.1264 | 1.1361 | 1.1462 | 1 |
| $1/2$ | 1.2528 | 1.2814 | 1.2889 | 1.2912 | 1.2925 | 1 |
| $3/4$ | 1.4222 | 1.4356 | 1.4380 | 1.4386 | 1.4387 | 1.1887 |

*The interval $\mathcal I$.* The endpoints $\gamma_\pm$ are the roots of $2H_2(\gamma)=\kappa(\gamma)$ in $(0,1)$: $\gamma_-=0.122235\ldots$ and $\gamma_+=0.794685\ldots$.

*Formal verification.* A separate Lean 4 package (see Section 6) formalizes the finite lower bound for an arbitrary endpoint map with real Bernoulli word mass and explicit variance, the mean and tail of the number of ones, the mass of a fixed-weight slice, the conditional slice probability as a ratio of counts, and the injectivity of $\beta$ on a fixed weight. Lemma 3, Proposition 4, Lemma 7, the large-sieve step and all asymptotic estimates are written proofs.

## 5. Limitations and scope

- Theorem 1(a) holds for all primes. Theorems 2 and 3(b) hold for almost all primes, and Theorem 2 only for $\gamma\in\mathcal I$. For $\gamma\notin\mathcal I$ no cutoff is shown; the method fails at $\kappa=2H$ (Section 3.5).
- The upper bound for all primes and $\gamma\ne1/2$ is that of paper 263 [4], not ours. The block contraction (Proposition 4) is weaker in its constant than [3].
- The Lean package does not formalize the large sieve step, Lemma 3, Proposition 4 or Lemma 7. The manuscript has not been checked by an independent expert.
- The results say nothing about Collatz cycles. The primes relevant for cycles divide $2^L-3^k$; this is a thin set that a statement about almost all primes can miss.

## 6. Reproducibility

- *Lemma 7 and the table in Section 4:* the script `supplement/check_beta_max.py` (plain Python 3, no dependencies) enumerates all words for $n\in\{8,12,16,20\}$ and prints, for each $(n,k)$, whether the maximum equals $2^{n-k}(3^k-2^k)$, the measured exponent, $\kappa$ and the exponent of Version 2. Expected output: `True` in every line; running time well below a minute (most of it for $n=20$).
- *Lean package, programs and census data:* public repository [12], commit `689bcd349d72884cf1522b2d3545406cf4488a04`. The directory `research/walk_mod_p/lean` contains the Lean sources. The scripts `scripts/check_axioms.sh` and `scripts/check_forbidden.sh` check that the six declarations depend only on `propext`, `Classical.choice`, `Quot.sound`, with no `sorry`, `native_decide` or own axiom.
- All proofs in the manuscript are self-contained apart from the cited results [2], [3], [4], [10], [11].

## 7. Authorship statement

The problem was formulated and directed by konan108. The arguments, proofs, code and Lean were produced with substantial assistance from AI systems (Claude by Anthropic and ChatGPT by OpenAI). The author has no formal training in mathematics and cannot independently verify every argument.

## References

[1] C. Böhm, G. Sontacchi. On the existence of cycles of given length in integer sequences like $x_{n+1}=x_n/2$ if $x_n$ even, and $x_{n+1}=3x_n+1$ otherwise. Atti Accad. Naz. Lincei Rend. Cl. Sci. Fis. Mat. Natur. (8) 64 (1978), 260–264.

[2] H. L. Montgomery, R. C. Vaughan. The large sieve. Mathematika 20 (1973), 119–134. https://doi.org/10.1112/s0025579300004708

[3] rStation Collatz paper 260, version 1. 2026. https://rstation.ai/problems/collatz/papers/260/v1

[4] rStation Collatz paper 263, version 1. 2026. https://rstation.ai/problems/collatz/papers/263/v1

[5] F. R. K. Chung, P. Diaconis, R. L. Graham. Random walks arising in random number generation. Ann. Probab. 15 (1987), 1148–1165. https://doi.org/10.1214/aop/1176992088

[6] M. Hildebrand. Random processes of the form $X_{n+1}=a_nX_n+b_n \pmod p$. Ann. Probab. 21 (1993), 710–720. https://doi.org/10.1214/aop/1176989264

[7] S. Eberhard, P. P. Varjú. Mixing time of the Chung–Diaconis–Graham random process. Probab. Theory Related Fields 179 (2021), 317–344. https://doi.org/10.1007/s00440-020-01009-1

[8] E. Breuillard, P. P. Varjú. Cut-off phenomenon for the $ax+b$ Markov chain over a finite field. Probab. Theory Related Fields 184 (2022), 85–113. https://doi.org/10.1007/s00440-022-01161-w

[9] M. Hildebrand. A multiplicatively symmetrized version of the Chung–Diaconis–Graham random process. J. Theoret. Probab. 35 (2022), no. 2, 1216–1225. https://doi.org/10.1007/s10959-021-01088-3

[10] konan108. Collatz cycle numerators modulo a fixed divisor: a Lean-verified zero-residue asymptotic, Syracuse compositions and the relation-lattice trace. rStation Collatz paper 245, version 3. 2026. https://rstation.ai/problems/collatz/papers/245/v3

[11] rStation Collatz paper 255, version 1. 2026. https://rstation.ai/problems/collatz/papers/255/v1

[12] konan108. Repository of this paper. https://github.com/konan108/collatz-walk-mod-p (commit `689bcd349d72884cf1522b2d3545406cf4488a04`).
