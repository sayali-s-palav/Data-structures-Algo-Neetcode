"""
Given an array of integers numbers that is sorted in non-decreasing order.

Return the indices (1-indexed) of two numbers, [index1, index2], such that they add up to a given target number target and index1 < index2. Note that index1 and index2 cannot be equal, therefore you may not use the same element twice.

Example : 
Input: numbers = [1,3,4,5,7,10,11], target = 9

Output: [3,4]

"""

def twoSum(nums: list[int], target: int) -> list[int] :
    left, right = 0, len(nums) - 1

    while left < right:
        cur_sum = nums[left] + nums[right]
        if cur_sum < target :
            left += 1
        elif cur_sum > target :
            right -= 1
        else :
            return [left + 1, right + 1]

    return []


if __name__ == "__main__": 
    # print(twoSum([1,3,4,5,7,10,11], 9))   # [3,4]
    print(twoSum([1,2,3,4], 3))     # [1,2]

"""
This function has a time complexity of O(n) and a space complexity of O(1)

Note: This O(n) time and O(1) space efficiency relies on nums already being sorted in non-decreasing order (asc order), as in Two Sum II.
"""