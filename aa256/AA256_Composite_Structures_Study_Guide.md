# AA 256 — Design of Composite Structures: Complete Review Guide

*Compiled from Prof. Fu-Kuo Chang's lecture slides (Weeks 1–9, Fall 2026), with Raphael Nardari's guest lecture.*
*Math is written in LaTeX (`$...$`, `$$...$$`). Render in any Markdown viewer with math support (VS Code, Obsidian, Typora, Jupyter).*

---

## 0. How this course fits together

The course builds one logical chain. Each week's math is the input to the next:

```
Constituents (fiber + matrix)
   → Ply (UD lamina): E1, E2, G12, ν12  →  Q (stiffness), S (compliance)
      → Rotate ply to angle θ  →  Q̄(θ)
         → Stack plies (laminate theory)  →  [A], [B], [D]
            → Add thermal/moisture/cure effects  →  residual stresses
               → Apply to structures: beams, I-beams, plates
                  → Predict failure: first-ply, progressive, laminate
                     → Stress concentrators: holes, bolts (Whitney–Nuismer)
                        → Interlaminar failure: free-edge delamination, G-criteria
                           → Impact (BVI), NDT/SHM, multifunctional composites
```

| Week | Topic | Section here |
|---|---|---|
| 1 | Advantages, promises, concerns | §1 |
| 2 | Constituents, plies, elasticity, transformations | §2–§3 |
| 3 | Ply & laminate, plate equations | §3–§4 |
| 4 | Lamination, cure, thermal/moisture effects | §4–§6 |
| 5 | Composite beams, I-beams, sandwich; composite tubes (5-2) | §7 |
| 6 | Failure criteria, progressive failure | §8 |
| 8 | Notched composites, bolted joints; edge delamination | §9–§10 |
| 9 | Delamination energy methods, impact (BVI), NDT/SHM, multifunctional | §10–§11 |

---

## 1. Motivation: Why composites? (Week 1)

### 1.1 Aircraft structure drivers
- Primary concern is **weight saving**. Figures of merit: **strength/weight** and **stiffness/weight** (specific strength, specific modulus).
- Monocoque / semi-monocoque (thin shells, stiffened shells). Traditionally many pieces → **joints and bonding are critical**.
- Advanced materials are needed.

### 1.2 Definition
A composite is made from **two or more non-miscible constituents**.
- **Reinforcement** (fiber): provides stiffness and strength.
- **Matrix**: holds fibers together (cohesion), **transfers load between plies**, protects from environment, sets the **temperature limit**.

**Scale ladder:** Chemistry/nano → Micro (constituents: fiber, matrix, interface) → Meso (single ply: UD or fabric) → Macro (layup) → Structure → Sub-structure.

### 1.3 Matrix families
| Family | Examples | Typical temp. limit |
|---|---|---|
| Polymer – **thermoset** | Epoxy (most common), phenolic, polyester, vinyl ester | — |
| Polymer – **thermoplastic** | PEI, PEEK | ~250–430 °F |
| Metal | GLARE, ARALL (fiber–metal laminates) | — |
| Ceramic | Aluminum oxide, graphite | ~1500–2000 °F |

### 1.4 Reinforcement forms
- **UD ply / UD fabric / tape**; **woven fabrics**: plain weave (hard to wrap, high undulation), satin (easy to wrap, low undulation), twill (medium on both).
- Random short fibers, oriented short fibers, continuous fibers.

### 1.5 Fiber properties (guest lecture table, MPa)
| | Glass E | Kevlar | Carbon HR | Carbon HM |
|---|---|---|---|---|
| $E_{fl}$ (longitudinal) | 74,000 | 130,000 | 230,000 | 390,000 |
| $E_{ft}$ (transverse) | 74,000 | 5,400 | 15,000 | 6,000 |
| $G_{flt}$ | 30,000 | 12,000 | 50,000 | 20,000 |
| $\nu_{flt}$ | 0.25 | 0.4 | 0.3 | 0.35 |

Glass is **isotropic**; carbon and Kevlar fibers are **anisotropic**.

### 1.6 Carbon fiber vs aerospace aluminum (Week 6 slide; room-temperature, fiber-only)
| | T800H | T300 | 7075-T6 Al |
|---|---|---|---|
| Density (g/cm³) | 1.81 | 1.76 | 2.81 |
| UTS (MPa) | 5,490 | 3,530 | 572 |
| E (GPa) | 294 | 230 | 71.7 |
| Specific strength vs Al | 14.9× | 9.85× | 1× |
| Specific stiffness vs Al | 6.37× | 5.12× | 1× |

*Caveat from the slide:* these are **fiber-only** numbers. A finished carbon/epoxy laminate is lower (resin fraction, layup, loading direction). Specific strength = UTS/ρ; specific modulus = E/ρ.

### 1.7 Advantages and concerns
**Advantages:** high strength- and stiffness-to-weight; properties can be **tailored**; higher damage tolerance (in some respects); longer fatigue life than metals.

**Concerns:** properties vary with fabrication; uncertainties; **complex failure modes**; **hidden (invisible) damage**; thickness, hole and cutout effects; higher cost.

### 1.8 Design/manufacturing philosophy
- *"With composites, the material drives the design of the structure."*
- Solutions: **co-curing**, **co-bonding**, **unibody/monolithic**, **sandwich**. Examples: Boeing 787 (~50% composites by weight), A350, Rafale, Solar Impulse, Zephyr, Helios, X-32.
- **Building-block approach** (testing pyramid): Block 1 material screening → 2 M&P spec development → 3 allowables (Group A: material property development) → 4 structural element tests → 5 sub-component tests (Group B: design value development) → 6 component tests (Group C: analysis verification). Full-scale wing bending tests: 787 at 150% limit load (~25 ft tip deflection), A350 at 150% limit (>5 m).
- Ply failure strength depends strongly on **fiber orientation** (T300 ply failure vs angle).

---

## 2. Foundations of Elasticity (Week 2-1)

### 2.1 The 15 equations / 15 unknowns
Unknowns: 3 displacements $u_i$, 6 strains $\epsilon_{ij}$, 6 stresses $\sigma_{ij}$.

**Equilibrium** (3 eqs; $b_i$ = body force):
$$\sigma_{ij,j} + b_i = 0 \;\;\Rightarrow\;\; \frac{\partial\sigma_{11}}{\partial x_1}+\frac{\partial\sigma_{12}}{\partial x_2}+\frac{\partial\sigma_{13}}{\partial x_3}=0 \text{ (and cyclic)}$$
Moment equilibrium gives $\sigma_{ij}=\sigma_{ji}$.

**Strain–displacement** (6 eqs, small strain):
$$\epsilon_{ij} = \tfrac12\left(\frac{\partial u_i}{\partial x_j}+\frac{\partial u_j}{\partial x_i}\right),\quad \gamma_{xy}=2\epsilon_{xy}=\frac{\partial u}{\partial y}+\frac{\partial v}{\partial x}$$

**Constitutive** (6 eqs): $\sigma_{ij}=E_{ijkl}\,\epsilon_{kl}$.

**Traction:** $t_i = \sigma_{ij} n_j$.

### 2.2 Voigt (engineering) notation
Contract pairs: $11\to1,\;22\to2,\;33\to3,\;23\to4,\;13\to5,\;12\to6$.
- Stress: $\sigma_4=\sigma_{23},\ \sigma_5=\sigma_{13},\ \sigma_6=\sigma_{12}$.
- **Engineering shear strain** $e_4 = \gamma_{23} = 2\epsilon_{23}$, etc.

$$\{\sigma\}=[C]\{e\},\qquad \{e\}=[S]\{\sigma\},\qquad [S]=[C]^{-1}$$
$C_{ij}$ are **stiffnesses** (moduli of elasticity); $S_{ij}$ are **compliances**.

### 2.3 Why $[C]$ is symmetric (21 constants, not 36)
If a strain-energy function $U$ exists with $\sigma_i=\partial U/\partial e_i$:
$$\frac{\partial^2U}{\partial e_i\partial e_j}=C_{ij},\qquad \frac{\partial^2 U}{\partial e_i\partial e_j}=\frac{\partial^2 U}{\partial e_j\partial e_i}\;\Rightarrow\; C_{ij}=C_{ji},\; S_{ij}=S_{ji}$$

### 2.4 Material symmetry hierarchy
| Class | Symmetry | Independent constants |
|---|---|---|
| **Triclinic** (general anisotropic) | none | **21** |
| **Monoclinic** | 1 plane ($x_3=0$) | **13** |
| **Orthotropic** | 3 orthogonal planes | **9** |
| **Transversely isotropic** | 1 isotropic plane (UD composite: plane ⟂ fibers) | **5** |
| **Isotropic** | ∞ planes | **2** |

How each reduction is derived: apply a reflection/rotation that must leave $[C]$ unchanged.
- **Monoclinic:** rotate 180° about $x_3$, so $[T]=\mathrm{diag}(1,1,1,-1,-1,-1)$ ⇒ $C_{14}=C_{15}=C_{24}=C_{25}=C_{34}=C_{35}=C_{46}=C_{56}=0$.
- **Orthotropic stiffness:**
$$[C]=\begin{bmatrix}C_{11}&C_{12}&C_{13}&0&0&0\\ &C_{22}&C_{23}&0&0&0\\ &&C_{33}&0&0&0\\ &&&C_{44}&0&0\\ &sym&&&C_{55}&0\\ &&&&&C_{66}\end{bmatrix}$$
- **Transversely isotropic** (isotropy in $y$–$z$ plane): $E_y=E_z,\ G_{zx}=G_{xy},\ \nu_{xy}=\nu_{xz}$, and
$$G_{yz}=\frac{0.5\,E_y}{1+\nu_{yz}}$$
Six constants $(E_x,E_y,G_{xy},G_{yz},\nu_{xy},\nu_{yz})$ reduce to **five** because $G_{yz}$ is determined. Stiffness form: $C_{22}=C_{33}$, $C_{55}=C_{66}$, $C_{44}=(C_{22}-C_{23})/2$ (the slide writes the isotropic-plane shear entry as $(C_{11}-C_{12})/2$).
- **Isotropic:** $C_{11}=C_{22}=C_{33}=\lambda+2\mu$, $C_{12}=\lambda$, shear $=\mu=G=(C_{11}-C_{12})/2$.
$$\lambda=\frac{E\nu}{(1+\nu)(1-2\nu)},\qquad \mu=G=\frac{E}{2(1+\nu)}$$

### 2.5 Orthotropic compliance in engineering constants
$$[S]=\begin{bmatrix}\frac1{E_x}&-\frac{\nu_{yx}}{E_y}&-\frac{\nu_{zx}}{E_z}&&&\\ -\frac{\nu_{xy}}{E_x}&\frac1{E_y}&-\frac{\nu_{zy}}{E_z}&&&\\ -\frac{\nu_{xz}}{E_x}&-\frac{\nu_{yz}}{E_y}&\frac1{E_z}&&&\\ &&&\frac1{G_{yz}}&&\\&&&&\frac1{G_{zx}}&\\&&&&&\frac1{G_{xy}}\end{bmatrix}$$
Poisson's ratio definition: $\nu_{xy}=-\epsilon_y/\epsilon_x$ under $\sigma_x$ only. **Reciprocity:**
$$\frac{\nu_{xy}}{E_x}=\frac{\nu_{yx}}{E_y},\qquad \frac{\nu_{xz}}{E_x}=\frac{\nu_{zx}}{E_z},\qquad \frac{\nu_{yz}}{E_y}=\frac{\nu_{zy}}{E_z}$$

