class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        arr = sorted(nums)

        mid = int(len(arr) / 2)

        return arr[mid]