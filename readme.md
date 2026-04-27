# Monte Carlo Option Pricing & Implied Volatility

This project implements and analyzes numerical methods for European option pricing and implied volatility under the Black–Scholes framework.

It focuses on understanding convergence behavior, variance reduction techniques, and numerical root-finding methods.

---

## 🔍 Key Components

### 1. Monte Carlo Option Pricing
- Simulates European call option prices using Monte Carlo methods
- Compares numerical results against the analytical Black–Scholes solution
- Studies convergence behavior as the number of simulations increases

---

### 2. Variance Reduction Techniques
- Implements antithetic variates and control variates
- Compares their impact on estimator variance and efficiency
- Demonstrates significant variance reduction compared to standard Monte Carlo

---

### 3. Implied Volatility Estimation
- Computes implied volatility from market prices using:
  - Newton’s method
  - Bisection method
- Compares convergence speed and numerical stability of both methods

---

## 📊 Key Insights

- Monte Carlo error decreases approximately at rate \(O(N^{-1/2})\)
- Variance reduction techniques significantly improve estimator efficiency
- Newton’s method converges faster but is sensitive to initialization
- Bisection is more robust but slower

---

## 📁 Project Structure

- `pricing.py` — Black–Scholes pricing and Monte Carlo implementation  
- `implied_vol.py` — Implied volatility solvers (Newton & bisection)  
- `notebook.ipynb` — Experiments, visualization, and analysis  
- `plots` — Plots and results

---

## ⚙️ Methods Summary

- Black–Scholes closed-form pricing  
- Monte Carlo simulation  
- Antithetic variates  
- Control variates  
- Newton’s method for root finding  
- Bisection method  

---
## Tech Stack

- Python
- NumPy
- SciPy
- Matplotlib