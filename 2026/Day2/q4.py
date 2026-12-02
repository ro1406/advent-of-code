from collections import Counter

with open("./input.txt",'r') as f:
    for line in f.readlines():
        instructions=line.strip()

    dic=Counter(instructions)
    # print(dic)

    ans=0
    curr='r'
    s='roygbv'

    while dic:
        #Find the best instruction - ch
        
        #If same ch is available then pick that
        if dic[curr]>0:
            ans+=6
            dic[curr]-=1
            if dic[curr]<=0: dic.pop(curr)
            # print(f"Chose {curr}. dic:",dic)
        else:
            #build the str to get distances from curr point easily
            s_temp = s[s.index(curr):]+s[:s.index(curr)]

            #go reverse through the string - further gets highest priority greedy style
            for i,x in enumerate(reversed(s_temp)):
                if dic[x]>0:
                    ch=x
                    ans+=len(s_temp)-i-1
                    # print(f"Chose {x}. dic:",dic, f"{s_temp=}")
                    curr=x
                    dic[x]-=1
                    if dic[x]<=0: dic.pop(x)
                    break
        
print('ANSWER:',ans)