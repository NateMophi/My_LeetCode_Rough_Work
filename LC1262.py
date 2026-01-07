nums = [3,6,5,1,8]
def maxSumDivThree(nums):
    idx = 0
    if sum(nums) % 3 ==0:
        return nums
    elif sum(nums)