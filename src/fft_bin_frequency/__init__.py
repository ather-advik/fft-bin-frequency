from __future__ import annotations

def solve(bin_index,sample_rate,n):
    if sample_rate<=0 or n<1 or not 0<=bin_index<=n//2: raise ValueError("invalid one-sided FFT bin")
    return bin_index*sample_rate/n
