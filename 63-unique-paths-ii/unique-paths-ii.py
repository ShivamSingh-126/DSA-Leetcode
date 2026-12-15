class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])

        # def solveRec(i, j):

        #     if i < 0 or i >= m or j < 0 or j >= n:
        #         return 0

        #     if obstacleGrid[i][j] == 1:
        #         return 0

        #     if i == m - 1 or j == n - 1:
        #         return 1

        #     right = solveRec(i, j + 1)
        #     down = solveRec(i + 1, j)

        #     return right + down

        # return solveRec(0, 0)

        # def solveMem(i, j, dp):

        #     if i < 0 or i >= m or j < 0 or j >= n:
        #         return 0

        #     if obstacleGrid[i][j] == 1:
        #         return 0

        #     if dp[i][j] != -1:
        #         return dp[i][j]

        #     if i == m - 1 and j == n - 1:
        #         return 1

        #     right = solveMem(i, j + 1, dp)
        #     down = solveMem(i + 1, j, dp)

        #     dp[i][j] = right + down

        #     return dp[i][j]

        # dp = [[-1] * 101 for _ in range(101)]
        # return solveMem(0, 0, dp)

        dp = [[0] * 101 for _ in range(101)]

        dp[m - 1][n - 1] = 1

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):

                if obstacleGrid[i][j] == 1:
                    dp[i][j] = 0
                    continue

                if i == m - 1 and j == n - 1:
                    continue

                right = dp[i][j + 1] if j + 1 < n else 0
                down = dp[i + 1][j] if i + 1 < m else 0

                dp[i][j] = right + down

        return dp[0][0]
