import threading

def check_even(n):
    if n%2 == 0:
        print("this is the even number")
num = int(input("enter the number:"))
t1 = threading.Thread(target=check_even, args=(num,))
def check_odd(n):
    if n%2 == 0:
        print("this is the odd number")
num = int(input("enter the number"))
t2 = threading.Thread(target= check_odd, args=(num,))
t1.start()
t1.join()
t2.start()
t2.join()