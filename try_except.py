try:
    n=int(input("hii"))
    print(n)
except ValueError as e:
    print("error",e)
else:
    print("not error")    

finally:
    print("successfuly")