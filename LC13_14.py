# Symbol       Value
# I             1
# V             5
# X             10
# L             50
# C             100
# D             500
# M             1000

# def RomanInt(s):
#     result = 0
#     table = {"I":1, "V":5, "X":10, "L":50, "C":100, "D":500, "M":1000}
#     for x,y in zip(s, s[1:]):
#         if table[x] < table[y]:
#             result-=table[x]
#         else:
#             result+=table[x]
#         # print(f"x is {x}, y is {y}")
#     return result + table[s[-1]]
    

# print(RomanInt("XCIX"))


# def common_prefix(strings):
#     if not strings:
#         return ""
#     prefix = strings[0]
#     for s in strings[1:]:
#         while not s.startswith(prefix):
#             prefix = prefix[:-1]
#             if prefix == "":
#                 return ""
#     return prefix

# words = ["flower", "flow", "flight"]
# print(common_prefix(words))  # "fl"
