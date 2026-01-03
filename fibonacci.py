import time
import sys
import matplotlib.pyplot as plt

sys.setrecursionlimit(2000)

memo = {}

def fibonacci_iterative(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

def fibonacci_recursive_memo(n):
    if n <= 1:
        return n
    
    if n in memo:
        return memo[n]
    
    hasil = fibonacci_recursive_memo(n - 1) + fibonacci_recursive_memo(n - 2)
    memo[n] = hasil
    return hasil

def analyze_fibonacci(n):
    ITERATIONS = 100_000
    
    start_iter = time.perf_counter()
    for _ in range(ITERATIONS):
        fibonacci_iterative(n)
    end_iter = time.perf_counter()

    memo.clear()
    
    start_rec = time.perf_counter()
    fibonacci_recursive_memo(n) 
    end_rec = time.perf_counter()

    total_iter_us = (end_iter - start_iter) * 1_000_000
    rec_us = (end_rec - start_rec) * 1_000_000
    
    avg_iter_us = total_iter_us / ITERATIONS

    return avg_iter_us, rec_us

input_line = input("Masukkan nilai n: ")

try:
    n_values = [int(x) for x in input_line.split()]
except ValueError:
    print("Input tidak valid.")
    exit()

if not n_values:
    exit()

n_values.sort()

iter_times_ms = []
rec_times_ms = []

print("\n" + "+" + "="*7 + "+" + "="*28 + "+" + "="*28 + "+")
print(f"| {'n':^5} | {'Waktu Iteratif (ms)':^26} | {'Waktu Rekursif (ms)':^26} |")
print("+" + "="*7 + "+" + "="*28 + "+" + "="*28 + "+")

for n in n_values:
    iter_us, rec_us = analyze_fibonacci(n)

    iter_ms = iter_us / 1000
    rec_ms = rec_us / 1000

    iter_times_ms.append(iter_ms)
    rec_times_ms.append(rec_ms)

    print(f"| {n:^5} | {iter_ms:>24.6f}   | {rec_ms:>24.6f}   |")
    print("+" + "-"*7 + "+" + "-"*28 + "+" + "-"*28 + "+")

# Visualisasi
plt.figure(figsize=(10, 6))
plt.plot(n_values, iter_times_ms, marker='o', linewidth=2, label='Iteratif')
plt.plot(n_values, rec_times_ms, marker='s', linestyle='--', color='orange', linewidth=2, label='Rekursif')

plt.title('Perbandingan Waktu Eksekusi: Iteratif vs Rekursif')
plt.xlabel('Nilai n')
plt.ylabel('Waktu Eksekusi (ms)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
