class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        rev = sorted(nums , reverse=True)
        ans = []
        for i in rev:
            if k==0:
                break
            if i in ans:
                continue
            ans.append(i)
            k-=1    

        return ans        


        