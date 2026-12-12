func majorityElement(nums []int) []int {
	maj := len(nums) / 3
	counts := make(map[int]int)

	for _, num := range nums {
		counts[num]++
	}

	var result []int
	for num, count := range counts {
		if count > maj {
			result = append(result, num)
		}
	}

	return result
}