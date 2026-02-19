class Laptop:


    def Apple(self):
        return {
            "Company": "Apple",
            "laptop_model": "air 3",
            "processor": "gent5xpro",
            "RAM": 32,
            "ROM": 512,
            "Battery": "4312mah",
            "price": 159000
        }

    def Samsung(self):
        return {
            "Company": "Samsung",
            "laptop_model": "samsung galaxy pro3",
            "processor": "intelpro",
            "RAM": 12,
            "ROM": 512,
            "Battery": "4312mah",
            "price": 89000
        }

    def Asus(self):
        return {
            "Company": "Asus",
            "laptop_model": "Asus rog 4",
            "processor": "Asmax",
            "RAM": 16,
            "ROM": 512,
            "Battery": "5312mah",
            "price": 59000
        }

    def Hp(self):
        return {
            "Company": "Hp",
            "laptop_model": "Hp volume",
            "processor": "xpro",
            "RAM": 32,
            "ROM": 512,
            "Battery": "6212mah",
            "price": 129000
        }

    def user(self):
        price = int(input("Enter price: "))
        if price < 60000:
            print(self.Asus())
        elif price < 100000:
            print(self.Samsung())
        elif price < 150000:
            print(self.Hp())
        elif price < 250000:
            print(self.Apple())
        else:
            print("We don't have any product in the price range you are looking for!")


lap = Laptop()
lap.user()
