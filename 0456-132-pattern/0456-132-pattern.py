class Solution:
    def find132pattern(self, nums: list[int]) -> bool:
        n= len(nums)
        if n < 3:
            return False
        right = SortedList(nums[2:])
        left_min = nums[0]
        for j in range(1, n-1):
            k = right.bisect_right(left_min)
            if k < len(right) and right[k] < nums[j]:
                 return True
            right.remove(nums[j+1])
            left_min = min(left_min, nums[j])
        return False
