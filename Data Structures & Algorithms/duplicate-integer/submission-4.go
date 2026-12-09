func hasDuplicate(nums []int) bool {
    tarik := make(map[int]bool)
	for i:=0 ; i < len(nums); i++ {
		if tarik[nums[i]] == true {
			return true
		}
		tarik[nums[i]] = true
	}
	return false
}
