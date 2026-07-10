def moveX(s):
    if s == "":
        return ""
    if s[0]=="x":
        return moveX(s[1:])+"x"
    else:
        return s[0] + moveX(s[1:])

def main():
    print(moveX("tenxtaxtioxn"))

main()