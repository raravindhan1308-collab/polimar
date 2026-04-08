class calculator:
    def multiple(self, a, b, c=0):
        return a * b * c
    
calc = calculator()
print(calc.multiple(10, 20))
print(calc.multiple(10, 20 ,30))