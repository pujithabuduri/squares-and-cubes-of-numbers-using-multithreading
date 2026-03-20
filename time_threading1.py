#with multithreading
from threading import*
import time
def square(num):
    for x in num:
        time.sleep(1)
        print('square of {} is:{}  '.format(x,x*x))
def cube(num):
    for x in num:
        time.sleep(1)
        print('cube of {} is:{}  '.format(x,x*x*x))
num=[1,2,3,4,5,6,7]
begintime=time.time()
t1=Thread(target=square,args=(num,))
t2=Thread(target=cube,args=(num,))
t1.start()
t2.start()
t1.join()
t2.join()
print("total time taken:",time.time()-begintime)


        
