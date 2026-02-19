# super keyword- main usage to call constructor from parent or any
# class

class mobileshop():
    def __init__(self):
        print("main shop")
        print("keyword example")
    def mobiles(self):
        print("Apple","Samsung","Nokia")
class subshop1(mobileshop):
    def __init__(self):
        super().__init__()
        print("subshop1")
    def subshop1(self):
        print("Samsung")
class subshop2(subshop1):
    def __init__(self):
        print("subshop2")
    def subshop2(self):
        print("Nokia")

s1=subshop1()
s1.subshop1()
s2=subshop2()
s2.subshop2()
s2.mobiles()