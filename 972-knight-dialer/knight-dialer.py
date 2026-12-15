class Solution:
    def knightDialer(self, n: int) -> int:
        
        MOD = 10**9 + 7
        adj = {
            0: [4, 6],
            1: [6, 8],
            2: [7, 9],
            3: [4, 8],
            4: [0, 3, 9],
            5: [],
            6: [0, 1, 7],
            7: [2, 6],
            8: [1, 3],
            9: [2, 4]
        }
        # dp = [[-1] * 10 for _ in range(n)]
        # def solveMem(n,cell):

        #     ans=0
        #     if n == 0:
        #         return 1

        #     if dp[n][cell] != -1:
        #         return dp[n][cell]

        #     for next_cell in adj[cell]:
        #         ans = (ans + solveMem(n-1,next_cell)) % MOD

        #     dp[n][cell] = ans
        #     return dp[n][cell]


        # result=0
        # for cell in range(10):
        #     result =(result +  solveMem(n-1,cell)) % MOD

        # return result


        res=0
        dp = [[-1] * 10 for _ in range(n)]
        for cell in range(10):
            dp[0][cell] = 1

        for i in range(1,n):
            for cell in range(10):
                ans = 0
                for next_cell in adj[cell]:
                    ans = (ans+dp[i-1][next_cell]) % MOD

                dp[i][cell] = ans

        
        for cell in range(10):
            res = (res+dp[n-1][cell]) % MOD

        return res