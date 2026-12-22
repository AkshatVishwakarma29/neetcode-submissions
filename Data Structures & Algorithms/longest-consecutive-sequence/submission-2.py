class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        
        mlen = 1
        
        for item in s:
            start = 0
            l=0
            if item-1 not in s:
                start = item
                l=1
            else:
                continue
            while(start+1 in s):
                l+=1
                mlen = max(l, mlen)
                start=start+1

        return mlen
        