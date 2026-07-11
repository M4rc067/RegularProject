import random

class Cards:

    suits=["Spades", "Hearts", "Clubs", "Diamonds"]
    labels=["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
    values=[11,2,3,4,5,6,7,8,9,10,10,10,10]
    deck=[[1,1,1,1,1,1,1,1,1,1,1,1,1], [1,1,1,1,1,1,1,1,1,1,1,1,1], [1,1,1,1,1,1,1,1,1,1,1,1,1], [1,1,1,1,1,1,1,1,1,1,1,1,1]]
    HouseHand=[]
    PlayerHand=[]

    def __init__(self):
        self.suit="Null"
        self.label="Null"
        self.value=-99

    def DrawCard():
        Card=Cards()
        while Card.label=="Null":
            suitPicked=random.randint(0,3)
            labelPicked=random.randint(0,12)
            if Cards.deck[suitPicked][labelPicked]==1:
                Cards.deck[suitPicked][labelPicked]=0
                Card.label=Cards.labels[labelPicked]
                Card.value=Cards.values[labelPicked]
                Card.suit=Cards.suits[suitPicked]
                return Card
            #else:
                #print("Nope")

    def ReDeck(): 
        Cards.deck=[[1,1,1,1,1,1,1,1,1,1,1,1,1], [1,1,1,1,1,1,1,1,1,1,1,1,1], [1,1,1,1,1,1,1,1,1,1,1,1,1], [1,1,1,1,1,1,1,1,1,1,1,1,1]]

    def Table():
        print(), print(), print(), print(), print(), print(), print(), print(), print(), print(), print(), print(), print(), print(), print()
        print(f"House: {Cards.HouseLabel()}")
        print(f"Score: {Cards.HouseScore()}")
        print()
        print(f"You: {Cards.PlayerLabel()}")
        print(f"Score: {Cards.PlayerScore()}")

    def HouseLabel():
        Labels=[]
        for i in Cards.HouseHand:
            Labels.append(i.label)
        return("-".join(Labels))

    def PlayerLabel():
        Labels=[]
        for i in Cards.PlayerHand:
            Labels.append(i.label)
        return("-".join(Labels))
    
    def HouseScore():
        A=0
        Score=0
        for i in Cards.HouseHand:
            Score=Score+i.value
        if Score>21:
            for i in Cards.HouseHand:
                if i.label=="A":
                    A=A+1
        if A!=0 and Score-10*A<12:
            Score=Score+10
        return(Score-10*A)
    
    def PlayerScore():
        A=0
        Score=0
        for i in Cards.PlayerHand:
            Score=Score+i.value
        if Score>21:
            for i in Cards.PlayerHand:
                if i.label=="A":
                    A=A+1
        if A!=0 and Score-10*A<12:
            Score=Score+10
        return(Score-10*A)