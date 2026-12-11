class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        st=set(nums)
        longest=0
        for x in st:
            if x-1 not in st: #check ki x beggining hai ki nai 
                cur=x #initialize seq
                cnt=1 # x ka count 1 krdenge 
                while cur+1 in st: #consecutive el of x 
                    cur+=1 # cur el +1 krdenge
                    cnt+=1 # leng of consec seq
                longest=max(cnt,longest)
        return longest
        