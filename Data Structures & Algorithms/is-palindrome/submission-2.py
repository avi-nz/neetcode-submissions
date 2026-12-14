import re

class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.replace(" ", "")
        clean_s = re.sub(r'[^a-zA-Z0-9]', '', s)

        left_pointer = 0
        right_pointer = len(clean_s) - 1

        while left_pointer <= right_pointer:
            if clean_s[left_pointer].lower() == clean_s[right_pointer].lower():
                left_pointer += 1
                right_pointer -= 1
            else:
                return False

        return True
        