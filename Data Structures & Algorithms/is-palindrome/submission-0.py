class Solution:
    def isPalindrome(self, s: str) -> bool:
        normalized_text = ""

        for c in s:
            if c.isalnum():
                normalized_text+=c.lower()

        if normalized_text != normalized_text[::-1]:
            return False
        
        return True

    