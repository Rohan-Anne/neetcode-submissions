class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        for i in range(len(nums)):
            number = None
            if isinstance(nums[i], tuple):
                number = nums[i][0]
            else:
                number = nums[i]


            nums[(i + k) % len(nums)] = (nums[(i + k) % len(nums)], number)
        for i in range(len(nums)):
            nums[i] = nums[i][1]
        

        # 1 2 3 4 5 6 7 8
        # l r
        # k = 1
        