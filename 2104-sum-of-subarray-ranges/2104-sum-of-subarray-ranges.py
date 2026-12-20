from typing import List
class Solution:
  def subArrayRanges(self, nums: List[int]) -> int:
    n = len(nums)
    def sum_subarray_mins(arr: List[int]) -> int:
      stack = []
      total = 0
      for i in range(n + 1):
        cur = arr[i] if i < n else float("-inf")
        while stack and arr[stack[-1]] > cur:
          mid = stack.pop()
          left = mid - (stack[-1] if stack else -1)
          right = i - mid
          total += arr[mid] * left * right
        stack.append(i)
      return total
    def sum_subarray_maxs(arr: List[int]) -> int:
      stack = []
      total = 0
      for i in range(n + 1):
        cur = arr[i] if i < n else float("inf")
        while stack and arr[stack[-1]] < cur:
          mid = stack.pop()
          left = mid - (stack[-1] if stack else -1)
          right = i - mid
          total += arr[mid] * left * right
        stack.append(i)
      return total
    return sum_subarray_maxs(nums) - sum_subarray_mins(nums)