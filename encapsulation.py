class access():
       def __init__(self):
        #self._companyname="apple"   #protected method- child class can access
         #self.__companyname="apple"  #private method- only within the class will execute
         self.companyname="apple" #public method- child class can access
       def execute(self):
       # super.__init__(self)
        print("execute:",self.companyname)

ac1=access()
print(ac1.execute())
