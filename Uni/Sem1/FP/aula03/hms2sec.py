def hms2sec(h,m,s):
    return h*3600 + m*60 + s

def main():
    print(hms2sec(1,1,1))
    print(hms2sec(2,10,10))

main()