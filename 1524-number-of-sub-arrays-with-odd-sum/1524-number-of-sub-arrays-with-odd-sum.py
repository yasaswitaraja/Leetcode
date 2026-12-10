class Solution:
    def numOfSubarrays(self, arr: list[int]) -> int:
        odd = 0
        even = 1
        prefix = 0
        count = 0
        MOD = 10**9 + 7

        for num in arr:
            prefix += num

            if prefix % 2 == 0:
                even += 1
                count += odd
            else:
                odd += 1
                count += even

        return count % MOD