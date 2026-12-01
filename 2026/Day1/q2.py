
ans=0
dic={}
with open("./input.txt",'r') as f:
    for line in f.readlines():
        num=int(line.strip())
        if num in dic:
            dic[num]+=1
        else:
            dic[num]=1

    #Find 3 most common keys
    s = sorted(dic.items(), key=lambda x:x[1], reverse=False)
    ans=s[0][0]*s[1][0]*s[2][0]

print('ANSWER:',ans)