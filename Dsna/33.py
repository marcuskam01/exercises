class Solution:
    def search(self, nums: list[int], target: int) -> int:
        #see which half is sorted:
        #see target is in that half

        #[4,5,6,7,0,1,2]
        #mid = 7
        #if r<mid, left half is sorted
        #if r>mid, right half is sorted
        
        l, r = 0, len(nums) - 1

        # 4 cases:
        # left sorted, target in left
        # left sorted, target in right
        # right sorted, target in left
        # right sorted, target in right
        while l <= r:
            mid = (l+r) // 2
            if nums[mid] == target:
                return mid
            #if left is sorted, case 1 & 2
            if nums[mid] > nums[r]:
                #if target in left
                if nums[l] <= target < nums[mid]:
                    r = mid - 1
                #if target in right
                else:
                    l = mid + 1
            #if right is sorted, case 3 & 4
            else:
                #if target in right
                if nums[mid] < target <= nums[r]:
                    l = mid + 1
                #if target in left
                else:
                    r = mid - 1

        return -1