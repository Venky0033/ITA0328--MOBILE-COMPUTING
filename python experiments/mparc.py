
import numpy as np
import matplotlib.pyplot as plt

# Function to calculate Free Space Path Loss
def fspl_db(d_km, f_mhz):
    return 20 * np.log10(d_km) + 20 * np.log10(f_mhz) + 32.44


# Transmitter and receiver parameters
Pt_dbm = 43.0
Gt_db = 15.0
Gr_db = 0.0

# Distance in kilometres
distances = np.array([0.1, 0.5, 1, 2, 5, 10])

# Operating frequencies in MHz
frequencies = [900, 1800]

# Store results for plotting
fspl_values = {}
received_values = {}

# Calculate FSPL and received power
for f in frequencies:

    print(f"\nFrequency = {f} MHz")
    print("-" * 55)
    print(f"{'Distance':>10}{'FSPL(dB)':>12}"
          f"{'Pr(dBm)':>12}{'Pr(W)':>15}")

    fspl_list = []
    pr_list = []

    for d in distances:

        loss = fspl_db(d, f)

        Pr = Pt_dbm + Gt_db + Gr_db - loss

        Pr_w = 10 ** (Pr / 10) / 1000

        fspl_list.append(loss)
        pr_list.append(Pr)

        print(f"{d:10.1f}{loss:12.2f}"
              f"{Pr:12.2f}{Pr_w:15.3e}")

    fspl_values[f] = fspl_list
    received_values[f] = pr_list


# Graph 1: FSPL versus Distance
plt.figure(figsize=(8, 5))

for f in frequencies:
    plt.plot(distances, fspl_values[f],
             marker='o', label=f'{f} MHz')

plt.title("Free Space Path Loss vs Distance")
plt.xlabel("Distance (km)")
plt.ylabel("FSPL (dB)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()


# Graph 2: Received Power versus Distance
plt.figure(figsize=(8, 5))

for f in frequencies:
    plt.plot(distances, received_values[f],
             marker='s', label=f'{f} MHz')

plt.title("Received Power vs Distance")
plt.xlabel("Distance (km)")
plt.ylabel("Received Power (dBm)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
