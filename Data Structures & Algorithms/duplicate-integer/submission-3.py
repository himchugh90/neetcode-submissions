class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dict1 = Counter(nums)

        for v in dict1.values():
            if v == 1:
                pass
            else:
                return True
        return False
        # dict1 = Counter(nums)
        # print(dict1)
        # for v in dict1.values():
        #     if v==1:
        #         pass
        #     else:
        #         return True
        # return False
        # for x in nums:
