# How much fatigue can one spectral moment overpredict?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal proposers. Research note for review, 19 December 2026 UTC.

## 1. Fix the prediction, vary the spectrum

Consider a real Gaussian stress over one full period $T=2\pi$:
$$
 X(t)=\sum_{k=1}^N\sqrt{v_k}\,(A_k\cos kt+B_k\sin kt),\qquad v_k\ge0 ,
$$
with independent standard normal coefficients. This stationary model allows spectral lines, gaps and exact repetitions. There is no ergodic or sample variance normalization. For each realization count **full ranges** by cyclic rainflow, defined in Section 3. Write
$$
 S(v)=\sum_{k=1}^N \sqrt{k}\,v_k,\qquad
 D(v)=\mathbb E\sum_i r_i^4,\qquad
 m_N=\inf_{S(v)=1}D(v)/128 .
$$
The single-moment method [1,2], in the full-range convention with fourth-power damage, predicts $128S(v)^2$ per period. One sinusoid confirms the normalization: its range is $2\sqrt{v_k}R$, $R$ standard Rayleigh, $\mathbb E R^4=8$, repeated $k$ times. The shift from amplitude to full range contributes a factor of sixteen consistently to both damages. We study the **ratio of expected damages**, not a fourth root or an average of random life ratios.

**Problem.** Determine the worst asymptotic coefficient
$$
                   K=\lim_{N\to\infty}(\log N)m_N
$$
to within a factor of $1.10$: give proved numerical bounds $0<L\le K\le U$ with $U/L\le1.10$ (natural log). Thus the largest prediction-to-mean-damage ratio at bandwidth $N$ is asymptotic to $(\log N)/K$. The target is a two-sided guarantee over unrestricted spectra in this model.

\newpage

# 2. Results for review

We prove existence of $K$ and the bounds
$$
                        0.3723<K<11.468 .
$$
The lower bound uses all increment variances. The upper bound uses a geometrically spaced family of pure tones. We establish convergence by repeating rescaled copies of a nearly optimal block, controlling the interaction via sums of the largest rainflow ranges. These results do not resolve the requested factor.

![](bands.png){width=100%}

Left: the rigorous upper-bound formula evaluated at selected integer ratios. Right: finite-grid diagnostics at 16, 256 and 4096 harmonics. The two spectra use power proportional to $k^{-3/2}$ on every integer, or $k^{-1/2}$ only on powers of 16, each with $S=1$. The bars show two empirical standard errors. Neither curve on the right estimates the infimum with a certified error.

### Two further comparisons

For the all-harmonic power law we obtain a separate asymptotic coefficient involving the fractional Brownian truncated-variation constant at Hurst index $1/4$. We do not assert that this spectrum minimizes damage.

Motivated by matched-spectrum wind simulations [3], we also show that outside the Gaussian class two stationary processes with the same covariance **and the same one-point law** can have mean damages on opposite sides of the Gaussian value at that covariance. This concerns prescribed stress histories, not a full aeroelastic model.

\newpage

# 3. The closed-cycle convention

For a nonconstant periodic history with finitely many monotone pieces, retain its cyclic list of alternating peaks and troughs. Collapse plateaus and remove redundant points on monotone pieces. Repeat the following:

* Choose a shortest edge in absolute height difference, record its range $r$ and erase its two endpoints, joining the neighbors.
* With two vertices remaining, record their absolute difference once and stop. A constant trace has no ranges.

For at least four vertices, the local pattern $A,B,C,D$ of successive heights with $B,C$ erased is, up to changing sign,
$$
                       A\le C<B\le D .
$$
This follows from the two neighboring edges being at least as large as $B-C$. The pattern remains alternating, and the new edge is at least as large as the deleted one. This is a full-cycle four-point rule on a circle. No unresolved half cycles are charged at a time cut. The greatest range is the global span, since deletion preserves the largest and smallest heights. A trigonometric polynomial of degree at most $N$ has at most $N$ cycles by counting zeros of the derivative.

### Cyclic truncated variation

For $c\ge0$ use the supremum over finite cyclically ordered samples of
$$
             V_c(x)=\sup\sum_i (|x(t_i)-x(t_{i-1})|-c)_+ ,
$$
including the closing edge exactly once. We claim
$$
             V_c(x)=2\sum_i(r_i-c)_+,\qquad
             \sum_i r_i^4=6\int_0^\infty c^2 V_c(x)\,dc .
