def sum():
    a = int(input("a: "))
    b = int(input("b: "))
    return a+b
def div():
    a = int(input("a: "))
    b = int(input("b: "))
    if b==0:
        return "делить на ноль нельзя иди куда подальше"
    else:
        return a/b
def mue():
    a = int(input("a: "))
    b = int(input("b: "))
    return a-b
def sub():
    a = int(input("a: "))
    b = int(input("b: "))
    return a*b
def poow():
    a = int(input("a: "))
    b = int(input("b: "))
    return a ** b
while True:


    znak = input("чё надо?\n 1:a+b \n 2:a-b \n 3:a/b \n 4:a*b \n 5:a**b \n 6:уйти \n")
    if znak == "2":
        print(mue())
    elif znak == "1":
        print(sum())
    elif znak == "3":
        print(div())
    elif znak == "4":
        print(sub())
    elif znak == "5":
        print(poow())
    elif znak == "6":
        print("пока")
        break
    else:
        print("ты чё?")
