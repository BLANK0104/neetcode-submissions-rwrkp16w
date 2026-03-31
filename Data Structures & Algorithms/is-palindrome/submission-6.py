class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.strip()
        s=s.lower()
        s=s.replace(" ","")
        s=s.replace("?","")
        s=s.replace(",","")
        s=s.replace("'","")
        s=s.replace(".","")
        s=s.replace(":","")

        
        print(s)
        print(s[::-1])
        if s==s[::-1]:
            return True

        else:
            return False
        