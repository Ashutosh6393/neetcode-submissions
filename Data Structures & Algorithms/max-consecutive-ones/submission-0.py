class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:

        longest = 0

        streak = 0
        for i in nums: 
            
            if i == 1: 
                streak += 1
            else:
                streak = 0
            
            longest = max(streak, longest)


           

        
        return longest
        