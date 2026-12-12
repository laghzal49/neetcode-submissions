func reverseString(s []byte) {
	t := make([]byte, len(s))
	g := 0
	for i := len(s) - 1; i >= 0; i--{
		t[g] = s[i]
		g += 1
	}
	for i := 0; i <= len(s) - 1; i ++ {
		s[i] = t[i]
	}
}