$$
The first identity also proves independence of ties: the right derivative of the piecewise linear function counts twice the remaining ranges with a minus sign. The second uses $\int_0^r c^2(r-c)\,dc=r^4/12$.

\newpage

# 4. Proof of the identity

For the lower bound discard from the cyclic list all recorded pairs with $r\le c$ until either nothing remains or every remaining edge exceeds $c$. Sample all remaining vertices. When $A,B,C,D$ reduce to $A,D$ with $r>c$, the sum of the three edge excesses exceeds the new excess by $2(r-c)$. The final two vertices also contribute twice their excess. This proves the lower bound by telescoping.

For the reverse bound construct a periodic approximant $y$ with $\|x-y\|_\infty\le c/2$. Any such approximant satisfies $V_c(x)\le\operatorname{TV}(y)$ by the triangle inequality. At the final two vertices move the values toward one another by $c/2$ each, or to their common midpoint if closer than $c$. Restore earlier pairs in reverse order, keeping the assigned exterior values $A',D'$ fixed.

* If $r>c$ set $B'=B-c/2$ and $C'=C+c/2$. Then $A'\le C'<B'\le D'$. Restoring the pair adds $2(r-c)$ to ordinary cyclic variation.
* If $r\le c$ the allowable intervals at $B,C$ intersect in $[B-c/2,C+c/2]$. This interval meets the closed segment between $A'$ and $D'$ since $A'\le C+c/2$ and $D'\ge B-c/2$. Set $B',C'$ to a common value in the intersection, adding no variation.

On each original monotone piece interpolate assigned endpoints affinely in the **height** of $x$. This retains the uniform error and adds precisely the absolute difference of the assigned heights. Flat pieces may be assigned a constant. The resulting approximant proves the reverse inequality. The same argument covers cyclic arrays by polygonal interpolation, since the lower bound needs only extrema.

In particular the full damage is a convex functional of the path, being a nonnegative integral of suprema of convex functions. Also $V_c$ vanishes for $c$ above the span and $V_0$ is ordinary cyclic variation.

\newpage

# 5. Comparing ordered ranges

Write $r_i(x)$ in nonincreasing order, padded with zeros. For an integer $j\ge1$,
$$
                 \sum_{i=1}^j r_i(x)
                  =\inf_{c\ge0}\left(jc+\tfrac12 V_c(x)\right).
$$
A minimizing threshold lies between the $j$th and $(j+1)$st ranges. The triangle inequality in the sampled path definition gives
$$
            V_{c+d}(x+y)\le V_c(x)+V_d(y).
$$
Taking separate optimizing thresholds proves
$$
       \sum_{i=1}^j r_i(x+y)\le
                    \sum_{i=1}^j(r_i(x)+r_i(y)).
$$
The right sequence is still decreasing. Thus for any finite sum of the trigonometric histories considered here,
$$
             \sum_i r_i\left(\sum_l x_l\right)^4
             \ \le\ \sum_i\left(\sum_l r_i(x_l)\right)^4 .
$$
Indeed the sum of the excesses above each threshold is the maximum over all prefix sums minus the prefix length times that threshold. Apply the prefix bound and integrate. No correspondence of individual cycles between histories is assumed.

### Scaling a block

For an integer $b\ge1$, the ranges of $b^{-1/4}x(bt)$ over a full period consist of $b$ copies of each original range, scaled by $b^{-1/4}$. To see this for $V_c$, repeat an optimizing cyclic sample for a lower bound and repeat the periodic tube approximant from Section 4 for the matching upper bound. The range list follows by threshold differentiation.

This scaling preserves the sum of fourth powers. Applied to a Gaussian block it also preserves $S$: the variance divides by $\sqrt b$ and each frequency multiplies by $b$.

\newpage

# 6. A geometric upper bound

Fix an integer $b\ge2$. Use the frequencies $b^j$, $0\le j<M$, and variances $b^{-j/2}$. Then $S=M$. Each tone has $b^j$ equal ranges $2a^j R_j$ where $a=b^{-1/4}$ and the $R_j$ are independent standard Rayleigh variables. Set $Y=\sum_{j\ge0}a^jR_j$; this sum converges in fourth mean.

By Section 5, at rank one the sum of the individual ranges has fourth moment at most $16\mathbb E Y^4$. At ranks $b^{l-1}<i\le b^l$, $1\le l<M$, only tones $j\ge l$ contribute and the fourth moment is at most $16 b^{-l}\mathbb E Y^4$. Hence
$$
             D\le16\mathbb E Y^4[1+(M-1)(1-1/b)] .
