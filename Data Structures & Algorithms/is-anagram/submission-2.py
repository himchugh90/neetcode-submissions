class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # s1 = "".join([x for x in s])
        # t1 = "".join([x for x in t])

        # print(s1, t1)
        if sorted(s) == sorted(t):
            return True
        return False
        # s1 = sorted(s)
        # t1=sorted(t)
        # print(s1, t1)
        # if s1==t1:
        #     return True
        # else:
        #     return False
        