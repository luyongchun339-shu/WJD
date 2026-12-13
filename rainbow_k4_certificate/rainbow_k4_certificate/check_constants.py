"""Exact rational checks of the numerical comparisons and exact values in Sections 2-4 of the paper.

Variable names follow the paper, and every output line names the lemma (or proof) it belongs to.
Only the Python standard library is used. The counting arguments of the paper are not checked here.
For m >= 6 the paper reduces each comparison to the case m = 6 by monotonicity in m; that case is checked.
"""
from fractions import Fraction as F

n_less = n_equal = 0


def less(label, small, big):
    """Check small < big exactly and print the margin big - small."""
    global n_less
    margin = big - small
    assert margin > 0, (label, margin)
    n_less += 1
    print(f"{label}   [margin {margin}]")


def equal(label, lhs, rhs):
    """Check lhs = rhs exactly."""
    global n_equal
    assert lhs == rhs, (label, lhs, rhs)
    n_equal += 1
    print(f"{label}   [exact]")


# ------------------------------------------------------------------------------------------
print("Sections 2 and 3, the case k = 6 (m = 5)")
k, m = 6, 5
T = F(1, 20550)                      # T for m = 5
mu, nu = F(61, 500), F(39, 400)      # mu and nu for m = 5 in the proof of Lemma 2.8
L = F(439, 2000) * F(39, 400)**3     # L for m = 5
eta = F(1, 100*k)                    # eta = 1/(100k)

less("Lemma 2.6: 2/15 < 343/2500", F(2, 15), F(343, 2500))
less("Lemma 2.6: (343/2500)^5 < T, so beta = T^(1/5) > 343/2500 > 2/15", F(343, 2500)**5, T)
less("Lemma 2.6: T < (1/5)^5, so beta < 1/5", T, F(1, 5)**5)
equal("Lemma 2.6: 2/5 - 2*(343/2500) = 157/1250, so 2/5 - 2*beta < 157/1250", F(2, 5) - 2*F(343, 2500), F(157, 1250))
equal("Lemma 2.6: k^(k-1) - 1 = 7775", k**(k-1) - 1, 7775)
less("Lemma 2.6: 2*beta^5 + (157/1250)^5 < 1/7775", 2*T + F(157, 1250)**5, F(1, 7775))
equal("Lemma 2.8: m*mu + (m-1)*nu = 1", m*mu + (m-1)*nu, 1)
equal("Lemma 2.8: (mu+nu)*nu^(m-2) = L", (mu + nu)*nu**(m-2), L)
less("Lemma 2.8: (mu+nu)*mu^(m-1) < T", (mu + nu)*mu**(m-1), T)
equal("Lemma 3.2: 1/(2^4*5^5) + eta/5^5 = 1/50000 + 1/1875000", F(1, 2**4 * 5**5) + eta/5**5, F(1, 50000) + F(1, 1875000))
less("Lemma 3.2: 1/50000 + 1/1875000 < 1/46650 = 1/(k^k - k)", F(1, 50000) + F(1, 1875000), F(1, k**k - k))
C = (k**k - k)*L / (2*(k - 2))
equal("Proof of Theorem 1.2: C = (k^k - k)L/(2(k-2)) = 24296291253/20480000000", C, F(24296291253, 20480000000))
less("Proof of Theorem 1.2: C < 43/36", C, F(43, 36))
equal("Proof of Theorem 1.2: 1 + 1/6 + 1/36 = 43/36", 1 + F(1, 6) + F(1, 36), F(43, 36))

# ------------------------------------------------------------------------------------------
print()
print("Sections 2 and 3, the case k >= 7 (m >= 6), at m = 6")
k, m = 7, 6
eta = F(1, 100*k)
less("Lemma 2.6: 2(7/10)^6 + (3/5)^6 < 1/3", 2*F(7, 10)**6 + F(3, 5)**6, F(1, 3))
less("Lemma 2.8: 2*(13/12)*e*(5/7)^6 < 1, checked with e < 3", 2*F(13, 12)*3*F(5, 7)**6, 1)
equal("Lemma 3.2: 3k/2^(m-1) + 3k*eta = 21/32 + 3/100", F(3*k, 2**(m-1)) + 3*k*eta, F(21, 32) + F(3, 100))
less("Lemma 3.2: 21/32 + 3/100 < 1", F(21, 32) + F(3, 100), 1)
equal("Proof of Theorem 1.2: 3k(2m+1)/(2^m(m-1)) = 273/320", F(3*k*(2*m + 1), 2**m * (m - 1)), F(273, 320))
less("Proof of Theorem 1.2: 273/320 < 1", F(273, 320), 1)

# ------------------------------------------------------------------------------------------
print()
print("Section 4, the case k = 4")
c = F(2761, 100000)                  # c in Lemma 4.1
gamma = F(469546120565657, 63 * 10**19)
D = 10**9
b_0 = F(59605, 10**7)                # constants of Lemma 4.2
alpha = F(244287, 10**6)
u = F(255713, 10**6)
f_0 = F(84609, 10**9)
epsilon = F(1, 36) - F(2760856, 10**8)