$$
For arbitrary cutoff take $M=1+\lfloor\log_b N\rfloor$, then divide the path by $\sqrt M$ to normalize $S$. This yields
$$
        \limsup_{N\to\infty}(\log N)m_N
        \le \frac{(\log b)(1-b^{-1})}{8}\,\mathbb E Y^4 .
$$
The choice $b=1296=6^4$ gives less than $11.468$.

### Reproducing the fourth moment

With $\mu=\sqrt{\pi/2}$ the Rayleigh moments of orders one through four are $\mu,2,3\mu,8$. Let $e_j=\mathbb E Y^j$, $e_0=1$. From $Y=R_0+aY'$ with an independent copy $Y'$,
$$
 (1-a^j)e_j=\sum_{i=0}^{j-1}\binom ji a^i e_i\,\mathbb E R_0^{j-i}.
$$
The factor $1-a^4=1-b^{-1}$ cancels in the upper bound. We use this convenient integer ratio for a bound, without claiming its optimality even among geometric designs.

\newpage

# 7. Repeating a finite band

Let $n\ge2$ and take any Gaussian block of degree at most $n$ and $S=1$. Let $Z_i$ be its ordered ranges and $D=\mathbb E\sum_i Z_i^4$. Choose an integer $B>n$ and combine $M$ independent blocks
$$
             X_j(t)=B^{-j/4}X^{(j)}(B^jt),\qquad 0\le j<M.
$$
Their spectral supports do not overlap. The sum is Gaussian, has $S=M$ and degree at most $nB^{M-1}$. By Section 5 its damage to the power $1/4$ (expectation taken before the root) is bounded by the $L^4$ norm of the sum of the individual sorted lists, on probability space times counting measure.

Partition the rank axis into the first $n$ positions and then the strips
$$
                    n B^{l-1}<i\le n B^l,\qquad 1\le l<M.
$$
Strip $l$ sees only blocks $j\ge l$. The $l$th block contributes at most $D^{1/4}$ in this norm. For $j=l+s$ with $s\ge1$, there are at most $nB^l$ positions and the fourth power at each is at most $B^{-j}$ times the fourth power of the original greatest range. Its expectation is at most $B^{-j}D$. This estimate works also in the first strip.

By Minkowski on each strip and then summing fourth powers, the combined damage is at most
$$
       MD\left(1+\frac{n^{1/4}}{B^{1/4}-1}\right)^4 .
$$
Only estimates on the sorted ranks were used; large cycles in the high-frequency blocks were not assumed to disappear.

\newpage

# 8. Existence of the limit

At cutoff $N\ge n$ we can fit
$$
                M=1+\left\lfloor\frac{\log(N/n)}{\log B}\right\rfloor
$$
blocks. Normalize by $\sqrt M$ and take the infimum over the base block. Section 7 gives
$$
 m_N\le\frac{m_n}{M}
             \left(1+\frac{n^{1/4}}{B^{1/4}-1}\right)^4 .
$$
First fixing $n,B$ and letting $N$ grow yields
$$
 \limsup_N (\log N)m_N\le (\log B)m_n
              \left(1+\frac{n^{1/4}}{B^{1/4}-1}\right)^4 .
$$
Now take $n$ along a subsequence realizing the liminf of $(\log n)m_n$, finite by Section 6. For large $n$ choose $B=\lceil n(\log n)^8\rceil$. Then $\log B/\log n\to1$ while the parenthesis tends to one. The limsup is at most the liminf, proving existence.

### Why the normalization is exact

Multiplying the path by a scalar multiplies $S$ by its square and the damage by its fourth power. Combining independent Gaussian blocks of disjoint frequencies simply concatenates the lists of variances. Thus every constructed spectrum lies in the indicated class after a deterministic rescaling.

At each fixed degree the infimum is attained. The set $\{v\ge0:S(v)=1\}$ is compact. The fourth root of path damage is a seminorm by Section 5 and Minkowski, and continuous on the finite-dimensional space. Using the same normal coefficients for nearby spectra, the damages converge pointwise and are dominated by a fixed multiple of the fourth power of the sum of their absolute coefficients, integrable at fixed degree. The expected damage is positive at every feasible point. This also justifies taking reciprocals for the maximal overprediction.

\newpage

