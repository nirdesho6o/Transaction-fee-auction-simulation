# Blockchain Transaction Fee Auction Simulation

## Overview

This project studies how blockchains decide which transactions get included in a block when space is limited.

Users attach fees (bids) to their transactions, and the system selects the highest bids. This creates an auction for block space.

We simulate different auction mechanisms and study how user behavior affects outcomes.

---

## Mechanisms Compared

### First-Price Auction
- Users pay their own bid  
- Users tend to bid lower than their true value (strategic behavior)

### Second-Price Auction
- Winners pay a common cutoff price  
- Encourages more truthful bidding

---

## What We Measure

- Social Welfare → total value of selected users  
- Revenue → total fees collected  

---

## Method

1. Generate users with random true values  
2. Model bidding behavior:
   - First-price:  
     bid = alpha * value + noise  
   - Second-price:  
     bid = value  
3. Select top-k bids (block capacity)  
4. Compute welfare and revenue  
5. Repeat many times and average results  

We vary alpha (0.1 to 1.0) to simulate how strategic users are.

---

## Results

![Welfare Plot](images/Figure_1.png)

---

## Observations

- Second-price auction gives consistently high welfare  
- First-price auction performs worse when users bid strategically  
- As alpha approaches 1, performance improves  

---

## Key Insight

Auction design affects user behavior, and behavior affects efficiency.

Systems that encourage truthful bidding lead to better outcomes.

---

## How to Run

`pip install numpy matplotlib`  
`python simulation.py`  

---

## Notes

This is a simplified simulation:
- Uses random noise to model imperfect behavior  
- Does not model full game-theoretic equilibrium  

---

## Takeaway

Better mechanism design leads to better system performance.