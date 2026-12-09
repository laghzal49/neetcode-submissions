class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        t = {}
        for n in nums:
            t[n] = t.get(n, 0) + 1
        s = sorted(t, key=lambda x: t[x], reverse=True)[:k]
        print(s)
        return s