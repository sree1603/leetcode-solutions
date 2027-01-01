class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        freq = {}
        result = []
        for num in nums:
            if num in freq:
                freq[num] += 1
            else :
                freq[num] = 1
        for num in freq.keys():
            if freq[num] > len(nums) // 3:
                result.append(num)
        return result