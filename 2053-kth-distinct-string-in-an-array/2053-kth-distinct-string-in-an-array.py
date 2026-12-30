class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = dict()

        for i in arr:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1

        for i, val in freq.items():
            if val == 1:
                k -= 1
                if k == 0:
                    return i

        return ""