import random
x = random.randint(1,10)
y = random.randint(1,10)
a = random.randint(10,50)
b = random.randint(10,50)
c = random.randint(50,100)
d = random.randint(50,100)
while True:
    print("menu")
    print("1. play")
    print("2. quit")
    cois = int(input("= "))
    if cois == 1:
        print("--level--")
        print("1. easy")
        print("2. medium")
        print("3. hard")       
        print("4. extreme")
        play = int(input("= "))
        if play == 1:
            print("level easy")
            print(x, "+", y)
            ans = int(input("= "))
            if ans == x + y :
                print("the answet is", x+y)
                print("yess you got it")
            else:
                print("try again")
        if play == 2:
                print("level medium")
                print(a, "x", b)
                ans = int(input("= "))
        if ans == a * b :
                print("the answet is", a+b)
                print("yess you got it")
        else:
                print("try again")
        if play == 3:
                print("level hard")
                print(c, "+", d)
                ans = int(input("= "))
        if ans == c + d :
                print("the answet is", c+d)
                print("yess you got it")
        else:
                print("try again")
        if play == 4:
                print("level extreme")
                print(c, "x", d)
                ans = int(input("= "))
        if ans == c * d :
                print("the answet is", c*d)
                print("yess you got it")
        else:
                print("try again")
    elif cois == 2:
        print("ciao ciao")
        break