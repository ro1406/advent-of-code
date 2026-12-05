import re
from itertools import permutations


def compute(arr):
    res='0'
    for x in arr:
        if x=='bksp':
            if len(res)<=1: res='0'
            else: res=res[:-1]
        elif x=='oct':
            res = str(oct(int(res)))[2:]
        elif '->' in x:
            arrow_idx = x.index('-')
            fromm=x[:arrow_idx]
            too = x[arrow_idx+2:]
            res=res.replace(fromm,too)
        elif x[0]=='/':
            res= str(int(res)//int(x[1:]))
        elif x[0]=='*':
            res = str(int(res)*int(x[1:]))
        else:
            #Just a number
            if res=='0': res=x
            else: res+=x

    return res


ans=set()
with open("./input.txt",'r') as f:
    for line in f.readlines():
        options = line.strip()

ops = re.findall(r'\[(.*?)\]',options)


print(ops)
print('-'*100)
for x in permutations(ops*3,3):
    comp_res=int(compute(x))
    # print(x,comp_res)
    ans.add(comp_res)

print('ANSWER:',sum(ans))