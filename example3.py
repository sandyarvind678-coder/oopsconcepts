class mobile:
    def __init__(self, name, type, ram, rom, camera, battery, display):
        self.name=name
        self.type=type
        self.ram=ram
        self.rom=rom
        self.camera=camera
        self.battery=battery
        self.display=display
    def input(self):
        print("Name:",self.name)
        print("Type:",self.type)
        print("RAM:",self.ram)
        print("ROM:",self.rom)
        print("Camera:",self.camera)
        print("Battery:",self.battery)
        print("Display:",self.display)

apple=mobile("apple","smartphone","12","512","64","5500","LED")
apple.input()