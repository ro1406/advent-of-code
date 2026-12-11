from collections import deque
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

def dist(src,dest):
    q=deque([(src,0)])
    visited=set()

    while q:
        node,steps=q.popleft()

        #Check if goal
        if node==dest:
            return steps

        #Add neighbors if not visited - mark as visited once in the q
        for neighbor in dic[node]:
            if neighbor not in visited:
                q.append((neighbor,steps+1))
                visited.add(neighbor)
    return None


# print('ANSWER:',dic)

goal='2026'

d1_goal = dist('1',goal)
d2_goal = dist('2',goal)
d3_goal = dist('3',goal)

print(f'dist(1,{goal}) =',d1_goal)
print(f'dist(2,{goal}) =',d2_goal)
print(f'dist(3,{goal}) =',d3_goal)

#Eqn1 -> |x − 11| + |y − 20| = 3 -> integers can only be at (11-3,20),(11+3,20),(11,20-3),(11,20+3)
#Check which of those 4 points satisfy eqn 2 and 3 - thats the answer
#Eqn2 -> |x − 10| + |y − 22| = 2
#Eqn3 -> |x − 12| + |y − 20| = 2

#Dummy data
# id1_coord=(11,20)
# id2_coord=(10,22)
# id3_coord=(12,20)

#Real data
id1_coord=(47,30)
id2_coord=(29,59)
id3_coord=(56,35)

def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def locate(node):
    # Find any other light that the three anchors place in exactly one spot
    # then keep only the candidates that are the right distance from it too

    r1, r2, r3 = dist('1', node), dist('2', node), dist('3', node)
    x1, y1 = id1_coord
    found = set()
    for dx in range(-r1, r1 + 1):
        rest = r1 - abs(dx)
        for point in [(x1 + dx, y1 + rest), (x1 + dx, y1 - rest)]:
            if manhattan(point, id2_coord) == r2 and manhattan(point, id3_coord) == r3:
                found.add(point)
    return found

candidates = locate(goal)

for node in dic:
    if len(candidates) == 1:
        break
    spot = locate(node)
    if len(spot) == 1:                 # this light's position is certain
        p = spot.pop()
        d = dist(node, goal)
        candidates = {c for c in candidates if manhattan(c, p) == d}

print(candidates)