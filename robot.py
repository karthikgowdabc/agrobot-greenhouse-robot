import time                                #Import time library
import RPi.GPIO as GPIO                    #Import GPIO library                            
GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)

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


RL1=21
RL2=20
RL3=16

GPIO.setup(RL1, GPIO.OUT)
GPIO.setup(RL2, GPIO.OUT)
GPIO.setup(RL3, GPIO.OUT)


GPIO.output(RL1, False)
GPIO.output(RL2, False)
GPIO.output(RL3, False)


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
    
def RELAY1():
    print('RELAY1')
    GPIO.output(RL1, True)
    time.sleep(2)
    GPIO.output(RL1, False)
    time.sleep(2)
    
def RELAY2():
    print('RELAY2')
    GPIO.output(RL2, True)
    time.sleep(2)
    GPIO.output(RL2, False)
    time.sleep(2)

def RELAY3():
    print('RELAY3')
    GPIO.output(RL3, True)
    time.sleep(2)
    GPIO.output(RL3, False)
    time.sleep(2)



import smbus
import time
from time import sleep
import sys

bus = smbus.SMBus(1)

bus.write_byte_data(0x53, 0x2C, 0x0B)
value = bus.read_byte_data(0x53, 0x31)
value &= ~0x0F;
value |= 0x0B;  
value |= 0x08;
bus.write_byte_data(0x53, 0x31, value)
bus.write_byte_data(0x53, 0x2D, 0x08)

def getAxes():
    bytes = bus.read_i2c_block_data(0x53, 0x32, 6)
        
    x = bytes[0] | (bytes[1] << 8)
    if(x & (1 << 16 - 1)):
        x = x - (1<<16)

    y = bytes[2] | (bytes[3] << 8)
    if(y & (1 << 16 - 1)):
        y = y - (1<<16)

    z = bytes[4] | (bytes[5] << 8)
    if(z & (1 << 16 - 1)):
        z = z - (1<<16)

    x = x * 0.004 
    y = y * 0.004
    z = z * 0.004

    x = x * 9.80665
    y = y * 9.80665
    z = z * 9.80665

    x = round(x, 4)
    y = round(y, 4)
    z = round(z, 4)

    print("   x = %.3f ms2" %x)
    print("   y = %.3f ms2" %y)
    print("   z = %.3f ms2" %z)
    print("\n")

    if x > 5 or z < 5 or y < -5:
          
          
          print("fall detect")
