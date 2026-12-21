class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        nums1= set(nums)
        nums[:]= sorted(nums1)
        return len(nums)
        
       