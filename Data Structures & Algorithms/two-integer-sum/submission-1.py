class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mp = {}
        for i,num in enumerate(nums):
            rm = target - num
            if rm in mp:
                return [mp.get(rm),i]
            mp[num] = i
        return [-1,-1]