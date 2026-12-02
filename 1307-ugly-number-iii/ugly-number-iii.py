class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:

        ab = math.lcm(a,b)
        bc = math.lcm(b,c)
        ac = math.lcm(a,c)
        abc = math.lcm(ab,c)

        def countuglyno(n):
            count = n//a + n//b + n//c

            count -= n//ab
            count -= n//bc
            count -= n//ac

            count += n//abc

            return count

        low = 1
        high = 2*10**9
        res=high
 
        while(low <= high):
            mid = low + (high-low) // 2
            if countuglyno(mid) >= n:
                res = mid
                high = mid-1

            else:
                low = mid+1

        return res
