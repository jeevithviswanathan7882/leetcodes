class Solution:
    def checkDivisibility(self, n: int) -> bool:
        s = 0
        d = 1

        for digit in str(n):
            s += int(digit)
            d *= int(digit)

        return n % (s + d) == 0