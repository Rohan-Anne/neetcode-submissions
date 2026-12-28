class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        if k == 0:
            return False
        start = 0
        numsDict = dict()
        numsDict[nums[start]] = 1
        for i in range(1, len(nums)):
            if (i - start) > k:
                numsDict[nums[start]] -= 1
                start += 1
            if nums[i] in numsDict:
                if numsDict[nums[i]] != 0:
                    return True
                else:
                    numsDict[nums[i]] += 1
            else:
                numsDict[nums[i]] = 1
        return False
            
            



        