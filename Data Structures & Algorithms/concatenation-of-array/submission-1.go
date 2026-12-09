func getConcatenation(nums []int) []int {
    new := make([]int, len(nums)*2 )
	var j int = len(nums)
	for i := 0 ;i < len(nums); i++ {
		new[i] = nums[i]
		new[j] = nums[i]
		j++
	}
	return new
}
