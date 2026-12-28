test = "abcdwasjw"
result={}
for ch in test:
    if ch in result:
        result[ch]+=1
    else:
        result[ch]=1
print(result)