# 9. From increments to threshold variation

We need a lower bound uniform over all spectra with $S=1$. Set
$$
  \sigma(h)^2=2\sum_k v_k(1-\cos kh),\quad
  F(c)=T^{-1}\mathbb E V_c(X),\quad
  g(t)=\mathbb E(|Z|-t)_+,\quad Z\sim N(0,1).
$$
For every lag $h>0$,
$$
             F(c)\ \ge\ h^{-1}\mathbb E(|\sigma(h) Z|-c)_+ .
$$
Indeed take equally spaced samples at step $h$ in $m$ consecutive periods, starting at zero. There are $\lfloor mT/h\rfloor$ whole increments. The sum of excesses is at most $mV_c(X)$ by repeating the periodic approximant of Section 4. Take expectations, divide by $mT$ and pass to the limit. This avoids a rationality or divisibility assumption on the lag.

Fix $t>0$. If $\sigma(h)\ge y>0$, then
$$
                   h\ \ge\ \frac{y g(t)}{F(ty)} .
$$
If the denominator vanishes there is no such lag. We also have the spectral identity
$$
 \int_0^\infty \sigma(h)^2\frac{dh}{h^{3/2}}
      =2\sqrt{2\pi}\sum_k\sqrt{k}\,v_k=2\sqrt{2\pi}.
$$
For example, integrate $(1-\cos u)u^{-3/2}$ by parts and use
$\int_0^\infty \sin(u)u^{-1/2}du=\sqrt{\pi/2}$ (insert $e^{-\epsilon u}$, apply the Gamma integral and let $\epsilon$ decrease to zero by the uniform Dirichlet tail bound).

Since $\sigma\le2$, integrate first over its levels $0<y<2$ and use the lag restriction. The integral of $h^{-3/2}$ from $A$ to infinity is $2/\sqrt A$, giving
$$
       2\sqrt{2\pi}\le\frac4{\sqrt{g(t)}}
                        \int_0^2 \sqrt{y F(ty)}\,dy .
$$

\newpage

# 10. A uniform positive coefficient

Put $y_0=N^{-1/4}/\log N$ for $N\ge2$. From ordinary variation and stationarity,
$$
 F(ty)\le F(0)=\sqrt{2/\pi}\left(\sum k^2 v_k\right)^{1/2}
      \le N^{3/4}.
$$
The last inequality uses $S=1$. Hence the integral in Section 9 below $y_0$ is at most $(2/3)(\log N)^{-3/2}$. Above it, Cauchy–Schwarz gives
$$
 \int_{y_0}^2\sqrt{yF(ty)}\,dy
       \le\left(\log(2/y_0)\int_0^\infty y^2 F(ty)\,dy\right)^{1/2}
       =\left(\frac{D(v)\log(2/y_0)}{6Tt^3}\right)^{1/2}.
$$
Combine and use $\log(2/y_0)/\log N\to1/4$. Uniformity of the small-level bound permits the infimum at each $N$, so
$$
       K\ \ge\ \frac{3\pi^2}{16}t^3g(t),\qquad
 g(t)=\sqrt{2/\pi}\,e^{-t^2/2}-t\,\operatorname{erfc}(t/\sqrt2).
$$
At $t=7/5$ the right side exceeds $0.3723$. The code encloses this value and the upper estimate of Section 6 with 128-bit real balls and checks strict decimal inequalities. Independent numerical integration and a cumulant calculation give the same constants.

The lag bound uses one equally spaced partition at a time, potentially far from the best partition. The geometric upper bound allows the largest cycles from all tones to combine as if ideally aligned. Neither relaxation is assumed sharp. These two losses matter for determining $K$.

\newpage

# 11. A benchmark with every harmonic present

For comparison take the **unnormalized** weights $v_k=k^{-3/2}$ for $1\le k\le N$. Denote the process by $Y_N$ and its expected damage by $D_N^*$. Write $B$ for standard fractional Brownian motion with increment variance $|t-s|^{1/2}$ and $B(0)=0$. Let
$$
       \gamma=\lim_{L\to\infty}L^{-1}\mathbb E
                         \operatorname{TV}^1(B,[0,L])
$$
where $\operatorname{TV}^c$ is the supremum of sums of threshold excesses on ordinary interval partitions including the two endpoints. This is the $H=1/4$ constant of [5,6]. We show
$$
       \lim_{N\to\infty}\frac{(\log N)D_N^*}{128S(v)^2}
                         = \frac{3\pi^2}{16}\gamma.
