class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s = set(nums)
        l = 0
        maxCount = 0
        n = len(nums)

        for num in s:
            if num-1 not in s:
                count=1
                l = num
                while l+1 in s:
                    count +=1 
                    l += 1
                maxCount = max(maxCount,count)
        return maxCount
