with open("./input.txt",'r') as f:
    lines = f.readlines()
    seed = lines[0].split(": ")[-1].strip()
    start = int(lines[1].split(": ")[-1].strip())
    length = int(lines[2].split(": ")[-1].strip())

s=seed
i=0

while len(s)<=start+length:
    #Pick i letters from pos i and reverse and append
    s+=s[i:2*i+1][::-1]
    i+=1

print("PASSWORD:",s[start-1:start+length-1])