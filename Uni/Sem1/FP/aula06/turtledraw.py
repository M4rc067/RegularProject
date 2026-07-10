# Exercise 5 on "How to think like a computer scientist", ch. 11.

import turtle

def main():
    screen = turtle.Screen()
    t = turtle.Turtle()

    # Use t.up(), t.down() and t.goto(x, y)

    # Put your code here
    with open ("drawing.txt","r") as f:
        for line in f:
            i = line.strip()
            if i == "UP":
                t.up()
            elif i=="DOWN":
                t.down()
            else:
                str=i.split(" ")
                x, y = int(str[0]), int(str[1])
                t.goto(x,y)

    # Wait until window is closed
    screen.mainloop()


if __name__ == "__main__":
    main()

