class Solution:
    def isPalindrome(self, s: str) -> bool:
        sa = [char.lower() for char in s if char.isalnum()]
        sa2 = sa[::-1]
        return sa == sa2