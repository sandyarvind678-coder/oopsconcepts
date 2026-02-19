#polymorphism- behaviour will change based on the condition
from inheritance_concepts import mainteam


def value(a,b,c=0):
 print("value:",a+b+c)

value(1,2) # here we didn't declare c value so it took from the zer from above class
value(1,2,3) # here we declared c value, so it added, it is called polymorphism