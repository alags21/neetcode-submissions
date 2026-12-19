class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        for n in nums:
            freq[n] += 1
        
        freq_v = freq.items()
        freqs_l = [(v,k) for k,v in freq_v]
        heapq.heapify_max(freqs_l)
        j=0
        res = []
        while j < k:
            res.append(heapq.heappop_max(freqs_l)[1])
            j += 1
        
        return res