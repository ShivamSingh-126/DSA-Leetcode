class Solution:
    def nthUglyNumber(self, n: int) -> int:

        arr = [0] * (n+1)
        i2 = i3 = i5 = 1    # 1st ugly number
        arr[1] = 1

        for i in range(2,n+1):
            i2_ugly = arr[i2] * 2
            i3_ugly = arr[i3] * 3
            i5_ugly = arr[i5] * 5

            min_ugly = min({i2_ugly,i3_ugly,i5_ugly})

            arr[i] = min_ugly

            if min_ugly == i2_ugly:
                i2 += 1
            if min_ugly == i3_ugly:
                i3 += 1
            if min_ugly == i5_ugly:
                i5 += 1
        return arr[n]
        