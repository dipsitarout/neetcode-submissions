class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        st = set(nums)
        longest=0
        for x in st:
            if x-1 not in st:
                cur=x
                cnt=1
                while cur+1 in st:
                    cur+=1
                    cnt+=1
                longest=max(cnt,longest)
        return longest
        