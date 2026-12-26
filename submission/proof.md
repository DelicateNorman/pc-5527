---
title: "Inverse-length absorption and centering effects in tilted electronic chains"
author: "Xinglang Zhang and Zhiqing Cui"
date: "Physics Commons PC-5527"
---

# Answer and convention

For the pulse in [PC-5527](https://openrsi.foundation/openrsi-physics/commons/p/PC-005527/), increasing the projected length does **not** in general restore the energy predicted by a dipole field fixed at the center. Two distinctions matter.

* In a complete multipolar transformation of the transverse bound-electron chain below, the limiting absorption samples the **lattice dispersion** at the incident phase advance per cell. The dispersion correction is quadratic in that phase advance. There is a second contribution from averaging the carrier phase across the sample. It survives at fixed pulse parameters, and can be large for short pulses. It cancels if the same carrier phase average is made in the dipole prediction.
* Dora et al. [1, Eqs. (1)–(2)] use the electric polarization interaction along rays from a common origin and state that they omit magnetic interactions. With precisely that electric-only interaction including its full spatial dependence, the same chain instead has absorbed energy per cell asymptotic to a positive constant divided by the number of cells. We calculate the constant. We also prove this order of decay in an open, dispersive two-band hopping model at every fixed nonzero pulse strength. Its leading coefficient can depend on chain parity even at arbitrarily small fixed phase advance per site.

**Scope relative to [Qian, #9187](https://github.com/OpenRSI-Foundation/physics-commons/issues/9187).** The complete-transformation oscillator result overlaps the [pinned derivation](https://github.com/QingyunQian/OpenProblemHunter/blob/fe3b6b2e41baacb21c36dc58cf78f2ef10ee73b5/problems/PC-005527-solution/proof.md) of that submission. We obtained this comparison independently and retain it to identify the role of the residual vector potential. The results added here concern the electric-only polarization rays, in particular (8) and the all-strength hopping theorem (11)–(12).

These are predictions for specified Hamiltonians. They do not claim a quantitative result for the trans-polyacetylene model of [1]. We exhibit both conventions because for very long samples the terms omitted in the common-origin electric-only convention need not be uniformly small.

# Tilted chain and exact energy

Choose a unit cell spacing $a$ along a line in the $yz$ plane, with projected spacing $b=a\sin\vartheta>0$ on the propagation axis $y$. The field is polarized along $x$. With $N$ cells write
$$
 m_j=j-(N-1)/2,\quad y_j=bm_j,\quad
 q=kb,\quad L_y=Nb,\quad Q=Nq=2\pi L_y/\lambda,\quad 0<q<\pi ,
$$
where $0\le j<N$ and the sample ends are half a cell beyond the end centers. We set $t_0=0$ by time translation. Use the prescribed external field
$$
 E_x(y,t)=E_0 e^{-t^2/\sigma^2}\operatorname{Re}e^{i(ky-\omega t)} .
$$
The envelope is simultaneous at all cells as in the question. Replacing it by a fully retarded envelope changes the phase calculation.

**Electronic model.** Each cell has a clamped compensating charge and a bound electron of mass $m$ and charge $e_c=-e$ restricted to the line along $x$ through its center. The electronic displacements $x_j$ interact between neighboring cells. The periodic Hamiltonian restricted to an open segment is
$$
 H_0=\sum_{j=0}^{N-1}\left[\frac{p_j^2}{2m}
          +\frac{m\Omega_0^2}{2}x_j^2\right]
         +\frac{m\kappa}{2}\sum_{j=0}^{N-2}(x_{j+1}-x_j)^2 ,
 \qquad \Omega_0>0,\quad \kappa>0 .                                  \tag{1}
$$
This is a coupled bound-electron model, with no electron transfer between the cells. Start in the ground state or a thermal state. Measure the increase in mechanical electronic energy after the pulse. Let $D$ be the matrix of squared frequencies in (1), a constant plus the free-end path Laplacian times $\kappa$.

**Spatial coupling.** Write the force as $e_c E_0 e^{-t^2/\sigma^2}\operatorname{Re}(w_j e^{-i\omega t})$. We compare
$$
 \begin{aligned}
 w_j^{\rm dip}&=1,\\
 w_j^{\rm full}&=e^{iqm_j},\\
 w_j^{\rm el}&=\int_0^1 e^{iuqm_j}du
          =e^{iqm_j/2}\operatorname{sinc}(qm_j/2),\qquad
          \operatorname{sinc} t=\sin(t)/t .
 \end{aligned}                                                       \tag{2}
$$
Values at zero are by continuity. To check these assignments, choose $A_x(y,t)$ with $-\partial_t A_x=E_x$ and zero scalar potential. The electric term of the common-origin Power–Zienau–Woolley (PZW) transformation is
$-e_c x_j\bar E_j$, with $\bar E_j=\int_0^1E_x(uy_j,t)du$. This follows also by inserting the charge position into [1, (1)–(2)]. The fixed compensating charge has zero $x$ coordinate. The electric-only prescription gives $w^{\rm el}$ without any Taylor truncation.

For the complete transformation write $\bar A_j=\int_0^1 A_x(uy_j,t)du$. The gauge function restricted to that electron's line is $-x_j\bar A_j$. It takes the velocity-gauge kinetic term $[p_j-e_c A_x(y_j,t)]^2/(2m)$ to
$$
 \frac{[p_j-e_c(A_x(y_j,t)-\bar A_j)]^2}{2m}
$$
and adds the scalar interaction $-e_c x_j\bar E_j$. Differentiating the mechanical momentum gives the force
$e_c\bar E_j-e_c\partial_t[A_x(y_j,t)-\bar A_j]=e_c E_x(y_j,t)$.
Equivalently, transform separately about each clamped center. The transverse line then samples the same $y_j$ throughout, and there is no residual potential along the line. This gives $w^{\rm full}$ exactly for (1). The mechanical energy convention avoids any endpoint gauge ambiguity for a pulse of nonzero time integral. Both spatial prescriptions give $w^{\rm dip}$ when the incident field is replaced everywhere by its center value.

**Normal modes.** Define the energy unit $U_0=\pi(e E_0\sigma)^2/(8m)$ and write the absorbed energy per cell in units of $U_0$ as $\mathcal E_N(w)$. For squared frequency $z>0$ put
$$
 g_\mp(z)=e^{-\sigma^2(\sqrt z\mp\omega)^2/4},\qquad
 F_\pm(z)=(g_-(z)\pm g_+(z))^2,\qquad
 B=(F_++F_-)/2,\quad C=(F_+-F_-)/2 .
$$
Writing $u=\operatorname{Re}w,\ v=\operatorname{Im}w$, the exact answer for every length is
$$
 \mathcal E_N(w)=\frac1N\big[u^T F_+(D)u+v^T F_-(D)v\big].            \tag{3}
$$
Here $D$ has eigenvalues $z(\theta_l)=\Omega_0^2+4\kappa\sin^2(\theta_l/2)$ with $\theta_l=\pi l/N$, $0\le l<N$. The orthonormal eigenvectors have entries
$\sqrt{(2-\mathbf1_{l=0})/N}\cos[\theta_l(j+1/2)]$.
These formulas follow by substitution at interior and end sites. Each mode is a forced oscillator. The energy added is the squared modulus of its force Fourier integral at the mode frequency divided by $2m$, by the sine and cosine solution of the driven equation. This holds also quantum mechanically because the drive shifts the canonical variables by the classical solution and the initial means vanish. The two temporal quadratures have real and imaginary Fourier integrals proportional to $g_-+g_+$ and $i(g_--g_+)$, proving (3). In particular
$$
 \mathcal E_{\rm dip}=F_+(\Omega_0^2)=B(\Omega_0^2)+C(\Omega_0^2).
$$

# Crossover and the two limits

A simple finite-length estimate avoids even the mode sum. Write
$M=\max_{\pm,z}|F_\pm'(z)|$ on $[\Omega_0^2,\Omega_0^2+4\kappa]$. The spectral theorem and (1) give
$$
 \left|\mathcal E_N(w)-
 \frac1N\sum_j[F_+(\Omega_0^2)u_j^2+F_-(\Omega_0^2)v_j^2]\right|
 \le\frac{\kappa M}{N}\sum_{j=0}^{N-2}|w_{j+1}-w_j|^2 .             \tag{4}
$$
This is at most $\kappa M q^2$ for the complete model and $\kappa M q^2/4$ for the electric-only model, using (2). At fixed $Q=Nq$ as $q\to0$ the two limiting crossover curves are
$$
 \begin{aligned}
 \mathcal E^{\rm full}(Q)&=B(\Omega_0^2)+C(\Omega_0^2)\operatorname{sinc}Q,\\
 \mathcal E^{\rm el}(Q)&=\frac1Q\int_{-Q/2}^{Q/2}
 \left[
 F_+(\Omega_0^2)\left(\frac{\sin t}{t}\right)^2+
 F_-(\Omega_0^2)\left(\frac{1-\cos t}{t}\right)^2\right]dt .
 \end{aligned}                                                       \tag{5}
$$
Indeed the sums in (4) are midpoint rules of spacing $q$. Their error from replacing the sum by the average integral is bounded by $q^2\sup|f''|/24$ for the respective integrand $f$, whose derivatives are bounded globally by the exponential representations (2). Thus the additive error in (5) is $O(q^2)$ uniformly in $Q$. Both curves start at the center dipole value with error $O(Q^2)$.

**Complete transformation at fixed $q$.** In the actual sequence the wavelength, tilt and material are fixed. Then
$$
 \mathcal E_N^{\rm full}
   =B(z(q))+ C(z(q))\,\frac{\sin(Nq)}{N\sin q}
        +O(q/N).                                                      \tag{6}
$$
In particular the limiting full-minus-dipole error is
$$
 \boxed{\ B(z(q))-B(\Omega_0^2)-2e^{-\sigma^2(\Omega_0^2+\omega^2)/2}\ }. \tag{7}
$$
Only the first difference is necessarily $O((a/\lambda)^2)$ at fixed material and pulse. The last term is the finite-pulse phase effect. For a many-cycle near-resonant pulse it is exponentially small. If the carrier gets an additional common phase $\phi$, the $C$ term for the dipole field is multiplied by $\cos(2\phi)$, and the same factor multiplies the oscillatory term in (6) by symmetry. Averaging both protocols over $\phi$ leaves exactly the microscopic dispersion difference in the limit. At fixed phase the limits of small projected spacing and infinite length generally do not commute.

To prove (6), let $K_l^\pm$ be the Fourier coefficients of the even periodic functions $F_\pm(z(\theta))$. They are smooth and $\sum_l l^2 |K_l^\pm|<\infty$. The matrix $F_\pm(D)$ acts by convolution with this kernel after reflection of the input at $-1/2$ and $N-1/2$ and periodic extension of period $2N$. Indeed this agrees on every cosine eigenvector above. Compare the reflected extension of $w_j^{\rm full}$ with the unrestricted infinite plane wave. For shift $l$ they differ at at most $\min(N,|l|)$ of the output sites, and their pointwise difference is at most $2q|l|$ since each unit step of either extension costs at most $q$. Thus the per-cell quadratic form error for either component is at most $2q\sum_l l^2 |K_l^\pm|/N$. On the infinite plane wave the multiplier is exactly $F_\pm(z(q))$. The finite average of $\cos(2qm_j)$ is $\sin(Nq)/(N\sin q)$, proving (6).

**Electric-only rays at fixed $q$.** The result instead is
$$
 \boxed{\ \mathcal E_N^{\rm el}\sim
 \frac{2\pi}{Nq^2}\int_0^q B(z(\theta))\,d\theta\ }.                 \tag{8}
$$
To prove it consider either centered lattice $\mathbb Z$ or $\mathbb Z+1/2$ according to the parity of $N$. On that lattice the infinite input is
$w_m=q^{-1}\int_0^q e^{im\theta}d\theta$.
Its real and imaginary parts have Fourier functions $(\pi/q)\mathbf1_{[-q,q]}$ and $-i(\pi/q)\operatorname{sgn}(\theta)\mathbf1_{[-q,q]}$, using synthesis with $e^{im\theta}d\theta/(2\pi)$. The half-integer modes are also a complete orthonormal basis with this normalization. In particular both sequences are square summable, each of squared norm $\pi/q$.

For each component and each fixed convolution shift the finite reflected quadratic form sum tends to the infinite one. The finitely many affected boundary terms tend to zero by decay of the input, and truncation of the infinite sum converges by square summability. Each shifted sum is uniformly bounded by twice the squared infinite norm, since every reflected sample occurs at most twice in any $N$ successive indices. Absolute summability of $K_l^\pm$ gives convergence after summing over shifts. Parseval then gives (8) for both parities. The difference from the dipole energy tends to $-F_+(\Omega_0^2)$. The $1/N$ is a consequence of spatial averaging along the long polarization rays in this prescription.

# A two-band chain with hopping

We test the electric-only Hamiltonian of [1] also with mobile electrons. Work in $\hbar=1$ units and take the open single-particle tight-binding Hamiltonian
$$
 H_0=\begin{pmatrix}K&0\\0&-K\end{pmatrix},\qquad
 K=t_0'I+t_1 A_N,\quad 0<2|t_1|<t_0',
$$
where $A_N$ is the path adjacency. Write $k_\pm=t_0'\pm2|t_1|$. Initially fill the lower band and leave the upper band empty. The transverse position is $d\sigma_x$ on the two orbitals of each cell, and $Y=\operatorname{diag}(y_j)$ is identical in both bands. Equivalently the transverse position eigenorbitals lie at $\pm d$ and their bonding and antibonding combinations are the band basis. These coordinates commute. Inserting them into the common-origin electric interaction gives
$$
 V(t)=e d E_0 e^{-t^2/\sigma^2}
 \begin{pmatrix}0&D_w(t)\\D_w(t)&0\end{pmatrix},\qquad
 D_w(t)=\operatorname{diag}\operatorname{Re}(w_j e^{-i\omega t})
$$
with $w^{\rm el}$ or $w^{\rm dip}$ from (2). The filled band's initial transverse reference moment is zero. We analyze this explicitly specified electric-only coupling. No full vector-potential transformation of this hopping model is assumed.

Let $P$ be the interaction-picture single-particle pulse propagator from $-\infty$ to infinity. Write $B_N=P_{+-}$ and $C_N=P_{-+}$. Since the initial one-body density is the lower-band projector, the total gain $G_N$ and its bounds are
$$
 G_N=\operatorname{Tr}K(B_N B_N^\dagger+C_N C_N^\dagger),\qquad
 2 k_-\|B_N\|_{\rm HS}^2\le G_N\le2 k_+\|B_N\|_{\rm HS}^2 .             \tag{9}
$$
Indeed $I-P_{--}P_{--}^\dagger=C_N C_N^\dagger$ by unitarity and the two off-diagonal blocks have equal squared Hilbert-Schmidt norms by tracing the row and column identities. Put
$$
 M_0=e d |E_0|\sqrt\pi\,\sigma,\qquad
 b_*=\min_{2k_-\le\nu\le2k_+}
   [e^{-\sigma^2(\nu-\omega)^2/4}-e^{-\sigma^2(\nu+\omega)^2/4}]>0,
 \quad \ell=M_0 b_*/2-(\sinh M_0-M_0).
$$
For each fixed pulse with $\ell>0$ we have the all-length bounds
$$
 2k_-\ell^2\,\frac{\|w\|_2^2}{N}\le G_N/N\le
 2k_+\sinh^2 M_0\,\frac{\|w\|_2^2}{N}.                               \tag{10}
$$
In fact $\|D_w(t)\|\le1$ and $\|D_w(t)\|_{\rm HS}\le\|w\|_2$. In each odd-order Dyson term use one Hilbert-Schmidt factor, with operator norms elsewhere. The term is bounded by $\|w\|_2 M_0^j/j!$ and even orders do not enter the transition block. For the first order diagonalize $K$ by a real orthogonal matrix $O$. The entry with transition frequency $\nu$ receives, up to a common phase and sign, $M_0/2$ times
$$
 (g_-(\nu^2)+g_+(\nu^2))(O^T\operatorname{diag}(u)O)_{ij}
 +i(g_-(\nu^2)-g_+(\nu^2))(O^T\operatorname{diag}(v)O)_{ij}.
$$
The two real matrices occur in orthogonal quadratures. Summing entrywise squares bounds the first-order norm below by $M_0 b_*\|w\|_2/2$. Subtract the entire higher odd-order tail to get (10).

For $q\le1$, $\|w^{\rm el}\|_2^2$ is comparable to $\min(N,1/q)$ by the central cells with $|qm_j|\le1$ and the upper bounds $N,2\pi/q$. Hence the absorption per cell is of order $\min(1,1/(Nq))$, including at fixed nonzero drive strength. The dipole absorption per cell stays bounded below and converges. In fact the open sine transform gives its exact limit
$$
 \frac{1}{\pi}\int_0^\pi
 2k(\theta)\,|P_{+-}^{(2)}(k(\theta))|^2 d\theta,\qquad
 k(\theta)=t_0'+2t_1\cos\theta ,
$$
where $P^{(2)}$ is the two-level propagator with energies $\pm k(\theta)$ and uniform coupling. This is a Riemann sum limit by continuity of the convergent pulse series. Thus the discrepancy is not specific to harmonic response.

# All nonzero pulse strengths and the effect of centering

**Theorem.** Keep the two-band model with $0<2|t_1|<t_0'$, $0<q<\pi$, $\sigma,\omega>0$, and any finite $M_0>0$. Let $s=0$ for odd $N$ and $s=1/2$ for even $N$. For the common-origin electric-only drive,
$$
 G_N/N=\mathcal G_s/N+O(N^{-3/2}),\qquad 0<\mathcal G_s<\infty .       \tag{11}
$$
The uniform dipole gain per cell converges to the strictly positive two-level integral above. For each fixed $q$, however small, there are allowed parameters with $\mathcal G_0\ne\mathcal G_{1/2}$. The coefficient in (11) can therefore depend on whether a site or a bond lies at the center. Constants here are for fixed parameters. Equation (10) retains the advantage of explicit bounds at every length in its stated strength range.

## Infinite-volume coefficients

Use the infinite lattice $\mathbb Z+s$ with nearest-neighbor hopping and input $w_m=(e^{iqm}-1)/(iqm)$ with value one at zero. Let $B_s,C_s$ be the two transition blocks of the interaction-picture propagator on this lattice. Define
$$
 \mathcal G_s=\|K^{1/2}B_s\|_{\rm HS}^2+\|K^{1/2}C_s\|_{\rm HS}^2.
$$
This uses finite excitation energy without subtracting two infinite ground-state energies. The input belongs to $\ell^2$. The interaction-picture perturbation is integrable in Hilbert-Schmidt norm, so the Dyson expansion gives Hilbert-Schmidt transition blocks. Moreover its terms of order at least two sum in trace norm. Use the ideal inequality for two Hilbert-Schmidt factors and the operator norm for the rest, giving at order $j\ge2$ the bound $\|w\|_2^2 M_0^j/j!$.

Here is a rate for the finite-chain approximation. Cut the two hopping bonds at the ends of the centered segment and zero the drive outside. This gives exactly the finite dynamics inside, and no interaction-picture transition outside. The cut and uncut free Hamiltonians have norm at most $k_+$. On vectors supported in $|m|\le N/4$ their powers agree up to orders strictly below $L=\lfloor N/4\rfloor$. At time $t$, the difference of the free propagators on this subspace thus has norm at most
$$
 2\sum_{j\ge L}(k_+|t|)^j/j!\le 2^{1-L}e^{2k_+|t|}.
$$
For the central part of the interaction use this estimate on both sides of its conjugation, since the central diagonal perturbation has input and output supported there. For each tail use $\|w\mathbf1_{|m|>N/4}\|_2=O(N^{-1/2})$. The Gaussian envelope makes the difference of interaction-picture Hamiltonians $O(N^{-1/2})$ in time-integrated Hilbert-Schmidt norm. Duhamel's formula and unitarity give this same estimate for the transition blocks. In (9) we may use the infinite $K$ on the zero-extended finite blocks since its compression is exactly the open-chain matrix. The difference of squared norms is $O(N^{-1/2})$, proving the approximation in (11).

## Positivity at arbitrary strength

The first-order upper transition block cannot be trace class. Indeed, on matrices put $\mathcal T D=KD+DK$. With $u=\operatorname{Re} w$, $v=\operatorname{Im}w$, that block, apart from a common nonzero constant, is
$$
 h_+(\mathcal T)\operatorname{diag}(u)+i h_-(\mathcal T)\operatorname{diag}(v),\qquad
 h_\pm(z)=e^{-\sigma^2(z-\omega)^2/4}\pm e^{-\sigma^2(z+\omega)^2/4}.
$$
This follows by integrating $e^{itK}D e^{itK}$ against the two pulse quadratures. Both matrices before multiplication by $i$ have real entries. If their complex combination were trace class, entrywise conjugation would make each trace class.

The inverse of $h_-(\mathcal T)$ is bounded on both trace and Hilbert-Schmidt classes. In fact, writing $a_*=\sigma^2\omega/2$, it is
$$
 e^{\sigma^2(\mathcal T^2+\omega^2 I)/4}
 \sum_{j\ge0}e^{-(2j+1)a_*\mathcal T}.
$$
The series converges in either operator norm because $D\mapsto e^{-tK}D e^{-tK}$ has norm at most $e^{-2tk_-}$ for $t\ge0$. Multiplication by $h_-(\mathcal T)$ telescopes. But $v_m=(1-\cos qm)/(qm)$ on the positive half-lattice is not summable. The cosine contribution converges by bounded partial sums and the harmonic contribution diverges. Consequently $\operatorname{diag}(v)$ is not trace class. This proves the first-order claim. The higher terms, being trace class, cannot cancel it. Hence $B_s\ne0$, and $K\ge k_- I$ proves strict positivity.

For the uniform dipole pulse let $a(t)=ed E_0e^{-t^2/\sigma^2}\cos(\omega t)$ and consider the two-level transition amplitude as a function of the energy difference $\nu$. The odd Dyson terms have phase
$e^{i\nu(t_1-t_2+\cdots+t_{2r+1})}$ on $t_1>\cdots>t_{2r+1}$. Their sum is entire by integrable Gaussian domination on each compact set and the factorial bound. At $\nu=-iY$ take $Y=4\pi n/(\sigma^2\omega)$ for positive integers $n$. The first term has magnitude $M_0 e^{\sigma^2(Y^2-\omega^2)/4}$. Bound the first time integral in every higher term by $M_0 e^{\sigma^2Y^2/4}$. Drop all remaining ordering conditions except those within each pair $t_{2j}>t_{2j+1}$. Each pair then costs at most
$\|a\|_1\|a\|_\infty/Y$ by integrating the exponential of the negative time difference. Summing the geometric tail shows that it is smaller than the first term for sufficiently large $n$. Thus the amplitude is not identically zero. Its zeros cannot fill the nondegenerate energy interval sampled by the dispersive band. The dipole integral is strictly positive.

## Distinguishing the two centered lattices

Keep $q,\sigma,\omega$ fixed. Take $t_0'\downarrow0$ and $0<|t_1|/t_0'\to0$. Then $K/t_0'\to I$ in norm, and the interaction-picture perturbation converges in integrated Hilbert-Schmidt norm to the zero-free-Hamiltonian drive by dominated convergence. At each site the latter commutes with itself at all times. Thus, putting $A=M_0 e^{-\sigma^2\omega^2/4}$,
$$
 \lim\frac{\mathcal G_s}{2t_0'}
    =\sum_{m\in\mathbb Z+s}\sin^2(A\operatorname{sinc}(qm)).          \tag{12}
$$
Both sums define entire functions of $A$ by square summability and uniform convergence on compact sets. Their coefficients of $A^{2r}$, $r\ge1$, are the same nonzero Taylor multiplier times $\sum_m\operatorname{sinc}^{2r}(qm)$. As $r\to\infty$ these moments tend to one on the integer lattice and zero on the shifted lattice by dominated convergence. Hence the functions differ for all sufficiently small nonzero real $A$.

More precisely the first unequal coefficient occurs at $r=\lfloor\pi/q\rfloor+1$. The density $f_r$ of the sum of $2r$ independent uniforms on $[-q,q]$ is continuous, strictly positive inside $[-2rq,2rq]$ and zero at the endpoints, by convolution. Its Fourier transform is $\operatorname{sinc}^{2r}(qm)$ at frequency $m$. Periodize $e^{isx} f_r(x)$ with period $2\pi$ and evaluate its absolutely convergent Fourier series at zero. This gives the moment as $2\pi\sum_j e^{2\pi i sj} f_r(2\pi j)$. At smaller orders only $j=0$ contributes. At the stated order $2\pi<2rq<4\pi$, so the difference equals $8\pi f_r(2\pi)>0$. Having fixed a strength with distinct limits in (12), take sufficiently small positive $t_0'$ and nonzero hopping as above. This gives the asserted difference at fixed allowed parameters, without requiring a discrepancy visible at machine precision for small $q$.

# Numerical example

Use $\vartheta=\pi/6$, $a/\lambda=1/50$, hence $q=\pi/50$, and time units with $\omega=\Omega_0=\sigma=1$, $\kappa=0.2$. For the oscillator, (3) gives the following gains per cell in units $U_0$. The center dipole value is $1.871094$ at every length.

| $N$ | $L_y/\lambda$ | Complete PZW | Electric-only rays |
|---:|---:|---:|---:|
| 1 | 0.01 | 1.871094 | 1.871094 |
| 10 | 0.1 | 1.824231 | 1.854197 |
| 25 | 0.25 | 1.604124 | 1.768478 |
| 50 | 0.5 | 1.135237 | 1.512100 |
| 75 | 0.75 | 0.978933 | 1.216301 |
| 100 | 1 | 1.135226 | 0.973387 |
| 200 | 2 | 1.135227 | 0.529822 |
| $\infty$ | $\infty$ | 1.135228 | 0 |

Here $N\mathcal E_N^{\rm el}\to113.529967$. The complete bulk error is about $-0.735866$, of which $-2e^{-1}$ is the phase effect. Under carrier phase averaging the discrepancy falls to about $-0.000107$. We chose a short pulse to make the difference visible. The same expressions apply to long pulses. For the hopping example take $t_0'=0.5$, $t_1=0.05$, $M_0=0.2$ and the same pulse timing. The transition interval is $[0.8,1.2]$, giving $b_*\ge e^{-0.01}-e^{-0.81}$ and $\ell>0.053$.

The accompanying ball arithmetic verifies the rounded table, both bulk constants and the hopping lower bound. Independent checks integrate coupled coordinate equations, canonical momenta with the residual vector potential, and the occupied orbitals in real time. A separate cosine transform at up to 50,001 sites checks both limits. The asymptotic claims use (3)–(10), independently of the simulations.

The additional checks use rational uniform-convolution densities for the first unequal moments. For example at $q=\pi/50$ the first unequal power of $A$ in (12) is 102. The strong-field diagnostic deliberately uses a large phase step $0.9\pi$ outside the small-step example, so finite-size differences are easier to resolve. Its finite-chain results do not prove limiting parity dependence.

# Source and scope

[1] R. Dora, R. Korol, V. Tiwari, R. Chourasiya and I. Franco, [Light-Matter Interactions Beyond the Electric Dipole Approximation in Extended Systems Without Multipole Expansion](https://arxiv.org/abs/2603.10271v2), especially Eqs. (1), (2), (21), (22), Fig. 6 and the discussion of the finite-to-bulk crossover.

The [Physics Commons question](https://openrsi.foundation/openrsi-physics/commons/p/PC-005527/) fixes the pulse envelope and asks for a specified model. Our results distinguish changing the starting point of electric polarization rays with the corresponding residual vector term retained from omitting that term. They concern post-pulse energy and make no inference about harmonic spectra or other choices of illumination.
