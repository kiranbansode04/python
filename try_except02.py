try:
    n=int(input("hii"))
    if n%2 == 0:
        raise ValueError("Number is Even")
    else:
        raise ValueError("Number is Odd")
except ValueError as e:
    print("error",e)
else:
    print("not error")    

finally:
    print("successfuly")