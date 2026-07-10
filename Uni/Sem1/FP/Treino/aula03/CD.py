def countdown(N):
    assert N>0 , "Tem de ser positivo!"
    for i in range(N,-1,-1):
        print(i)
    return(i)
        
countdown(5)
print("mimimi")
countdown(9)
print("mimimi")
countdown(2)
print("mimimi")