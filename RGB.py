from machine import Pin, PWM
import time

r = PWM(Pin(15))
g = PWM(Pin(14))
b = PWM(Pin(13))

for led in (r, g, b):
    led.freq(1000)

def set_color(rv, gv, bv):
    r.duty_u16(rv)
    g.duty_u16(gv)
    b.duty_u16(bv)

while True:
    for i in range(0, 65535, 512):
        set_color(65535 - i, i, 0)
        time.sleep(0.01)
    for i in range(0, 65535, 512):
        set_color(0, 65535 - i, i)
        time.sleep(0.01)
    for i in range(0, 65535, 512):
        set_color(i, 0, 65535 - i)
        time.sleep(0.01)
