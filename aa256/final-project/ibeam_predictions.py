"""Predicted 3-point-bend stiffness and strength of the group 14 C-channel I-beam.

Thin-walled beam model built from CLT laminate stiffnesses:
  - flanges carry bending as membrane load, web adds its own in-plane bending
  - web carries the transverse shear (shear flow from modulus-weighted Q)
  - midspan deflection = bending + shear terms
  - strength from ply stresses (max stress and Tsai-Wu) plus local buckling of the
    compression-flange outstands
"""

import numpy as np

# T800/3900-2 ply properties (psi, in)
E1, E2, NU12, G12 = 23.2e6, 1.30e6, 0.28, 0.90e6
XT, XC, YT, YC, S = 412e3, 225e3, 10e3, 24.3e3, 10e3
T_PLY = 0.007

# geometry (in); aluminum mandrels removed before test
SPAN = 12.0
H_WEB = 1.0                      # web height between flange inner faces (mandrel height)
B_FLANGE = 1.0                   # flange width (K cap plies)
FLANGE = [0, 0, 45, -45, -45, 45, 0, 0]          # outer K caps, C-channel legs, M plies
WEB = [45, -45, -45, 45, 45, -45, -45, 45]       # two [+45/-45]_s C-channel webs

# measured (group14.dat, see ibeam_group14.py)
K_MEAS = 1262.0     # N/mm, 20-50% of peak, includes fixture compliance
P_FIRST_DROP = 1709.0   # N
P_PEAK = 2636.0     # N

LBF_TO_N = 4.448222
LBF_PER_IN_TO_N_PER_MM = LBF_TO_N / 25.4


def q_ply() -> np.ndarray:
    """Reduced stiffness of a ply in material axes."""
    nu21 = NU12 * E2 / E1
    d = 1 - NU12 * nu21
    return np.array([[E1 / d, NU12 * E2 / d, 0],
                     [NU12 * E2 / d, E2 / d, 0],
                     [0, 0, G12]])


def strain_to_ply(theta: float) -> np.ndarray:
    """Maps laminate strains (ex, ey, gxy) to ply strains (e1, e2, g12)."""
    c, s = np.cos(np.radians(theta)), np.sin(np.radians(theta))
    return np.array([[c*c, s*s, c*s],
                     [s*s, c*c, -c*s],
                     [-2*c*s, 2*c*s, c*c - s*s]])


def q_bar(theta: float) -> np.ndarray:
    Te = strain_to_ply(theta)
    return Te.T @ q_ply() @ Te


