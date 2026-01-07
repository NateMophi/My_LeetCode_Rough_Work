def kLengthApart(nums, k):
    if k ==0:
        return True
    d = []
    for idx, x in enumerate(nums, start=1):
        if x ==1:
            d.append(idx)
    differences = []
    for i in range(len(d)):
        for j in range(1, len(d)):
            if d[j] - d[i] >= k:
                differences.append(d[j]-d[i]-1)
    # return differences
    return not all(x for x in differences if x >= k)
print(kLengthApart([1,0,0,1,0,1], k = 2))
