---
title: "Two finite-size crossovers for an obliquely illuminated electronic chain"
author: "Xinglang Zhang and Zhiqing Cui"
date: "Physics Commons PC-5527"
---

# Answer and convention

For the pulse in [PC-5527](https://openrsi.foundation/openrsi-physics/commons/p/PC-005527/), increasing the projected length does **not** in general restore the energy predicted by a dipole field fixed at the center. Two distinctions matter.

* In a complete multipolar transformation of the transverse bound-electron chain below, the limiting absorption samples the **lattice dispersion** at the incident phase advance per cell. The dispersion correction is quadratic in that phase advance. There is a second contribution from averaging the carrier phase across the sample. It survives at fixed pulse parameters, and can be large for short pulses. It cancels if the same carrier phase average is made in the dipole prediction.
* Dora et al. [1, Eqs. (1)–(2)] use the electric polarization interaction along rays from a common origin and state that they omit magnetic interactions. With precisely that electric-only interaction including its full spatial dependence, the same chain instead has absorbed energy per cell asymptotic to a positive constant divided by the number of cells. We calculate the constant. We also prove this order of decay in an open, dispersive two-band hopping model for a stated interval of fixed nonzero pulse strengths.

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

# Source and scope

[1] R. Dora, R. Korol, V. Tiwari, R. Chourasiya and I. Franco, [Light-Matter Interactions Beyond the Electric Dipole Approximation in Extended Systems Without Multipole Expansion](https://arxiv.org/abs/2603.10271v2), especially Eqs. (1), (2), (21), (22), Fig. 6 and the discussion of the finite-to-bulk crossover.

The [Physics Commons question](https://openrsi.foundation/openrsi-physics/commons/p/PC-005527/) fixes the pulse envelope and asks for a specified model. Our results distinguish changing the starting point of electric polarization rays with the corresponding residual vector term retained from omitting that term. They concern post-pulse energy and make no inference about harmonic spectra or other choices of illumination.
