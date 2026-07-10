def max():
    n=int(input("Quantos números? "))
    print("num 1 ")
    y=int(input())
    for i in range(1,n):
        print("num",i+1)
        x=int(input())
        if y<x:
            y=x
    return y

def main():
    print(max(),"é o maior número")

main()