from typing import List

class Solution:
    def pivotArray(self, nums: List[int], pivot: int) -> List[int]:
        lessThanPivot = []
        equalToPivot = []
        greaterThanPivot = []
        for num in nums:
            if num < pivot:
                lessThanPivot.append(num)
            elif num > pivot:
                greaterThanPivot.append(num)
            else:
                equalToPivot.append(num)
        return lessThanPivot + equalToPivot + greaterThanPivot
    


nums = [9,12,5,10,14,3,10]
pivot = 10
solution = Solution().pivotArray(nums, pivot)
print(solution)