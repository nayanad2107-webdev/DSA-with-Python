class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n=len(nums)
        left=0
        right=n-1
        res=[0]*n
        k=n-1
        while left<=right:
            if abs(nums[left])>abs(nums[right]):
                res[k]=nums[left]**2
                k-=1
                left+=1
            else:
                res[k]=nums[right]**2
                k-=1
                right-=1
        return res