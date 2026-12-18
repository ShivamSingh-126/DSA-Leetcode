class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        
        n= len(triangle)

        # def solveRec(triangle,row,col):

        #     if row == n-1:
        #         return triangle[row][col]

        #     minsum = triangle[row][col] + min(solveRec(triangle,row+1,col),solveRec(triangle,row+1,col+1))

        #     return minsum


        # return solveRec(triangle,0,0)

        # def solveMem(triangle,row,col,dp):

        #     if row == n-1:
        #         return triangle[row][col]

        #     if dp[row][col] is not None:
        #         return dp[row][col]

        #     down = solveMem(triangle,row+1,col,dp)
        #     diagonal = solveMem(triangle,row+1,col+1,dp)

        #     minsum = triangle[row][col] + min(down,diagonal)

        #     dp[row][col] =  minsum

        #     return dp[row][col]


        # dp = [[None] * (n+1) for _ in range(n+1)]
        # return solveMem(triangle,0,0,dp)





        # dp = [row[:] for row in triangle]

        # for row in range(n-2,-1,-1):
        #     for col in range(row+1):

        #         down = dp[row+1][col]
        #         diagonal = dp[row+1][col+1]

        #         dp[row][col] = dp[row][col] + min(down,diagonal)

        # return dp[0][0]




        dp = triangle[n-1][:]

        for row in range(n-2,-1,-1):
            for col in range(row+1):

                down = dp[col]
                diagonal = dp[col+1]

                dp[col] = triangle[row][col] + min(down,diagonal)


        return dp[0]