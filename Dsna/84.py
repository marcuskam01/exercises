class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        #O(n^2) brute force sol:
        #iterate through all left/right pairs, store min height for each left anchor, compare and update max area
        max_area = heights[0]
        for i in range(len(heights)):
            min_h = heights[i]
            for j in range(i, len(heights)):
                min_h = min(min_h, heights[j])
                max_area = max(max_area, min_h*(j-i+1))
        return max_area

        #optimal O(n) solution with stack tbd