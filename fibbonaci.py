import math
import time

fibnumber = int(input("What number of the fibonacci sequence do you want to check? "))

repititionamount = 0

a,b=(0,1)
while repititionamount<=fibnumber:
    c = a+b 
    a=b
    b=c
    repititionamount = repititionamount+1
print(c)