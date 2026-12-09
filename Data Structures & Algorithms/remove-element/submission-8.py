class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        if not nums or val not in nums:
            return len(nums)
        removed = True
        while True:
            if removed == False:
                return len(nums)
            if not nums:
                return 0
            for i in range(len(nums)):
                if nums[i] == val:
                    del nums[i]
                    removed = True
                    break
                else:
                    removed = False