def reverseNumber(partNumber, invNumber):
    if partNumber== 0:
        return invNumber
    
    remainder = partNumber % 10
    newInvNumber = invNumber*10+remainder
    newPartNumber=partNumber//10
    return reverseNumber(newPartNumber,newInvNumber)

def main():
    print(76,"->",reverseNumber(76,0))

main()