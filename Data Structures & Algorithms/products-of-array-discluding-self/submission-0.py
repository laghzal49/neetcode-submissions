class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        g = len(nums)
        t = []
        for i in range(len(nums)):
            total = 1
            for k in range(g):
                if k == i:
                    continue
                total *= nums[k]
            t.append(total)
        return t