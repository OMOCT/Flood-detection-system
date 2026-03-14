from sensors.waterflow import read_flow_lpm
from sensors.waterlevel import get_distance
import RPi.GPIO as GPIO


try:
    while True:
        dist = get_distance()
        flow_speed = read_flow_lpm()

        print(f"Distance: {dist:.2f} cm")
        print(f"Speed: {dist:.2f} lpm")
except KeyboardInterrupt:
    print("Closing")
finally:
    GPIO.cleanup()
