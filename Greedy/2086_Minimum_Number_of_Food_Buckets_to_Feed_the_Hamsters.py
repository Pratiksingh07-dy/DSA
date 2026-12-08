
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:

        n = len(hamsters)
        fed = [False] * n
        count = 0

        for i in range(n):

            if hamsters[i] == 'H':

                if fed[i]:
                    continue

                # Prefer placing bucket on right
                if i + 1 < n and hamsters[i + 1] == '.':
                    fed[i] = True
                    fed[i + 1] = True
                    count += 1

                # Otherwise place bucket on left
                elif i > 0 and hamsters[i - 1] == '.':
                    fed[i] = True
                    fed[i - 1] = True
                    count += 1

                else:
                    return -1

        return count
