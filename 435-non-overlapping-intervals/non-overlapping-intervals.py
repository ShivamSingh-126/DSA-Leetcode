class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:

        # intervals.sort(key=lambda x: x[0])
        # n = len(intervals)

        # count = 0
        # i = 0
        # j = 1
        # curr = []
        # last = []

        # while j < n:

        #     curr = intervals[i]
        #     last = intervals[j]

        #     cs = curr[0]
        #     ce = curr[1]

        #     ns = last[0]
        #     ne = last[1]

        #     if ce <= ns:  # non overlapping
        #         i = j
        #         j += 1

        #     elif ce <= ne:  # overlapping remove next intervals
        #         j += 1
        #         count += 1

        #     elif ce > ne:  # overlapping remove curr intervals
        #         i = j
        #         j += 1
        #         count += 1

        # return count


        intervals.sort(key=lambda x: x[1])

        count = 0
        prev_end = float('-inf')

        for start, end in intervals:

            if start >= prev_end:
                count += 1
                prev_end = end

        return len(intervals) - count
