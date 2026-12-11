import re
dic={}
with open("./input.txt",'r') as f:
    for line in f.readlines():
        line=line.strip()
        k = line.split(' is ')[0]
        dic[k]=line[len(k)+1:]

# for k,v in dic.items():
#     print(k,v)
# print('-'*100)

def recurse(node):
    # print("At:",node)
    if 'at' in dic[node]: 
        #Know exact coordinates, so lets return them
        return list(map(int,dic[node].split('at ')[-1].split(',')))
    if 'from' in dic[node]:
        #Offset from something else, so need to recurse and handle
        offset = list(map(int,re.findall(r'[+-]\d+\b',dic[node])))
        # print(f"{offset=}")
        from_node = dic[node].split(' ')[-1]
        base=recurse(from_node)
        return [base[0]+offset[0],base[1]+offset[1]]
    if 'between' in dic[node]:
        a,b = re.findall('between (\w+) and (\w+)',dic[node])[0]
        # print(f'between {a=},{b=}')
        a_coord = recurse(a)
        b_coord = recurse(b)
        #Halfway between them
        return [(a_coord[0]+b_coord[0])//2, (a_coord[1]+b_coord[1])//2]


# print(f"{recurse('A')=}")
# print(f"{recurse('B')=}")
print(f"{recurse('SHOVEL')=}")

