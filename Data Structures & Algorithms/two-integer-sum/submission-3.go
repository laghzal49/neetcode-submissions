func twoSum(nums []int, target int) []int {
    hash := make(map[int]int)
	for i:= 0; i < len(nums); i++ {
		j := target - nums[i]
		result , err := hash[j]
		if err {
			a := []int{result, i}
			return a
		}
		hash[nums[i]] = i
	}
	return []int{-1, -1}
}
