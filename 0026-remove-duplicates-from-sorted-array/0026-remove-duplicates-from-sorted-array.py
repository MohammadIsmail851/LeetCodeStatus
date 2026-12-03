class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = sorted(set(nums))
        k = len(n)

        for i in range(k):
            nums[i] = n[i]

        return k