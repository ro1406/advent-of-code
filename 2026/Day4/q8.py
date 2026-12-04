import math
def solve(barcode):
    if barcode=='?'*len(barcode):
        return 1
    if '?' not in barcode:
        for i in range(1,len(barcode)+1):
            if (barcode[:i]* math.ceil(len(barcode)/i))[:len(barcode)] == barcode:
                return i

    unique_letters = set(barcode.replace('?',''))
    if len(unique_letters)==1: return 1

    #Lets try every length and see if any clashes occur
    for step in range(1,len(barcode)+1):
        arr=[]
        #pad barcode with ? until its a multiple
        temp_barcode = barcode + '?'*(step*math.ceil(len(barcode)/step)-len(barcode))
        for i in range(0,len(barcode),step):
            arr.append(list(temp_barcode[i:i+step]))

        # print(step)
        # for x in arr:
        #     print(x)
        # print('-'*10)

        #Check each col of the arr, if any col has two different letters, then break and continue to next step size
        #If no col has 2 diff letters, than return step as answer

        for col in range(len(arr[0])):
            seen=set()
            breakncontinue=False
            for row in range(len(arr)):
                if arr[row][col]!='?':
                    seen.add(arr[row][col])
                    if len(seen)>1:
                        breakncontinue=True
                if breakncontinue:
                    break
            if breakncontinue:
                break
        if not breakncontinue:
            #The loop finished successfully
            return step

ans=0
with open("./input.txt",'r') as f:
    barcode=''
    for line in f.readlines():
        barcode+=line.strip()
    ans=solve(barcode)

print('ANSWER:',ans)