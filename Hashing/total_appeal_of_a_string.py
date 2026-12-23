class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        total = 0
        current = 0

        for i in range(len(s)):
            prev = last.get(s[i], -1)

            current += i - prev
            total += current

            last[s[i]] = i

        return total