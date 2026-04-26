# Monte Carlo Option Pricing & Implied Volatility

## Overview
This project implements a Monte Carlo simulation framework for pricing European call options under the Black–Scholes model and compares results from different numerical methods with the analytical solution.

The project also studies convergence behavior and variance reduction using antithetic sampling.

---

## Methods

### 1. Black–Scholes Analytical Pricing
Closed-form solution used as a benchmark for Monte Carlo estimates.

### 2. Monte Carlo Simulation
Simulates terminal asset prices under the geometric Brownian motion assumption:

- Direct sampling of terminal distribution
- Optional antithetic variance reduction

### 3. Variance Reduction
Implemented antithetic variates to reduce estimator variance and improve convergence stability.

---

## Numerical Experiments

- Compared Monte Carlo estimates with analytical Black–Scholes price
- Studied convergence behavior as a function of simulation size (10² to 10⁶)
- Analyzed absolute pricing error vs sample size

---

## Key Results

- Monte Carlo estimator converges to analytical solution as sample size increases
- Antithetic variates improve variance reduction and stabilize convergence

---

## Visualization

- Monte Carlo convergence curve
- Log-log error decay vs sample size

---

## Tech Stack

- Python
- NumPy
- SciPy
- Matplotlib