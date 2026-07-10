def tax(r):
    if r<=1000:
        imposto=r*.1
    elif 1000<r<=2000:
        imposto=.2*r-100
    elif r>2000:
        imposto=r*.3-300
    else:
        print("error")
    return imposto
    

def test(result, expected_result):
    if result==expected_result:
        report="passed"
    else:
        report="failed" + "(expected {}).format(repr(expected_result))"


def main():
    print("1000")
    print(tax(1000))
    print("2000")
    print(tax(2000))
    print("3000")
    print(tax(3000))
    print()
    test(tax(10),1)
    test(tax(1500),200)
    test(tax(3000),600)

main()