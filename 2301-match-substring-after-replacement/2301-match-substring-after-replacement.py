from typing import List

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        allowed = set()

        for old_char, new_char in mappings:
            allowed.add((old_char, new_char))

        n = len(s)
        m = len(sub)

        for start in range(n - m + 1):
            valid = True

            for j in range(m):
                if sub[j] == s[start + j]:
                    continue

                if (sub[j], s[start + j]) not in allowed:
                    valid = False
                    break

            if valid:
                return True

        return False