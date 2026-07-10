def sec2hms(seconds):
    h = seconds // 3600
    r = seconds % 3600
    m = r // 60
    s = r % 60
    return h,m,s


def main():
    h,m,s=sec2hms(5000)
    print("{}:{}:{}".format(h,m,s))


main()