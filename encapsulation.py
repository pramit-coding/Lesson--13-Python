class Shares:

    def __init__(self):
        self.__maxprice = 900

    def sell(self):
        print("Selling bid is {}".format(self.__maxprice))

    def setMaxPrice(self, price):
        self.__maxprice = price

s = Shares()
s.sell()

s.__maxprice = 100
s.sell()

s.setMaxPrice(100)
s.sell()


