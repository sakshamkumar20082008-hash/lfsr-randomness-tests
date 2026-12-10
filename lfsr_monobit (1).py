"""
16-bit LFSR (Fibonacci style) + NIST SP 800-22 Frequency (Monobit) Test
Taps (from the LFSR table, n=16, LFSR-4): 16, 14, 13, 11  ->  period 2^16 - 1 = 65535

How the register works (stage 1 = left/input end, stage 16 = right/output end):
  1. output the right-most bit (stage 16)
  2. new bit = XOR of the bits at the tap stages (16, 14, 13, 11)
  3. shift everything one place to the right
  4. put the new bit in at the left (stage 1)
"""
import math

N = 16                                        # register size
TAPS = (16, 14, 13, 11)                       # tap stages from the LFSR table
SHIFTS = [N - t for t in TAPS]                # stage t is bit (N - t) counting from the right -> 0, 2, 3, 5

def lfsr_bits(seed=0xACE1, count=65535):
    """Yields `count` output bits (0/1). Seed must not be 0."""
    state = seed
    for _ in range(count):
        out = state & 1                       # output bit = right-most bit
        new = 0
        for sh in SHIFTS:                     # XOR the tap bits together
            new ^= (state >> sh) & 1
        state = (state >> 1) | (new << (N - 1))   # shift right, new bit enters on the left
        yield out

def monobit_test(bits):
    """NIST 2.1: returns (n, ones, S, s_obs, p_value)."""
    bits = list(bits)
    n = len(bits)
    S = sum(2 * b - 1 for b in bits)          # 1 -> +1, 0 -> -1, then add up
    s_obs = abs(S) / math.sqrt(n)
    p = math.erfc(s_obs / math.sqrt(2))
    return n, sum(bits), S, s_obs, p

def report(name, bits):
    n, ones, S, s_obs, p = monobit_test(bits)
    verdict = "PASS (random-looking)" if p >= 0.01 else "FAIL (not random)"
    print(f"{name:<28} n={n:<6} ones={ones:<6} S={S:<6} s_obs={s_obs:.4f}  p={p:.6f}  {verdict}")

if __name__ == "__main__":
    # 1) Self-check with the example from NIST (n=100) -> p should be 0.109599
    eps = "1100100100001111110110101010001000100001011010001100001000110100110001001100011001100010100010111000"
    report("NIST example (expect .1096)", [int(c) for c in eps])

    # 2) Make sure our LFSR really has the full period 65535
    seq = list(lfsr_bits(count=65535 * 2))
    assert seq[:65535] == seq[65535:], "period is not 65535!"
    print("LFSR period check: OK (repeats after 65535 bits)\n")

    # 3) Run the test on the LFSR output
    for count in (100, 1000, 10000, 65535):
        report(f"LFSR first {count} bits", lfsr_bits(count=count))
    report("LFSR, other seed 0x1234", lfsr_bits(seed=0x1234, count=65535))

    # 4) A deliberately bad generator, to see the test fail
    biased = [1 if i % 10 < 7 else 0 for i in range(10000)]   # 70% ones
    report("Biased (70% ones)", biased)
