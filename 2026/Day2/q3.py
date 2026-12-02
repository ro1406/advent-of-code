ans=0

with open("./input.txt",'r') as f:
    for line in f.readlines():
        instructions=line.strip()

    curr='r'
    s='roygbv'
    for ch in instructions:
        chidx=s.index(ch)
        curridx=s.index(curr)
        # print(ch,chidx,curridx,end=' ')
        if ch==curr:
            ans+=6
        elif chidx < curridx:
            ans+=chidx+len(s)-curridx
        else:
            ans+=chidx-curridx
        curr=ch
        # print(ans)

print('ANSWER:',ans)