import time
import matplotlib.pyplot as plt

def fibonacci_iterative(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

def fibonacci_recursive(n):
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

def analyze_fibonacci(n, iterations=100_000):
    start_iter = time.perf_counter()
    for _ in range(iterations):
        fibonacci_iterative(n)
    end_iter = time.perf_counter()

    start_rec = time.perf_counter()
    fibonacci_recursive(n)
    end_rec = time.perf_counter()

    iter_time_us = (end_iter - start_iter) * 1_000_000
    rec_time_us = (end_rec - start_rec) * 1_000_000

    return iter_time_us, rec_time_us

input_line = input("Masukkan deret nilai n: ")

try:
    n_values = [int(x) for x in input_line.split()]
except ValueError:
    print("Input tidak valid. Masukkan angka saja.")
    exit()

if not n_values:
    print("Tidak ada nilai n.")
    exit()

iter_times_ms = []
rec_times_ms = []

print("\n" + "+" + "="*7 + "+" + "="*24 + "+" + "="*24 + "+")
print(f"| {'n':^5} | {'Waktu Iteratif (ms)':^22} | {'Waktu Rekursif (ms)':^22} |")
print("+" + "="*7 + "+" + "="*24 + "+" + "="*24 + "+")

for n in n_values:
    iter_us, rec_us = analyze_fibonacci(n)

    iter_ms = iter_us / 1000
    rec_ms = rec_us / 1000

    iter_times_ms.append(iter_ms)
    rec_times_ms.append(rec_ms)

    print(f"| {n:^5} | {iter_ms:>20.4f}   | {rec_ms:>20.4f}   |")
    print("+" + "-"*7 + "+" + "-"*24 + "+" + "-"*24 + "+")

plt.style.use('seaborn-v0_8-whitegrid')
plt.figure(figsize=(10, 6))

plt.plot(n_values, iter_times_ms, marker='o', linewidth=2, label='Iteratif')
plt.plot(n_values, rec_times_ms, marker='s', linestyle='--', linewidth=2, label='Rekursif')

plt.title('Perbandingan Waktu Eksekusi Fibonacci', fontsize=14)
plt.xlabel('Nilai n')
plt.ylabel('Waktu Eksekusi (ms)')
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()
