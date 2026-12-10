
class Solution:
    def arrayChange(self, nums, operations):
        pos = {}

    # Store each number and its index
        for i in range(len(nums)):
            pos[nums[i]] = i

    # Apply replacement operations
        for old, new in operations:
            idx = pos[old]

            nums[idx] = new

            del pos[old]
            pos[new] = idx

        return nums
