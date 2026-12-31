class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        mp= {}
        for num in nums:
                if mp.get(num):                        
                       return True
                else:
                    mp[num]= 1
        return False

        