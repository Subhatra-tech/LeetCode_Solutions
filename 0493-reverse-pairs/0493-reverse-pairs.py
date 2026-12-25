class Solution:
    def reversePairs(self, nums: list[int]) -> int:
        seen = SortedList()
        count = 0
        for num in nums:
            pos = seen.bisect_right(2*num)
            count += len(seen) - pos
            seen.add(num)
        return count
        