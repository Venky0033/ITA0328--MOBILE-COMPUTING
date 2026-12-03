
import numpy as np
import matplotlib.pyplot as plt

# Random number generator
rng = np.random.default_rng(7)

# Base station parameters
D = 2000.0
P0 = -30.0
n = 3.5
sigma = 4.0

# Mobile position
x = np.arange(10, D, 5.0)

# Received signal strength
def rss(d, shadow):
    return P0 - 10 * n * np.log10(d) + shadow


# Calculate RSS from both base stations
r1 = rss(x, rng.normal(0, sigma, x.size))
r2 = rss(D - x, rng.normal(0, sigma, x.size))


# Handoff simulation
def run(H):
    serving = 1
    handoffs = 0
    log = []

    for xi, a, b in zip(x, r1, r2):

        if serving == 1 and b > a + H:
            serving = 2
            handoffs += 1
            log.append((xi, '1->2'))

        elif serving == 2 and a > b + H:
            serving = 1
            handoffs += 1
            log.append((xi, '2->1'))

    return handoffs, log


# Test different hysteresis values
hysteresis = [0, 2, 4, 6, 8, 10]
handoff_counts = []
pingpong_counts = []

print(f"{'H(dB)':>8}{'Handoffs':>12}"
      f"{'Ping-pongs':>14}")

for H in hysteresis:

    h, log = run(H)

    handoff_counts.append(h)
    pingpong_counts.append(max(h - 1, 0))

    print(f"{H:8d}{h:12d}"
          f"{max(h-1,0):14d}")


# Display handoff events
h, log = run(6)

print("\nHandoff events for H = 6 dB:")
for event in log:
    print(event)


# Graph 1: RSS versus mobile position
plt.figure(figsize=(9, 5))

plt.plot(x, r1, label="Base Station 1")
plt.plot(x, r2, label="Base Station 2")

plt.xlabel("Mobile Position (m)")
plt.ylabel("Received Signal Strength (dBm)")
plt.title("RSS versus Mobile Position")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()


# Graph 2: Handoffs versus hysteresis
plt.figure(figsize=(8, 5))

plt.plot(hysteresis, handoff_counts,
         marker='o', label="Handoffs")

plt.plot(hysteresis, pingpong_counts,
         marker='s', label="Ping-pong Events")

plt.xlabel("Hysteresis (dB)")
plt.ylabel("Number of Events")
plt.title("Effect of Hysteresis on Handoffs")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
