from gpiozero import Button, RGBLED
from ADCDevice import ADCDevice, PCF8591, ADS7830
import time

BUTTON_PIN = 18
RED_PIN = 27
GREEN_PIN = 23
BLUE_PIN = 26

button = Button(BUTTON_PIN)

led = RGBLED(red=RED_PIN,green=GREEN_PIN,blue=BLUE_PIN,active_high=False)

adc = ADCDevice()


def setup():
    global adc

    if adc.detectI2C(0x48):
        adc = PCF8591()
        print("PCF8591 ADC detected")

    elif adc.detectI2C(0x4B):
        adc = ADS7830()
        print("ADS7830 ADC detected")

    else:
        raise RuntimeError("No supported ADC found. ""Check the I2C connection.")


def set_colour(colour):
    led.color = colour


def read_joystick():
    x = adc.analogRead(1)
    y = adc.analogRead(0)
    pressed = button.is_pressed

    return x, y, pressed


def update_led(x, y):
    if 30 <= x <= 135 and y == 0:
        set_colour((1, 0, 0))       # Red

    elif 230 <= x <= 255 and 100 <= y <= 150:
        set_colour((0, 1, 0))       # Green

    elif 50 <= x <= 140 and 220 <= y <= 255:
        set_colour((0, 0, 1))       # Blue

    elif x == 0 and 67 <= y <= 250:
        set_colour((0, 1, 1))       # Cyan

    else:
        set_colour((1, 0, 1))       # Purple


def main():
    setup()

    print("Joystick RGB Controller started")
    print("Press CTRL+C to stop")

    try:
        while True:
            x, y, pressed = read_joystick()

            update_led(x, y)

            print(f"X: {x} | Y: {y} | "f"Button pressed: {pressed}")

            time.sleep(0.01)

    except KeyboardInterrupt:
        print("\nController stopped")

    finally:
        led.off()
        adc.close()
        button.close()
        led.close()


if __name__ == "__main__":
    main()
