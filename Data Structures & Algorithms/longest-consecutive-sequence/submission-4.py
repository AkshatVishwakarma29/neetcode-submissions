class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        mlen = 0

        for item in s:
            if item - 1 not in s:
                start = item
                l = 1

                while start + 1 in s:
                    start += 1
                    l += 1

                mlen = max(mlen, l)

        return mlen
