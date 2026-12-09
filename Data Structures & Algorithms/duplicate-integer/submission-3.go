func hasDuplicate(nums []int) bool {
    tarik := make(map[int]int)
	for i:=0 ; i < len(nums); i++ {
		tarik[nums[i]] += 1
		if tarik[nums[i]] > 1 {
			return true
		}
	}
	return false
}
