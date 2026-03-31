class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        flag=0
        for i in range (0, len(nums)):
        
            curre=nums[i]
            if nums.count(curre) > 1:
                flag+=1
            
        if flag==0:
            return False
        else:
            return True