---

## 3. The Unidirectional Ply (Weeks 2-1, 3-1)

### 3.1 Plane-stress reduction
For thin plies, $\sigma_3=\sigma_4=\sigma_5=0$. Local (material) axes: $x$ (=1) along fibers, $y$ (=2) transverse.

$$\begin{Bmatrix}\sigma_x\\\sigma_y\\\sigma_{xy}\end{Bmatrix}=[Q]\begin{Bmatrix}e_x\\e_y\\\gamma_{xy}\end{Bmatrix},\qquad [S]=\begin{bmatrix}\frac1{E_x}&-\frac{\nu_{xy}}{E_x}&0\\-\frac{\nu_{xy}}{E_x}&\frac1{E_y}&0\\0&0&\frac1{G_{xy}}\end{bmatrix},\quad [Q]=[S]^{-1}$$

$$Q_{xx}=\frac{E_x}{1-\nu_{xy}\nu_{yx}},\quad Q_{yy}=\frac{E_y}{1-\nu_{xy}\nu_{yx}},\quad Q_{xy}=\frac{\nu_{xy}E_y}{1-\nu_{xy}\nu_{yx}}=\frac{\nu_{yx}E_x}{1-\nu_{xy}\nu_{yx}},\quad Q_{ss}=G_{xy}$$

**Only four independent constants:** $E_x,\,E_y,\,G_{xy},\,\nu_{xy}$ (with $\nu_{yx}=\nu_{xy}E_y/E_x$).

### 3.2 Material behavior of a UD graphite/epoxy ply
- Along fibers ($\sigma_x$–$e_x$): **linear to brittle failure** (fiber-dominated).
- Transverse ($\sigma_y$–$e_y$): roughly linear, fails early (matrix-dominated); dotted curve shows some nonlinearity.
- Shear ($\sigma_{xy}$–$\gamma_{xy}$): **strongly nonlinear** (matrix).
- Fiber: linear/nonlinear elastic. **Matrix (polymer): nonlinear, viscoelastic/viscoplastic, sensitive to temperature, time, loading rate.** Incremental form: $d\sigma_i=[Q(T,\dot\epsilon,\dots)]\,de_j$.

