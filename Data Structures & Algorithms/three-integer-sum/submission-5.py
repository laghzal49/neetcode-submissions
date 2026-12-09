class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if not nums:
            return []
        nums.sort()
        res = []
        seen = set()
        n = len(nums) 
        for i in range(n - 2):
            j, k = i + 1, n - 1
            while j < k:
                g = nums[i] + nums[j] + nums[k]
                if g == 0:
                    x = (nums[i], nums[j], nums[k])
                    if x not in seen:
                        res.append([nums[i], nums[j], nums[k]])
                        seen.add(x)
                    j += 1
                    k -= 1
                if g < 0:
                    j += 1
                elif g > 0:
                    k -= 1
            i += 1
        return list(res)