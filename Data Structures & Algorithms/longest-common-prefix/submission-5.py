class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        pre = ""
        ist = True
        check = min(strs)
        if len(check) == 1 and all(check in s for s in strs):
            return check
        for i in range(len(check) + 1):
            new = check[:i]
            print(new)
            for word in strs:
                if word.startswith(new):
                    continue
                else:
                    return pre
            pre = new
        return pre