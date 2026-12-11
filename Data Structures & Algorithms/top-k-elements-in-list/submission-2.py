class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mp={}
        for x in nums:
            mp[x]=mp.get(x,0)+1
        import heapq
        pq=[]
        for el,freq in mp.items():
            heapq.heappush(pq,(freq,el))
            if len(pq)>k:
                heapq.heappop(pq)
            ans=[]
        while pq:
            freq,el=heapq.heappop(pq)
            ans.append(el)

        return ans
        