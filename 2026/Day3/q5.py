ans=0
grid=[]

with open("./input.txt",'r') as f:
    for line in f.readlines():
        grid.append(list(line.strip()))

    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j]=='#':
                #Search through all other # in the same row and check if current pos is top left of a square
                for k in range(j+1,len(grid[i])):
                    if grid[i][k]=='#':
                        #Found the top right corner of possible square
                        #Check bottom left and bottom right
                        if 0<=i+k-j<len(grid) and grid[i+k-j][j]=='#' and grid[i+k-j][k]=='#':
                            #Found a square 
                            ans+=1

print('ANSWER:',ans)