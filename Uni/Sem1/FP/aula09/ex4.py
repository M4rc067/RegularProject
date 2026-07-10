def median(lst):
    ordlst=sorted(lst)
    n=len(ordlst)
    if n%2==0:
        n1=ordlst[n//2-1]
        n2=ordlst[n//2]
        return (n1+n2)/2
    else:
        n1=ordlst[n//2]
        return n1


def main():
    list1=[6,7,1,5,2]
    list2=[9,1,7,4,2,7]
    print(median(list1))
    print(median(list2))
    

main()