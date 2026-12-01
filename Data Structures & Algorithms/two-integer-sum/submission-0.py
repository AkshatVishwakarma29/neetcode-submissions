class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res = []
        mp = dict()
        for i in range(len(nums)):
            rem = target - nums[i]
            if rem in mp:
                res.append(mp[rem])
                res.append(i)

                return res
            mp[nums[i]]=i    
        return []
        