$$
The normalization $S(v)=\sum_{k=1}^N k^{-1}\sim\log N$ gives asymptotically equal contributions per logarithmic frequency interval.

### Opening the circle and joining intervals

For a periodic path one always has
$$
  \operatorname{TV}^c(x,[0,T])\le V_c(x)
                \le \operatorname{TV}^c(x,[0,T])+c .
$$
The first inequality follows by identifying the endpoints, the second by splitting the edge crossing the cut. Indeed breaking one increment into two decreases the sum of positive excesses by at most $c$. Likewise joining two intervals gives at least the sum of their truncated variations and at most that sum plus $c$.

These observations prove existence of $\gamma$ as well. Expected interval variation is superadditive by stationary increments; expected variation plus one is subadditive. For any fixed block length $L$, taking many full blocks and a leftover gives liminf and limsup bracketed by $\mathbb E\operatorname{TV}^1(B,[0,L])/L$ and that quantity plus $1/L$. Finiteness on bounded intervals follows below. Positivity follows from the single-increment test.

\newpage

# 12. The local Gaussian process

For $c>0$, consider
$$
       Z_{N,c}(t)=c^{-1}(Y_N(c^4t)-Y_N(0)).
$$
On any fixed bounded interval this process converges in law in the uniform topology to $\sqrt{\kappa} B$ when $c\to0$ and $Nc^4\to\infty$, where $\kappa=2\sqrt{2\pi}$. Indeed at lag $h$ its increment variance is
$$
      2c^4\sum_{k=1}^N
       \frac{1-\cos(kc^4h)}{(kc^4)^{3/2}}
       \ \longrightarrow\
      2\int_0^\infty\frac{1-\cos(uh)}{u^{3/2}}\,du
       =\kappa |h|^{1/2}.
$$
Dominate the two tails of this Riemann sum by constants times $u^{1/2}h^2$ and $u^{-3/2}$. Splitting the original series at $k\sim1/|c^4h|$ also gives a uniform bound $C|h|^{1/2}$, valid even if the split is below the first frequency. Pinned Gaussian covariances are determined by increment variances.

### Regularity and expected variation

On any fixed interval the $1/8$-Hölder seminorms have uniformly bounded moments of every finite order. In fact, at dyadic mesh level $j$ the $L^p$ norm of the largest adjacent increment is at most $C_p 2^{-j/4+j/p}$ by summing $p$th moments. For $p>8$ the sum over $j$ after multiplication by $2^{j/8}$ is finite. This sum controls the seminorm: approximate two endpoints on the dyadic grid at their separation scale and telescope the successive refinements. This proves tightness and the same bounds for $B$ and for $Y_N$ on a fixed interval.

If the seminorm is $H_*$, then on a length $L$ interval
$$
        \operatorname{TV}^d(x)\le L H_*^8 d^{-7}.
$$
Indeed $(|z|-d)_+\le |z|^8/d^7$. Thus unit-threshold variations are uniformly integrable. They are continuous in the uniform topology: path perturbations of size $\epsilon$ are bounded by moving the threshold in both directions by $2\epsilon$, and variation as a function of positive threshold is finite and convex for a continuous path (uniform continuity bounds the number of paying increments). This gives convergence of their expectations.

\newpage

# 13. Extracting the benchmark coefficient

For $0<c\le1$ set $F_N(c)=T^{-1}\mathbb E V_c(Y_N)$. Opening the circle as in Section 11 gives
$$
       c^3 F_N(c)=
       \frac{\mathbb E\operatorname{TV}^1(Z_{N,c},[0,T/c^4])}{T/c^4}
              +O(c^4).
$$
Split the interval on the right into blocks of fixed length $L$. The leftover is bounded in expectation by one more block by stationary increments. For $c\to0$, $Nc^4\to\infty$, Section 12 bounds the liminf and limsup by the length-$L$ rate of $\sqrt{\kappa} B$ and that rate plus $1/L$. Letting $L\to\infty$ and using $\sqrt{\kappa} B(t)\overset{\rm law}=B(\kappa^2 t)$ as processes proves
$$
                  c^3 F_N(c)\longrightarrow\kappa^2\gamma .
$$
Using $L=1$ also bounds the left side uniformly over $0<c\le1$ and all $N$.

