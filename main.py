from itertools import combinations
import numpy as np

n = 15
k = 11
g_poly = [1,0,0,1,1]

info_vector = [0,0,0,0,1,0,1,0,0,1,1]

def poly_mod(dividend, divisor):
    dividend = dividend.copy()
    while len(dividend) >= len(divisor):
        if dividend[0] == 1:
            for i in range(len(divisor)):
                dividend[i] ^= divisor[i]
        dividend = dividend[1:] 
    return dividend

def encode(info):
    m_shifted = info + [0]*(n-k)
    remainder = poly_mod(m_shifted, g_poly)
    codeword = info + remainder
    return codeword

def generate_error_vectors(n, weight):
    errors = []
    for positions in combinations(range(n), weight):
        e = [0]*n
        for p in positions:
            e[p] = 1
        errors.append(e)
    return errors

def build_syndrome_table():
    table = {}
    for i in range(n):
        e = [0]*n
        e[i] = 1
        s = poly_mod(e, g_poly)
        table[tuple(s)] = i
    return table

Vc = encode(info_vector)
syndrome_table = build_syndrome_table()
results = []

for i in range(1, n+1):
    err_vectors = generate_error_vectors(n, i)
    Cin = len(err_vectors)
    No = 0
    Nk = 0
    for e in err_vectors:
        r = [(Vc[j] ^ e[j]) for j in range(n)]
        s = poly_mod(r, g_poly)
        if any(s):
            No += 1
            s_tuple = tuple(s)
            if s_tuple in syndrome_table:
                pos = syndrome_table[s_tuple]
                r_corrected = r.copy()
                r_corrected[pos] ^= 1
                if r_corrected == Vc:
                    Nk += 1
    Co = (No / Cin) * 100 if Cin != 0 else 0
    Ck = (Nk / Cin) * 100 if Cin != 0 else 0
    results.append((i, Cin, No, Nk, Co, Ck))

def print_table(results):
    print(f"{'i':>20} | "
          f"{'Cᵢ':>23} | "
          f"{'Nₒ':>30} | "
          f"{'Nk':>30} | "
          f"{'Ck, %':>33}")
    print("-"*150)
    for row in results:
        i, Cin, No, Nk, Co, Ck = row
        print(f"{i:20d} | {Cin:23d} | {No:30d} | {Nk:30d} | {Ck:33.1f}")

print_table(results)
