def mySqrt(x):
    count = 0
    while count * count < x:
        count+=1
    if count * count > x:
        return count - 1
    return count
print(mySqrt(99))
