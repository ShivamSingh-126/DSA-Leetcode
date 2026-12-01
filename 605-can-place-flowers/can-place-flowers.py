class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        siz = len(flowerbed)
        if n == 0:
            return True

        for i in range(siz):
            if flowerbed[i] == 0:

                left = (i == 0 or flowerbed[i-1] == 0)
                right = (i == siz-1 or flowerbed[i+1] == 0)

                if left and right:
                    flowerbed[i] = 1
                    n -= 1

                    if n == 0:
                        return True
                

        return False


        # 2nd approach

        # flowerbed = [0] + flowerbed + [0]

        # for i in range(1, len(flowerbed)-1):
        #     if flowerbed[i-1] + flowerbed[i] + flowerbed[i+1] == 0:
        #         flowerbed[i] = 1
        #         n -= 1

        #     if n <= 0:
        #         return True

        # return False