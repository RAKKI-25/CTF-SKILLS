#!/usr/bin/env python3
"""
Mersenne Twister (MT19937) 32-bit State Cloner & Predictor
"""
def unshift_right(x, shift):
    res = x
    for _ in range(32 // shift):
        res = x ^ (res >> shift)
    return res

def unshift_left(x, shift, mask):
    res = x
    for _ in range(32 // shift):
        res = x ^ ((res << shift) & mask)
    return res

def untemper(y):
    y = unshift_right(y, 18)
    y = unshift_left(y, 15, 0xefc60000)
    y = unshift_left(y, 7, 0x9d2c5680)
    y = unshift_right(y, 11)
    return y

class MT19937Recover:
    def __init__(self, outputs_624):
        assert len(outputs_624) == 624
        self.state = [untemper(y) for y in outputs_624]
        self.index = 624

    def twist(self):
        for i in range(624):
            y = (self.state[i] & 0x80000000) + (self.state[(i + 1) % 624] & 0x7fffffff)
            self.state[i] = self.state[(i + 397) % 624] ^ (y >> 1)
            if y % 2 != 0:
                self.state[i] ^= 0x9908b0df
        self.index = 0

    def extract_number(self):
        if self.index >= 624:
            self.twist()
        y = self.state[self.index]
        y ^= (y >> 11)
        y ^= ((y << 7) & 0x9d2c5680)
        y ^= ((y << 15) & 0xefc60000)
        y ^= (y >> 18)
        self.index += 1
        return y & 0xffffffff
