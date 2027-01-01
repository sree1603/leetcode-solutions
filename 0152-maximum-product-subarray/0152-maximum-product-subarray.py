class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        max_product = nums[0]
        min_product = nums[0]
        result = nums[0]
    
        for i in range(1, len(nums)):
            temp = max_product
            num = nums[i]
            max_product = max(num, max_product*num, min_product*num)
            min_product = min(num, temp*num, min_product*num)
            result = max(result, max_product)
        return result