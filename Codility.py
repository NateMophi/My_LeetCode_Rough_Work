# def NpairsNrem(size, H):
#     count = {}
#     if size!=len(H):
#         return None
#     elif size==len(H):
#         for i in H:
#             if i not in count:
#                 count[i]=1
#             else:
#                 count[i]+=1
#     vals = list(count.values())
#     pairs = 0
#     remnants = 0
#     for x in vals:
#         if x%2==0:
#             pairs = pairs+ x//2
#         elif x%2==1:
#             pairs = pairs + x//2
#             remnants += x%2
#     return pairs, remnants

'''Superior Version'''
def NpairsNrem(size, H):
    if size != len(H):
        return None
    count = {}
    for i in H:
        count[i] = count.get(i, 0) + 1  # shorter way to count

    pairs = sum(v // 2 for v in count.values())
    remnants = sum(v % 2 for v in count.values())

    return pairs, remnants

# print(NpairsNrem(7, [11,5,11,5,11,5,11]))

def solution(A):
    # Implement your solution here
    # if max(A)<0:
    #     return 1
    A = set([x for x in A if x>0])
    smallest = 1
    while smallest in A:
        smallest+=1
    return smallest

print(solution([1, 3, 6, 4, 1, 2]))
    
    
    

        
