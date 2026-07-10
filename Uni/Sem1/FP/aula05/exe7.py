def ispolindromo(str):
    revstr=""
    for i in range(len(str)-1,-1,-1):
        revstr=revstr+str[i]
    if str==revstr:
        return True
    else:
        return False

def main():
    print(ispolindromo("ovo"))
    print(ispolindromo("cao"))

main()