class Solution:
    def reverseBits(self, n: int) -> int:
        reverseVal = 0
        # n = 1001
        for i in range(32):
            reverseVal = reverseVal | (n & 1)
            # reverseVal= 0100
            n = n>>1
            # n = 0001
            if i != 31:
                reverseVal = reverseVal << 1
                # reverseVal=1000
        return reverseVal
        