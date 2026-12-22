class Solution:
    def summa(self, n:int) -> int:
        num = str(n)
        s = 0
        for c in num:
            s+= (int(c))**2
        return s    

    def isHappy(self, n: int) -> bool:
        seen = set()
        while n!=1:
            if n in seen:
                return False
            else:
                n = self.summa(n)
                seen.add(n)    
        return True    
        