### 3.3 Coordinate transformations (rotation by $\theta$ about $x_3$)
Notation: $c=\cos\theta,\ s=\sin\theta$. Direction cosines $\beta_{ki}=\cos(x'_k,x_i)$, with $x'_k=\beta_{ki}x_i$.

**Stress transformation** ($\sigma'_{ij}=\beta_{ik}\beta_{jl}\sigma_{kl}$), 2-D:
$$\begin{Bmatrix}\sigma'_1\\\sigma'_2\\\sigma'_6\end{Bmatrix}=[T]\begin{Bmatrix}\sigma_1\\\sigma_2\\\sigma_6\end{Bmatrix},\quad [T]=\begin{bmatrix}c^2&s^2&2sc\\ s^2&c^2&-2sc\\ -sc&sc&c^2-s^2\end{bmatrix}$$
Expanded: $\sigma'_{11}=\sigma_{11}c^2+\sigma_{22}s^2+2\sigma_{12}sc$; $\sigma'_{22}=\sigma_{11}s^2+\sigma_{22}c^2-2\sigma_{12}sc$; $\sigma'_{12}=(-\sigma_{11}+\sigma_{22})sc+\sigma_{12}(c^2-s^2)$.

**Strain transformation.** For *tensor* strains the same $[T]$ applies. For *engineering* strains use the **Reuter matrix**
$$[R]=\mathrm{diag}(1,1,1,2,2,2)\quad(\{e\}=[R]\{\epsilon\})$$
$$\{e'\}=[R][T][R]^{-1}\{e\}=[T]^{-T}\{e\}$$
Plane stress 2-D: $\{e'\}=[T]^{-T}\{e\}$ and $\{e\}=[T]^{T}\{e'\}$. (Plane-strain variant: the slide gives $\begin{bmatrix}c^2&s^2&sc\\ s^2&c^2&-sc\\-2sc&2sc&c^2-s^2\end{bmatrix}$ acting on tensor-shear form.)

**General property transformation:**
$$[C']=[T][C][R][T]^{-1}[R]^{-1}$$

### 3.4 Off-axis (global) ply stiffness $[\bar Q]$
Global ($x_1,x_2$) from local ($x,y$) with ply angle $\theta$:
$$\{\sigma\}_{global}=[T]^{-1}[Q]\,[T]^{-T}\{e\}_{global}=[\bar Q]\{e\},\qquad [\bar Q]=\begin{bmatrix}Q_{11}&Q_{12}&Q_{16}\\Q_{12}&Q_{22}&Q_{26}\\Q_{16}&Q_{26}&Q_{66}\end{bmatrix}$$
(The slides write the global entries as $Q_{ij}$ or $\bar Q_{ij}$; here they are the *transformed* values.)

$$\begin{aligned}
Q_{11}&=Q_{xx}c^4+2(Q_{xy}+2Q_{ss})s^2c^2+Q_{yy}s^4\\
Q_{12}&=(Q_{xx}+Q_{yy}-4Q_{ss})s^2c^2+Q_{xy}(s^4+c^4)\\
Q_{22}&=Q_{xx}s^4+2(Q_{xy}+2Q_{ss})s^2c^2+Q_{yy}c^4\\
Q_{16}&=(Q_{xx}-Q_{xy}-2Q_{ss})sc^3+(Q_{xy}-Q_{yy}+2Q_{ss})s^3c\\
Q_{26}&=(Q_{xx}-Q_{xy}-2Q_{ss})s^3c+(Q_{xy}-Q_{yy}+2Q_{ss})sc^3\\
Q_{66}&=(Q_{xx}+Q_{yy}-2Q_{xy}-2Q_{ss})s^2c^2+Q_{ss}(s^4+c^4)
\end{aligned}$$

Off-axis **compliance** $[\bar S]$:
$$\begin{aligned}
S_{11}&=S_{xx}c^4+(2S_{xy}+S_{ss})s^2c^2+S_{yy}s^4\\
S_{12}&=S_{xy}(s^4+c^4)+(S_{xx}+S_{yy}-S_{ss})s^2c^2\\
S_{22}&=S_{xx}s^4+(2S_{xy}+S_{ss})s^2c^2+S_{yy}c^4\\
S_{16}&=(2S_{xx}-2S_{xy}-S_{ss})sc^3-(2S_{yy}-2S_{xy}-S_{ss})s^3c\\
S_{26}&=(2S_{xx}-2S_{xy}-S_{ss})s^3c-(2S_{yy}-2S_{xy}-S_{ss})sc^3\\
S_{66}&=2(2S_{xx}+2S_{yy}-4S_{xy}-S_{ss})s^2c^2+S_{ss}(s^4+c^4)
\end{aligned}$$

**Key concepts**
- $Q_{16},Q_{26}\neq0$ for off-axis plies ⇒ **shear–extension coupling** (a normal load produces shear, and vice versa).
- $\bar Q_{11}\ne 1/\bar S_{11}$ in general (see 3.5).
- $\bar Q$ and $\bar S$ are still inverses as full matrices.

### 3.5 Long vs short specimen (why $E_{11}$ depends on test geometry)
- **Long specimen** (free to contract/shear): $\sigma_2=\sigma_6=0$ ⇒ $e_1=\bar S_{11}\sigma_1$ ⇒ $E_{11}=1/\bar S_{11}$.
- **Short specimen** (clamped grips): $e_2\approx e_6\approx0$ ⇒ $\sigma_1=\bar Q_{11}e_1$ ⇒ apparent modulus $E_{11}^*=\bar Q_{11}\neq 1/\bar S_{11}$.

---

## 4. Plate & Laminate Theory (Weeks 3-1, 4-1, 4-2)

### 4.1 Force and moment resultants (per unit width)
$$N_1=\int_{-H/2}^{H/2}\sigma_{11}dx_3,\;\; N_2=\int\sigma_{22}dx_3,\;\; N_{12}=N_6=\int\sigma_{12}dx_3$$
$$Q_1=\int\sigma_{13}dx_3,\;\; Q_2=\int\sigma_{23}dx_3$$
$$M_1=\int\sigma_{11}x_3dx_3,\;\; M_2=\int\sigma_{22}x_3dx_3,\;\; M_{12}=M_6=\int\sigma_{12}x_3dx_3$$
Surface loads: $f_1=\sigma_{13}|_{-H/2}^{H/2}$, $f_2=\sigma_{23}|_{-H/2}^{H/2}$, $p=\sigma_{33}|_{-H/2}^{H/2}$; $m_1=\tfrac H2(\sigma_{13}|_{H/2}+\sigma_{13}|_{-H/2})$, $m_2$ similarly.

### 4.2 General plate equilibrium equations
$$\frac{\partial N_1}{\partial x_1}+\frac{\partial N_{12}}{\partial x_2}+f_1=0,\quad \frac{\partial N_{12}}{\partial x_1}+\frac{\partial N_2}{\partial x_2}+f_2=0,\quad \frac{\partial Q_1}{\partial x_1}+\frac{\partial Q_2}{\partial x_2}+p=0$$
$$\frac{\partial M_1}{\partial x_1}+\frac{\partial M_{12}}{\partial x_2}+m_1=Q_1,\qquad \frac{\partial M_{12}}{\partial x_1}+\frac{\partial M_2}{\partial x_2}+m_2=Q_2$$

**Combined (reduced) form without out-of-plane shear:** eliminate $Q_1,Q_2$:
$$\frac{\partial^2M_1}{\partial x_1^2}+2\frac{\partial^2M_{12}}{\partial x_1\partial x_2}+\frac{\partial^2M_2}{\partial x_2^2}=-p$$
(with the two in-plane equations unchanged).

### 4.3 Kirchhoff (classical lamination) hypothesis — thin plates
Displacements:
$$u=u_0-z\frac{\partial w}{\partial x_1},\quad v=v_0-z\frac{\partial w}{\partial x_2},\quad w=w_0(x_1,x_2)$$
Consequences: $e_3=\partial w/\partial z=0$ and $e_4=e_5=0$ (**no interlaminar shear deformation, no out-of-plane normal deformation**). Valid for **thin** plates.

Strains (small deformation):
$$\begin{Bmatrix}e_1\\e_2\\e_6\end{Bmatrix}=\begin{Bmatrix}e^0_1\\e^0_2\\e^0_6\end{Bmatrix}+z\begin{Bmatrix}k_1\\k_2\\k_6\end{Bmatrix},\quad e^0_1=\frac{\partial u_0}{\partial x_1},\ e^0_2=\frac{\partial v_0}{\partial x_2},\ e^0_6=\frac{\partial u_0}{\partial x_2}+\frac{\partial v_0}{\partial x_1}$$
$$k_1=-\frac{\partial^2w}{\partial x_1^2},\quad k_2=-\frac{\partial^2 w}{\partial x_2^2},\quad k_6=-2\frac{\partial^2 w}{\partial x_1\partial x_2}$$

### 4.4 Laminate constitutive law: [A], [B], [D]
Ply $k$ stress: $\{\sigma\}_k=[\bar Q]_k(\{e^0\}+z\{k\})$. Integrate through thickness (ply $k$ spans $z_{k-1}\to z_k$, $z=0$ at mid-plane):
$$\begin{Bmatrix}N\\M\end{Bmatrix}=\begin{bmatrix}A&B\\B&D\end{bmatrix}\begin{Bmatrix}e^0\\k\end{Bmatrix}$$
$$\boxed{A_{ij}=\sum_{k=1}^{N}\bar Q^k_{ij}(z_k-z_{k-1}),\quad B_{ij}=\frac12\sum\bar Q^k_{ij}(z_k^2-z_{k-1}^2),\quad D_{ij}=\frac13\sum\bar Q^k_{ij}(z_k^3-z_{k-1}^3)}$$

| Matrix | Name | Meaning |
|---|---|---|
| **A** | extensional stiffness | in-plane force ↔ in-plane strain |
| **B** | coupling stiffness | in-plane ↔ bending/twisting coupling |
| **D** | bending stiffness | moment ↔ curvature |

(Intuition: $A$ weights plies by thickness, $B$ by thickness × distance from mid-plane (zero if symmetric), $D$ by distance cubed — **outer plies dominate bending**.)

**Through-thickness character of laminates (inhomogeneous & anisotropic):**
1. In-plane strains $(e_1,e_2,e_6)$ — **continuous**, linear in $z$.
2. In-plane stresses $(\sigma_1,\sigma_2,\sigma_6)$ — **discontinuous** (jump at each ply interface because $\bar Q$ changes).
3. Out-of-plane strains $(e_4,e_5,e_3)$ — discontinuous.
4. Out-of-plane stresses $(\sigma_4,\sigma_5,\sigma_3)$ — **continuous** (equilibrium at interfaces). This is why interlaminar stresses are determined by integrating equilibrium (§11).

### 4.5 Laminate classes and their ABD structure
| Laminate | Stacking | Non-zero structure |
|---|---|---|
| **Symmetric** | mirror about mid-plane, $[\pm\theta_m/\pm\theta_n]_s$ | **$B=0$** — no stretch–bend coupling |
| **Specially orthotropic** | $[0/90]_s$ | $A_{16}=A_{26}=0$, $D_{16}=D_{26}=0$; only $A_{11},A_{12},A_{22},A_{66};D_{11},D_{12},D_{22},D_{66}$ |
| **Symmetric angle-ply** | $[-\theta_m/+\theta_n]_s$ | $B=0$; $A_{16},A_{26},D_{16},D_{26}\neq0$ |
| **Antisymmetric angle-ply** | $[-\theta/+\theta/-\theta/+\theta]$ or $[-\theta/\theta]_T$ | $A_{16}=A_{26}=0$, $D_{16}=D_{26}=0$; $B_{11},B_{12},B_{22},B_{66},B_{16},B_{26}\neq0$ |
| **Antisymmetric cross-ply** | $[0/90]_T$ | $B_{22}=-B_{11}$; other $B=0$; $A_{16}=A_{26}=0$ |

**Why coupling matters:** symmetric laminates stay flat under in-plane load (and when cooled after curing). Unsymmetric laminates warp. Balanced angle-plies ($\pm\theta$) have $A_{16}=A_{26}=0$ ⇒ no shear–extension coupling.

### 4.6 Higher-order plate theories
**FSDT (Mindlin):** out-of-plane shear is *not* zero. Kinematics: $\gamma_4=\partial w/\partial x_1-\theta_1$ (slide notation), $\gamma_5=\partial w/\partial x_2-\theta_2$, $k_1=\partial\theta_1/\partial x_1$, $k_2=\partial\theta_2/\partial x_2$, $k_6=\partial\theta_1/\partial x_2+\partial\theta_2/\partial x_1$. Constitutive law adds transverse shear stiffness $G_{ij}$:
$$\begin{Bmatrix}N\\Q_1\\Q_2\\M\end{Bmatrix}=\begin{bmatrix}A&0&B\\0&G&0\\B&0&D\end{bmatrix}\begin{Bmatrix}e^0\\\gamma_4,\gamma_5\\k\end{Bmatrix}$$
Equilibrium (FSDT): $\partial Q_1/\partial x_1+\partial Q_2/\partial x_2=-q$ and $\partial M_1/\partial x_1+\partial M_6/\partial x_2+m_1=Q_1$, etc.

**Second-order / higher-order shear deformation (HSD):** $u_1=u^0+z\theta_1+z^2\xi_1+z^3\eta_1$ with the condition that $\sigma_4=\sigma_5=0$ on top/bottom surfaces. This gives the **parabolic shear** form
$$u_1=u+z\Big[\theta_1-\tfrac43\big(\tfrac zh\big)^2(\theta_1+\omega_{,1})\Big],\;\;u_2=v+z\Big[\theta_2-\tfrac43\big(\tfrac zh\big)^2(\theta_2+\omega_{,2})\Big],\;\;u_3=\omega$$
and strains $e_1=e_1^0+z(\kappa_1^0+z^2\kappa_1^2)$, $e_4=e^0_4+z^2\kappa^2_4$, etc., with $\kappa^2_1=-\frac{4}{3h^2}(\theta_{1,1}+\omega_{,11})$, $\kappa^2_4=-\frac4{h^2}(\theta_2+\omega_{,2})$. The constitutive matrix gains $E,F,H$ blocks (plus $A_{44}\dots F_{55}$ for shear) and a higher-order moment resultant $P$, $R$.

**Accuracy comparison (Table 4.6, $0/90/0$ plate, sinusoidal load, $b/a=3$):**
| $a/h$ | Pagano (exact) $\bar w$ | HSDPT | FSDPT | CPT |
|---|---|---|---|---|
| 4 | 2.82 | 2.64 | 2.36 | — |
| 10 | 0.919 | 0.862 | 0.803 | — |
| 20 | 0.610 | 0.594 | 0.578 | — |
| 100 | 0.508 | 0.507 | 0.506 | 0.503 |

**Take-away:** for thick plates ($a/h$ small) CPT/FSDPT under-predict deflection; HSDPT is closest to the exact 3-D solution; all converge when thin ($a/h=100$).

---

## 5. Manufacturing and Cure (Week 4-1)

### 5.1 Autoclave process
Layers from tool surface upward: **tool → release agent → prepreg stack → peel ply (optional) → release film → breather → bagging film**, sealed with **sealant tape**, with a **vacuum port**. Vacuum removes air/volatiles; autoclave pressure consolidates the laminate.

### 5.2 Typical manufacturer cure cycle (epoxy)
- Vacuum ≈ −108 kPa; autoclave pressure ≈ 304 kPa.
- 1 °C/min (slide also shows 2 °C/min) heat-up → **hold 90 °C for 45 min** → ramp → **hold 127 °C for 90 min** → 2 °C/min cool-down.
- Over the cycle: viscosity falls then rises sharply at **gelation**; **degree of cure** rises; **glass-transition temperature $T_g$** rises as crosslinking proceeds (post-cure drives $T_g$ up).

### 5.3 Degree of cure
$$\alpha(t)=\frac{H(t)}{H_{total}},\qquad \alpha=1-\frac{H_r}{H_{total}},\quad 0\le\alpha\le1$$
$H(t)$: cumulative heat released; $H_{total}$: total heat of complete cure; $H_r$: residual heat (measured by DSC). Liquid resin → **gelation** → crosslinked network → fully cured matrix.

**Ply stiffness is a function of cure state:** $Q=f(\alpha,T,V_f,\text{fiber props},\text{matrix props})$. $E_y$ and $G_{xy}$ are **much more sensitive to cure** than $E_x$ because $E_x$ is fiber-dominated.

The compliance $[S]$ is also affected by: degree of cure, cure temperature, resin volume fraction after cure, fiber/matrix interface bonding, voids (in-ply and interlaminar).

---

## 6. Thermal and Moisture Effects; Residual Stresses (Weeks 4-1, 4-2)

### 6.1 Free (unconstrained) strains
$$\begin{Bmatrix}e^T_x\\e^T_y\\\gamma^T_{xy}\end{Bmatrix}=\begin{Bmatrix}\alpha_x\\\alpha_y\\\alpha_{xy}\end{Bmatrix}\Delta T,\quad \Delta T=T-T_0$$
For a UD ply, $\alpha_{xy}=0$ (orthotropy: no thermal shear in material axes). **Moisture:** $\{e^H\}=\{\beta_x,\beta_y\}^T C$ with swelling coefficients $\beta$ and concentration $C$.

**Superposition (linear theory):**
$$\{e\}=\{e^M\}+\{e^T\}+\{e^H\},\qquad \{e^M\}=[S]\{\sigma\}$$
$$\boxed{\{\sigma\}=[Q]\big(\{e\}-\{e^T\}-\{e^H\}\big)}$$
Only the **mechanical** part $\{e\}-\{e^T\}-\{e^H\}$ produces stress. Note $\alpha_x\approx0$ (small, possibly negative for carbon) and $\alpha_y$ large — the mismatch between plies is what causes residual stress.

*Physical picture (Fig 1-12):* a 0° and 90° ply cooled from $T_0$ would **freely** shrink by different amounts ($e^T_x$ vs $e^T_y$). Bonded together they take a common strain, so each ply is left with **residual stress** $\sigma^R$.

### 6.2 Off-axis ply
$$\{\sigma\}^M=[\bar Q]\big(\{e\}_{total}-\{e^T\}\big),\qquad \{e^T\}=[T]^T\begin{Bmatrix}\alpha_x\\\alpha_y\\0\end{Bmatrix}\Delta T$$
In global axes a rotated ply develops a **thermal shear strain** $e^T_6=2sc(\alpha_x-\alpha_y)\Delta T$ even though material-axis shear thermal strain is zero.

### 6.3 Thermal/moisture resultants for a laminate
$$\begin{Bmatrix}N\\M\end{Bmatrix}=\begin{bmatrix}A&B\\B&D\end{bmatrix}\begin{Bmatrix}e^0\\k\end{Bmatrix}-\begin{Bmatrix}N^T\\M^T\end{Bmatrix}-\begin{Bmatrix}N^H\\M^H\end{Bmatrix}$$
$$\{N^T\}=\int_{-H/2}^{H/2}[\bar Q]\{e^T\}dz=\sum_k\int_{z_{k-1}}^{z_k}[\bar Q]^k\{e^T\}^kdz,\qquad \{M^T\}=\sum_k\int_{z_{k-1}}^{z_k}[\bar Q]^kz\{e^T\}^kdz$$
(same for $N^H,M^H$ with $e^H$). These act like **equivalent applied loads**.

### 6.4 Free thermal deformation of the laminate (no mechanical load)
Set $N=M=0$: let $N^N=N^T+N^H$, $M^N=M^T+M^H$ (superscript $N$ = total **non**-mechanical).
$$\{N^N\}=[A]\{e^{0N}\}+[B]\{k^N\},\quad \{M^N\}=[B]\{e^{0N}\}+[D]\{k^N\}$$
Inverting:
$$\{e^{0N}\}=[a]\{N^N\}+[b]\{M^N\},\qquad \{k^N\}=[b]\{N^N\}+[\delta]\{M^N\}$$
where $[a],[b],[\delta]$ are the blocks of the inverse of the full $[ABD]$ matrix. For a **symmetric** laminate $B=0$, so $M^T=0$ and $k^N=0$ (no warping).

### 6.5 Residual strains and stresses (the procedure)
Laminate (constrained) nonmechanical strain in ply $k$:
$$\{\epsilon^N\}_k=\{e^{0N}\}+z\{k^N\}$$
Free (unconstrained) strain of that ply: $\{e^N\}_k=[T]^T\big[\{\alpha\}\Delta T+\{\beta\}C\big]_k$.
$$\boxed{\{e^R\}_k=\{\epsilon^N\}_k-\{e^N\}_k\quad(\text{with constraint} - \text{no constraint})}$$
$$\{\sigma^R\}_k=[\bar Q]_k\{e^R\}_k\quad(\text{global axes}),\qquad \begin{Bmatrix}\sigma_x^R\\\sigma_y^R\\\sigma_{xy}^R\end{Bmatrix}=[Q]\{e^R\}\ (\text{local axes after rotating } e^R)$$
(The slides label the "with constraint" strain $\{e\}^T_k$ and the "no constraint" strain $\{\epsilon\}^T_k$ in the thermal-only version.)

### 6.6 Combined mechanical + environmental loads — workflow
1. Evaluate $[Q(T,H)]$ (properties depend on temperature and humidity).
2. Compute $[A],[B],[D]$ at those conditions.
3. Compute $\{N\}^T,\{M\}^T,\{N\}^H,\{M\}^H$.
4. Determine residual stresses.
5. Calculate mechanical strains and stresses (apply the real loads).
6. **Total** strains/stresses = mechanical + residual (use for failure analysis).

---

## 7. Composite Beams and Columns (Week 5-1)

### 7.1 Beam equilibrium
Undeformed: $\dfrac{dN_1}{dx_1}=0,\ \ \dfrac{d^2M}{dx_1^2}+q(x)=0$. Deformed (adds axial-force effect):
$$\frac{dN_1}{dx_1}=0,\qquad \frac{d^2M}{dx_1^2}+q(x)+N_1\frac{d^2w}{dx_1^2}=0$$
Kinematics: $u_1=u_0-z\,dw/dx$, $w=w_0$.

**Isotropic beam–column:** $EI\dfrac{d^4w}{dx_1^4}+P_0\dfrac{d^2w}{dx_1^2}=q(x)$ with $P_0=N_1$ (tension/bending decoupled for small deformation).

### 7.2 Plane strain vs plane stress for a 1-D beam
- **Plane strain** (only $e_x=e_0$ and $w(x)$; $e_y=e_{xy}=0$): $N_1=AE^*e_0$, $M_1=-IE^*\,\partial^2w/\partial x_1^2$, with $E^*=\dfrac{E}{1-\nu^2}$.
- **Plane stress** (only $\sigma_x\ne0$): $N_1=AEe_0$, $M_1=-IE\,\partial^2w/\partial x_1^2$.
- For $\nu\approx0.3$ the difference in deflection is small for a long beam.

### 7.3 Problem with naive beam theory for laminates
The "displacement assumption" ($e_1^0\neq0$, $e_2^0=e_6^0=0$, $k_1\ne0$, $k_2=k_6=0$) forces **$N_2,N_6,M_2,M_6\ne0$** — non-physical for a beam where those resultants should vanish.

The **load assumption** instead sets $N_2=N_6=M_2=M_6=0$:
$$\begin{Bmatrix}e^0\\k\end{Bmatrix}=\begin{bmatrix}a&b\\b&\delta\end{bmatrix}\begin{Bmatrix}N_1,0,0\\M_1,0,0\end{Bmatrix}$$
which gives $e_2^0,e_6^0,k_2,k_6\neq0$ (anticlastic curvature, Poisson effects).

**1-D laminated-beam results:**
- *Displacement-based* (plane strain): $N_1=A_{11}e_0+B_{11}k_1$, $M_1=B_{11}e_0+D_{11}k_1$ (times width $W$).
- *Load-based* (plane stress): with $d_{11}=a_{11}\delta_{11}-b_{11}^2$,
$$N_1=\frac{\delta_{11}}{d_{11}}e_0-\frac{b_{11}}{d_{11}}k_1,\qquad M_1=-\frac{b_{11}}{d_{11}}e_0+\frac{a_{11}}{d_{11}}k_1$$
- For **symmetric** laminates: displacement basis $N_1=A_{11}e_0$, $M_1=D_{11}k_1$; load basis $N_1=e_0/a_{11}$, $M_1=k_1/\delta_{11}$ — and note **$1/a_{11}\ne A_{11}$**, $1/\delta_{11}\neq D_{11}$.

### 7.4 Laminated beam force/moment
$$N_1=W\sum_k\int_{z_{k-1}}^{z_k}\bar Q_{11}\{e_1^0+x_3k_1\}dx_3=W(A_{11}e^0_1+B_{11}k_1),\qquad M_1=W(B_{11}e_1^0+D_{11}k_1)$$

### 7.5 Neutral axis/plane of a laminate
Pure bending about the neutral axis produces **zero axial extension**: $\int_A\sigma_1(M)\,dA=0$. Shift axis by $d_0$ ($x_3'=x_3-d_0$):
$$0=W\sum_k\int\bar Q_{11}(x_3-d_0)k_1\,dx_3=W(B_{11}-d_0A_{11})k_1\;\Rightarrow\;\boxed{d_0=\frac{B_{11}}{A_{11}}}$$
For a symmetric laminate $d_0=0$.

### 7.6 Composite I-beam bending rigidity $D_1$ (∼ $EI$)
Layout: two flanges (areas $A_1$ bottom, $A_3$ top; widths $W_1,W_3$; offsets $H_1,H_3$ from the reference axis) and a web $A_2$ (height $L$). Example layups: flanges $[\pm45/0_n/\pm45]$, web $[\pm45]_s$. Conditions: long beam, **balanced** plies ($\pm\theta$ or 0/90 only, so $A_{16}=0$).

Moment: $M_1=\int_A\sigma_1x_3\,dA=(M_1)_1+(M_1)_2+(M_1)_3$, with ply stress $\sigma_1^i=\bar Q^i_{11}(e_0+x_3\kappa_1)$ (plane strain). For **plane stress**, replace $\bar Q^i_{11}$ with $1/S^i_{11}$.

Flange contribution (offset by $H$): 
$$(M_1)_1=W_1\big[B^{(1)}_{11}+H_1A^{(1)}_{11}\big]e^0_1+W_1\big[D^{(1)}_{11}+2H_1B^{(1)}_{11}+H_1^2A^{(1)}_{11}\big]k_1$$
(same for flange 3). Web contribution: $(M_1)_2=\dfrac{L^3}{12}A^{(2)}_{11}k_1$.

At the neutral axis ($e_1=0$):
$$\boxed{D_1=W_1\big[D^{(1)}_{11}+2H_1B^{(1)}_{11}+H_1^2A^{(1)}_{11}\big]+W_3\big[D^{(3)}_{11}+2H_3B^{(3)}_{11}+H_3^2A^{(3)}_{11}\big]+\frac{L^3}{12}A^{(2)}_{11}},\quad M_1=D_1k_1$$
This is the **parallel-axis theorem** generalized to laminated sections.

### 7.7 Structural forms shown
- **Stiffened panels** (skin + stringers/frames; co-cured/bonded), I-beam fabrication details (web, foot, stiffener core/noodle, stiffener tip where delaminations initiate).
- **Honeycomb sandwich:** facesheets + core (HOBE expansion process; also CFRP folded honeycomb). Failure/damage types: **dent + crushed core, face–core debonding, wrinkle**. Repair: scarf the damaged facesheet, replace core with core-splice adhesive, add film adhesive, filler ply and repair plies.
- Aircraft sandwich uses: fairings, landing-gear doors, ducts, engine inner barrel.

### 7.8 Composite tubes (Week 5-2)
*Transcribed from the mostly handwritten Week 5-2 deck. Notation: $x_1$ = tube axis, $\theta$ = angle around the section, $x_3=r\sin\theta$, $r_c$ (or $R_0$) = mid-wall radius, $A^*$ = area enclosed by the wall's median line, $s$ = perimeter of that median line, $t$ = wall thickness, $[\alpha]=[A]^{-1}$ (in-plane compliance of the wall laminate). Wall-laminate axes: 1 = axial, $t$ (or $\theta$) = hoop, $s$ = shear.*

#### Bending of circular laminated tubes
Kirchhoff (small deflection): $u_1=u_1^0(x_1)-x_3\beta$, $\beta=\partial w/\partial x_1$, so
$$e_1=e_1^0-x_3\frac{\partial^2w}{\partial x_1^2}=e_1^0+x_3k_1$$
Isotropic check: $M_1=\int_A\sigma_1x_3\,dA=EIk_1$, $I=\frac\pi4(r_o^4-r_i^4)$.

Composite, **balanced plies only** ($\pm\theta$ pairs, 0, 90; no lone $+\theta$ or $-\theta$), ply $k$ between $r_i+t_{k-1}$ and $r_i+t_k$:
$$M_1=\int_0^{2\pi}\sum_{k=1}^{M}\int_{r_i+t_{k-1}}^{r_i+t_k}\bar Q^k_{11}\,(e_1^0+r\sin\theta\,k_1)\,r^2\sin\theta\,dr\,d\theta=B_1e_1^0+D_1k_1$$
$$B_1=\int_0^{2\pi}\!\!\sum_k\!\int\bar Q^k_{11}r^2\sin\theta\,dr\,d\theta=0\quad(\textstyle\int_0^{2\pi}\sin\theta\,d\theta=0)$$
$$\boxed{D_1=\frac\pi4\sum_{k=1}^{M}\bar Q^k_{11}\big[(r_i+t_k)^4-(r_i+t_{k-1})^4\big]=\sum_k\bar Q^k_{11}I_k},\qquad M_1=D_1k_1$$
So a tube's bending rigidity is just "$EI$ ply by ply": each ply's $\bar Q_{11}$ times that ply ring's moment of inertia. (Plane stress version: $1/\bar S_{11}$ in place of $\bar Q_{11}$, as in §7.6.)

#### Bending of tubes with an arbitrary symmetric cross-section
Assumptions: (1) long beam, (2) thin section, (3) Kirchhoff–Love.
$$\{M\}=\begin{Bmatrix}{}^3M_1\\{}^2M_1\end{Bmatrix}=\int_H\!\!\int_s\sigma_1\begin{Bmatrix}x_3\\x_2\end{Bmatrix}ds\,dt,\qquad \sigma_1^i=Q^i_{11}\,(e_1^0+x_3k_1)$$
$$\{M\}=\Big(\sum_i Q^i_{11}\begin{Bmatrix}{}^3I_i\\{}^2I_i\end{Bmatrix}\Big)k_1$$
where ${}^3I_i,{}^2I_i$ are layer $i$'s moments of inertia about the neutral axes. Wall contour $r(\theta)$: $ds=[r^2+(dr/d\theta)^2]^{1/2}d\theta$; if $dr/d\theta\ll r$, $ds\approx r\,d\theta$. For a symmetric section $B_1=0$, so again $D_1=\sum_k\bar Q^k_{11}I_k$, $M_1=D_1k_1$.

Elliptical example: $f=\dfrac{x_2^2}{a^2}+\dfrac{x_3^2}{b^2}-1$, $\ \phi=\tan^{-1}\!\Big(\dfrac{a^2}{b^2}\cot\theta\Big)$, $\ r_i^2(\theta)=\dfrac{a^2b^2}{(a^2-b^2)\sin^2\theta+b^2}$.

#### Torsion of thin-walled tubes — isotropic baseline (Bredt–Batho)
Assumptions: (1) free warping (no end constraints), (2) cross-section shape unchanged by deformation, (3) constant shear flow around the wall (thin wall). Wall laminate symmetric about its own mid-surface.

Shear flow $q=\int_{-t/2}^{t/2}\tau\,dt=t\tau$. Equilibrium:
$$T=M_{11}=\oint q\,r_c\sin\theta\,ds=\oint q\,(\vec r_c\times d\vec s)=\boxed{2qA^*}=2tG\gamma A^*$$
Virtual work, $\tfrac12M_{11}\Delta\phi=\big(\tfrac12\oint q\gamma\,ds\big)\Delta x_1$, gives
$$\frac{d\phi}{dx_1}=\frac{M_{11}}{4A^{*2}G}\oint\frac{ds}{t}=\frac{M_{11}}{GJ},\qquad J=\frac{4A^{*2}}{\oint ds/t}\ \xrightarrow{\ t\ \text{const}\ }\ \frac{4A^{*2}t}{s}$$
$$\gamma=R_c\frac{d\phi}{dx_1},\qquad R_c=\frac{2A^*}{s}$$

#### Torsion — balanced composite tube
Shear flow is the wall's shear resultant, $q=N_s$. Balanced ⇒ $\alpha_{16}=\alpha_{26}=0$:
$$\begin{Bmatrix}e_1\\e_t\\e_s\end{Bmatrix}=\begin{bmatrix}\alpha_{11}&\alpha_{12}&0\\\alpha_{12}&\alpha_{22}&0\\0&0&\alpha_{66}\end{bmatrix}\begin{Bmatrix}N_1=0\\N_t=0\\N_s\end{Bmatrix}$$
so $e_s=\gamma=\alpha_{66}N_s$, $\ q=N_s=\dfrac{1}{\alpha_{66}}R_c\dfrac{d\phi}{dx_1}$, and with $M_{11}=2N_sA^*$:
$$\boxed{\frac{d\phi}{dx_1}=\frac{t\,\alpha_{66}}{J}M_{11}}\qquad\Longleftrightarrow\qquad \boxed{G_{\text{eff}}\approx\frac{1}{t\,\alpha_{66}}}$$
i.e. use the isotropic formula with the wall laminate's effective shear modulus $1/(t\alpha_{66})$. Pure torque gives **no** axial or hoop strain.

#### Unbalanced tube $[+\theta_1/-\theta_2]_T$, $\theta_1\ne\theta_2$ — extension–twist coupling
Beam assumption: wall curvatures $k=0$, so $\{N\}=[A]\{e\}$ and $\{e\}=[\alpha]\{N\}$ with $\alpha_{16},\alpha_{26}\ne0$.

Circular tube under axial load $P$ and torque $T$: $P=\int_0^{2\pi}N_1r_c\,d\theta=2\pi r_cN_1$, $\ T=\oint N_s r_c\,ds=2\pi r_c^2N_s$:
$$\begin{Bmatrix}e_1\\e_t\\r_c\,\dfrac{d\phi}{dx_1}\end{Bmatrix}=\begin{bmatrix}\alpha_{11}&\alpha_{12}&\alpha_{16}\\\alpha_{12}&\alpha_{22}&\alpha_{26}\\\alpha_{16}&\alpha_{26}&\alpha_{66}\end{bmatrix}\begin{Bmatrix}P/(2\pi r_c)\\0\\T/(2\pi r_c^2)\end{Bmatrix}$$
$$e_1=\frac{du}{dx}=\alpha_{11}\frac{P}{2\pi r_c}+\alpha_{16}\frac{T}{2\pi r_c^2},\qquad r_c\frac{d\phi}{dx_1}=\alpha_{16}\frac{P}{2\pi r_c}+\alpha_{66}\frac{T}{2\pi r_c^2}$$
- **Pure torsion** ($N_1=N_t=0$): $e_1=\alpha_{16}N_s$ (axial strain), $e_t=\alpha_{26}N_s$ (hoop strain), $e_s=\alpha_{66}N_s$. **Twisting makes it stretch.**
- **Pure tension**: $\alpha_{16}$ makes it **twist**. This is the extension–twist idea behind the Nixon tilt-rotor blade paper in the readings.

General (non-circular) section: $P=sN_1$, $M_{11}=2A^*N_s$:
$$\frac{du_1}{dx_1}=\alpha_{11}\frac Ps+\alpha_{16}\frac{M_{11}}{2A^*},\quad \frac{du_\theta}{r\,d\theta}=\alpha_{12}\frac Ps+\alpha_{26}\frac{M_{11}}{2A^*},\quad R_0\frac{d\phi}{dx_1}=\alpha_{16}\frac Ps+\alpha_{66}\frac{M_{11}}{2A^*}$$

#### Bending of an unbalanced tube
Let $e_1\neq0$, $e_s\ne0$, $e_t=0$, with $e_1=e_1^0+x_3k_1$ and $e_s=R_0\,d\phi/dx_1$; ply stress $\{\sigma\}_k=[\bar Q]_k\{e_1,0,e_s\}^T$:
$$M_1=\int_0^{2\pi}\!\sum_k\!\int\Big[\bar Q^k_{11}(e_1^0+r\sin\theta\,k_1)+\bar Q^k_{16}R_0\frac{d\phi}{dx_1}\Big]r^2\sin\theta\,dr\,d\theta=D_1k_1+0\cdot e_s$$
The $\bar Q_{16}$ (twist) term integrates $\sin\theta$ around the full circle and vanishes, so a circular unbalanced tube's **bending is not coupled to twist**; only axial load ↔ torque couple.

#### Coupon test results shown (end of deck)
Load–elongation curves: $[0/90/90/0]$ and $[0/0/90/90]$ are linear to ~16–18 kN, then fail suddenly (brittle, fiber-dominated). $[+30/-30/-30/+30]$ is nonlinear and fails at ~8 kN. "Sample 4 $[?\,?\,?\,?]$" reaches only ~2.3 kN but plateaus out to ~8 mm. *(My inference, not on the slide: that low-strength, highly ductile, matrix/shear-dominated response is the signature of a $\pm45$ layup. Expect a "which layup is this?" question.)*

**Likely exam asks from this deck:** $D_1$ of a layered tube; why $B_1=0$; $T=2qA^*$ and $J=4A^{*2}t/s$; the effective $G=1/(t\alpha_{66})$ for a balanced tube; which $\alpha$ terms create extension–twist in an unbalanced tube, and the axial strain under pure torque ($e_1=\alpha_{16}N_s$).

---

## 8. Failure of Composites (Week 6-1)

### 8.1 Basic failure modes of a ply (fiber-direction $x$, transverse $y$)
| Loading | Strength symbol | Mechanism |
|---|---|---|
| Tension along fibers | $X_t$ | Fiber breakage (+ matrix failure); brittle, linear to failure |
| Compression along fibers | $X_c$ | **Microbuckling, kinking, fiber shear-out, bending**; matrix plastic flow or brittle shear banding; also longitudinal splitting, shear crippling |
| Tension ⟂ fibers | $Y_t$ | **Matrix cracking** |
| Compression ⟂ fibers | $Y_c$ | Matrix (shear) failure |
| In-plane shear | $S$ | Matrix **shear-out**; nonlinear stress–strain |

**Laminate-level modes:** matrix cracking → **delamination** → fiber breakage. In $[0/90_n]_s$ laminates, transverse cracks in 90° plies accumulate (crack density vs applied stress; onset lower for thicker 90° clusters, $n=3<n=2<n=1$), then free-edge delamination, then final fiber failure. In $[\pm30]$ laminates, failure planes follow the fiber angles.

### 8.2 Testing methods
- **Tension:** hydraulic grips; **Compression:** IITRI fixture; 10 lab layups tested (UD, cross-ply, ±30, ±45, 0/60, quasi-isotropic, 90-dominant).
- **Shear:** **Rail shear** (bolted specimen between steel plates) and **Iosipescu** (V-notched beam). Shear strength depends on thickness and ply orientation (e.g., $[(0_n/90_n)]_s$ trends differ from $[0/90]_n$ sequences). Failed shear specimens show matrix cracking and delamination or shear-out.
- **Biaxial/triaxial:** plate flexure, anticlastic bending, bulge test, off-axis test, Arcan, tension–torsion tubes, tension–pressure tubes, cruciform in-plane biaxial machines, true triaxial machines.

### 8.3 Ply-level failure criteria
**(a) Maximum stress** (no interaction): no failure if
$$\sigma_x<X_t,\ \ |\sigma_x|<X_c,\ \ \sigma_y<Y_t,\ \ |\sigma_y|<Y_c,\ \ |\sigma_s|<S$$
Failure when any limit is reached. Simple, but ignores interaction.

**(b) Quadratic interaction (Tsai–Wu family)**
$$f=F_{ij}\sigma_i\sigma_j+F_i\sigma_i=1,\qquad i,j=1,2,6$$
Expanded: $F_{11}\sigma_1^2+2F_{12}\sigma_1\sigma_2+F_{22}\sigma_2^2+F_{66}\sigma_6^2+2F_{16}\sigma_1\sigma_6+2F_{26}\sigma_2\sigma_6+F_1\sigma_1+F_2\sigma_2+F_6\sigma_6=1$.

Determine coefficients from uniaxial tests: $\sigma_x=X_t$ ⇒ $F_{xx}X_t^2+F_xX_t=1$; $\sigma_x=-X_c$ ⇒ $F_{xx}X_c^2-F_xX_c=1$. Hence
$$F_{xx}=\frac1{X_tX_c},\quad F_x=\frac1{X_t}-\frac1{X_c},\quad F_{yy}=\frac1{Y_tY_c},\quad F_y=\frac1{Y_t}-\frac1{Y_c},\quad F_{ss}=\frac1{S^2}$$

**Tsai–Wu (plane stress):**
$$\frac{\sigma_x^2}{X_tX_c}-\frac{\sigma_x\sigma_y}{\sqrt{X_tX_cY_tY_c}}+\frac{\sigma_y^2}{Y_tY_c}+\frac{\sigma_s^2}{S^2}+\Big(\frac1{X_t}-\frac1{X_c}\Big)\sigma_x+\Big(\frac1{Y_t}-\frac1{Y_c}\Big)\sigma_y=1$$
with the interaction term often taken as $F_{xy}=-\dfrac{1}{2\sqrt{X_tX_cY_tY_c}}$ (this choice makes the criterion reduce to Tsai–Hill when strengths are symmetric). $F_{12}$ is the hardest to measure (needs biaxial tests); the slides show Tsai-Wu with different $F_{12}$ values and Tsai–Hill nearly coinciding on off-axis strength vs angle.

**Tsai–Hill** (equal tension/compression strengths $X$, $Y$):
$$\frac{\sigma_x^2}{X^2}-\frac{\sigma_x\sigma_y}{XY}+\frac{\sigma_y^2}{Y^2}+\frac{\sigma_s^2}{S^2}=1$$

**(c) Hashin (mode-based)** — identifies *which* mechanism fails:
| Mode | Condition | Criterion |
|---|---|---|
| Fiber tension | $\sigma_x>0$ | $\left(\dfrac{\sigma_x}{X_t}\right)^2+\left(\dfrac{\sigma_{xy}}{S}\right)^2=1$ |
| Fiber compression | $\sigma_x<0$ | $|\sigma_x|=X_c$ |
| Matrix tension | $\sigma_y>0$ | $\left(\dfrac{\sigma_y}{Y_t}\right)^2+\left(\dfrac{\sigma_{xy}}{S}\right)^2=1$ |
| Matrix compression | $\sigma_y<0$ | $\left(\dfrac{\sigma_y}{2S}\right)^2+\left[\left(\dfrac{Y_c}{2S}\right)^2-1\right]\dfrac{\sigma_y}{Y_c}+\left(\dfrac{\sigma_{xy}}{S}\right)^2=1$ |

Biaxial failure envelopes from many theories (Puck, Wolfe, Tsai, Hart-Smith, Zinoviev, …) differ noticeably — failure theory is not "settled"; the figure compares them for $[90/30/90]$ glass/epoxy and $[0/\pm45/90]$ carbon/epoxy.

### 8.4 First-ply failure (FPF) of a laminate
Use the (quadratic) criterion with $e_k$ = failure index of ply $k$:
$$\Big(\frac{\sigma^k_x}{X}\Big)^2-\frac{\sigma_x^k\sigma_y^k}{XY}+\Big(\frac{\sigma_y^k}{Y}\Big)^2+\Big(\frac{\sigma_s^k}{S}\Big)^2=e_k^2,\quad k=1,\dots,N$$
Linear elasticity ⇒ $\sigma\propto P_0$. If load is scaled by $N_0$ so the worst ply $m$ just fails:
$$\Big(\frac{\sigma_x^m}{X}\Big)^2-\cdots=\Big(\frac1{N_0}\Big)^2\;\Rightarrow\; N_0=\frac1{e_m},\qquad \boxed{P_f=N_0P_0=\frac{P_0}{e_m}}$$
where $e_m=\max_k e_k$ (the highest failure index in the laminate).

### 8.5 In-situ strength effects (ply clustering)
Strength of a ply inside a laminate depends on how many same-angle plies are clustered ($n$) and the angle mismatch $\Delta\theta$ with neighbors:
$$Y_t=Y_t^0\Big(1+A\frac{\sin\Delta\theta}{n^B}\Big),\qquad S=S^0\Big(1+C\frac{\sin\Delta\theta}{n^D}\Big)$$
Fewer clustered plies (small $n$) ⇒ higher in-situ transverse and shear strength (constraint from neighbors suppresses cracking). Constants $A,B,C,D$ are fit from data (T300/934, Flaggs & Kural).

### 8.6 Material degradation rules (after a failure is detected)
- **Matrix cracking**: lose transverse stiffness and Poisson coupling, keep fiber stiffness and shear: $[Q]\to\begin{bmatrix}E_x&0&0\\0&0&0\\0&0&E_s\end{bmatrix}$.
- **Fiber failure or shear failure**: ply carries nothing: $[Q]\to[0]$.

### 8.7 Yamada–Sun laminate failure criterion
Final laminate failure when, in **any** ply,
$$\Big(\frac{\sigma_x}{X}\Big)^2+\Big(\frac{\sigma_{xy}}{S_c}\Big)^2=e^2,\quad e=1\text{ at failure}$$
**Procedure:** (1) Build degenerated $[A]$ with $Q_{ij}$ using only $E_x,E_s$:
$$\begin{aligned}Q^k_{11}&=E_xc^4+4E_ss^2c^2,&Q^k_{12}&=s^2c^2(E_x-4E_s),\\ Q^k_{16}&=sc^3(E_x-2E_s)+2E_ss^3c,&Q^k_{22}&=E_xs^4+4E_ss^2c^2,\\ Q^k_{26}&=s^3c(E_x-2E_s)+2E_ssc^3,&Q^k_{66}&=E_xs^2c^2+E_s(c^2-s^2)^2\end{aligned}$$
(2) Compute $\sigma_x,\sigma_{xy}$ in each ply; (3) evaluate $e$; (4) $e<1$ ⇒ no failure; (5) $P_{max}=P_0/e$.

### 8.8 Progressive failure analysis
**Idea:** instead of stopping at first ply failure, keep loading and degrade failed plies.

*Ply stiffness as function of crack density $\phi$* (from shear-lag unit-cell analysis of transverse cracks):
$$[Q^D]_k=\begin{bmatrix}Q_{xx}(\phi)&Q_{xy}(\phi)&0\\Q_{yx}(\phi)&Q_{yy}(\phi)&0\\0&0&G_{xy}(\phi)\end{bmatrix},\quad E_{xx}(\phi)=\frac{Q_{xx}(\phi)}{m},\ E_{yy}(\phi)=\frac{Q_{yy}(\phi)}{m},\ \ m=\Big[1-\frac{Q_{xy}^2}{Q_{xx}Q_{yy}}\Big]^{-1}$$
$$\nu_{xy}(\phi)=\frac{Q_{xy}(\phi)}{Q_{yy}(\phi)},\ \ \nu_{yx}(\phi)=\frac{Q_{xy}(\phi)}{Q_{xx}(\phi)},\ \ G_{xy}(\phi)=Q_{ss}(\phi)$$

*Ply failure indices (progressive):*
$$\text{Matrix cracking: }\Big(\frac{\sigma_{yy}}{Y_t(\phi)}\Big)^2+\Big(\frac{\sigma_{xy}}{S(\phi)}\Big)^2=e_M^2$$
$$\text{Fiber–matrix shear-out: }\Big(\frac{\sigma_{xx}}{X_t}\Big)^2+\Big(\frac{\sigma_{xy}}{S(\phi)}\Big)^2=e_S^2,\qquad \text{Fiber breakage: }\frac{\sigma_{xx}}{X_t}=e_F$$
The stress–strain curve softens along secant stiffness $[Q^D]$ as crack density rises.

*Finite-element implementation (incremental, nonlinear):* variational equilibrium $\int_\Omega\sigma^n_i\Delta\bar e_i\,dv-\int_\Gamma\bar T_n\Delta\bar u_i\,d\Gamma=0$ with $\sigma^n=\sigma^{n-1}+\Delta\sigma$ gives
$$\int\Delta e_j[C_{ij}(\sigma)]\Delta\bar e_i\,dv=\int_\Gamma(\bar T^{n-1}+\Delta\bar T)\Delta\bar u\,d\Gamma-\int_\Omega\sigma^{n-1}\Delta\bar e\,dv$$
$$[K^n(\sigma)]\{q\}=\{f^n\},\quad [K^n]=\sum_e\int_{\Omega_e}[B]^T[C(\sigma)][B]\,d\Omega$$
Solve by **Newton–Raphson**: ${}^{m-1}[K(\sigma)]\{\Delta q\}=R^n-{}^mF^n$, ${}^m\{q\}={}^{m-1}\{q\}+\{\Delta q\}$. **Algorithm:** increment load → compute stresses → apply failure criterion → degrade damaged plies → redistribute stresses/iterate until no new damage → next increment; final failure when the laminate can carry no more load.

---

## 9. Notched Composites and Bolted Joints (Week 8-1)

### 9.1 Why cutouts matter
Fuselage windows, doors, access holes, hinge/lug joints (e.g., AA Flight 587's composite vertical-stabilizer attachment lugs) all create stress concentrations. Fuselage critical-technology issues: crown (biaxial tension, damage tolerance), side panels (shear, postbuckling), keel (load redistribution, compression), splices, frames/stiffeners.

### 9.2 Hole-size effect (T300/1034-C, $W/D=4$)
Larger holes ⇒ lower notched strength (same $W/D$):
| Layup | $D=0.125$ in | $D=0.25$ in | Effect |
|---|---|---|---|
| $[0/\pm45/90]_s$ | 44,640 psi | 42,240 psi | +5% |
| $[90/\pm30/\pm60]_s$ | 33,280 psi | 28,600 psi | +17% |
| $[0/90]_s$ | 59,712 psi | 54,094 psi | +10% |

Classical elasticity gives an SCF that is **size-independent**, so it cannot explain this — a **characteristic-length** model is needed. Stress distribution ahead of the hole is steep: the normal stress $\sigma_2$ decays from ~$K_T\sigma^\infty$ at the hole edge; $[0/90]_s$ has higher concentration, $[\pm45]_s$ much lower with the peak *away* from the edge (matrix plasticity).

**Fatigue note ($[0/90]_s$ graphite/epoxy, R=0.1, 5×10⁶ cycles):** residual strength can be *higher* than static strength for notched specimens (e.g., 0.063" hole: static 68,900 → residual 77,700 psi; hole + notch 58,300 → 79,400 psi) because fatigue damage **blunts** the stress concentration; the unnotched value drops from 83,500 → 77,200 psi.

### 9.3 Stress along the axis ahead of a hole (infinite orthotropic plate)
For uniform remote stress $\sigma^\infty$ along $y$ and hole radius $R$, on the $x$-axis ($x>R$):
$$\sigma_y(x,0)=\frac{\sigma^\infty}{2}\Big\{2+\Big(\frac Rx\Big)^2+3\Big(\frac Rx\Big)^4-(K_T^\infty-3)\Big[5\Big(\frac Rx\Big)^6-7\Big(\frac Rx\Big)^8\Big]\Big\}$$
(The slide typesets the first exponent ambiguously; the standard form uses $(R/x)^2$ for the second term.) At $x=R$ this gives $\sigma_y=K_T^\infty\sigma^\infty$.

**Orthotropic SCF of an infinite plate:**
$$K_T^\infty=1+\left[\frac{2}{A_{22}}\left(\sqrt{A_{11}A_{22}}-A_{12}+\frac{A_{11}A_{22}-A_{12}^2}{2A_{66}}\right)\right]^{1/2}$$
(isotropic and quasi-isotropic laminates: $K_T^\infty=3$.)

### 9.4 Whitney–Nuismer failure models
**Point-stress criterion:** failure when stress at distance $d_0$ from the hole edge reaches unnotched strength $\sigma_0$:
$$\sigma_y(x,0)\big|_{x=R+d_0}=\sigma_0$$
$$\boxed{\frac{\sigma_N^\infty}{\sigma_0}=\frac{2}{2+\xi_1^2+3\xi_1^4-(K_T^\infty-3)(5\xi_1^6-7\xi_1^8)},\quad \xi_1=\frac{R}{R+d_0}}$$
**Average-stress criterion:** failure when the **average** stress over distance $a_0$ equals $\sigma_0$:
$$\sigma_0=\frac1{a_0}\int_R^{R+a_0}\sigma_y(x,0)\,dx\;\Rightarrow\;\frac{\sigma_N^\infty}{\sigma_0}=\frac{2(1-\xi_2)}{2-\xi_2^2-\xi_2^4+(K_T^\infty-3)(\xi_2^6-\xi_2^8)},\quad\xi_2=\frac R{R+a_0}$$
**Limits (sanity checks):** $R\to\infty$: $\xi\to1$, $\sigma_N/\sigma_0\to1/K_T^\infty$ (=1/3 quasi-iso). $R\to0$: $\xi\to0$, $\sigma_N/\sigma_0\to1$. For $K_T=3$: point-stress $=\dfrac{2}{2+\xi_1^2+3\xi_1^4}$, average-stress $=\dfrac{2(1-\xi_2)}{2-\xi_2^2-\xi_2^4}$.

**Calibration examples (Fig 7-8):** graphite/epoxy $[0_2/\pm45]_{2s}$: $\sigma_0=802$ MPa, $W=127$ mm, $K_T^\infty=3.49$, $d_0=2.18$ mm, $a_0=6.00$ mm. Boron/aluminum $[\pm45/0_2]_s$: $\sigma_0=844.6$ MPa, $W=25.4$ mm, $K_T^\infty=3.13$, $d_0=0.64$ mm, $a_0=2.20$ mm. $d_0$ and $a_0$ are **fitted characteristic lengths** (material/layup-dependent).

### 9.5 Progressive (fiber-interaction) notch model & PDCOMP
Stress is degraded by a damage factor $d_f$:
$$\bar\sigma=[Q^M(\phi)]\,\mathrm{diag}(d_f,d_f,d_f)\,\bar\epsilon,\qquad d_f=\exp\!\Big[-\Big(\frac{A_f}{\delta^2}\Big)^\beta\Big]$$
$A_f$: area where stress ≥ average tensile strength; $\delta$: **fiber interaction (ineffective) length zone**:
$$\delta=2d\Big(\frac{X_f}{4\tau_y}\Big)^{\frac{\omega}{\omega+1}}\Big[\frac{(\omega+1)L}{d}\Big]^{\frac1{\omega+1}}$$
$d$: fiber diameter, $X_f$: mean fiber strength, $\tau_y$: matrix yield stress, $L$: fiber length (typ. 1 in), $\omega$: Weibull shape parameter. The **PDCOMP** code reproduces notch strength vs panel width (strength falls then plateaus with width; point-stress and classical over-predict large-panel strength for some layups).

### 9.6 Bolted joints
**Joint configurations:** double-lap (symmetric) and single-lap (eccentric). **Failure modes:**
| Mode | Load–displacement signature |
|---|---|
| **Net-tension** | linear, then sudden drop (brittle) |
| **Shear-out** | slightly nonlinear, then drop |
| **Bearing** | progressive: sawtooth plateau (damage accumulates) |

Bearing is the **most desirable (benign) mode**; design joint geometry ($W/D$, $E/D$) to avoid net-tension/shear-out. Bearing strength $=P/(DH)$; increases with $W/D$ and $E/D$ and is layup-dependent.

**Clamping (through-thickness constraint) effect** (T800H/3900-2, $[(90/\pm45/0)_3]_s$, $D=0.25$", $W/D=8$, $E/D=6$): finger-tight → ~4,500 lb; 100 lb clamp → ~5,500 lb; 400 lb clamp → ~6,000 lb. Clamping suppresses delamination and microbuckling under the washer.

**Characteristic-curve method** (failure of bolted joints): failure occurs when, in any ply, the stress state at **any point on a characteristic curve** around the hole satisfies a ply failure criterion:
$$r_c(\theta)=\frac D2+R_{0t}+(R_{0c}-R_{0t})\cos\theta,\qquad -\frac\pi2\le\theta\le\frac\pi2$$
$R_{0t}$, $R_{0c}$ are characteristic lengths (tension / compression sides). Predictions vs data shown for many layups, $W/D=3,5$.

**Multiple loads:** real joints see bearing load plus bypass load (axial $P^A_{bypass}$, transverse $P^T_{bypass}$, gross $P_{gross}$). The **strength envelope** plots normalized bypass stress (vertical) vs normalized bearing stress (horizontal). Quadrants: tension bypass + bearing (TRB), compression bypass + bearing (CRB). Net-tension governs the top (dashed), bearing governs the sides (solid); regions: points A–H around the envelope with FHT (filled-hole tension) at top and bearing-only at ±1 on the horizontal axis. Load offset angle $\theta$ shifts the envelope (shown for $[90/0]_{6s}$, $\theta=0,15,30,45°$).

---

## 10. Delamination (Weeks 8-2, 9-1, 9-2)

### 10.1 Where interlaminar stresses arise
Free straight/curved edges, **ply drops** (internal/external), corners, skin–stiffener interactions, solid–sandwich transitions, holes. They are concentrated in boundary layers about **one laminate thickness** wide.

### 10.2 Free-edge effect — angle-ply laminate under $N_1$
For symmetric $[\pm\theta]_s$ with only $N_1\neq0$ (and $N_2=N_6=0$):
$$\begin{Bmatrix}N_1\\0\\0\end{Bmatrix}=\begin{bmatrix}A_{11}&A_{12}&0\\A_{12}&A_{22}&0\\0&0&A_{66}\end{bmatrix}\begin{Bmatrix}e_1^0\\e_2^0\\e_6^0\end{Bmatrix}\Rightarrow e^0_1=\frac{A_{22}N_1}{A_{11}A_{22}-A_{12}^2},\ e^0_2=\frac{-A_{12}N_1}{A_{11}A_{22}-A_{12}^2},\ e^0_6=0$$
(The laminate-level $A_{16}=A_{26}=0$ because the $\pm\theta$ cancel.) But **per ply**:
$$(\sigma_{12})_k=(Q_{16})_ke_1^0+(Q_{26})_ke_2^0\neq0$$
Each ply wants to shear but its neighbor (opposite sign) pulls the other way. At the **free edge** $\sigma_{12}\to0$ must hold, so equilibrium is carried by the interlaminar shear $\sigma_{13}$ (and normal $\sigma_{33}$), which **rises sharply near $x_2/b\to1$** while $\sigma_{12}$ drops (Pagano–Pipes-type result for $[\pm45]_s$, $b=8h$).

### 10.3 Free-edge effect — cross-ply laminate $[0/90/90/0]$
Under uniaxial $N_1$: $\{N_1,0,0\}=[A]\{e^0\}$; ply stresses $\sigma_1=Q_{11}e^0_1+Q_{12}e^0_2$, $\sigma_2=Q_{12}e^0_1+Q_{22}e^0_2$. The mismatch is in **Poisson's ratio** ($\nu_{xy}$ of 0° vs 90° plies). Out-of-plane normal stress $\sigma_3$ across the width: **compressive in the interior, sharply tensile at the free edge** (Fig 6-17) ⇒ **Mode I** opening of the interface.

### 10.4 Determining interlaminar stresses from equilibrium
Given in-plane stresses in ply $k$, integrate the 3-D equilibrium equations through the thickness:
$$\frac{\partial\sigma_{13}}{\partial x_3}=-\Big(\frac{\partial\sigma_{11}}{\partial x_1}+\frac{\partial\sigma_{12}}{\partial x_2}\Big),\ \ \frac{\partial\sigma_{23}}{\partial x_3}=-\Big(\frac{\partial\sigma_{12}}{\partial x_1}+\frac{\partial\sigma_{22}}{\partial x_2}\Big),\ \ \frac{\partial\sigma_{33}}{\partial x_3}=-\Big(\frac{\partial\sigma_{13}}{\partial x_1}+\frac{\partial\sigma_{23}}{\partial x_2}\Big)$$
$$\sigma_{13}^k(z)=-\int_{z_{k-1}}^{z}\Big[\frac{\partial\sigma_{11}^k}{\partial x_1}+\frac{\partial\sigma_{12}^k}{\partial x_2}\Big]dz'$$
Interface **continuity** conditions: $\sigma^k_{i3}(x_1,x_2,z_k)=\sigma^{k+1}_{i3}(x_1,x_2,z_k)$ for $i=1,2,3$. So if $e_1,e_2,e_6$ are known, in-plane stresses follow from $\bar Q$; then integrate downward from the free surface ($\sigma_{i3}=0$). The classical-lamination solution gives *no* interlaminar stress by itself, so the **free-body (force-balance) argument** is used: shear forces $\iint\sigma_{13}\,dx\,dx_3$, $\iint\sigma_{32}\,dx\,dx_3$ at the interface balance the in-plane forces transferred at the edge.

### 10.5 Fracture modes and energy release rate
| Mode | Name | Dominant stress | Motion |
|---|---|---|---|
| **I** | Opening | $\sigma_{33}$ | faces separate |
| **II** | In-plane shear / sliding | $\sigma_{23}$ (shear in plane of crack, ⟂ front) | faces slide |
| **III** | Tearing / out-of-plane shear | $\sigma_{13}$ | faces tear |

**Strain energy release rate** ($V$ = total potential energy, $a$ = crack size):
$$G_{I,II,III}=-\frac{dV}{da}=-\Big(\frac{dU}{da}-\frac{dW}{da}\Big)=-\Big(\frac{U_{del}-U_{undel}}{\Delta a}-\frac{W_{del}-W_{undel}}{\Delta a}\Big)$$
$U$: strain energy; $W$: work of external loads. Strain energy: $dU=\int\sigma_{ij}de_{ij}$; for linear elastic $U=\int_v\tfrac12\sigma_{ij}e_{ij}\,dv$.

**Criterion:** crack (delamination) advances when
$$G_I>G_{Ic},\quad G_{II}>G_{IIc},\quad G_{III}>G_{IIIc}$$
$G_{Ic},G_{IIc},G_{IIIc}$ are **material properties** from standard tests (DCB, ENF, etc.); $G_I,G_{II},G_{III}$ come from **analysis** (FE / virtual crack closure). Mixed mode: combine with an interaction criterion.

### 10.6 Simple closed-form $G$ for edge delamination (displacement control)
Under **fixed applied strain** $\bar\epsilon_x$, external work does not change ($\Delta W=0$): lost stiffness provides the energy.
$$G=-\frac{\Delta U}{\Delta a}\Big|_{disp.\ ctrl}$$
$$U_{undel}=\tfrac12E_x\bar\epsilon_x^2\,\mathcal V,\qquad U_{del}=\tfrac12E_x^*\bar\epsilon_x^2\,\mathcal V,\qquad \mathcal V=LWH$$
Delaminating the **full width** over length $L$ (so $\Delta a\to$ area $LW$):
$$\boxed{G=\frac{1}{2}H\,\bar\epsilon_x^2\,(E_x-E_x^*)}$$
- $E_x$: undelaminated laminate modulus, $E_x=1/(H\,a_{11})$ with $[a]=[A]^{-1}$ (symmetric laminate under uniaxial load).
- $E_x^*$: modulus of the **fully delaminated** laminate = thickness-weighted average of the sublaminate moduli:
$$E_x^*=\frac{\sum_{i=1}^{m}E_iH_i}{H}$$
$E_i,H_i$: modulus and thickness of sublaminate $i$; $m$ number of sublaminates created.

**Example $[\pm30]_s$ with a mid-plane delamination:** two sublaminates each of thickness $H/2$. Each sublaminate $[\pm30]$ is **no longer symmetric**, so use the full $[ABD]$: invert it with $N_2=N_6=M=0$ to find $\bar\epsilon_1=\alpha_{11}\bar N_1$ (the $\alpha_{11}$ of the full $6\times6$ inverse), then
$$E_{x(\pm30)}^{sub}=\frac{1}{\alpha_{11}\,(H/2)},\qquad E_x^*=\frac{\tfrac H2E^{sub}+\tfrac H2E^{sub}}{H}=E^{sub}$$
(The B-coupling terms $B_{16},B_{26}$ make the sublaminate less stiff than the intact laminate — that difference drives $G$.)

Interpretation: edge delamination occurs when $G\ge G_c$ ⇒ critical strain $\bar\epsilon_c=\sqrt{2G_c/\big[H(E_x-E_x^*)\big]}$. **Thicker laminates and bigger stiffness loss lower the critical strain.** Stacking sequence matters: the same plies in different order give different $E^*$.

---

## 11. Impact Damage, NDT/SHM and Multifunctional Composites (Week 9-2)

### 11.1 Barely Visible Impact Damage (BVID)
- Sources: **tool drops, hail, runway debris, door-surround areas, harsh landing, ground-handling, bird strike, lightning**.
- Danger: little visible dent at the surface but **extensive internal delamination + matrix cracking**; large strength loss in compression (**Compression After Impact, CAI**).
- **Damage vs velocity** (T300/976 $[45_s/-45_s/45_s]$, mass 0.16 kg): below a threshold (~3 m/s) no delamination; above it the first delamination appears and grows with impact velocity (4.15 → 5.89 → 9.02 m/s: small → "peanut/bow-tie" shaped → large with second delamination). Delaminations are elongated **along the fiber direction of the lower ply** at each interface.
- **Damage mechanisms** (e.g., $[0_n/90_m/0_n]$, $[90_n/0_m/90_n]$): (1) **critical matrix crack** — bending crack at the bottom (tension) face or shear crack in mid-thickness; (2) crack hits an interface with different fiber angle ⇒ **delamination**; (3) additional **micro matrix cracks** and a delamination stack ("pine-tree" pattern through thickness). Delamination size is driven by bending stiffness mismatch between adjacent plies.
- Characterize by: C-scan/ultrasound, X-ray, cross-section; predict with FE using progressive damage + cohesive/energy-release models.

### 11.2 Lightning strike protection
Composites are poorly conductive; add **expanded copper mesh/foil** on the surface (or conductive layers/toughened adhesive) to spread current. Example: B787 composite fuselage lightning damage.

### 11.3 Repair
Scarf (tapered) removal of damaged plies, bonded/co-cured **scarf repair** with film adhesive, filler ply, repair plies and extra cap ply; cured with vacuum bag, heating blanket, caul plate, breather/bleeder, perforated/non-perforated parting films (the repair bagging stack mirrors the autoclave stack in §5.1). Bonded repair requires NDI before/after.

### 11.4 Non-destructive testing (Boeing overview slides)
- **Why NDT:** reliability, safety, product quality, cost control, design feedback.
- **Primary structure** (failure ⇒ loss of life/aircraft) generally requires **visual, dimensional and 100% instrumented NDI**; 787 has ~11,000 ft² of fuselage and ~7,000 ft² of wing composite area.
- **Manufacturing defects of concern:** porosity, delaminations, foreign material/objects, disbonds, cracking, wrinkles. **In-service:** delaminations, disbonds, cracking, **moisture ingress, heat damage**; triggers for NDI: BVID, known significant impact, lightning/heat/chemical damage.
- **Ultrasonic testing (UT)** is the primary method: mechanical wave reflection detects interface/planar defects; velocity relates to stiffness ($E\sim\rho v^2$, slide writes $E\sim kv^2$). Outputs: A-scan waveform, **C-scan** images (through-transmission squirters, water-immersion tanks, laser UT).
- Factory vs in-service: controlled environment/throughput vs uncontrolled access, calibration, low-cost systems.

### 11.5 Structural Health Monitoring (SHM)
| NDI | SHM |
|---|---|
| Since 1940s; high human involvement | Built on NDI physics + **in-situ sensors** |
| Local, intermittent, needs access | Autonomous, rapid, remote, real-time |
| Disassembly may be required | No disassembly; digital data for AI analysis |

**Concept/operation:** event detection → failure location → failure severity → mitigation. **Active ultrasonic (guided-wave) sensing** with embedded **PZT** actuator/sensor networks (**SMART Layer®**): actuation pulse → sensor signal compared with the pristine baseline → (1) detect damage, (2) localize, (3) classify/quantify (crack, debond, delamination; size), (4) **prognostics & health management** — health index vs time → remaining useful life (RUL), with states Healthy → Caution → Repair → Failure.

### 11.6 Multifunctional composites: structural batteries (MESC)
- Motivation: eVTOL/eUAV range limited by low specific battery energy and **uncertain battery health** ⇒ conservative flight range. Conventional EV pack ≈ 50% supporting structure + 50% pouch cells by weight ⇒ integrate energy storage into the load-bearing structure.
- **MESC (Multifunctional Energy Storage Composite) box beam:** pouch cells embedded in CFRP; tested in 3-point bending.
- **Health monitoring with embedded PZT sensors** between CFRP and pouch cell: ultrasonic guided waves estimate battery **state of charge (SoC)** and **state of health (SoH)** and detect structural damage; a large change in signal was detected **one mechanical cycle block before a crack was visually observed** (fatigue test).

---

## 12. Quick-Reference Cheat Sheet

### 12.1 Procedure: from ply properties to laminate stress and failure
1. Ply data: $E_x,E_y,G_{xy},\nu_{xy}$ (and $\alpha_x,\alpha_y,\beta_x,\beta_y$; strengths $X_t,X_c,Y_t,Y_c,S$).
2. Build $[S]$ → $[Q]$ (plane stress); rotate each ply: $[\bar Q]_k(\theta_k)$.
3. Compute $z_k$ (mid-plane at 0, $z_0=-H/2$) and $A_{ij},B_{ij},D_{ij}$.
4. Loads: apply $\{N\},\{M\}$ plus $\{N^T\},\{M^T\},\{N^H\},\{M^H\}$ if $\Delta T$ or moisture present. Solve $\{e^0\},\{k\}$ from the $6\times6$ system (or inverse: $[a],[b],[\delta]$).
5. Ply strains $\{e\}_k=\{e^0\}+z\{k\}$; ply stresses $\{\sigma\}_k=[\bar Q]_k(\{e\}_k-\{e^T\}_k-\{e^H\}_k)$.
6. Rotate to material axes: $\{\sigma'\}=[T]\{\sigma\}$ (for stress) and check Tsai–Wu / Hashin / max stress in each ply ⇒ $e_k$ ⇒ $P_f=P_0/e_{max}$ (first-ply).
7. After a ply fails: degrade $[Q]$ (§8.6), recompute; repeat until laminate failure (progressive).
8. Near free edges/holes/ply drops: check interlaminar stresses and $G$ vs $G_c$ (§10); check notch strength (§9).

### 12.2 Common pitfalls
- $[\bar Q]_{11}\neq1/[\bar S]_{11}$; $A_{11}\ne 1/a_{11}$. Use the right one for the boundary condition (clamped vs free).
- Engineering vs tensor shear strain: remember the factor 2 (use Reuter $[R]$).
- Symmetric ⇒ $B=0$; balanced ⇒ $A_{16}=A_{26}=0$; **neither** implies $D_{16}=D_{26}=0$ (symmetric angle-plies still have bending–twisting coupling).
- Residual stress = (constrained strain) − (free strain); it is **not** the thermal strain itself.
- Interlaminar stresses are *not* given by classical lamination theory; they come from equilibrium integration or 3-D/FE analysis.
- Hole-size effect needs a characteristic length ($d_0$ or $a_0$); classical SCF alone is insufficient.

### 12.3 Symmetry/constants summary
| Material class | # independent constants |
|---|---|
| General anisotropic | 21 |
| Monoclinic | 13 |
| Orthotropic | 9 |
| Transversely isotropic (UD ply) | 5 |
| Isotropic | 2 |
| UD ply in plane stress | 4 ($E_x,E_y,G_{xy},\nu_{xy}$) |

### 12.4 Laminate coupling summary
| Type | $B$ | $A_{16},A_{26}$ | $D_{16},D_{26}$ |
|---|---|---|---|
| Symmetric cross-ply $[0/90]_s$ | 0 | 0 | 0 |
| Symmetric angle-ply | 0 | ≠0 | ≠0 |
| Antisymmetric cross-ply $[0/90]_T$ | $B_{11}=-B_{22}$ only | 0 | 0 |
| Antisymmetric angle-ply | ≠0 (incl. $B_{16},B_{26}$) | 0 | 0 |

---

## Appendix: Notes on the source material
- A few slides are **images of scanned/handwritten notes**; I transcribed equations from the images. Where a slide had a typo or ambiguous typesetting (e.g., the exponents in the hole stress distribution, the transversely isotropic shear entry), I noted the standard form.
- Week 8-2 and Week 9-1/9-2 partly repeat earlier material (constitutive laws, failure criteria, notched composites); I merged duplicates.
- The Week 9-1 deck also includes a BVI section (slides 33–38) and Week 9-2 includes embedded Boeing NDT slides and Stanford SACL structural-battery slides; those are summarized in §11 from the slide text and images.
- Always verify formulas against your own lecture notes/textbook before using them on homework or exams.
