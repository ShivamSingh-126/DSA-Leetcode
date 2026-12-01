class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        n=len(blocks)
        no_of_black = 0
        min_op = float('inf')
        left=0
        for right in range(n):
            ch = blocks[right]

            if ch == 'B':
                no_of_black += 1

            if (right - left + 1 ) == k:

                min_op = min(min_op,k - no_of_black)

                if blocks[left] == 'B':
                    no_of_black -= 1
                    
                left += 1

        return min_op