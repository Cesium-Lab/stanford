clc
clear
close all
format short g

%% Problem 2
% Units: ksi and in throughout, so stresses are ksi and N is kip/in

% T800/3900-2
material.E1 = 23.2e3;
material.E2 = 1.30e3;
material.G = 0.90e3;
material.nu1 = 0.28;

material.Xt = 412;
material.Xc = 225;
material.Yt = 10;
material.Yc = 24.3;
material.S = 10;

material.h = 0.007;

% Vessel, plies listed inside to outside, 0 deg = vessel axis
angles = [0 60 -60 90 90 -60 60 0];
num_layers = numel(angles);
thickness = num_layers * material.h;  % in

D_outer = 20;       % in
L = 8 * 12;         % in

Q = getQ(material.E1, material.E2, material.G, material.nu1);

T = @(x) [
    cos(x)*cos(x)   sin(x)*sin(x)  2*cos(x)*sin(x);
    sin(x)*sin(x)   cos(x)*cos(x) -2*cos(x)*sin(x);
    -sin(x)*cos(x) sin(x)*cos(x)   cos(x)*cos(x)-sin(x)*sin(x)];

% Each ply is an annulus, stepping inward from the outer surface
d_out = D_outer - 2 * (num_layers - (1:num_layers)) * material.h;
d_in = d_out - 2 * material.h;

[A,~,~,alpha,~,~,Qbar] = laminate(Q, T, angles, material.h);
Q11 = squeeze(Qbar(1,1,:))';
Q66 = squeeze(Qbar(3,3,:))';

%% Part a: bending rigidity
fprintf('\n==================== Part a ====================\n');
I = pi/64 * (d_out.^4 - d_in.^4);
EI = sum(Q11 .* I);  % kip*in^2
fprintf('EI = %.4e lbf*in^2\n', 1e3 * EI);

%% Part b: torsional rigidity
fprintf('\n==================== Part b ====================\n');
J = pi/32 * (d_out.^4 - d_in.^4);
GJ = sum(Q66 .* J);  % kip*in^2
fprintf('GJ = %.4e lbf*in^2\n', 1e3 * GJ);

%% Part c: Minimal pressure at which first ply failure occurs
fprintf('\n==================== Part c ====================\n');
R = (D_outer - thickness) / 2;  % mean radius

P = 0:0.1:10000;   % psi (NOT KSI)

N = [P*R/2; P*R; zeros(size(P))] / 1e3;   % kip/in
eps = alpha * N;

F1 = 1/material.Xt - 1/material.Xc;
F2 = 1/material.Yt - 1/material.Yc;
F11 = 1/(material.Xt*material.Xc);
F22 = 1/(material.Yt*material.Yc);
F66 = 1/material.S^2;
F12 = -0.5/sqrt(material.Xt*material.Xc*material.Yt*material.Yc);

p_fail = inf(1, num_layers);

for k = 1:num_layers
    s = Q / T(deg2rad(angles(k)))' * eps;   % ply axes, 3 x numel(P)
    FI = F1*s(1,:) + F2*s(2,:) + F11*s(1,:).^2 + F22*s(2,:).^2 + F66*s(3,:).^2 + 2*F12*s(1,:).*s(2,:);
    
    i_fail = find(FI >= 1, 1);
    if ~isempty(i_fail)
        p_fail(k) = P(i_fail);  % rip
    end
end

Pe = min(p_fail);
fprintf('Pe = %.1f psi\n', Pe);

%% Part d: maximum pressure with Yamada-Sun
fprintf('\n==================== Part d ====================\n');
small = 1e-6;
Q_YamSun = getQ(material.E1, small*material.E2, material.G, small*material.nu1);
[~,~,~,alpha_YamSun] = laminate(Q_YamSun, T, angles, material.h);
eps_YamSun = alpha_YamSun * N;

p_fail_ys = inf(1, num_layers);
for k = 1:num_layers
    s = Q_YamSun / T(deg2rad(angles(k)))' * eps_YamSun;
    X = material.Xt*(s(1,:) >= 0) + material.Xc*(s(1,:) < 0);
    index = (s(1,:)./X).^2 + (s(3,:)/material.S).^2;
    i_fail = find(index >= 1, 1);
    if ~isempty(i_fail)
        p_fail_ys(k) = P(i_fail);
    end
end
Pf = min(p_fail_ys);
fprintf('Pf = %.1f psi\n', Pf);

%% Part e: hole, point-stress criterion
fprintf('\n==================== Part e ====================\n');
d_hole = 2;         % in
d0 = 0.04;          % in, point-stress characteristic distance
xi = (d_hole/2) / (d_hole/2 + d0);

% so it can be done with both axial and transverse
K = @(A_load, A_trans) 1 + sqrt(2/A_trans * (sqrt(A_load*A_trans) - A(1,2) + (A_load*A_trans - A(1,2)^2)/(2*A(3,3))));
ratio = @(K_inf) (2 + xi^2 + 3*xi^4 - (K_inf - 3) * (5*xi^6 - 7*xi^8)) / 2;

% Axial (x) is 0 deg, hoop (y) is 90 deg
P_hole_axial = min(p_fail_ys(angles == 0)) / ratio(K(A(1,1), A(2,2)));
P_hole_hoop = min(p_fail_ys(angles == 90)) / ratio(K(A(2,2), A(1,1)));

fprintf('Axial: P with hole = %.1f psi\n', P_hole_axial);
fprintf('Hoop:  P with hole = %.1f psi\n', P_hole_hoop);
fprintf('Actual P for failure  = %.1f psi\n', min(P_hole_axial, P_hole_hoop));

%% Functions (same as first problem)

function Q = getQ(E1, E2, G12, nu12)
    nu21 = E2 / E1 * nu12;
    Q = [
        E1/(1-nu12*nu21)      nu12*E2/(1-nu12*nu21) 0;
        nu12*E2/(1-nu12*nu21) E2/(1-nu12*nu21)      0;
        0                     0                     G12
        ];
end

function [A, B, D, alpha, beta, delta, Qbar] = laminate(Q, T_func, angles, t_ply)
    n = numel(angles);
    z = linspace(-n*t_ply/2, n*t_ply/2, n+1);
    A = zeros(3); B = zeros(3); D = zeros(3);
    Qbar = zeros(3, 3, n);  % one per ply
    for k = 1:n
        Tk = T_func(deg2rad(angles(k)));
        Qbar(:,:,k) = Tk \ Q / Tk';
        A = A + Qbar(:,:,k) * (z(k+1) - z(k));
        B = B + Qbar(:,:,k) * (z(k+1)^2 - z(k)^2) / 2;
        D = D + Qbar(:,:,k) * (z(k+1)^3 - z(k)^3) / 3;
    end

    ABD = [A B; B' D];
    compliance = ABD \ eye(6);

    alpha = compliance(1:3,1:3);
    beta = compliance(1:3,4:6);
    delta = compliance(4:6,4:6);
end
