
import glob
import re
import shlex
import collections
import matplotlib.pyplot as plt

# Simulation parameters
SIM_TIME = 60.0
PACKET_SIZE = 1000  # Bytes

# Store results
data = collections.defaultdict(
    lambda: collections.defaultdict(list)
)

# Read all scalar files
for fn in glob.glob("results/*.sca"):

    num_ue = None

    with open(fn, "r") as file:

        for line in file:

            if line.startswith("attr iterationvars"):

                match = re.search(
                    r'\$numUe=(\d+)', line
                )

                if match:
                    num_ue = int(match.group(1))

            elif line.startswith("scalar ") and num_ue is not None:

                parts = shlex.split(line)

                module = parts[1]
                name = parts[2]
                value = float(parts[3])

                if name in [
                    "packetReceived:count",
                    "packetSent:count",
                    "endToEndDelay:mean"
                ]:

                    data[num_ue][name].append(value)


# Calculate performance metrics
ues = []
throughput = []
delay = []
packet_loss = []

print("\nCellular Network Performance")
print("-" * 75)

print(
    f"{'UEs':>8}"
    f"{'Received':>12}"
    f"{'Throughput(Mbps)':>20}"
    f"{'Delay(s)':>12}"
    f"{'Packet Loss(%)':>18}"
)

for n in sorted(data):

    received = sum(
        data[n]["packetReceived:count"]
    )

    sent = sum(
        data[n]["packetSent:count"]
    )

    delays = data[n]["endToEndDelay:mean"]

    mean_delay = (
        sum(delays) / len(delays)
        if delays else 0
    )

    # Throughput in Mbps
    tp = (
        received * PACKET_SIZE * 8
        / SIM_TIME / 1e6
    )

    # Packet loss percentage
    loss = (
        ((sent - received) / sent) * 100
        if sent > 0 else 0
    )

    ues.append(n)
    throughput.append(tp)
    delay.append(mean_delay)
    packet_loss.append(loss)

    print(
        f"{n:8d}"
        f"{received:12.0f}"
        f"{tp:20.4f}"
        f"{mean_delay:12.4f}"
        f"{loss:18.2f}"
    )


# Graph 1: Throughput versus number of UEs
plt.figure(figsize=(8, 5))

plt.plot(ues, throughput, marker='o')

plt.xlabel("Number of UEs")
plt.ylabel("Throughput (Mbps)")
plt.title("Throughput versus Number of UEs")
plt.grid(True)
plt.tight_layout()
plt.show()


# Graph 2: Delay versus number of UEs
plt.figure(figsize=(8, 5))

plt.plot(ues, delay, marker='s')

plt.xlabel("Number of UEs")
plt.ylabel("Average Delay (seconds)")
plt.title("End-to-End Delay versus Number of UEs")
plt.grid(True)
plt.tight_layout()
plt.show()


# Graph 3: Packet loss versus number of UEs
plt.figure(figsize=(8, 5))

plt.plot(ues, packet_loss, marker='^')

plt.xlabel("Number of UEs")
plt.ylabel("Packet Loss (%)")
plt.title("Packet Loss versus Number of UEs")
plt.grid(True)
plt.tight_layout()
plt.show()
