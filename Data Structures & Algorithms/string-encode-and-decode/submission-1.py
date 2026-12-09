class Solution:

    def encode(self, strs: List[str]) -> str:
        new = ""
        for s in strs:
            new += "labcao" + s 
        return new

    def decode(self, s: str) -> List[str]:
        lis = s.split("labcao")[1:]
        print(lis)
        return lis