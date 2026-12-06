dic={} # node:[neighbors_i]

with open("./input.txt",'r') as f:
    for line in f.readlines():
        line=line.strip()
        l,r=line.split('-')
        r=r.split(',')
        for k in r:
            if l in dic:
                dic[l].add(k)
            else:
                dic[l]={k}
            if k in dic:
                dic[k].add(l)
            else:
                dic[k]={l}

# for k,v in dic.items():
#     print(k,v)

while len(dic)>1:
    #Remove all the outer edge of the grid - all nodes with <=3 neighbors
    print(len(dic))
    to_remove_from=[]
    for k,v in dic.items():
        if len(v)<=3:
            #Put in temp list so we dont keep making changes to dic as we iterate over it
            to_remove_from.append(k)

    for k in to_remove_from:
        #Remove k from all of its neighbors' grids
        for x in dic[k]:
            dic[x].remove(k)
        #Remove the key itself now
        dic.pop(k,None)

print('ANSWER:',dic)