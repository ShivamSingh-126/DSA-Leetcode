class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        
        n= len(triangle)

        # def solveRec(triangle,row,col):

        #     if row == n-1:
        #         return triangle[row][col]

        #     minsum = triangle[row][col] + min(solveRec(triangle,row+1,col),solveRec(triangle,row+1,col+1))

        #     return minsum


        # return solveRec(triangle,0,0)

        def solveMem(triangle,row,col,dp):

            if row == n-1:
                return triangle[row][col]

            if dp[row][col] is not None:
                return dp[row][col]

            down = solveMem(triangle,row+1,col,dp)
            diagonal = solveMem(triangle,row+1,col+1,dp)

            minsum = triangle[row][col] + min(down,diagonal)

            dp[row][col] =  minsum

            return dp[row][col]

        dp = [[None] * (n+1) for _ in range(n+1)]
        return solveMem(triangle,0,0,dp)