def h(x):
    """h(x) = 257x/9000 - x^2/36 in the proof of Lemma 4.2."""
    return F(257, 9000)*x - x*x/36


def psi(x, p):
    """psi(x) in the proof of Lemma 4.2, with p = p_{i_0}."""
    return x*x - F(35, 9)*(p*p + (x - p)**2/3) + F(27, 1000)*(1 - x)


def psi_prime(x, p):
    """psi'(x) = -16x/27 + 70p/27 - 0.027."""
    return -F(16, 27)*x + F(70, 27)*p - F(27, 1000)


equal("Appendix A: 30240*D^2*gamma = 22538213787151536, the maximum printed by verify.cpp", 30240 * D**2 * gamma, 22538213787151536)
equal("Lemma 4.2: 257/9000 = 1/18 - 0.027, so Phi = 1/36 - 35V/9 - 2f - h(b)", F(257, 9000), F(1, 18) - F(27, 1000))
less("Lemma 4.2: epsilon < h(b_0)", epsilon, h(b_0))
less("Lemma 4.2: epsilon < h(1)", epsilon, h(F(1)))
less("Lemma 4.2: epsilon/2 < f_0", epsilon/2, f_0)
less("Lemma 4.2: 27*epsilon/140 < 0.005713^2", F(27, 140)*epsilon, F(5713, 10**6)**2)
less("Lemma 4.2: 0.2427 < (1-b_0)/4 - 0.005713", F(2427, 10**4), (1 - b_0)/4 - F(5713, 10**6))
less("Lemma 4.2: 0 < psi'(1) when p_{i_0} = 0.2427", 0, psi_prime(F(1), F(2427, 10**4)))
for p in (F(0), F(1, 4), F(1)):      # both sides are quadratic in p, so three values suffice
    equal(f"Lemma 4.2: psi(1) = 1/36 - (140/27)(p_{{i_0}} - 1/4)^2 at p_{{i_0}} = {p}", psi(F(1), p), F(1, 36) - F(140, 27)*(p - F(1, 4))**2)
equal("Lemma 4.2: alpha = 1/4 - 0.005713", alpha, F(1, 4) - F(5713, 10**6))
equal("Lemma 4.2: u = 1/4 + 0.005713", u, F(1, 4) + F(5713, 10**6))
equal("Lemma 4.3(i): (2/21)/6 = 1/63", F(2, 21)/6, F(1, 63))
less("Lemma 4.3(ii): 0.02760856 < c = 0.02761", F(2760856, 10**8), c)
less("Lemma 4.3(iii): 1 - 35*alpha/9 - 0.0135 < 0.037", 1 - F(35, 9)*alpha - F(135, 10**4), F(37, 1000))
less("Lemma 4.5: 0.0426 < (alpha^2 - b_0 - 2f_0)/(1+u)", F(426, 10**4), (alpha**2 - b_0 - 2*f_0)/(1 + u))
equal("Lemma 4.5: 0.037*(0.0426 - 0.037) = 0.0002072", F(37, 1000)*(F(426, 10**4) - F(37, 1000)), F(2072, 10**7))
less("Lemma 4.5: 2f_0 < 0.00017", 2*f_0, F(17, 10**5))
less("Lemma 4.5: 0.00017 < 0.0002072", F(17, 10**5), F(2072, 10**7))
less("Lemma 4.6: (2/3)^3 < 1/2, so 4/3 < 2t for t = 2^(-1/3)", F(2, 3)**3, F(1, 2))
less("Lemma 4.6: (79/100)^3 < 1/2, so t > 79/100", F(79, 100)**3, F(1, 2))
equal("Lemma 4.6: 4/3 - 79/100 = 163/300", F(4, 3) - F(79, 100), F(163, 300))
less("Lemma 4.6: 1/2 + (163/300)^3 < 2/3", F(1, 2) + F(163, 300)**3, F(2, 3))
bound = F(2, 3)*((1 - alpha)/3)**3 + u**2/27 + b_0/4
equal("Lemma 4.6: (2/3)((1-alpha)/3)^3 + u^2/27 + b_0/4 = 590023080346752097/(405*10^17)", bound, F(590023080346752097, 405 * 10**17))
less("Lemma 4.6: 590023080346752097/(405*10^17) < 1/63", bound, F(1, 63))
less("Lemma 4.6: (3/4)^3 < 1/2, so rho > 1/2 gives rho^(1/3) > 3/4", F(3, 4)**3, F(1, 2))
less("Lemma 4.6: 3u/4 < 1/4", 3*u/4, F(1, 4))
equal("Lemma 4.6: alpha^2 - 5u/24 - b_0 = 1326290107/(3*10^12)", alpha**2 - F(5, 24)*u - b_0, F(1326290107, 3 * 10**12))
less("Lemma 4.6: 0 < alpha^2 - 5u/24 - b_0", 0, alpha**2 - F(5, 24)*u - b_0)
less("Lemma 4.7: b_0 < alpha^2", b_0, alpha**2)
less("Proof of Theorem 1.3: u + b_0 < 1/2", u + b_0, F(1, 2))

print()
print(f"PASS: {n_less} strict inequalities and {n_equal} exact values hold in exact rational arithmetic.")
