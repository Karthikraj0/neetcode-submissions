class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        comp_dict = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in comp_dict:
                return [comp_dict[complement],i]
            comp_dict[num] = i
        
            

                       
        
        

        