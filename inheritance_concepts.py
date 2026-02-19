#single inheritance

class mainteam():
    def maintm(self):
     print("selection commitee:")

class team1(mainteam):
    def tm1(self):
     print("tmm1:")
#multiple inheritance-- note: only left side class will cal for multiple inheritance(ex: team1 only execute if we do multiple inheritance )
class team2(team1,mainteam):

    def tm2(self):
     print("tmm2:")
#multilevel inheritance- subclass doesn't need to add all subclass to access if already integrated another sub class
class team3(team2):
    def tm3(self):
     print("tmm3:")
class team4():
    def tm4(self):
     print("tmm4:")

tem1=team1()
tem1.maintm()

tem2=team2()

tem3=team3()
tem3.tm2()

#heirherachy inheritance- one main class and multiple base class

class dad():
    def property(self):
     print("5 acres:")

class son1(dad):
    def sn1(self):
     pass
class son2(dad):
    def sn2(self):
     pass

class son3(dad):
    def sn3(self):
     pass

sn1=son1()
sn1.property()