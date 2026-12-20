class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)
        max_sum = 0
        min_sum = 0
        stack = []

        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] < nums[i]):
                mid = stack.pop()
                left = stack[-1] if stack else -1

                max_sum += nums[mid] * (mid - left) * (i - mid)

            stack.append(i)

        stack = []

        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] > nums[i]):
                mid = stack.pop()
                left = stack[-1] if stack else -1

                min_sum += nums[mid] * (mid - left) * (i - mid)

            stack.append(i)

        return max_sum - min_sum