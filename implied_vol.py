import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
from pricing import black_scholes_call 


# Analytic vega value under Black-Scholes framework
def black_scholes_vega(S0, K, T, r, sigma):
    d1 = (np.log(S0/K) + (r + 0.5*sigma**2)*T) / (sigma*np.sqrt(T))
    return S0 * norm.pdf(d1) * np.sqrt(T)



# Implied volatility by Newton–Raphson approach
def implied_vol_newton(C_market, S0, K, T, r,
                      sigma_init=0.2, tol=1e-6, max_iter=100):

    sigma = sigma_init

    for i in range(max_iter):
        price = black_scholes_call(S0, K, T, r, sigma)
        vega = black_scholes_vega(S0, K, T, r, sigma)

        diff = price - C_market

        if abs(diff) < tol:
            return sigma, i+1, True  # converged

        if vega < 1e-8:
            return sigma, i+1, False  # failed

        sigma = sigma - diff / vega

    return sigma, max_iter, False


# Implied volatility by bisection approach

def implied_vol_bisection(C_market, S0, K, T, r,
                         low=1e-6, high=3.0, tol=1e-6, max_iter=100):

    for i in range(max_iter):
        mid = 0.5 * (low + high)
        price = black_scholes_call(S0, K, T, r, mid)

        if abs(price - C_market) < tol:
            return mid, i+1, True

        if price > C_market:
            high = mid
        else:
            low = mid

    return mid, max_iter, False
