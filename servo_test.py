import time                                #Import time library
import RPi.GPIO as GPIO                    #Import GPIO library                            
GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)
def servo1():
    servoPIN = 12
    GPIO.setup(servoPIN, GPIO.OUT)
    p = GPIO.PWM(servoPIN, 50)
    p.start(0)
    for i in range(2, 13):
        p.ChangeDutyCycle(i)
        time.sleep(1)
        
    for i in range(12, 0, -1):
        p.ChangeDutyCycle(i)
        time.sleep(1)
while True:
    servo1()
