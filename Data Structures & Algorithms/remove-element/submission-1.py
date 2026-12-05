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
                index = i
                while index < lastIndex:
                    temp = nums[index + 1]
                    nums[index + 1] = nums[index]
                    nums[index] = temp
                    index += 1
                lastIndex -= 1
        return len(nums) - k
        


        
        
        
        