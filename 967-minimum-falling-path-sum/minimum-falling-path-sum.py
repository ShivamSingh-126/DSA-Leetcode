class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        
        n=len(matrix)

        # def solveRec(matrix,row,col):

        #     if col < 0 or col >=n:
        #         return float('inf')

        #     if row == n-1:
        #         return matrix[row][col]

        #     sum = matrix[row][col]

        #     left = sum + solveRec(matrix,row + 1 ,col - 1)
        #     down = sum + solveRec(matrix,row + 1 ,col)
        #     right = sum + solveRec(matrix,row + 1 ,col + 1)

        #     return min(left,down,right)


        # result = float('inf')
        # row=0
        # dp = [[-1] * (101) for _ in range(101)]
        # for col in range(n):
        #     result = min(result,solveRec(matrix,row,col))

        # return result


        def solveMem(matrix,row,col,dp):

            if col < 0 or col >=n:
                return float('inf')

            if row == n-1:
                return matrix[row][col]

            if dp[row][col] is not None:
                return dp[row][col]

            sum = matrix[row][col]

            left = sum + solveMem(matrix,row + 1 ,col - 1,dp)
            down = sum + solveMem(matrix,row + 1 ,col,dp)
            right = sum + solveMem(matrix,row + 1 ,col + 1,dp)

            dp[row][col] =  min(left,down,right)

            return dp[row][col]


        dp = [[None] * (n) for _ in range(n)]
        result = float('inf')
        row=0
        for col in range(n):
            result = min(result,solveMem(matrix,row,col,dp))

        return result