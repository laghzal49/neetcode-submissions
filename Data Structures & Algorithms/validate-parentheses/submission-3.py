class Solution:
    def isValid(self, s: str) -> bool:
        di = {"[":"]", "{":"}", "(":")"}
        stack = []
        for x in s:
            if x in di.keys():
                stack.append(x)
            if x in di.values():
                if not stack:
                    return False
                if di[stack[-1]] == x:
                    stack.pop()
                else:
                    return False

        return len(stack) == 0