func topKFrequent(nums []int, k int) []int {
	hash := make(map[int]int)
	s := make([]int, k)
	for i:= 0 ; i < len(nums); i++{
		num, check := hash[nums[i]]
		if check {
			hash[nums[i]] = num + 1
		} else {
			hash[nums[i]] = 1
		}
	}
	check := true
	var i int
	for check {
		var big_idx, biggest_value int
		for name, score := range hash{
			if score > biggest_value {
				big_idx = name
				biggest_value = score
			}
		}
		s[i] = big_idx
		i+= 1
		k -= 1
		delete(hash, big_idx)
		if k == 0 {
			check = false
		}
	}
	return s
}
