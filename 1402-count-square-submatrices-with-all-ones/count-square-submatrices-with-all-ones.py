class Solution:
    def countSquares(self, matrix: list[list[int]]) -> int:
        m=len(matrix)
        n=len(matrix[0])

        # def solveRec(i,j,matrix):

        #     if i>= m or j>= n or matrix[i][j] == 0:
        #         return 0

        #     right = solveRec(i,j+1,matrix)
        #     diagonal = solveRec(i+1,j+1,matrix)
        #     down = solveRec(i+1,j,matrix)

        #     return 1 + min({right,diagonal,down})

        # res=0
        # for i in range(m):
        #     for j in range(n):
        #         if matrix[i][j] == 1:
        #             res += solveRec(i,j,matrix)


        # return res


        # def solveMem(i,j,matrix,dp):

        #     if i>= m or j>= n or matrix[i][j] == 0:
        #         return 0

        #     if dp[i][j] != -1:
        #         return dp[i][j]

        #     right = solveMem(i,j+1,matrix,dp)
        #     diagonal = solveMem(i+1,j+1,matrix,dp)
        #     down = solveMem(i+1,j,matrix,dp)

        #     dp[i][j] =  1 + min({right,diagonal,down})

        #     return dp[i][j]

        # res=0
        # dp = [[-1]*(n) for _ in range(m)]
        # for i in range(m):
        #     for j in range(n):
        #         if matrix[i][j] == 1:
        #             res += solveMem(i,j,matrix,dp)


        # return res

        res = 0
        dp = [[0]*(n) for _ in range(m)]

        for i in range(m):
            for j in range(n):

                if i == 0 or j == 0:

                    dp[i][j] = matrix[i][j]
                    
                elif matrix[i][j] == 1:

                    dp[i][j] = 1 + min(dp[i][j-1],dp[i-1][j-1],dp[i-1][j])

                res += dp[i][j]


        return res