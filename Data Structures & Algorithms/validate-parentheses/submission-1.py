class Solution:
    def isValid(self, st: str) -> bool:
        stack = []
        lookup = {")": "(", "}": "{", "]": "["}
        for s in st:
            if s in lookup:
                if not stack or stack[-1] != lookup[s]:
                    return False
                stack.pop()
            else:
                stack.append(s)
        return len(stack) == 0