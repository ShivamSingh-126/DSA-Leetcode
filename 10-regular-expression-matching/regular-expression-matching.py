class Solution:
    def isMatch(self, s: str, p: str) -> bool:

        # def solveRec(i,j,s,p):
        #     if j == len(p):
        #         return i == len(s)

        #     fir_char_match = False

        #     if i < len(s) and (s[i] == p[j] or p[j] == '.'):
        #         fir_char_match = True

        #     if j+1 < len(p) and p[j+1] == '*':

        #         not_take = solveRec(i,j+2,s,p)
        #         take = fir_char_match and solveRec(i+1,j,s,p)

        #         return take or not_take

        #     return fir_char_match and solveRec(i+1,j+1,s,p)

        # return solveRec(0,0,s,p)


        def solveMem(i,j,s,p,dp):

            if j == len(p):
                return i == len(s)

            if dp[i][j] != -1:
                return dp[i][j]

            fir_char_match = False

            if i < len(s) and (s[i] == p[j] or p[j] == '.'):
                fir_char_match = True

            if j+1 < len(p) and p[j+1] == '*':

                not_take = solveMem(i,j+2,s,p,dp)
                take = fir_char_match and solveMem(i+1,j,s,p,dp)

                dp[i][j] =  take or not_take

                return dp[i][j]

            dp[i][j] =  fir_char_match and solveMem(i+1,j+1,s,p,dp)

            return dp[i][j]

        dp = [[-1]*(21) for _ in range(21)]
        return solveMem(0,0,s,p,dp)