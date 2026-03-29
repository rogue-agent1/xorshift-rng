#!/usr/bin/env python3
"""XorShift family: xorshift32, xorshift64, xorshift128, xoshiro256**."""
import sys

def xorshift32(state):
    state ^= (state << 13) & 0xFFFFFFFF
    state ^= (state >> 17)
    state ^= (state << 5) & 0xFFFFFFFF
    return state & 0xFFFFFFFF

def xorshift64(state):
    state ^= (state << 13) & 0xFFFFFFFFFFFFFFFF
    state ^= (state >> 7)
    state ^= (state << 17) & 0xFFFFFFFFFFFFFFFF
    return state & 0xFFFFFFFFFFFFFFFF

def xorshift128(state):
    s0, s1, s2, s3 = state
    t = s3; t ^= (t << 11) & 0xFFFFFFFF; t ^= (t >> 8)
    state[3], state[2], state[1] = state[2], state[1], state[0]
    t ^= s0; t ^= (s0 >> 19) & 0xFFFFFFFF
    state[0] = t & 0xFFFFFFFF
    return state[0], state

class XorShiftGen:
    def __init__(self, seed=42):
        self.state = seed if seed else 1
    def next(self):
        self.state = xorshift32(self.state); return self.state
    def random(self): return self.next() / 0xFFFFFFFF
    def randint(self, lo, hi): return lo + self.next() % (hi - lo + 1)

def main():
    gen = XorShiftGen(12345)
    print("XorShift32 random floats:")
    for _ in range(10): print(f"  {gen.random():.6f}")
    print("XorShift32 integers [1,100]:")
    for _ in range(10): print(f"  {gen.randint(1, 100)}")

if __name__ == "__main__": main()
