# fft-bin-frequency

Convert a one-sided FFT bin index to its frequency in hertz.

## Python API

```python
from fft_bin_frequency import solve
frequency_hz = solve(bin_index, sample_rate, n)
```

`bin_index` is an integer bin from zero through `n // 2`, `sample_rate` is in samples per second, and `n` is the FFT length. The result is `bin_index * sample_rate / n`.

```python
from fft_bin_frequency import solve
print(solve(4, 8000, 1024))  # 31.25 Hz
```

This helper covers the nonnegative half of a real-valued FFT spectrum. Inputs must describe a valid positive sample rate and transform length.

## Tests

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```
