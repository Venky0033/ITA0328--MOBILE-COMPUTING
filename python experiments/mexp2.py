
import math
import matplotlib.pyplot as plt

# System parameters
S = 420
M = 10
n = 4

# Generate valid cluster sizes
valid = sorted({
    i*i + i*j + j*j
    for i in range(5)
    for j in range(5)
} - {0})[:8]

reuse_ratios = []
channels_per_cell = []
capacities = []
si_values = []

print(f"{'N':>5}{'D/R':>10}{'Channels':>12}"
      f"{'Capacity':>12}{'S/I(dB)':>12}")

for N in valid:

    Q = math.sqrt(3 * N)
    k = S // N
    C = M * k * N

    si = (Q ** n) / 6
    si_db = 10 * math.log10(si)

    reuse_ratios.append(Q)
    channels_per_cell.append(k)
    capacities.append(C)
    si_values.append(si_db)

    print(f"{N:5d}{Q:10.3f}{k:12d}"
          f"{C:12d}{si_db:12.2f}")

# Find minimum cluster size for 18 dB
req = 18.0

for N, si_db in zip(valid, si_values):
    if si_db >= req:
        print(f"\nMinimum cluster size for S/I >= "
              f"{req} dB is N = {N}")
        break

# Graph 1: S/I versus cluster size
plt.figure(figsize=(8, 5))
plt.plot(valid, si_values, marker='o')
plt.axhline(y=18, linestyle='--',
            label='18 dB requirement')
plt.xlabel("Cluster Size (N)")
plt.ylabel("S/I (dB)")
plt.title("S/I versus Cluster Size")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

# Graph 2: Channels per cell
plt.figure(figsize=(8, 5))
plt.plot(valid, channels_per_cell, marker='s')
plt.xlabel("Cluster Size (N)")
plt.ylabel("Channels per Cell")
plt.title("Channels per Cell versus Cluster Size")
plt.grid(True)
plt.tight_layout()
plt.show()

# Graph 3: System capacity
plt.figure(figsize=(8, 5))
plt.plot(valid, capacities, marker='^')
plt.xlabel("Cluster Size (N)")
plt.ylabel("System Capacity")
plt.title("System Capacity versus Cluster Size")
plt.grid(True)
plt.tight_layout()
plt.show()
