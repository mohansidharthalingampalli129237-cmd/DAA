class Solution:
    def reverseBits(self, n):
        result = 0

        n = n & 0xFFFFFFFF

        for i in range(32):
            bit = n & 1
            result = (result << 1) | bit
            n >>= 1

        return result