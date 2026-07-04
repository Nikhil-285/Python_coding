ch=int(input("Enter your choice"))
ch=ch%7
match(ch):
    
    case  1:
        print("Its MONDAY")
    case 2:
        print("Its TUESDAY")
    case 3:
        print("Its WEDNESDAY")
    case _:
        print("Invalid Choice")