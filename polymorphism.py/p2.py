class dog:
    def sound(self):
        print("dog barks")
        
class cat:
    def sound(self):
        print("cat meows")
        
def make_sound(obj):
    obj.sound()
    
d = dog()
c = cat()

make_sound(d)
make_sound(c)