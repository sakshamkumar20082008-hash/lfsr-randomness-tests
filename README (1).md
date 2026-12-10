# 16-bit LFSR and the NIST Frequency (Monobit) Test

Lesson 1 of my randomness-testing project.

## What this does
- Builds a 16-bit Galois LFSR with taps 16, 14, 13, 11 (from the LFSR tap table). It cycles through all 65,535 non-zero states.
- Runs the NIST SP 800-22 Frequency (Monobit) Test on its output bits.
- Checks the code against the worked example in the NIST document (n = 100, p = 0.109599).

## How to run
```
python lfsr_monobit.py
```
Python 3 is needed. No extra libraries.

## Result
On the full 65,535-bit cycle: 32,768 ones, 32,767 zeros, S = 1, p = 0.9969. The test passes (p >= 0.01).

## Files
- `lfsr_monobit.py`: LFSR and monobit test
- `LFSR_Project_Lesson1.pptx`: slides for this lesson

## References
- NIST SP 800-22 Rev. 1a, Section 2.1
- Ward and Molteno, Table of Linear Feedback Shift Registers
