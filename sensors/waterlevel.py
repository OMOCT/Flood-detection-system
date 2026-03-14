from typing import get_type_hints
import RPi.GPIO as GPIO
import time

TRIG = 23
ECHO = 24

GPIO.setmode(GPIO.BCM)
GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)


def get_distance():
    GPIO.output(TRIG, False)
    time.sleep(0.05)

    GPIO.output(TRIG, True)
    time.sleep(0.00002)
    GPIO.output(TRIG, False)

    start, end = 0.0, 0.0
    while GPIO.input(ECHO) == 0:
        start = time.time()
    while GPIO.input(ECHO) == 1:
        end = time.time()

    delta = end - start
    dist = (delta * 34300) / 2
    return dist


if __name__ == "__main__":
    try:
        while True:
            dist = get_distance()
            print(f"Distance : {dist:.2f}")
            time.sleep(1)
    except KeyboardInterrupt:
        print("Closing")
    finally:
        GPIO.cleanup()
