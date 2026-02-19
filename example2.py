class mobile:
    def data(self):
        self.mobilebrand=""
        self.display=""
        self.processor=""
        self.ram=""
        self.rom=""
        self.battery=""
        self.price=""
        self.warranty=""
    def input(self):
            print("Brand:",self.mobilebrand)
            print("Display:",self.display)
            print("Processor:",self.processor)
            print("RAM:",self.ram)
            print("ROM:",self.rom)
            print("Battery:",self.battery)
            print("Price:",self.price)
            print("Warranty:",self.warranty)
Apple=mobile()
Apple.mobilebrand="Apple"
Apple.display="LED"
Apple.processor="I17"
Apple.ram="12"
Apple.rom="256"
Apple.battery="4567"
Apple.price="89000"
Apple.warranty="1year"


Samsung=mobile()
Samsung.mobilebrand="Samsung"
Samsung.display="LED"
Samsung.processor="Sampro"
Samsung.ram="8"
Samsung.rom="256"
Samsung.battery="5567"
Samsung.price="39000"
Samsung.warranty="2year"

Lenovo=mobile()
Lenovo.mobilebrand="Lenovo"
Lenovo.display="LCD"
Lenovo.processor="Lenitl"
Lenovo.ram="8"
Lenovo.rom="128"
Lenovo.battery="5500"
Lenovo.price="25000"
Lenovo.warranty="1year"

Sony=mobile()
Sony.mobilebrand="Sony"
Sony.display="LED"
Sony.processor="Sonyxpro"
Sony.ram="16"
Sony.rom="512"
Sony.battery="3547"
Sony.price="81000"
Sony.warranty="1year"

Apple.input()


