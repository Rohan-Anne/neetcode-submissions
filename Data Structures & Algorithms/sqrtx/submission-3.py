class Solution:
    def mySqrt(self, x: int) -> int:
        l = 0
        r = x
        while l < r - 1:
            m = int((l + r) / 2)
            number = m * m
            if number == x:
                return m
            elif number > x:
                r = m - 1
            elif number < x:
                l = m

        if r * r <= x:
            return r
        return l
        