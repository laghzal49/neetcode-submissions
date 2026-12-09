import "slices"

func groupAnagrams(strs []string) [][]string {
	hash := make(map[string][]string)
	for i := 0; i < len(strs); i++ {
		runes := []rune(strs[i])
		slices.Sort(runes)
		hash[string(runes)] = append(hash[string(runes)], strs[i])
	}
	g := make([][]string, len(hash))
	i := 0
	for _, value := range hash {
        g[i] = value
		i += 1
    }
	return g
}
