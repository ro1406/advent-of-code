from time import time

def can_square(a,b,locs):
    #Assume a and b are top edge of square
    dy,dx=b[0]-a[0], b[1]-a[1]
    #Check bottom right from b and bottom left from a:
    return (b[0]+dx,b[1]-dy) in locs and (a[0]+dx,a[1]-dy) in locs



grid=[]
locs=[]
ans=0
with open("./input.txt",'r') as f:
    for line in f.readlines():
        grid.append(list(line.strip()))


    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j]=='#':
                locs.append((i,j))

    print("Number of #'s:",len(locs))
    locs_set=set(locs)
    # print(locs)
    t0=time()
    for i in range(len(locs)):
        for j in range(i+1,len(locs)):
            #Check if i,j can form a square somehow
            if can_square(locs[i],locs[j], locs_set):
                # if tuple(sorted([i,j,k,l])) not in ans:
                #     print(locs[i],locs[j],locs[k],locs[l])
                ans+=1

end=time()                
print(f'ANSWER: {ans}. Time taken: {end-t0:.2f}s')
