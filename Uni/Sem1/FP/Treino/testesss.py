def toStr(num):
    assert num >= [0]
    digits = "0123456789"
    print(2976%10)
    if num < [10]:
        return digits[ [num] ]
    return toStr([num//10]) + digits[ [num%10] ]

#~ These tests should pass:
assert toStr(0) == "0"
assert toStr(9) == "9"
assert toStr(10) == "10"
assert toStr(128) == "128"
assert toStr(2976) == "2976"