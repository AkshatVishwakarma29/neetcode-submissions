class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = dict()
        for i in nums:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        rev = sorted(d ,  key = lambda x : d[x] , reverse = True )
        res = []
        for i in rev:
            if k==0:
                break
            
            res.append(i)   
            k-=1
        return res         



        