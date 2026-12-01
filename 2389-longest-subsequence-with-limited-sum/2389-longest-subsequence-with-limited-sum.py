class Solution:
    def lowerBound(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums)
        while left < right:
            mid = (left + right) // 2
            if nums[mid] < target:
                left = mid + 1
            else:
                right = mid
        return left

    def answerQueries(self, nums: list[int], queries: list[int]) -> list[int]:
        nums.sort()
        pre = []
        s = 0
        for x in nums:
            s += x
            pre.append(s)
        ans = []
        for q in queries:
            i = self.lowerBound(pre, q + 1)
            ans.append(i)
        return ans



        