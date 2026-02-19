try:
    a=int(input("enter a"))
    b=int(input("enter b"))
    c=int(input("enter c"))
    print(a/b)
    print(a/c)

except Exception as e:
    print("Not working",e)
finally:
    print("Not my problem")