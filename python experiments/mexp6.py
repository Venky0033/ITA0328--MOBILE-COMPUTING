
import numpy as np
import matplotlib.pyplot as plt

# Random number generator
rng = np.random.default_rng(1)

# Simulation parameters
U = 6
TTI = 2000

# Average SNR for six users
mean_snr_db = np.array([25, 20, 15, 10, 5, 0])
mean_snr = 10 ** (mean_snr_db / 10)

# Rayleigh fading channel
rate = np.log2(
    1 + mean_snr * rng.exponential(1.0, (TTI, U))
)


# Jain's fairness index
def jain(x):
    return x.sum()**2 / (len(x) * (x**2).sum())


# Scheduler simulation
def simulate(policy):

    served = np.zeros(U)
    avg = np.ones(U)

    for t in range(TTI):

        if policy == 'RR':
            u = t % U

        elif policy == 'MaxCI':
            u = np.argmax(rate[t])

        else:
            u = np.argmax(rate[t] / avg)

        served[u] += rate[t, u]

        inst = np.zeros(U)
        inst[u] = rate[t, u]

        avg = 0.99 * avg + 0.01 * inst

    return served / TTI


# Run all three schedulers
policies = ['RR', 'MaxCI', 'PF']

results = {}

print("OFDMA Scheduler Performance\n")

print(f"{'Scheduler':>10}", end="")

for i in range(U):
    print(f"{'U'+str(i+1):>9}", end="")

print(f"{'Total':>10}{'Jain':>10}")

for p in policies:

    th = simulate(p)
    results[p] = th

    print(f"{p:>10}", end="")

    for v in th:
        print(f"{v:9.3f}", end="")

    print(f"{th.sum():10.3f}{jain(th):10.3f}")


# Graph 1: Per-user throughput
plt.figure(figsize=(9, 5))

users = np.arange(1, U + 1)
width = 0.25

for i, p in enumerate(policies):
    plt.bar(
        users + (i-1)*width,
        results[p],
        width,
        label=p
    )

plt.xlabel("Users")
plt.ylabel("Throughput (bits/s/Hz)")
plt.title("Per-User Throughput Comparison")
plt.xticks(users)
plt.grid(axis='y')
plt.legend()
plt.tight_layout()
plt.show()


# Graph 2: Total throughput
total = [results[p].sum() for p in policies]

plt.figure(figsize=(8, 5))
plt.bar(policies, total)

plt.xlabel("Scheduling Algorithm")
plt.ylabel("Total Throughput")
plt.title("Total Throughput Comparison")
plt.grid(axis='y')
plt.tight_layout()
plt.show()


# Graph 3: Jain's fairness index
fairness = [jain(results[p]) for p in policies]

plt.figure(figsize=(8, 5))
plt.bar(policies, fairness)

plt.xlabel("Scheduling Algorithm")
plt.ylabel("Jain's Fairness Index")
plt.title("Fairness Comparison")
plt.ylim(0, 1)
plt.grid(axis='y')
plt.tight_layout()
plt.show()
