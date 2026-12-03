
import matplotlib.pyplot as plt

# Erlang B formula
def erlang_b(E, m):
    B = 1.0

    for k in range(1, m + 1):
        B = (E * B) / (k + E * B)

    return B


# Traffic loads and number of channels
loads = [2, 5, 10, 20]
channels = [5, 10, 15, 20, 25, 30]

print("Blocking Probability (%)")
print(f"{'E/m':>6}", end="")

for m in channels:
    print(f"{m:>10}", end="")

print()

for E in loads:
    print(f"{E:>6}", end="")

    for m in channels:
        print(f"{erlang_b(E, m)*100:10.3f}", end="")

    print()


# Required channels for 10 Erlangs and 2% GoS
E = 10
target = 0.02

m = 1

while erlang_b(E, m) > target:
    m += 1

print(f"\nTraffic = {E} Erlangs")
print(f"Target GoS = {target*100}%")
print(f"Required Channels = {m}")


# Graph: Blocking probability versus channels
plt.figure(figsize=(8, 5))

for E in loads:
    probabilities = [
        erlang_b(E, m) * 100 for m in channels
    ]

    plt.plot(channels, probabilities,
             marker='o', label=f'{E} Erlangs')

plt.axhline(y=2, linestyle='--',
            label='2% GoS requirement')

plt.xlabel("Number of Channels")
plt.ylabel("Blocking Probability (%)")
plt.title("Erlang B Blocking Probability")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
