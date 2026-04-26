import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

# Black-Scholes Analytical Price
def black_scholes_call(S0, K, T, r, sigma):
    d1 = (np.log(S0/K) + (r + 0.5*sigma**2)*T) / (sigma*np.sqrt(T))
    d2 = d1 - sigma*np.sqrt(T)
    return S0 * norm.cdf(d1) - K * np.exp(-r*T) * norm.cdf(d2)

# Monte Carlo Simulation (with antithetic variance reduction and control variates)
def monte_carlo_call(S0, K, T, r, sigma, N, antithetic=True, control_variate=True):

    Z = np.random.randn(N)

    if antithetic:
        Z_neg = -Z

        ST1 = S0 * np.exp((r - 0.5*sigma**2)*T + sigma*np.sqrt(T)*Z)
        ST2 = S0 * np.exp((r - 0.5*sigma**2)*T + sigma*np.sqrt(T)*Z_neg)

        payoff1 = np.maximum(ST1 - K, 0)
        payoff2 = np.maximum(ST2 - K, 0)

        # Pairwise averages
        Y = 0.5 * (payoff1 + payoff2)
        X = 0.5 * (ST1 + ST2)

    else:
        ST = S0 * np.exp((r - 0.5*sigma**2)*T + sigma*np.sqrt(T)*Z)
        Y = np.maximum(ST - K, 0)
        X = ST

    if control_variate:
        EX = S0 * np.exp(r*T)

        cov = np.cov(Y, X)[0, 1]
        var = np.var(X)
        beta = cov / var

        Y_cv = Y - beta * (X - EX)
    else:
        Y_cv = Y

    price = np.exp(-r*T) * np.mean(Y_cv)

    # Correct standard error (now independent across i)
    std_error = np.std(Y_cv) / np.sqrt(len(Y_cv))
    ci_low = price - 1.96 * std_error
    ci_high = price + 1.96 * std_error

    return price, ci_low, ci_high
