class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_vol = 0
        l = 0
        n = len(heights)
        r = n-1

        while l<=r and r<= n-1:
            b = min(heights[l], heights[r])
            ln = r-l
            vol = b*ln
            max_vol = max(vol, max_vol)
            print(max_vol)
            if heights[l]<=heights[r]:
                l+=1
            else:
                r-=1
        return max_vol








        # l = 0
        # r = len(heights)-1
        # max_vol=0
        # # while l<r :
            
        # while l<r :
            
        #     b = (r-l)
        #     h = min(heights[l],heights[r])
        #     # print(b,h)
        #     v = b*h
        #     print(v)
        #     max_vol = max(v, max_vol)
            
        #     if heights[r]<=heights[l]:
        #         r-=1
        #     else:
        #         l+=1
        # return max_vol

































        # max_water = 0
        # max_area = 0
        # left_pt = 0
        # area = 0
        # right_pt = len(heights) - 1
        # while left_pt < right_pt and right_pt<= len(heights) - 1:
        #     area = abs(right_pt - left_pt) * min(left_pt, right_pt)
        #     print(area)
        #     if area > max_area:
        #         max_area = area
        #         print(max_area)
        #         left_pt +=1
        #     else:
        #         right_pt +=1
        # return max_area


        