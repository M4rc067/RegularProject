def hideCharacters(string) :
    ast=""
    for i in string:
        ast=ast+"*"
    return ast

ponte=hideCharacters(input("string="))
print(ponte)