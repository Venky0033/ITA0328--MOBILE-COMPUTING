
import numpy as np
import matplotlib.pyplot as plt

# Walsh codes
W = np.array([
    [1, 1, 1, 1],
    [1, -1, 1, -1],
    [1, 1, -1, -1],
    [1, -1, -1, 1]
])

# Data of three users
bits = {
    1: [1, 0, 1, 1],
    2: [0, 0, 1, 0],
    3: [1, 1, 0, 1]
}

L = W.shape[1]
nbits = 4


# BPSK conversion
def bpsk(b):
    return 2 * np.array(b) - 1


# Spreading
tx = np.zeros(nbits * L)
spread_signals = {}

print("CDMA Spreading")

for u, b in bits.items():

    spread = (
        np.repeat(bpsk(b), L)
        * np.tile(W[u-1], nbits)
    )

    spread_signals[u] = spread

    print(f"\nUser {u} data: {b}")
    print(f"User {u} spread: {spread.astype(int)}")

    tx += spread


# Composite transmitted signal
print("\nComposite transmitted signal:")
print(tx.astype(int))


# Despreading
print("\nDespreading at receiver")

recovered = {}

for u, b in bits.items():

    corr = (
        tx * np.tile(W[u-1], nbits)
    ).reshape(nbits, L).sum(axis=1) / L

    rec = (corr > 0).astype(int)

    recovered[u] = rec

    print(
        f"User {u} correlator: {corr}"
        f" -> bits {rec.tolist()}"
        f" {'OK' if rec.tolist() == b else 'ERROR'}"
    )


# Graph 1: User 1 data and spreading signal
plt.figure(figsize=(9, 5))

plt.subplot(2, 1, 1)
plt.step(range(len(bits[1])), bits[1],
         where='mid', marker='o')
plt.title("User 1 Original Data")
plt.ylabel("Data Bit")
plt.grid(True)

plt.subplot(2, 1, 2)
plt.step(range(len(spread_signals[1])),
         spread_signals[1], where='mid')
plt.title("User 1 Spread Signal")
plt.xlabel("Chip Index")
plt.ylabel("Amplitude")
plt.grid(True)

plt.tight_layout()
plt.show()


# Graph 2: Composite transmitted signal
plt.figure(figsize=(9, 4))

plt.stem(range(len(tx)), tx)

plt.title("Composite CDMA Transmitted Signal")
plt.xlabel("Chip Index")
plt.ylabel("Amplitude")
plt.grid(True)
plt.tight_layout()
plt.show()


# Graph 3: Recovered data
plt.figure(figsize=(8, 5))

for u in recovered:
    plt.plot(range(nbits), recovered[u],
             marker='o', label=f'User {u}')

plt.title("Recovered Data after Despreading")
plt.xlabel("Bit Index")
plt.ylabel("Recovered Bit")
plt.yticks([0, 1])
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
