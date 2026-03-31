class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s=s.strip()
        s=s.split()
        p=str(s[len(s)-1:len(s)])
        print(p)
        return (len(p)-4)
        