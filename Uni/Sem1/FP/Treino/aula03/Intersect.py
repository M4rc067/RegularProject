def Intersect(a,b,c,d):
    if b>c and a<c or d<b and d>a:
        return False
    else:
        return True

def main():
    print(Intersect(1,5,3,8))
    print(Intersect(4,5,2,3))
    print(Intersect(1,3,4,7))
    print(Intersect(3,7,6,9))

main()