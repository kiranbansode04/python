try:
    num=int(input("Enter the number: "))
    if num%2!=0:
        raise Exception(" number is odd")
    else:
        raise Exception("Number is Even")
except ValueError as e:
    print(e)  
except Exception as e:
    print(e)      