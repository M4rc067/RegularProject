def shorten(str):
    acronimo=""
    for i in str:
        if i.isupper():
            acronimo=acronimo+i
    return acronimo

def main():
    print(shorten("University of Aveiro"))
    print(shorten("United Nations Organizations"))

main()