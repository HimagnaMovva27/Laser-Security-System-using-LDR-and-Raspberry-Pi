import RPi.GPIO as GPIO
import time

light = 37

def setup():
    GPIO.setmode(GPIO.BOARD)
    GPIO.setup(light, GPIO.IN)

def read_light():
    while True:
        light_state = GPIO.input(light)
        if light_state == 0:
            print("light detected")
        else:
            print("light not detected")
        time.sleep(0.6)

def destroy():
    GPIO.cleanup()

if __name__ == '__main__':
    try:
        setup()
        read_light()  
    except KeyboardInterrupt:
        destroy()