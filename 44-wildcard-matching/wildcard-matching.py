class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m = len(s)
        n = len(p)

        # def solveRec(i, j, s, p):

        #     if i < 0 and j < 0:
        #         return True

        #     if i >= 0 and j < 0:
        #         return False

        #     if i < 0 and j >= 0:
        #         for k in range(j + 1):
        #             if p[k] != "*":
        #                 return False
        #         return True

        #     if s[i] == p[j]:
        #         return solveRec(i - 1, j - 1, s, p)

        #     elif  p[j] == "?":
        #         return solveRec(i - 1, j - 1, s, p)

        #     elif p[j] == "*":
        #         return solveRec(i - 1, j, s, p) or solveRec(i, j - 1, s, p)
        #     else:
        #         return False

        # return solveRec(m - 1, n - 1, s, p)

        # def solveMem(i, j, s, p, dp):

        #     if i < 0 and j < 0:
        #         return True

        #     if i >= 0 and j < 0:
        #         return False

        #     if i < 0 and j >= 0:
        #         for k in range(j + 1):
        #             if p[k] != "*":
        #                 return False
        #         return True

        #     if dp[i][j] != -1:
        #         return dp[i][j]

        #     if s[i] == p[j] or p[j] == "?":
        #         dp[i][j] = solveMem(i - 1, j - 1, s, p, dp)

        #     elif p[j] == "*":
        #         dp[i][j] = solveMem(i - 1, j, s, p, dp) or solveMem(i, j - 1, s, p, dp)

        #     else:
        #         dp[i][j] = False

        #     return dp[i][j]

        # dp = [[-1] * (n) for _ in range(m)]
        # return solveMem(m - 1, n - 1, s, p, dp)

        def solveTab(i, j, s, p, dp):

            dp[0][0] = True

            for k in range(1, j + 1):
                if p[k - 1] == "*":
                    dp[0][k] = dp[0][k - 1]
                else:
                    break

            for row in range(1, i + 1):

                for col in range(1, j + 1):

                    if s[row - 1] == p[col - 1] or p[col - 1] == "?":
                        dp[row][col] = dp[row - 1][col - 1]

                    elif p[col - 1] == "*":
                        dp[row][col] = dp[row - 1][col] or dp[row][col - 1]

                    else:
                        dp[row][col] = False

            return dp[i][j]

        dp = [[False] * (n + 1) for _ in range(m + 1)]
        return solveTab(m, n, s, p, dp)
