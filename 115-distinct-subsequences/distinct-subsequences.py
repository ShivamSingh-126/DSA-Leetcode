class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        m=len(s)
        n=len(t)

        # def solveRec(s,t,i,j):

        #     if j == n:
        #         return 1
        #     if i == m:
        #         return 0

        #     if s[i] == t[j]:
        #         return solveRec(s,t,i+1,j+1) + solveRec(s,t,i+1,j)

        #     else:
        #         return solveRec(s,t,i+1,j)

        # return solveRec(s,t,0,0)

        # def solveMem(s,t,i,j,dp):

        #     if j == n:
        #         return 1
        #     if i == m:
        #         return 0

        #     if dp[i][j] != None:
        #         return dp[i][j]

        #     if s[i] == t[j]:
        #         dp[i][j] = solveMem(s,t,i+1,j+1,dp) + solveMem(s,t,i+1,j,dp)

        #     else:
        #         dp[i][j] =  solveMem(s,t,i+1,j,dp)

        #     return dp[i][j]
        

        # dp = [[None] * (n+1) for _ in range(m+1)]
        # return solveMem(s,t,0,0,dp)


        def solveKS01(s,t,m,n,dp):

            if n==0:
                return 1
            if m==0:
                return 0

            if dp[m][n] is not  None:
                return dp[m][n]

            if s[m-1] == t[n-1]:
                dp[m][n] = solveKS01(s,t,m-1,n-1,dp) + solveKS01(s,t,m-1,n,dp)

            else:
                dp[m][n] =  solveKS01(s,t,m-1,n,dp)

            return dp[m][n]
        

        dp = [[None] * (n+1) for _ in range(m+1)]
        return solveKS01(s,t,m,n,dp)