import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        pattern="[^a-z0-9]"

        p=str(re.sub(pattern,"", s))

        
        print(p)
        print(p[::-1])
        if p==p[::-1]:
            return True

        else:
            return False
        