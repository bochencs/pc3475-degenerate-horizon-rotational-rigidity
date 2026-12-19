# An elliptic equation for the affine cuts of a rotating degenerate horizon

## Theorem

Under the hypotheses of PC-3475 the answer is **yes**. There is a complete Killing field \(Y\) on the domain of outer communications \(\mathcal D\) and the specified future horizon component \(H\), commuting with \(X\), whose flow gives an effective action of \(\mathbb R/(2\pi\mathbb Z)\). No arithmetic condition on the projected stationary flow is needed.

**Idea.** In the Gaussian null construction of [Hollands and Ishibashi, §2, equations (19) and (22)](https://arxiv.org/pdf/0809.2659), two transport equations have to be solved on a compact cut. The second has special right hand side \(1-P\). The tangential vacuum equation in the *original* coordinates, before changing the cuts, gives
\[
                 sQ=(\Delta+2W\cdot D)P
\]
for a known scalar \(Q\) and a one-form \(W\) invariant under the projected flow \(s\). A single elliptic solve modulo constants now suffices. No estimate on the inverse of \(s\) for general functions is involved.

We give the argument including the passage from the cut to a global group action. We use signature \((-,+,\ldots,+)\), and parentheses on indices denote symmetrization with weight one.

## 1. Starting cut and horizon geometry

Take the end generating \(\mathcal D\). Its stationary development is denoted by \(\mathcal E\), so \(\mathcal D=I^+(\mathcal E)\cap I^-(\mathcal E)\). The future horizon under consideration is on the side \(\partial I^-(\mathcal E)\cap I^+(\mathcal E)\). We use the stationary cuts of the question, with \(X(u)=1\), writing \(\Sigma=\{u=0\}\). They are compact spacelike sections. Use \(n\) for the generator normalized by \(n(u)=1\), and set \(s=X-n\). Both \(n\) and \(s\) are preserved by \(X\), by uniqueness of \(n\). On \(H\), \(u\) ranges over \(\mathbb R\) and the cuts are related by the complete flow of \(X\). In these product coordinates \(n\) is the sum of translation and a fixed smooth field on a compact manifold. Thus its flow also exists for all parameter values and meets each cut once. This statement concerns the parameter \(u\), before any affine normalization.

For clarity, the slice hypothesis places the component in \(I^+(\mathcal E)\) even if the future horizon is initially defined using all of \(\partial I^-(\mathcal E)\). Here are details that only require the regular section and a topological slice collar at its boundary. Near a point of the boundary section \(S\), project the slice onto the smooth null hypersurface along timelike coordinate lines. This projection is one-to-one locally, since the closure of the acausal slice is achronal by openness of the timelike relation. Timelike relations between interior points of the slice can also be tested inside \(\mathcal D\), by its causal convexity. The projection of the interior of a small half-ball in the slice lies strictly on one side of \(S\) in the horizon, since the boundary projects identically to a neighborhood in \(S\). It covers a one-sided neighborhood. Indeed, in coordinates flattening \(S\), extend the projection to the doubled half-ball by reflection across \(S\). The resulting map is continuous and injective, hence open by invariance of domain. Each interior point projects to its chronological future, since the opposite would place a point of the horizon in the past set \(I^-(\mathcal E)\). Thus each generator has points in \(I^+(\mathcal E)\) arbitrarily close to its crossing of \(S\), and all points strictly to the future of this crossing are in that set. The \(u\) values on \(S\) are bounded, so a sufficiently far future stationary cut lies entirely in \(I^+(\mathcal E)\), using the appropriate sign of \(u\) along future generators. Stationary invariance now gives the assertion on all of \(H\).

We recall the two standard causal facts we use, with the relevant hypotheses. The dimension-independent area argument in [Chruściel and Costa, Proposition 4.10 and proof of Theorem 4.11](https://arxiv.org/pdf/0806.0016) gives nonnegative future expansion on this smooth future horizon. It uses global hyperbolicity of the domain, stationarity with complete orbits, asymptotic flatness with vacuum near the end, and the null energy condition. The compact sections and acausal spacelike slice supply the regular future boundary in the question. In particular the expansion assertion is the first step of that proof, preceding its choice of a special transverse cut. It is local to the future boundary and does not depend on having only one component. The topological censorship result [Corollary 2.4 of the same paper](https://arxiv.org/pdf/0806.0016) asserts simple connectedness for a globally hyperbolic asymptotically flat domain of outer communications satisfying the null energy condition. Here \(\mathcal D\) is exactly such a domain, with global hyperbolicity assumed, the ordinary asymptotically flat end (spatial infinity of type \(S^{D-2}\)), and \(\operatorname{Ric}(k,k)=0\) for every null \(k\) by vacuum. Neither fact requires nonzero surface gravity.

Let \(\gamma\) be the metric on the cuts. The expansion for \(n\) has one sign by the first fact. Its integral is zero since
\[
 \theta_n=\tfrac12\operatorname{tr}_{\gamma}\mathcal L_n\gamma
          =-\operatorname{div}_{\gamma}s
\]
on each compact boundaryless cut. Here the Lie derivatives are those of the induced degenerate metric on \(H\), restricted to the cuts, and \(\mathcal L_Xg=0\). Thus \(\theta_n=0\). The twist-free null Raychaudhuri equation
\(n\theta_n=\alpha\theta_n-\theta_n^2/(D-2)-|\sigma_n|^2-\operatorname{Ric}(n,n)\)
gives \(\sigma_n=0\), so
\[
                 \mathcal L_n\gamma=0,\qquad \mathcal L_s\gamma=0.
\]
In particular \(s\) on \(\Sigma\) is Killing and is nonzero somewhere by rotation.

Use coordinates \(x^i\) on \(\Sigma\) transported first along \(n\) and then along the transverse null geodesics orthogonal to each cut. Their initial tangent \(\ell\) satisfies \(g(n,\ell)=1\) and their affine parameter \(r\) vanishes on \(H\). The metric has the form
\[
   g=2\,du\,dr-2r\alpha\,du^2-4r\omega_i\,du\,dx^i+
              \gamma_{ij}\,dx^i dx^j.                                    \tag{1}
\]
Indeed \(\partial_r\) is null and affinely geodesic. Since coordinate fields commute, for any index \(a\)
\[
 \partial_r g_{ra}=g(\partial_r,\nabla_{\partial_r}\partial_a)
      =g(\partial_r,\nabla_{\partial_a}\partial_r)=\tfrac12\partial_a g_{rr}=0.
\]
Thus \(g_{ru}=1\) and \(g_{ri}=g_{rr}=0\) by their initial values. The \(uu\) and \(ui\) components vanish at \(r=0\). The factor in \(\omega\) means \(\omega=\beta/2\) in the cited Gaussian null convention. The isometry of \(X\) preserves the construction, sending a coordinate triple to \((u+t,r,\phi_t x)\), with \(\phi_t\) the flow of \(s\) on \(\Sigma\). In particular \(s=s^i(x)\partial_i\) in this chart and
\[
       \partial_u=-\mathcal L_s
       \quad\text{on the coefficient fields and their \(r\)-derivatives}.    \tag{2}
\]
This equality is only applied to stationary fields. In formulas on a cut, write \(D_i\) for the connection of its metric, \(\Delta=D^iD_i\), \(T_{ij}=\tfrac12\partial_r\gamma_{ij}|_{r=0}\), and omit restriction symbols for the other coefficients.

## 2. Two components of the vacuum equation

In the initial gauge the horizon equations needed are
\[
 \begin{split}
       D_i\alpha&=\partial_u\omega_i=-\mathcal L_s\omega_i,\\
       (\mathcal L_s T)_{ij}-\alpha T_{ij}
          &=D_{(i}\omega_{j)}+\omega_i\omega_j-\tfrac12\operatorname{Ric}^\gamma_{ij}.
 \end{split}                                                             \tag{3}
\]
To verify these identities, the nonzero inverse entries other than the spatial inverse are \(g^{ur}=1\), \(g^{ri}=2r\omega^i\), \(g^{rr}=2r\alpha+4r^2|\omega|^2\), using the metric at the given \(r\). At zero, apart from the Christoffel symbols of \(\gamma\) and symmetry of the lower indices, the only possibly nonzero symbols are
\[
\begin{array}{lll}
 \Gamma^u_{uu}=\alpha,& \Gamma^u_{ui}=\omega_i,&\Gamma^u_{ij}=-T_{ij},\\
 \Gamma^r_{ur}=-\alpha,&\Gamma^r_{ri}=-\omega_i,&
 \Gamma^k_{ur}=-\omega^k,\qquad \Gamma^k_{ri}=T_i{}^k.
\end{array}
\]
Here \(\partial_u\gamma|_0=0\) has been used. Differentiating the symbols with upper index \(r\) before restriction gives
\[
 \partial_r\Gamma^r_{ui}|_0=-D_i\alpha+2\alpha\omega_i,\qquad
 \partial_r\Gamma^r_{ij}|_0=-2D_{(i}\omega_{j)}-\partial_u T_{ij}-2\alpha T_{ij}.
\]
In \(\operatorname{Ric}_{ui}\) the product terms contribute \(-2\alpha\omega_i\), while in \(\operatorname{Ric}_{ij}\) their contribution beyond the intrinsic terms is \(-2\omega_i\omega_j\). Adding the \(u\) derivatives of the symbols with upper index \(u\) gives
\[
 \operatorname{Ric}_{ui}=\partial_u\omega_i-D_i\alpha,\qquad
 \operatorname{Ric}_{ij}=\operatorname{Ric}^\gamma_{ij}
        -2\partial_u T_{ij}-2\alpha T_{ij}-2D_{(i}\omega_{j)}-2\omega_i\omega_j.
\]
Vacuum and (2) yield (3).

## 3. Elliptic solution of the cut equation

All operators in this section act on \(\Sigma\). The closure \(G\) of \(\{\phi_t\}\) in the isometry group of the compact Riemannian manifold \((\Sigma,\gamma)\) is compact, connected and abelian, hence a torus. This uses the compact Lie group theorem for Riemannian isometries. Write \(A\) for normalized Haar averaging of pullbacks over \(G\). It preserves smoothness, commutes with \(D\) and contractions, and kills Lie derivatives along \(s\). Invariance along \(s\) implies invariance under \(G\) by continuity. In particular orbit stabilizers and changes of orbit dimension require no choice of angular coordinates.

First solve \(\Delta F=-D^i\omega_i\), which is possible since the right side integrates to zero. The first equation in (3) and commutation with isometries give \(\Delta(sF-\alpha)=0\). This difference is constant by connectedness. Its integral vanishes by the mean degeneracy assumption and the divergence-free property of \(s\). Consequently
\[
       sF=\alpha,\quad
       P=\frac{\exp(-F)}{A(\exp(-F))}>0,\quad
       AP=1,\quad sP=-\alpha P,\quad
       W=\omega-d\log P,\quad \mathcal L_s W=0.                           \tag{4}
\]
In particular \(W\) is \(G\)-invariant.

Now use the **second** equation in (3) on this same cut. Multiplying by \(P\) absorbs the \(-\alpha T\) term in the derivative. Substituting \(\omega=W+d\log P\), the square of \(d\log P\) cancels the quadratic part of its Hessian, yielding
\[
 \begin{split}
 (\mathcal L_s(PT))_{ij}
   &=D_iD_jP+W_iD_jP+W_jD_iP+P C_{ij},\\
 C_{ij}&=D_{(i}W_{j)}+W_iW_j-\tfrac12\operatorname{Ric}^\gamma_{ij}.
 \end{split}                                                              \tag{5}
\]
Since \(C\) and \(W\) are invariant, averaging (5) gives \(0=C\). Trace (5) and put
\[
          Q=P\operatorname{tr}_\gamma T,\qquad
          Bv=\Delta v+2W^i D_i v.
\]
We have obtained the differential identity
\[
                          sQ=BP,\qquad sB=Bs.                             \tag{6}
\]
(Compare [Li and Lucietti, `arXiv:1509.03469`, §2.1](https://arxiv.org/abs/1509.03469) and [Zhou, `arXiv:2611.11495`, Lemma 2.2](https://arxiv.org/abs/2611.11495), where the same drift operator $\Delta + 2 W\cdot D$ governs transverse trace deformations once a degenerate Killing horizon is already given; here (6) holds on the original merely stationary cut and constrains $1 - P$ before any Killing generator is constructed.)

For any smooth \(Q\) there are a smooth \(v\) and a real \(c\) with \(Bv=Q+c\). Indeed, on Hölder spaces \(C^{2,\eta}\to C^{0,\eta}\), \(0<\eta<1\), the Laplacian has kernel the constants and range the zero-integral functions by the compact Poisson theorem. The first order term is compact in this mapping by the compact embedding into \(C^{1,\eta}\). The Fredholm index therefore remains zero. By the strong maximum principle the kernel of \(B\) consists just of constants, hence its range has codimension one. A nonzero constant cannot be in that range, by testing at a maximum and minimum. The constants thus complement the range, and elliptic regularity gives smoothness. This argument does not assume \(B\) is self-adjoint.

Apply \(s\) to this elliptic solve. By (6), \(B(sv-P)=0\), so \(sv-P\) is constant. Applying \(A\) identifies the constant as \(-1\). Therefore
\[
                  U=Av-v,\qquad AU=0,\qquad sU=1-P.                     \tag{7}
\]
The normalization makes \(U\) unique since any \(s\)-invariant difference equals its average. This step solves the transport problem for the actual geometric source, including angular velocities with arbitrarily small nonzero integer combinations.

## 4. New stationary cuts

Extend \(P,U\) to \(H\) by \(X\)-invariance. Equations (4) and (7) hold on all cuts since the construction is stationary. Put
\[
                   \tilde u=u+U,\qquad \tilde n=P^{-1}n.
\]
Then \(X\tilde u=1\), \(n\tilde u=P>0\), and \(\tilde n\tilde u=1\). Each level is a smooth compact graph along the \(X\)-orbits over \(\Sigma\). It meets every generator once because \(U\) stays bounded and \(\tilde u\) is strictly increasing with the old \(u\) on each generator. Transversality to the null direction makes each cut spacelike. As \(nP=-sP=\alpha P\), one has
\[
          \nabla_{\tilde n}\tilde n
          =\big(n(P^{-1})+\alpha P^{-1}\big)\tilde n=0.
\]
Thus the new Gaussian null coordinates have \(\tilde\alpha|_0=0\). The projection \(\tilde s=X-\tilde n\) is still nonzero somewhere, since the projection of \(X\) to \(TH/\mathbb R n\) is unchanged.

## 5. All transverse orders

Use (1) in this new gauge, dropping tildes until the end. In particular \(s\) is now the new projected Killing field on the new cut. Write \(h=\mathcal L_{\partial_u}g=\partial_u g\) in this chart. We have
\[
    \alpha|_0=\partial_u\alpha|_0=\partial_u\omega|_0
             =\partial_u\gamma|_0=0,
\]
where the third equality follows from (3). Differentiating the second line of (3) in \(u\) and using (2) gives \(\mathcal L_s^2 T=0\). For any tensor \(Z\) on the cut with \(\mathcal L_s^2 Z=0\), its pullback by \(\phi_t\) is \(Z+t\mathcal L_s Z\). This is bounded in the uniform norm since \(\phi_t\) is an isometry of a compact cut. Hence \(\mathcal L_s Z=0\). It follows that \(\partial_u T=0\), so \(h=O(r^2)\) and \(h_{ra}=0\) identically.

We give the induction in detail. Here \(O(r^j)\) means divisible by \(r^j\) with smooth coefficients. Suppose \(h=O(r^k)\) for \(k\ge2\). In this gauge \(g^{ri}=O(r)\) and \(g^{rr}=O(r^2)\). Write \(H_{ab}\) for the leading coefficient in \(h_{ab}=r^k H_{ab}+O(r^{k+1})\), and use \(a,b,c,d\) for spacetime indices and \(i,j,l\) for spatial cut indices. Define
\[
 E^a_{bc}=\partial_u\Gamma^a_{bc}
  =\tfrac12 g^{ad}(\partial_b h_{cd}+\partial_c h_{bd}-\partial_d h_{bc})
        -g^{ad}h_{de}\Gamma^e_{bc}.
\]
Differentiated vacuum says
\[
 0=\partial_c E^c_{ab}-\partial_b E^c_{ac}
   + E^c_{cd}\Gamma^d_{ab}+\Gamma^c_{cd}E^d_{ab}
   - E^c_{bd}\Gamma^d_{ac}-\Gamma^c_{bd}E^d_{ac}.                          \tag{8}
\]
For \(a=r,\ b=u,i\), the only term of degree \(k-2\) can come from \(\partial_r E^r_{rb}\), because \(b\) is tangential and \(E=O(r^{k-1})\). Since \(h_{r*}=0\),
\[
       E^r_{rb}=\tfrac12 k r^{k-1}H_{ub}+O(r^k).
\]
Equation (8) gives \(H_{ub}=0\). Thus the only remaining leading coefficient is \(H_{ij}\).

For the \(ij\) component, the entries of \(E\) possibly nonzero in degree \(k-1\) are now just
\[
 E^u_{ij}=-\tfrac12 k r^{k-1}H_{ij}+O(r^k),\qquad
 E^l_{ri}=\tfrac12 k r^{k-1}H_i{}^l+O(r^k)
\]
and lower-index interchanges. Also
\[
 E^r_{ij}=-\tfrac12 r^k\partial_u H_{ij}+O(r^{k+1}).
\]
Indeed the \(g^{rr}\partial_r h_{ij}\) term is \(O(r^{k+1})\), as are the spatial inverse cross terms and the variation of the inverse in this entry. The trace \(E^c_{ic}\) has no term in degree \(k-1\). At that degree the products in (8) vanish by \(\Gamma^r_{ij}|_0=\Gamma^l_{uj}|_0=\Gamma^c_{cu}|_0=0\). Thus \(\partial_u E^u_{ij}+\partial_r E^r_{ij}\) gives \(-k\partial_u H_{ij}=0\) at degree \(k-1\). If \(Z_{ij}\) denotes the degree \(k\) Taylor coefficient of \(\gamma_{ij}\), then \(H_{ij}=\partial_u Z_{ij}=-\mathcal L_s Z_{ij}\). Consequently \(\mathcal L_s^2 Z=0\), and the boundedness argument gives \(H_{ij}=0\). This proves \(h=O(r^{k+1})\), completing the induction.

## 6. From jets to a local circle

The cuts only had to be smooth. In analytic spacetime coordinates the Gaussian null parametrization is
\[
         (u,r,x)\longmapsto \exp_{q(u,x)}\big(r\ell(u,x)\big)
\]
with \(q,\ell\) smooth initial data. The geodesic map is analytic in the initial data and \(r\), on a neighborhood of the initial data at each point for small \(r\), by analytic ODE theory. For fixed \(u,x\), its derivatives in \(u,x\) of any fixed finite order are analytic in \(r\) as well, by the chain rule. These facts hold on a common small \(r\)-interval locally in \(u,x\). Hence the pulled-back \(h_{ab}\) are analytic in \(r\) there. Their Taylor coefficients vanish by §5, giving \(h=0\). In particular \(\partial_u\) and \(s=X-\partial_u\) are Killing near the cut.

For a uniform collar one may use a small interval about \(u=0\) and a uniform transverse interval by compactness of the cut, shrinking both for the Gaussian null map to be embedded. This follows from the inverse function theorem and compactness, since its restriction to the central cut is an embedding. The closed torus generated by the **new** \(s\) on that cut acts on the collar by \(x\)-action alone. Indeed all its elements are limits of the \(\phi_t\) and the metric coefficients are invariant under \(\phi_t\) by (2) and \(h=0\). This is a torus of positive dimension, acting effectively by its definition as a subgroup of the isometry group. The action preserves \(r\), hence also the exterior side of the collar, shrinking the collar if needed. A primitive circle in it has generator \(Y\), scaled to period \(2\pi\) (in particular \(Y = (\tau/(2\pi))s\) when the torus has rank one and \(s\) has minimal positive period \(\tau\)), and commutes with \(X\); at any cut point where \(Y \neq 0\), \(Y u = 0\) while \(X u = 1\), so \(Y\) is nontrivial and linearly independent of \(X\). This Killing field is analytic in analytic spacetime charts. Along every radial geodesic from a point it is the Jacobi field determined by its value and covariant derivative there, since local isometries take geodesics to geodesics. The Jacobi equation depends analytically on the initial velocity in analytic normal coordinates.

The same construction at every \(u\) agrees along \(H\). One uses the same labels \(x\) transported along \(\tilde n\), so the action on \(H\) is a single product action preserving each new cut. In overlapping local Gaussian null collars near any such point the actions agree as germs because they use the same initial data for the transverse geodesics. Thus \(Y\) is complete on \(H\).

## 7. Global extension and completeness

By simple connectedness from §1 and the analytic Killing extension theorem of Nomizu, in its pseudo-Riemannian form [Chruściel, Theorem 2.1](https://arxiv.org/pdf/gr-qc/9610011), the restriction of \(Y\) to a connected exterior open subset of the collar extends uniquely to a Killing field on \(\mathcal D\). The continuation agrees with all exterior collar germs by uniqueness along overlapping collars following any path in connected \(H\). Locally the exterior is on one side of the smooth future horizon. The bracket \([X,Y]\) vanishes throughout the domain by uniqueness for Killing fields, since it vanishes on the original open set.

We prove completeness separately, adapting the compact diamond argument of [Chruściel, §2](https://arxiv.org/pdf/gr-qc/9610011). It suffices that \(Y\) commutes with the given complete \(X\). Fix a complete timelike \(X\)-orbit \(c\) sufficiently far out in the chosen end. The local \(Y\)-flow exists on some interval \((-2\delta,2\delta)\) at one point of \(c\), hence on that very interval at every point of \(c\) by transport under \(X\). Every \(p\in\mathcal D\) lies on a future timelike piecewise smooth curve from \(q_-\) to \(q_+\) on \(c\). Indeed \(p\) is chronologically bracketed by points in the stationary end, and any point there can be reached from \(c\) and can reach \(c\) by timelike curves. For the latter statement follow any compact spatial path in the end sufficiently slowly in stationary time, since \(X\) is timelike there. These curves lie in \(\mathcal D\) by its definition.

Let \(K_\pm\) be the compact \(Y\)-flow segments of \(q_\pm\) for times in \([-\delta,\delta]\). As long as the flow exists on the entire joining curve in this interval its image is future timelike and contained in
\[
                       J^+(K_-)\cap J^-(K_+),
\]
compact by global hyperbolicity. There is initially a uniform time by compactness of the joining curve. If the supremum of the common positive times were at most \(\delta\), one could restart just before that time for a fixed positive duration valid on the compact diamond, a contradiction. The same holds backwards. Hence \(Y\) has a uniform existence interval \((-\delta,\delta)\) at every point of the domain. Iterating gives completeness.

The time-\(2\pi\) isometry fixes an exterior open set pointwise by the collar action. An isometry on a connected pseudo-Riemannian manifold is determined by its value and derivative at one point, by propagation in normal neighborhoods. It is therefore the identity everywhere. Effectiveness on the cut rules out a smaller common positive period, also on the exterior by continuity. This proves the theorem.
