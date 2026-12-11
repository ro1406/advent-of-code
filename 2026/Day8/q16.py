import math
with open("./input.txt",'r') as f:
    lines = f.readlines()
    seed = lines[0].split(": ")[-1].strip()
    start = int(lines[1].split(": ")[-1].strip()) + 100000000000000
    length = int(lines[2].split(": ")[-1].strip())


#Work backwards:
#10 -> 10-5=5.  n=3 takes sum to 6. So go to n=3 total and count target-n*(n-1)/2 = 2 from the back go to (2n-2)=4

#Want n(n+1)/2 to be just >= loc-len(seed)
#n^2+n-2(loc-len(seed))>=0
#n=(-1+sqrt(1+4*2*(loc-len(seed))))//2
#n=math.ceil(n)-1
#Count target-n*(n-1)/2 = 2 from the back go to (2n-2)=4 and find that location from seed. If bigger than seed then recurse on new value

def recurse(loc):
    # print(f"Called with: {loc=}")
    target=loc-len(seed)
    #Invert to get the n that takes the sum to this:
    n=(-1+math.sqrt(1+4*2*(loc-len(seed))))/2
    # print(f"Inverse formula gave {n=}")
    #round it to below
    n=math.ceil(n)
    #Count how many
    num_after_n= target-n*(n-1)//2
    # print(f'{num_after_n=}')

    if 2*n-num_after_n>len(seed):
        # print(f"Too large {2*n-num_after_n}, will recurse...")
        return recurse(2*n-num_after_n)
    else:
        # print(f"Finally got it at {2*n-num_after_n-1} index")
        return seed[2*n-num_after_n-1]

# print(f"{recurse(10)=}\n") #d
# print(f"{recurse(20)=}\n") #e
# print(f"{recurse(30)=}\n") #d
# print(f"{recurse(60)=}\n") #d

# print(f"{recurse(62)=}\n") #e

ans=''
for loc in range(start,start+length):
    ans+=recurse(loc)

print("PASSWORD:",ans)
