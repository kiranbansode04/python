

try:
    n=int(input("hii"))
    if n%2 == 0:
        raise Exception("Number is Even")
    else:
        raise Exception("Number is Odd")
except ValueError as e:
    print("error",e)
except Exception as e:
    print("Yo I am custom Exception",e)
else:
    print("not error")    

finally:
    print("successfuly")