import RPi.GPIO as GPIO
import time

FLOW = 17
PULSE_CNT = 0


def count_pulse(channel):
    global PULSE_CNT
    PULSE_CNT += 1


GPIO.setmode(GPIO.BCM)
GPIO.setup(FLOW, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.add_event_detect(FLOW, GPIO.FALLING, callback=count_pulse)


def read_flow_lpm():
    global PULSE_CNT
    PULSE_CNT = 0
    time.sleep(1)
    pulses = PULSE_CNT
    return (pulses / 450.0) * 60


if __name__ == "__main__":
    try:
        while True:
            flow = read_flow_lpm()
            print(f"Speed of water : {flow:.2f}")
    except KeyboardInterrupt:
        print("Closing")
    finally:
        GPIO.cleanup()
