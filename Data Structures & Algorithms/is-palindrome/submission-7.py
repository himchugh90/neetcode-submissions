class Solution:
    def isPalindrome(self, s: str) -> bool:
        s1 = "".join(x for x in s if x.isalnum())
        print(s1)
        # s1 = s[::-1]
        # print(s1)
        # print(s.lower())
        # print(s[0])
        s1 = s1.lower()
        l = 0
        n = len(s1)
        r = n-1

        while l<= r and r<=n-1:
            if s1[l] == s1[r]:
                # print(s1[l],s1[r])
                l+=1
                r-=1
            else:
                return False
        return True
            
        