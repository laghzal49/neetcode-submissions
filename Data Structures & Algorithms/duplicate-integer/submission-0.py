class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        t = set()
        for i in range(len(nums)):
            t.add(nums[i])
        return len(t) != len(nums)