def abd(layup: list[int]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    n = len(layup)
    z = (np.arange(n + 1) - n / 2) * T_PLY
    A, B, D = np.zeros((3, 3)), np.zeros((3, 3)), np.zeros((3, 3))
    for k, theta in enumerate(layup):
        Q = q_bar(theta)
        A += Q * (z[k+1] - z[k])
        B += Q * (z[k+1]**2 - z[k]**2) / 2
        D += Q * (z[k+1]**3 - z[k]**3) / 3
    return A, B, D


def ply_stresses(layup: list[int], eps0: np.ndarray) -> list[np.ndarray]:
    """Material-axis stresses in each ply for a midplane strain (no curvature)."""
    return [q_ply() @ strain_to_ply(theta) @ eps0 for theta in layup]


def max_stress_factor(sig: np.ndarray) -> float:
    """Load multiplier to reach first max-stress failure."""
    s1, s2, t12 = sig
    lims = [(XT if s1 > 0 else XC) / abs(s1) if s1 else np.inf,
            (YT if s2 > 0 else YC) / abs(s2) if s2 else np.inf,
            S / abs(t12) if t12 else np.inf]
    return min(lims)


def tsai_wu_factor(sig: np.ndarray) -> float:
    """Load multiplier R solving Tsai-Wu(R*sig) = 1."""
    s1, s2, t12 = sig
    F1, F2 = 1/XT - 1/XC, 1/YT - 1/YC
    F11, F22, F66 = 1/(XT*XC), 1/(YT*YC), 1/S**2
    F12 = -0.5 * np.sqrt(F11 * F22)
    a = F11*s1**2 + F22*s2**2 + F66*t12**2 + 2*F12*s1*s2
    b = F1*s1 + F2*s2
    return (-b + np.sqrt(b*b + 4*a)) / (2*a)


def first_ply_failure(layup: list[int], eps0_per_lbf: np.ndarray) -> tuple[float, float, int]:
    """(max stress, Tsai-Wu) failure loads in lbf and the critical ply angle (Tsai-Wu)."""
    sigs = ply_stresses(layup, eps0_per_lbf)
    ms = min(max_stress_factor(s) for s in sigs)
    tw = [tsai_wu_factor(s) for s in sigs]
    i = int(np.argmin(tw))
    return ms, tw[i], layup[i]


def main() -> None:
    Af, _, Df = abd(FLANGE)
    Aw, _, Dw = abd(WEB)
    af, aw = np.linalg.inv(Af), np.linalg.inv(Aw)
    t_f, t_w = len(FLANGE) * T_PLY, len(WEB) * T_PLY

    # equivalent membrane moduli
    Ex_f, Ex_w = 1 / (af[0, 0] * t_f), 1 / (aw[0, 0] * t_w)
    Gxy_w = 1 / (aw[2, 2] * t_w)

    # modulus-weighted section properties (lbf*in^2, lbf)
    z_f = H_WEB / 2 + t_f / 2
    EI_flanges = 2 * (B_FLANGE / af[0, 0] * z_f**2 + B_FLANGE * Df[0, 0])
    EI_web = Ex_w * t_w * H_WEB**3 / 12
    EI = EI_flanges + EI_web
    GA = Gxy_w * t_w * H_WEB

    # midspan stiffness: bending + shear deflection
    c_bend = SPAN**3 / (48 * EI)
    c_shear = SPAN / (4 * GA)
    k = 1 / (c_bend + c_shear)
    k_bend_only = 1 / c_bend

    # strength per 1 lbf midspan load
    M, V = SPAN / 4, 0.5
    eps_x = M * z_f / EI                                    # flange membrane strain magnitude
    eps_top = af[:, 0] / af[0, 0] * -eps_x                  # compression flange
    eps_bot = af[:, 0] / af[0, 0] * eps_x                   # tension flange
    EQ = B_FLANGE / af[0, 0] * z_f + Ex_w * t_w * (H_WEB / 2)**2 / 2
    q = V * EQ / EI                                         # web shear flow at neutral axis
    eps_web = aw[:, 2] * q

    fails = {
        'compression flange': first_ply_failure(FLANGE, eps_top),
        'tension flange': first_ply_failure(FLANGE, eps_bot),
        'web shear': first_ply_failure(WEB, eps_web),
    }

    # local buckling of compression-flange outstands: long plate, one edge free,
    # web edge simply supported (conservative); half-wavelength taken as half-span
    b_out = (B_FLANGE - t_w) / 2
    a_wave = SPAN / 2
    Nx_cr = 12 * Df[2, 2] / b_out**2 + np.pi**2 * Df[0, 0] / a_wave**2
    Nx_per_lbf = eps_x / af[0, 0]
    P_buckle = Nx_cr / Nx_per_lbf

    print('Laminate equivalent moduli')
    print(f'  flange Ex = {Ex_f/1e6:.2f} Msi, web Ex = {Ex_w/1e6:.2f} Msi, web Gxy = {Gxy_w/1e6:.2f} Msi')
    print('Section')
    print(f'  t_flange = t_web = {t_f:.3f} in, flange centroid z = {z_f:.3f} in')
    print(f'  EI = {EI:.0f} lbf*in^2 (flanges {EI_flanges/EI:.0%}, web {EI_web/EI:.0%}), GA = {GA:.0f} lbf')
    print('Stiffness')
    print(f'  bending only: {k_bend_only*LBF_PER_IN_TO_N_PER_MM:.0f} N/mm')
    print(f'  bending + shear: {k*LBF_PER_IN_TO_N_PER_MM:.0f} N/mm '
          f'(shear is {c_shear/(c_bend+c_shear):.0%} of deflection)')
    print(f'  measured: {K_MEAS:.0f} N/mm ({K_MEAS/(k*LBF_PER_IN_TO_N_PER_MM):.0%} of predicted)')
    print('Strength (first-ply failure, midspan load)')
    for name, (ms, tw, ang) in fails.items():
        print(f'  {name:<19} max stress {ms*LBF_TO_N:6.0f} N, Tsai-Wu {tw*LBF_TO_N:6.0f} N '
              f'(critical ply {ang:+d} deg)')
    print(f'  flange outstand buckling (b = {b_out:.3f} in): {P_buckle*LBF_TO_N:.0f} N')
    print(f'  measured: first load drop {P_FIRST_DROP:.0f} N, peak {P_PEAK:.0f} N')


if __name__ == '__main__':
    main()
