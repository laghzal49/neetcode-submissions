func sortColors(nums []int) {
    swapped := true
	for swapped {
		swapped = false
		for i := 0; i < len(nums) - 1; i++{
			if nums[i] > nums[i + 1] {
				nums[i], nums[i + 1] = nums[i + 1], nums[i]
				swapped = true
			}
		}
	}
}
