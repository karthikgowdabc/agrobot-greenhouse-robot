import serial
import os
import time                                #Import time library
import RPi.GPIO as GPIO                    #Import GPIO library                            
GPIO.setmode(GPIO.BCM)                     #Set GPIO pin numbering 

ser = serial.Serial(
  
   port='/dev/ttyS0',  #ttyAMA0 ttyS0
   baudrate = 9600,
   parity=serial.PARITY_NONE,
   stopbits=serial.STOPBITS_ONE,
   bytesize=serial.EIGHTBITS,
   timeout=1
)
#right wheels
IN1=26
IN2=19
IN3=22
IN4=27

GPIO.setup(IN1, GPIO.OUT)
GPIO.setup(IN2, GPIO.OUT)
GPIO.setup(IN3, GPIO.OUT)
GPIO.setup(IN4, GPIO.OUT)

GPIO.output(IN1, False)
GPIO.output(IN2, False)
GPIO.output(IN3, False)
GPIO.output(IN4, False)

#left wheels
IN5=17
IN6=4
IN7=6
IN8=5

GPIO.setup(IN5, GPIO.OUT)
GPIO.setup(IN6, GPIO.OUT)
GPIO.setup(IN7, GPIO.OUT)
GPIO.setup(IN8, GPIO.OUT)

GPIO.output(IN5, False)
GPIO.output(IN6, False)
GPIO.output(IN7, False)
GPIO.output(IN8, False)


def FORWARD():
    print('FORWARD')
    GPIO.output(IN1,False)
    GPIO.output(IN2, True)
    GPIO.output(IN3,False)
    GPIO.output(IN4,True)
    
    GPIO.output(IN5,False)
    GPIO.output(IN6, True)
    GPIO.output(IN7,False)
    GPIO.output(IN8,True)
    time.sleep(1)
    
def BACKWARD():
    print('BACKWARD')
    GPIO.output(IN1,True)
    GPIO.output(IN2, False)
    GPIO.output(IN3,True)
    GPIO.output(IN4,False)
    
    GPIO.output(IN5,True)
    GPIO.output(IN6, False)
    GPIO.output(IN7,True)
    GPIO.output(IN8,False)
    time.sleep(1)
    
def STOP():
    print('STOP')
    GPIO.output(IN1, False)
    GPIO.output(IN2, False)
    GPIO.output(IN3, False)
    GPIO.output(IN4, False)
    GPIO.output(IN5, False)
    GPIO.output(IN6, False)
    GPIO.output(IN7, False)
    GPIO.output(IN8, False)
    time.sleep(1)
    
def RIGHT():
    print('RIGHT')
    GPIO.output(IN1,False)
    GPIO.output(IN2, True)
    GPIO.output(IN3,False)
    GPIO.output(IN4,True)
    
    GPIO.output(IN5,True)
    GPIO.output(IN6, False)
    GPIO.output(IN7,True)
    GPIO.output(IN8,False)
    time.sleep(1)
    
def LEFT():
    print('LEFT')
    GPIO.output(IN1,True)
    GPIO.output(IN2, False)
    GPIO.output(IN3,True)
    GPIO.output(IN4,False)
    
    GPIO.output(IN5,False)
    GPIO.output(IN6, True)
    GPIO.output(IN7,False)
    GPIO.output(IN8,True)
    time.sleep(1)
    


while True:
    data = ser.readline()
    data=data.decode('UTF-8','ignore')

    print ("received data:", str(data))
    if str(data) == 'FS':
        print('FORWARD')
        FORWARD()
        time.sleep(2)
#         STOP()
#         time.sleep(2)
    
    if str(data) == 'BS':
        print('BACKWARD')
        BACKWARD()
        time.sleep(2)
#         STOP()
#         time.sleep(2)


    if str(data) == 'LS':
        print('LEFT')
        LEFT()
        time.sleep(2)
        #STOP()
        #time.sleep(2)

    if str(data) == 'RS':
        print('RIGHT')
        RIGHT()
        time.sleep(2)
