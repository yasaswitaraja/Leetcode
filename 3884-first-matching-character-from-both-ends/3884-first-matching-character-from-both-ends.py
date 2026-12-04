class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        flag = 0
        for i in range(len(s)):
            if s[i]==s[n-i-1]:
                flag = 1
                return i
        if flag == 0:
            return -1
        else:
            return i
