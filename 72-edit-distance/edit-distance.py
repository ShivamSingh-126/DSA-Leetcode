class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m=len(word1)
        n=len(word2)

        # def solveRec(s1,s2,i,j):
        #     if i == m:
        #         return n-j

        #     elif j == n:
        #         return m-i
            
        #     elif s1[i] == s2[j]:
        #         return solveRec(s1,s2,i+1,j+1)

        #     insert = 1 + solveRec(s1,s2,i,j+1)
        #     delete = 1 + solveRec(s1,s2,i+1,j)
        #     replace = 1 + solveRec(s1,s2,i+1,j+1)


        #     return min({insert,delete,replace})



        # return solveRec(word1,word2,0,0)


        #     def solveMem(s1, s2, i, j, dp):

        #     if i == m:
        #         return n - j

        #     if j == n:
        #         return m - i

        #     if dp[i][j] != -1:
        #         return dp[i][j]

        #     if s1[i] == s2[j]:
        #         dp[i][j] = solveMem(s1, s2, i+1, j+1, dp)
        #         return dp[i][j]

        #     insert = 1 + solveMem(s1, s2, i, j+1, dp)
        #     delete = 1 + solveMem(s1, s2, i+1, j, dp)
        #     replace = 1 + solveMem(s1, s2, i+1, j+1, dp)

        #     dp[i][j] = min(insert, delete, replace)
        #     return dp[i][j]

        # dp = [[-1] * (n+1) for _ in range(m+1)]

        # return solveMem(word1, word2, 0, 0, dp)


        # def solveMem(s1,s2,i,j,dp):
        #     if i == 0:
        #         return j

        #     elif j == 0:
        #         return i

        #     if dp[i][j] != -1:
        #         return dp[i][j]
            
        #     elif s1[i-1] == s2[j-1]:
        #         dp[i][j] =  solveMem(s1,s2,i-1,j-1,dp)
        #         return dp[i][j]

        #     insert = 1 + solveMem(s1,s2,i,j-1,dp)
        #     delete = 1 + solveMem(s1,s2,i-1,j,dp)
        #     replace = 1 + solveMem(s1,s2,i-1,j-1,dp)


        #     dp[i][j] =  min({insert,delete,replace})
        #     return dp[i][j]


        # dp = [[-1]*(n+1) for _ in range(m+1)]
        # return solveMem(word1,word2,m,n,dp)

        dp = [[0] * (n+1) for _ in range(m+1)]

        # Base cases
        for i in range(m+1):
            dp[i][0] = i

        for j in range(n+1):
            dp[0][j] = j

        for i in range(1, m+1):
            for j in range(1, n+1):

                if word1[i-1] == word2[j-1]:
                    dp[i][j] = dp[i-1][j-1]

                else:
                    insert = 1 + dp[i][j-1]
                    delete = 1 + dp[i-1][j]
                    replace = 1 + dp[i-1][j-1]

                    dp[i][j] = min(insert, delete, replace)

        return dp[m][n]