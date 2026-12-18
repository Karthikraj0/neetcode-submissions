class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        org_set = set(nums)
        if len(org_set) != len(nums):
            return True
        elif len(org_set) == len(nums):
            return False
        