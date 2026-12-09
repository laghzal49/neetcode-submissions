class Solution:

    def encode(self, strs: List[str]) -> str:
        stra = ""
        for i in range(len(strs)):
            stra += str(len(strs[i])) + ":" + strs[i]
        return stra

    def decode(self, s: str) -> List[str]:
        lis = []
        i = 0
        while i < len(s):
            j = s.find(":", i)
            length = int(s[i:j])
            lis.append(s[j+1 : j+1+length])
            i = j + 1 + length
        return lis