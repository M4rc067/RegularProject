def inputFloatList():
    l=[]
    i=0
    n=input("Por na lista:")
    while n!="":
        i=i+1
        l.append(float(n))
        n=input("Por na lista:")
    print(l)
    n=0
    return l

def countLower(l,v):
    count=0
    for i in l:
        if i < v:
            count+=1
    return count

def minmax(l):
    max=l[0]
    min=l[0]
    for i in range(1,len(l)):
        if max<l[i]:
            max=l[i]
        elif min>l[i]:
            min=l[i]
    return min,max


def main():
    lista=inputFloatList()
    print(countLower(lista,4))
    min,max=minmax(lista)
    media=(min+max)/2
    print(countLower(lista,media))
   
    
main()