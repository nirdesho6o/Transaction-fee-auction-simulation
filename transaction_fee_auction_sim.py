import numpy as np
import matplotlib.pyplot as plt

# ------------------------
# Generate users
# ------------------------
def generate_users(n):
    return np.random.uniform(0, 10, n)


# ------------------------
# First-price auction
# ------------------------
def first_price(values, bids, k):
    winners = np.argsort(bids)[-k:]
    welfare = np.sum(values[winners])
    revenue = np.sum(bids[winners])
    return welfare, revenue


# ------------------------
# Second-price auction
# ------------------------
def second_price(values, bids, k):
    order = np.argsort(bids)
    winners = order[-k:]

    clearing_price = bids[order[-k-1]] if len(bids) > k else 0

    welfare = np.sum(values[winners])
    revenue = clearing_price * k
    return welfare, revenue


# ------------------------
# Simulation
# ------------------------
def run_simulation(n=100, k=10, runs=1000):
    alphas = np.linspace(0.1, 1.0, 10)

    fp_welfare, sp_welfare = [], []
    fp_revenue, sp_revenue = [], []

    for alpha in alphas:
        w1 = w2 = r1 = r2 = 0

        for _ in range(runs):
            values = generate_users(n)

            # --- KEY CHANGE: different behavior ---
            noise = np.random.normal(0, 1, n)

            # First-price: strategic + noisy bids
            bids_fp = alpha * values + noise

            # Second-price: truthful (no shading)
            bids_sp = values

            wf1, rev1 = first_price(values, bids_fp, k)
            wf2, rev2 = second_price(values, bids_sp, k)

            w1 += wf1
            w2 += wf2
            r1 += rev1
            r2 += rev2

        fp_welfare.append(w1 / runs)
        sp_welfare.append(w2 / runs)
        fp_revenue.append(r1 / runs)
        sp_revenue.append(r2 / runs)

    return alphas, fp_welfare, sp_welfare, fp_revenue, sp_revenue


# ------------------------
# Plot
# ------------------------
def plot_results(alphas, fp_welfare, sp_welfare, fp_revenue, sp_revenue):
    plt.figure()
    plt.plot(alphas, fp_welfare, label="First Price Welfare")
    plt.plot(alphas, sp_welfare, label="Second Price Welfare")
    plt.xlabel("Bidding factor (alpha)")
    plt.ylabel("Welfare")
    plt.legend()
    plt.show()

    plt.figure()
    plt.plot(alphas, fp_revenue, label="First Price Revenue")
    plt.plot(alphas, sp_revenue, label="Second Price Revenue")
    plt.xlabel("Bidding factor (alpha)")
    plt.ylabel("Revenue")
    plt.legend()
    plt.show()


# ------------------------
# Run
# ------------------------
if __name__ == "__main__":
    alphas, fp_w, sp_w, fp_r, sp_r = run_simulation()
    plot_results(alphas, fp_w, sp_w, fp_r, sp_r)