def main():
    x,y=getnum()
    calc(x,y)
def getnum():
    try:
        x=int(input("enter 1st number: "))
        y=int(input("enter 2nd number: "))
    except ValueError:
        print("try again")
        return getnum()
    else:
        return x,y
        
def calc(m,n):
    print("1.+\n2.-\n3.*\n4./\n ")
    z=str(input("choose an option: "))
    match z:
        case "1":
            print(f"sum is {m+n}")
        case "2":
            print(f"subtraction is {m-n}")
        case "3":
            print(f"product is {m*n}")
        case "4":
            print(f"division is {m/n}")
        case _:
            print("that's not an operator, try again...-_-")
            calc(m,n)
main()