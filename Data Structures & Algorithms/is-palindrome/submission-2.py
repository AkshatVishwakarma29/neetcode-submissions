class Solution:
    def isPalindrome(self, s: str) -> bool:
        t = ""
        for c in s:
            if c.isalnum():
                t+=c
        t=t.lower()
        rev = "".join(reversed(t.lower()))
        print(t)
        print(rev)
        if t==rev:
            return True        


        return False
        