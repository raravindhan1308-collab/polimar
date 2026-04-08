class iteam:
    def __init__(self, price):
        self.price = price
    
    def __mul__(self, other):
        return self.price * other.price
i1 = iteam(5)
i2 = iteam(10)
print("total cost:", i1 * i2)