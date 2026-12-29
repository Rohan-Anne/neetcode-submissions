class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1
        # -1 0 2 4 6 8
        #        l r  
        while l < r:
            m = (l + r) // 2
            if nums[m] == target:
                return m
            elif nums[m] < target:
                l = m + 1
            else:
                r = m - 1

        print(l)
        if nums[l] >= target:
            return l
        else:
            return l + 1
    

        
        
        