The damage integral below $c=N^{-1/4}$ contributes only $O(1)$ since $F_N(0)=O(N^{3/4})$ directly from $\sum_{k\le N} k^{1/2}$. Above one, apply Section 12 on the original period, treating also the closing edge by the periodic Hölder bound (split at zero, increasing the seminorm by at most two). This gives $F_N(c)\le C c^{-7}$, again an integrable contribution after weighting by $c^2$.

For the middle integral use $c=N^{-u/4}$. Dominated convergence on $0<u<1$ now gives
$$
 \frac{D_N^*}{\log N}\longrightarrow
               \frac{6T}{4}\kappa^2\gamma=24\pi^2\gamma .
$$
Dividing by 128 and restoring the normalization gives Section 11. A comparison of this coefficient with that of any particular sparse family would not settle the unrestricted infimum.

\newpage

# 14. What covariance matching cannot decide

The main optimization keeps Gaussianity. To see why this matters, we construct two non-Gaussian stationary processes with the same covariance and one-point distributions, but with expected fourth-power damages strictly below and above that of the corresponding Gaussian. This is a separate result. Both have marginal kurtosis above three.

Let $G_j$ denote independent standard Gaussian tones at frequencies $j$ as in Section 1, each with pointwise variance one. Take
$$
                  X=G_1+\sqrt\epsilon\, G_3,\qquad 0<\epsilon<1 .
$$
Let $J$ be independent, with probabilities $1/(1+\epsilon),\epsilon/(1+\epsilon)$ at $1,3$. Form $Y=\sqrt{1+\epsilon}\,G_J$. Both processes are stationary with covariance $\cos h+\epsilon\cos(3h)$ and identical single-time normal laws. The damage of the mixture before a further random rescaling has expectation
$$
                 128(1+\epsilon)(1+3\epsilon).
$$
Use $S_*$ independent, positive, with $S_*^2=1\pm\sqrt\epsilon$ equally likely. Then $S_*Y$ and $S_*X$ have the same covariance as $X$ and the same marginal law as each other, a two-variance normal mixture of kurtosis $3(1+\epsilon)$. Their mean damages multiply by $1+\epsilon$ relative to $Y$ and $X$, respectively. In particular $S_*X$ is strictly more damaging than $X$, whereas the mean damage of $S_*Y$ is
$$
                  128+640\epsilon+O(\epsilon^2).
$$
We show next that this is strictly **less** than the Gaussian mean damage for all sufficiently small positive $\epsilon$. These mixtures choose globally random amplitudes or frequencies for a record. We make no assumption that they are ergodic or that they model a turbine controller or local bursts in a real wind field.

\newpage

# 15. A shifted crest

Condition on the fundamental and move its crest to zero. Its amplitude $R$ is Rayleigh. The conditioned history is
$$
     x(t)=R\cos t+h(U\cos 3t+V\sin 3t),\qquad h=\sqrt\epsilon ,
$$
where $U,V$ remain independent standard normals by rotation invariance. The trace is antiperiodic over a half-period, so its span is at least $2|x(t)|$ for any $t$. Its damage includes the full span to the fourth power by Section 3.

For fixed $R>0$, evaluate at $\theta=3hV/R$. Then
$$
 x(\theta)=R+hU+\frac{9h^2V^2}{2R}+O_{R,U,V}(h^3).
$$
The conditional expectation of $16x(\theta)^4$ has zero linear coefficient and quadratic coefficient
$$
         \mathbb E_{U,V}(96R^2 U^2+288R^2 V^2)=384R^2 .
$$
Interchanging derivatives through order two and expectation at fixed $R$ is valid since for bounded $h$ the trigonometric functions and their derivatives in the angle are bounded and the remaining factors admit polynomial Gaussian majorants. There is **no** uniform Taylor remainder asserted as $R\downarrow0$.

Let $d_R(h)$ be the conditional expected damage. It is at least $16R^4$ for every $h$, by taking the crest at zero and using Jensen on $16(R+hU)^4$. Hence the differences divided by $h^2$ are nonnegative before averaging over $R$. Fatou and the shifted-crest estimate give
$$
   \liminf_{h\to0}\frac{\mathbb E_R d_R(h)-128}{h^2}
                 \ge384\,\mathbb E R^2=768 .
$$
Since $768>640$, the claimed strict order follows. This also illustrates why a convex damage functional in the time history does not impose a universal sign on the change caused by a covariance-preserving mixture.

\newpage

# 16. Verification and limitations

### Counting and constants

