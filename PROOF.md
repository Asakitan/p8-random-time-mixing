# Exact uniform average mixing on the eight-site quantum spin chain

**Byline:** Chain.Ren · Independent research

**Version:** [proof-v1.0.0](https://github.com/Asakitan/p8-random-time-mixing/releases/tag/proof-v1.0.0) · version date: 2026-11-26 (Australia/Sydney); see the release for the actual publication timestamp.

OpenAI Codex provided substantive assistance with the proof and reproducibility materials. No institutional endorsement, peer review, or verified worldwide priority is claimed.

**Theorem.** Let $A$ be the adjacency matrix of the path $P_8$, with unit edge coupling and $\hbar=1$, and $M(t)_{ij}=|(e^{itA})_{ij}|^2$. There is a probability law supported on the following **actual readout times**:
$
 0,\ 1,\ 3/2,\ 5/2,\ 3,\ 4,\ 9/2,\ 6,\ 13/2,\ 15/2,\ 8,\ 19/2,\ 10,\ 11,\ 23/2,\ 15,\ 31/2
$
such that $\mathbb E[M(t)]=J/8$, with $J$ the all-ones matrix. All seventeen probabilities are strictly positive. This is one law for every starting site, not eight individually tuned laws. It asserts neither instantaneous uniform mixing nor uniformity under the long-time Cesàro average.

**Open record.** [Kang (2026), theorem and Outlook](https://arxiv.org/html/2609.14463v1) proves existence for $q=N+1$ a power of two, a prime or twice a prime, and nonexistence for $15\mid q,\ 21\mid q$, or $6\mid q,\ N\ge11$. The preprint explicitly leaves moduli outside these families unresolved in that work. For $N\ge2$ the first such modulus is $q=9$. This is a consequence of the published statement, not a direct quotation identifying $P_8$ by name. Searches through 2026-11-26 using “eight-site”, “P8”, “randomly timed chain”, “uniform average mixing” and “q=9” found no prior answer specific to this case. This bounded search is not a worldwide priority determination. The uniform mixing of a *cycle* at a single time, normalized-Laplacian dynamics, and discrete-time walks are different problems.

## 1. From eight transition distributions to sixteen cosine moments

The eigenvalues of $A$ are $\theta_r=2\cos(r\pi/9)$ and an orthonormal eigenvector has entries $u_r(k)=\sqrt{2/9}\sin(rk\pi/9)$, $1\le r,k\le8$. Put $E_r=u_ru_r^\top$. Write $R$ for reversal of the eight sites and $\circ$ for entrywise product. We use the sufficient moments
$
 y_{rs}=\mathbb E\cos((\theta_r-\theta_s)t)
  =\begin{cases}-1/8,&r\ne s,\ r\equiv s\pmod2,\\0,&r\not\equiv s\pmod2.\end{cases}       \tag{1}
$
These are Kang's forced coherences, but sufficiency has a short independent check. Let $D_0=\sum_r E_r\circ E_r$. The sine formula gives $D_0=(2J+I+R)/18$: expand the two sine squares at entries $i,j$ and use $\sum_{r=1}^8\cos(2\pi kr/9)=9[9\mid k]-1$. Also $\sum_{r\ \mathrm{odd}}E_r=(I+R)/2,\ \sum_{r\ \mathrm{even}}E_r=(I-R)/2$, by the parity of each sine eigenvector. Thus $\sum_{r\equiv s\bmod2} E_r\circ E_s=(I+R)/2$. Expanding the transition probabilities and substituting (1) gives
$
 \mathbb E[M(t)]=D_0-\tfrac18\big((I+R)/2-D_0\big)=J/8 .
$

Set $x=2\cos(2\pi/9)$ and $y=x^2-2=2\cos(4\pi/9)$. The triple $(x,y,1)$ is rationally independent because $x^3-3x+1=0$ is irreducible over the rationals (rational-root test). The identity $2\cos(\pi/9)=x+y$, the value $\theta_3=1$, and the mirror symmetries now give $\theta_r=v_r\cdot(x,y,1)$ with
$
 v_r=(1,1,0),(1,0,0),(0,0,1),(0,1,0),
 (0,-1,0),(0,0,-1),(-1,0,0),(-1,-1,0).
$
Let $W$ be the set of the 28 pairwise differences modulo sign, represented by the lexicographically smaller of the two signs; duplicates collapse to 16 elements. For each $w=v_r-v_s$ up to sign, set $d_w=-1/8$ for equal index parity and 0 otherwise. The verifier checks consistent parity for every duplicate. A change in row order has no effect when applied to the matrix and target together.

## 2. The actual law and the positivity certificate

Let $t_j$ be the listed half-integers in increasing order, and let $B$ be the $17\times17$ real matrix with top row 1 and other entries $B_{wj}=\cos((w\cdot(x,y,1))t_j)$. The exact probabilities are
$
       p=B^{-1}(1,(d_w)_{w\in W})^\top .                           \tag{2}
$
A formula using the inverse of an explicitly defined real matrix is an exact specification of the law; decimals are not substituted for $p$ in the theorem. Invertibility and positivity are established as follows.

1. The only root of $X^3-3X+1$ above 1 lies in $[3/2,8/5]$; this is $x$. Sixty rational bisections give a rational midpoint $\hat x$ with error below $10^{-18}$. For $\hat y=\hat x^2-2$, $|y-\hat y|<(16/5)10^{-18}$. Since the first two coefficients of each gap have absolute value at most 2 and $0\le t_j<16$, the resulting cosine argument has error below $2\cdot10^{-16}$.
2. For the rational surrogate argument $z$, $|z/64|\le1$. Compute the degree-15 Taylor polynomial of $\cos(z/64)$ (last nonzero term has degree 14), then apply $u\mapsto 2u^2-1$ six times. At each of the seven steps round down to a grid of mesh $10^{-13}$ and clip to $[-1,1]$. The Taylor remainder is at most $1/16!$; clipping cannot increase error from the true cosine, and each doubling is 4-Lipschitz on $[-1,1]$. Including the error in $z$, each entry of the resulting rational matrix $B_0$ differs from $B$ by at most
$
 e=2\cdot10^{-16}+4^6(1/16!+10^{-13})+10^{-13}\sum_{i=0}^5 4^i <10^{-8}.
$
The first row is exact.
3. By exact rational elimination the verifier finds $T=B_0^{-1}$, $\|T\|_\infty<7$, and for $p_0=T(1,d)^\top$, $\min_j p_{0,j}>9/1000,\ \|p_0\|_\infty<1$. Here the matrix infinity norm is maximum absolute row sum. With $k=17e\|T\|_\infty<1$, $B=B_0(I+T(B-B_0))$ is invertible. The Neumann-series bound gives
$
 \|p-p_0\|_\infty\le k\|p_0\|_\infty/(1-k)<10^{-5}.
$
Thus the probabilities in (2) are all positive; their sum is 1 by the first equation. The remaining equations are precisely (1), proving the theorem.

Run the accompanying standard-library Python verifier as $\texttt{python -B verify.py}$. It constructs all frequencies, obtains the rational error bound, inverts the surrogate exactly with fractions and checks the strict inequalities. No tolerance-dependent optimizer is used to verify the theorem. An optimizer was used only to find the proposed list of times.

## 3. A smaller rational certificate for existence alone

For an independent proof not requiring real-argument cosine evaluation, use the phase grid $g\in(\mathbb Z/6\mathbb Z)^3$, in units of $2\pi/6$. Give every point mass $5/1728$. Add $1/24$ at each of $(0,3,0),(3,0,0),(3,3,0)$, and $1/12$ at each of $(1,1,2),(1,4,2),(2,5,4)$. The mass sums to 1. The table $2\cos(2\pi j/6)=(2,1,-1,-2,-1,1)_j$ verifies with integers that the sixteen averages of $\cos(2\pi w\cdot g/6)$ equal $d_w$; the accompanying script checks every one.

These are torus samples, **not directly physical times**. Here is why they also prove existence on the time axis. Modulo 6 the sixteen characters are all nonzero, distinct up to sign, and none is self-inverse, as checked from $W$. By character orthogonality their real parts and the constant function are linearly independent on the grid. Therefore the moment vectors span a full 16-dimensional affine hull. Since every grid point has positive mass, the target is in the interior of their convex hull: any supporting hyperplane at the target would have to contain every vertex, contradicting that full affine hull.

By rational independence of $(x,y,1)$, Kronecker's theorem makes the nonnegative real-time phase orbit dense in the three-torus. Choose one actual time approximating each of the finitely many grid points. To see why the approximation can preserve **exact membership**, take a closed ball of radius $\eta>0$ around the target inside the grid hull. In every unit direction the support value exceeds the target's projection by at least $\eta$. Perturbing every grid moment vector by Euclidean distance $<\eta/2$ preserves strict support margins in every direction. The separating hyperplane theorem places the target inside the new convex hull of actual-time vectors. Carathéodory's theorem then requires at most 17 time atoms. Section 2 specifies an actual choice of 17 atoms and certifies their probabilities independently.

**Limits.** This settles exactly the $N=8,\ q=9$ case, not all the moduli omitted in Kang's result. The number of atoms and the maximum readout time are upper bounds, not claimed optimal. The theorem is mathematical; no physical experiment is reported.
