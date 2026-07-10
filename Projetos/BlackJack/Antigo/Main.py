import random
import time

num1 = random.randint(0,12)
num2 = random.randint(0,12)
num3 = random.randint(0,12)
whi = 0
who = 0
blh=0
game=0
invhit=0
ap=0
ah=0
pipu=0
session=0
bj=0
betcon=0
invdec1=0
cont=0
mon=1000
bet=0

cards = list(('a ','k ','j ','q ','2 ','3 ','4 ','5 ','6 ','7 ','8 ','9 ','10 '))
value = list([11,10,10,10,2,3,4,5,6,7,8,9,10])

pppppp = input("BLACKJACK")
time.sleep(1)

while session==0:


    while game==0:

        if invdec1 == 0:

            if mon==0:
                print("You have no money left")
                exit()
            print()
            print("Your money is",mon)
            time.sleep(1)
            num1 = random.randint(0,12)
            num2 = random.randint(0,12)
            num3 = random.randint(0,12)
            ah=0
            ap=0
            pipu=0

        else:
            betcon = 1

        while betcon == 0:

            if value[num2] + value[num3] == 21 and bj==1:
                bj=0

            if invdec1 == 0:
                wrong=True
                while wrong:
                    try:
                        print("Place your bets!")
                        bet = int(input())
                        wrong=False
                    except ValueError:
                        print("Números, otário")

                cont=0
                if bet > mon:
                    print("You dont have enough money")
                elif 0 > bet:
                    print("Not a valid amount")
                else:
                    betcon = betcon + 1

        invdec1=0
        betcon = 0


        c = cards[num2]+cards[num3]
        c2 = value[num2]+value[num3]
        h = cards[num1]
        h2 = value[num1]

        if value[num2]+value[num3] == 22 and pipu == 0:
            c2=12
            ap=1
            pipu=1

        elif value[num2] == 11 or value[num3] == 11 and pipu == 0:
            ap=1
            pipu=1

        if value[num1]==11:
            ah=1

        print()
        print("house:")
        print(h,"    value:",h2)
        print()
        print("you:")
        print(c,"    value:",c2)
        print()

        if value[num2]+value[num3] == 21:
            time.sleep(1)
            print("BLACKJACK")
            time.sleep(1)
            print("you win")
            mon=mon+bet
            bj=1
            continue

        if cont==1:
            continue

        print("(1) hold or (2) hit")
        dec1 = input()
        

        if dec1 == "2":
            print()

            if cont==1:
                continue


            while whi == 0:

                y = random.randint(0,12)
                c = c+(cards[y])
                c2=c2+value[y]

                if y==0:
                    ap=ap+1

                if c2 > 21 and ap != 0:
                    c2=c2-10
                    ap=ap-1

                print("house:")
                print(h,"    value:", h2)
                print()
                print("you:")
                print(c,"    value:",c2)
                print()
                time.sleep(1)
                invhit=0


                if c2 > 21:
                    whi = whi + 1
                    print("bust...")
                    time.sleep(1)
                    print("house wins")
                    mon=mon-bet
                    time.sleep(1)
                    continue

                while invhit ==0:
                    print("(1) hold or (2) hit")
                    dec1 = input()

                    if dec1 == "1":
                        whi = whi + 1
                        invhit=1

                    elif dec1 == "2":
                        time.sleep(1)
                        print()
                        invhit=1

                    else:
                        print("invalid decision")
                        time.sleep(1)
                        print()
                        print("house:")
                        print(h, "    value:", h2)
                        print()
                        print("you:")
                        print(c, "    value:", c2)
                        print()
            whi=0
            invhit=0


        if dec1 == "1":
            print()

            if cont==1:
                continue

            while who == 0:

                if blh==1:
                    blh=0
                    continue

                time.sleep(1)
                n = random.randint(0,12)
                h = h+(cards[n])
                h2=h2+value[n]

                if cont == 1:
                    continue

                if value[n]==11:
                    ah=ah+1

                if h2 > 21 and ah!=0:
                    h2=h2-10
                    ah=ah-1



                print("house:")
                print(h, "    value:", h2)
                print()
                print("you:")
                print(c, "    value:", c2)
                print()
                time.sleep(1)


                if h2 == 21 and blh == 0:
                    print("BLACKJACK")
                    time.sleep(1)
                    print("House Wins")
                    time.sleep(1)
                    mon=mon-bet
                    who=1
                    cont=1
                    continue

                elif h2 > 21:
                    time.sleep(1)
                    who = who + 1
                    print("bust...")
                    time.sleep(1)
                    print("you win")
                    time.sleep(1)
                    mon=mon+bet
                    continue

                elif h2 > 16:
                    who = who+2
                    if h2 > c2 and who==2:
                        print("house wins")
                        time.sleep(1)
                        mon=mon-bet
                        continue
                    elif c2 > h2:
                        print("you win")
                        time.sleep(1)
                        mon=mon+bet
                        continue
                    elif c2 == h2:
                        print("draw")
                        time.sleep(1)
                        continue

                blh=1
            who=0

        elif dec1 == "2":
            continue

        else:
            print("invalid decision")
            print()
            time.sleep(1)
            invdec1=1