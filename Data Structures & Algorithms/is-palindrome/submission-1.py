class Solution:
    def isPalindrome(self, s: str) -> bool:
        t=str()
        for i in range(len(s)):
            if s[i].isalnum():
                t+=s[i].lower()
        r=str()
        for i in range(len(t)-1,-1,-1):
            r+=t[i]
        if r==t:
            return True

        return False
        