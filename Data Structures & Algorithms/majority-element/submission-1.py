class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        my_dict = {}

        for i in range(len(nums)):
            if my_dict.get(nums[i], 0) == 0:
                my_dict[nums[i]] = 1
            else:
                my_dict[nums[i]] += 1
        return max(my_dict, key=lambda x : my_dict[x]) 