* **verify.py** computes the constants in Sections 6 and 10 by real ball arithmetic. It separately exhausts length-seven words on four levels up to cyclic shifts, including ties, constant traces and repeated extrema. It compares shortest-edge elimination to the maximum over cyclic subsequences at seven thresholds. At positive edge differences of these integer words the excess functions can change slope; checking all half-unit thresholds through three gives direct controls at and between the breakpoints. It checks reversal, repetition and rotation.
* **cycles.cpp** uses a turning-point stack beginning and ending at a global maximum. It is used for the diagnostics alone. **audit.py** checks the stack against the independent shortest-pair routine on all 65536 length-eight words on four levels and 3600 additional integer records. It checks every prefix bound for 1200 sums, evaluates the comb moment via cumulants and the Gaussian tail by quadrature, and differentiates the shifted-crest example symbolically.
* **figure.py** uses 240 independent realizations per case, with 16 samples per fastest cycle. The accompanying output lists the estimated normalized damage, its empirical standard error and the mean discrepancy versus keeping every second grid point. That discrepancy is not a continuous-time error bound. The rigorous inequalities are independent of the stack and simulations.

### Scope of an answer

The single-moment estimate is an engineering approximation. Its error in the adversarial class here is not an assessment of a particular field spectrum or a design code. Integer frequency cutoffs, ensemble expectations, continuous-time cycles, the center frequency units and the natural logarithm all matter for the coefficient. In particular a finite maximization over one, two or three spectral lines cannot certify an upper bound on worst overprediction without a reduction valid for every admissible spectrum.

A constructive upper bound for $K$ can use any sequence of cutoffs tending to infinity, since we proved convergence. A lower bound needs uniform control of spectra, including changing supports and arbitrarily small nonzero weights. The scripts do not claim either a sharp optimizer or a ten-percent enclosure.

\newpage

# 17. Sources

1. L. D. Lutes and C. E. Larsen, [Improved spectral method for variable amplitude fatigue prediction](https://doi.org/10.1061/%28ASCE%290733-9445%281990%29116%3A4%281149%29), *J. Struct. Eng.* **116** (1990), 1149–1164; C. E. Larsen and L. D. Lutes, [Predicting the fatigue life of offshore structures by the single-moment spectral method](https://doi.org/10.1016/0266-8920%2891%2990023-W), 1991. Original method, identified through [2] and bibliographic records.
2. A. Zorman, J. Slavič and M. Boltežar, [Vibration fatigue by spectral methods — A review with open-source support](https://doi.org/10.1016/j.ymssp.2023.110149), *Mech. Syst. Signal Process.* **190** (2023), 110149, Eqs. (82)–(84). See also the [FLife implementation](https://github.com/ladisk/FLife/blob/e4e243f3f29078be8e7702eca65accd08c769b2e/FLife/freq_domain/single_moment.py). We use the formula with exponent four, angular frequencies, a period of $2\pi$ and damage in full ranges.
3. J. Friedrich, J. Lengyel, A. Syed and J. Mann, [Intermittency of turbulent inflow persists in short-lived wind turbine load extremes](https://arxiv.org/pdf/2612.08391v1), December 2026, Eqs. (1)–(2). Motivation for matched spectra and fourth-power steel damage; those simulations modify the inflow, whereas we prescribe the scalar load.
4. M. Olagnon and Z. Guédé, [Rainflow fatigue analysis for loads with multimodal power spectral densities](https://doi.org/10.1016/j.marstruc.2007.12.004), [open manuscript](https://archimer.ifremer.fr/doc/2008/publication-4197.pdf), especially Sections 2–3. Different frequency separation assumptions and estimates. For related path convexity see Y. Shi et al., [A convex cycle-based degradation model](https://arxiv.org/pdf/1703.07968v2), Appendix; we prove the periodic identities used here.
5. W. M. Bednorz and R. M. Łochowski, [Concentration of the truncated variation of fractional Brownian motions of any Hurst index, their $1/H$-variations and local times](https://arxiv.org/pdf/2512.14021v1), 2025, Corollary 2.1.
6. W. M. Bednorz and R. M. Łochowski, [Comparison of fractional Brownian variation constants](https://arxiv.org/pdf/2610.38894v1), October 2026, Eq. (1) and Theorem 1. We use the normalization in (1); no strict comparison theorem is needed for our bounds.

The extremal approximation problem is newly proposed. The bounds and examples are for review.
