class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # freq = defaultdict(int)
        # for n in nums:
        #     freq[n] += 1
        
        # freq_v = freq.items()
        # freqs_l = [(v,k) for k,v in freq_v]
        # heapq.heapify_max(freqs_l)
        # j=0
        # res = []
        # while j < k:
        #     res.append(heapq.heappop_max(freqs_l)[1])
        #     j += 1
        
        # return res

        # bucket sort impl
        buckets = [[] for i in range(len(nums))]
        freqs = defaultdict(int)
        for i in nums:
            freqs[i] += 1
        for n,f in freqs.items():
            buckets[f-1].append(n)

        res = []
        i = len(nums)- 1
        while len(res) < k and i >= 0:

            while buckets[i] != []:
                if len(res) == k:
                    break
                res.append(buckets[i].pop(0))
            i -= 1
        return res
