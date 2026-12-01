from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.times = defaultdict(list)    # key -> 所有时间
        self.values = defaultdict(list)   # key -> 对应的值
    
    def lowerBound(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums)
        while left <right:
            mid = (left + right) // 2
            if nums[mid] < target:
                left = mid + 1
            else:
                right = mid
        return left
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.times[key].append(timestamp)
        self.values[key].append(value)
        

    def get(self, key: str, timestamp: int) -> str:
        i = self.lowerBound(self.times[key],timestamp + 1) - 1
        if i < 0:
            return ""
        return self.values[key][i]
        


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)