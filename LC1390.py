def sumFourDivisors(nums):
    n = len(nums)
    divisors = [[] for _ in range(n)]
        
    for i in range(n):
        for j in range(1, nums[i]+1):
            if nums[i] % j == 0:
                divisors[i].append(j)
    s = 0
    divisors = [div for div in divisors if len(div) == 4]
    for d in divisors:
        s = s + sum(d)
    return s
print(sumFourDivisors([21, 21, 8])) 