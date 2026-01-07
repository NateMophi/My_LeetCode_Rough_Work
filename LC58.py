# def LastWord(s):
#     for i in range(len(s)-1, 0, -1):    
#         if s[i].isalpha():
#             return len(s[i])
#         elif not s[i].isalpha():
#             i-=1
S = "Fuck you too !"

# print(S.split()[::-1])

def LastWord(s):
    for i in reversed(s.split()):
        if i.isalpha():
            return len(i)
        else:
            continue

# print(LastWord(S))

