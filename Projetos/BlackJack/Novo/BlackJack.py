from Cards import Cards
import time

money=1000; bet=0; decision=0; game=1; session=1; tc=0

print()
print("~~~~~~~~~~~~~")
print("´´BlackJack``")
print("~~~~~~~~~~~~~")
print()

time.sleep(1.5)

while session==1:
    
    if money<=0:
        print()
        print("You lost all your money")
        time.sleep(1)
        print("GAME OVER")
        time.sleep(1)
        break


    Cards.ReDeck()
    Cards.HouseHand=[]
    Cards.PlayerHand=[]
    bet=0; decision=0; game=1; session=1; tc=0


    print()
    print(f"Your money is: {money}$")
    print("Place your bets!")

    tc=0
    while tc==0:
        try:
            bet=int(input())
            if bet<0:
                print()
                print("Invalid value")
                time.sleep(0.5)
                print("Place your bets!")
            elif bet>money:
                print()
                print("You don't have enough money")
                time.sleep(0.5)
                print("Place your bets!")
            else:
                tc=1
        except ValueError:
            print()
            print("Invalid value")
            time.sleep(0.5)
            print("Place your bets!")



    Cards.HouseHand.append(Cards.DrawCard()); Cards.PlayerHand.append(Cards.DrawCard())
    Cards.Table()
    time.sleep(1)
    Cards.PlayerHand.append(Cards.DrawCard())
    Cards.Table()
    time.sleep(1)

    if Cards.PlayerScore()==21:
        print()
        print("BlackJack!!")
        time.sleep(1)
        print()
        print(f"+{int(bet*1.5)}$")
        money=int(money+bet*1.5)
        game=0

    while game==1:

        if decision!=2:
            print()
            print("(1)Hit or (2)Hold?")
            tc=0
            while tc==0:
                try:
                    decision=int(input())
                    tc=1
                except ValueError:
                    print()
                    print("Invalid option")
                    time.sleep(0.5)
                    print("(1)Hit or (2)Hold?")
                    print()


        if decision==1:
            Cards.PlayerHand.append(Cards.DrawCard())

            if Cards.PlayerScore()<=21:
                Cards.Table()
                time.sleep(1)
            else:
                Cards.Table()
                time.sleep(1)
                print()
                print("BUST")
                print(f"-{bet}$")
                time.sleep(1)
                money=money-bet
                game=0



        elif decision==2:
            Cards.HouseHand.append(Cards.DrawCard())
            if Cards.HouseScore()==21:
                Cards.Table()
                time.sleep(1)
                print("BlackJack!!")
                money=money-bet
                time.sleep(1)
                print()
                print(f"-{bet}$")
                game=0

            while game==1:
                time.sleep(1)
                Cards.Table()
                
                if Cards.HouseScore()<17:
                    Cards.HouseHand.append(Cards.DrawCard())
                elif Cards.HouseScore()<22:
                    if Cards.HouseScore()<Cards.PlayerScore():
                        money=money+bet
                        print()
                        time.sleep(1)
                        print(f"+{bet}$")
                        time.sleep(1)
                        game=0
                    elif Cards.HouseScore()>Cards.PlayerScore():
                        money=money-bet
                        print()
                        time.sleep(1)
                        print(f"-{bet}$")
                        time.sleep(1)
                        game=0
                    else:
                        print()
                        time.sleep(1)
                        print("Draw")
                        time.sleep(1)
                        game=0
                elif Cards.HouseScore()>21:
                    money=money+bet
                    print()
                    time.sleep(1)
                    print(f"+{bet}$")
                    time.sleep(1)
                    game=0

        else:
            print()
            print("Invalid option")
