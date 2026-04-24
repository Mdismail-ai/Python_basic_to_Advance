from threading import Thread
from time import sleep
class A(Thread):
    def run(self):
        for i in range(1,10):
            print("Hello-1")
            sleep(0.1)
class B(Thread):
    def run(self):
        for i in range(1,10):
            print("Hello-2----")
            sleep(0.2)
t1 = A()
t2 = B()

t1.start()
t2.start()


t1.join()
t2.join()

print("bye Brother ")



# class level Threading 

def abc():
    for i in range(0,5):
        print("Hello-3")
        sleep(0.2)
def abcd():
    for i in range(0,5):
        print("Hello-4----")
        sleep(0.2)

t3 = Thread(target=abc)
t4 = Thread(target=abcd)


t3.start()
t4.start()



