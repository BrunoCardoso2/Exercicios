class Solution(object):
    def containsDuplicate(self, nums):
        answer = False
        nums.sort()
        for i in range (len(nums) - 1):
            j = i + 1
            if(nums[i] == nums[j]):
                answer = True
        return answer