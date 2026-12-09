class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        both = []
        for i in range(len(speed)):
            both.append((position[i], speed[i]))

        stack = []
        for p, s in sorted(both, reverse=True):
            stack.append((target-p) / s)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()


        return len(stack)