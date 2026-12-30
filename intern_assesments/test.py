# test = "abcdwasjw"
# result={}
# for ch in test:
#     if ch in result:
#         result[ch]+=1
#     else:
#         result[ch]=1
# print(result)


# this is for charecter count

# test = "python java python sql java python"
# a=test.split()
# result={}
# for word in a:
#     for ch in word:
#         if ch in result:
#             result[ch]+=1
#         else:
#             result[ch]=1
# print(result)

# # this is for word count

# test = "python java python sql java python"
# a=test.split()
# result={}
# for word in a:
#     if word in result:
#         result[word]+=1
#     else:
#         result[word]=1
# print(result)


#this is for dict comprehension

# test = "python java python sql java python"
# result={word:test.count(word) for word in test.split()}
# print(result)