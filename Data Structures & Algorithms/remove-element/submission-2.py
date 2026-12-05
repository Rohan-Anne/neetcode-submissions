class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        lastIndex = len(nums) - 1
        k = 0
        for i in range(len(nums) - 1, -1, -1):
            print(nums)
            if nums[i] != val:
                continue
            else:
                k += 1
                nums[i] = nums[lastIndex]
                lastIndex -= 1
        return len(nums) - k
        


        
        
        
        