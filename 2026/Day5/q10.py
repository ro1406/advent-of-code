import re
from collections import deque

def compute(button,res='0'):

    if button=='bksp':
        if len(res)<=1: res='0'
        else: res=res[:-1]
    elif button=='oct':
        if len(str(oct(int(res)))[2:])<=4:
            res = str(oct(int(res)))[2:]
    elif '->' in button:
        arrow_idx = button.index('-')
        fromm=button[:arrow_idx]
        too = button[arrow_idx+2:]
        res=res.replace(fromm,too)
    elif button[0]=='/':
        res= str(int(res)//int(button[1:]))
    elif button[0]=='*':
        if len(str(int(res)*int(button[1:])))<=4:
            res = str(int(res)*int(button[1:]))
    else:
        #Just a number
        if res=='0': res=button
        else:
            if len(res)<=3: res+=button

    return res


with open("./input.txt",'r') as f:
    for line in f.readlines():
        options = line.strip()
ops = re.findall(r'\[(.*?)\]',options)
print(ops)
print('-'*100)


#Do BFS over numbers we've created
seen={0}
q=deque(['0'])

while q:
    val=q.popleft()

    #Check goal then stop
    #There is no goal here... crazy huh

    #Check all neighbors and iterate
    #Apply every button to val
    for op in ops:
        neighbor = compute(op,val)
        if int(neighbor) not in seen:
            seen.add(int(neighbor))
            q.append(neighbor)
            

print('ANSWER:',sum(seen))