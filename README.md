# PC-3475: Global Rotational Killing Symmetry Enhancement for Higher-Dimensional Rotating Degenerate Vacuum Black Holes

Complete mathematical proof, symbolic multi-dimensional Ricci/operator verification script, and Lean 4.35.0 companion formalization for **PC-3475** (*Global rotational Killing symmetry enhancement for higher-dimensional stationary rotating degenerate vacuum black holes*).

## Main Result

**Yes — with no Diophantine restriction on the projected stationary angular velocities.** Under the hypotheses of `PC-3475` ($D \ge 5$, real-analytic asymptotically flat vacuum metric and rotating connected horizon component $\mathbb R \times \Sigma$ of zero area-averaged surface gravity $\int_\Sigma \alpha = 0$, globally hyperbolic domain of outer communications $\mathcal D$ with complete stationary Killing field $X$ and regular acausal slice), there exists a nontrivial complete Killing vector field $Y$ on $\mathcal D \cup H$ that commutes with $X$ and generates an effective $2\pi$-periodic circle action (`PROOF.md` §§1–7).

### Key Bypass of the Small-Divisor Obstruction (`PROOF.md` §3)

In Hollands and Ishibashi (`arXiv:0809.2659`, §2, Eqs. (19) and (22)), passing to affine stationary cuts requires solving two transport equations along the projected stationary Killing field $s$ on $(\Sigma, \gamma)$: $s F = \alpha$ (solved unconditionally by $\Delta F = -D^i \omega_i$) and $s U = 1 - P$, where $P = e^{-F} / A(e^{-F}) > 0$ and $A$ denotes Haar pullback averaging over the compact torus closure $G = \overline{\{\phi_t\}} \subset \operatorname{Isom}(\Sigma, \gamma)$. Because $A(e^{-F})$ is $G$-invariant, $A P \equiv 1$ is the **global constant $1$** on all of $\Sigma$ (even when $G$ is non-transitive), while $W = \omega - d\log P$ is $G$-invariant ($\mathcal L_s W = 0$). Multiplying the **original** tangential vacuum Einstein equation $(\mathcal L_s T)_{ij} - \alpha T_{ij} = D_{(i}\omega_{j)} + \omega_i \omega_j - \frac{1}{2}\operatorname{Ric}^\gamma_{ij}$ by $P$, averaging over $G$ to eliminate $D_{(i}W_{j)} + W_i W_j - \frac{1}{2}\operatorname{Ric}^\gamma_{ij} = 0$, and taking the trace yields
$$s Q = B P, \qquad Q = P\operatorname{tr}_\gamma T, \qquad B v = \Delta v + 2 W^i D_i v, \qquad [s, B] = 0.$$
Because $B$ has Fredholm index $0$ and kernel the constants on connected $\Sigma$ by the strong maximum principle, there exist smooth $v$ and $c \in \mathbb R$ with $B v = Q + c$; applying $s$ gives $B(s v - P) = 0$, so $s v - P = -A P = -1$, and $U = A v - v$ solves $s U = 1 - P$ smoothly for **arbitrary** irrational angular velocities.

## Repository Contents & Verification Scope

- [`PROOF.md`](PROOF.md): Complete self-contained mathematical proof (§§1–7).
- [`PC3475.lean`](PC3475.lean): Auxiliary Lean 4.35.0 / Mathlib formalization of the conjugated Ricci quadratic-cancellation identity (`Horizon.weighted_entry`) and the abstract operator theorem deducing $C(1) = 0$ and unique existence of $U$ solving $A U = 0$, $S U = 1 - P$ from the Fredholm/maximum-principle hypotheses (`Horizon.section_correction`), verified with `-DwarningAsError=true` and standard axioms `[propext, Classical.choice, Quot.sound]` only.
- [`verify_pc3475.py`](verify_pc3475.py): Standalone Python (`python3 -I -B verify_pc3475.py`) verifier checking the mixed and tangential Gaussian-null Ricci identities on symbolic metric jets in dimensions $D = 5, 6, 7, 9$, the logarithmic-gradient Hessian cancellation, and the operator-averaging algebra.
- [`check_lean.sh`](check_lean.sh), [`lakefile.toml`](lakefile.toml), [`lean-toolchain`](lean-toolchain), [`lake-manifest.json`](lake-manifest.json): Portable Lean 4.35.0 build configuration.
- [`outputs/verification_output.txt`](outputs/verification_output.txt): Recorded verification output.
- [`AI_TRAJECTORY.md`](AI_TRAJECTORY.md) & [`trace/session_trace.jsonl`](trace/session_trace.jsonl): Chronological session overview and redacted UTC event trajectory.
- [`SHA256SUMS.txt`](SHA256SUMS.txt): SHA-256 integrity manifest.

## Offline Reproduction

```sh
sh check_lean.sh
python3 -I -B verify_pc3475.py
shasum -a 256 -c SHA256SUMS.txt
```
