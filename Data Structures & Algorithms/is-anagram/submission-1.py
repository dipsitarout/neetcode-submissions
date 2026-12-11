class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        mp={}
        mq={}
        for i in s:
            mp[i] = mp.get(i, 0) + 1
        for i in t:
            mq[i] = mq.get(i, 0) + 1
        if mp==mq:
            return True
        return False
        