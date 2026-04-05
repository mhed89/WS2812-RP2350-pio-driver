# WS2812 (NeoPixel) driver for RP2350 using PIO
# Creator: mhed89 (GitHub)
# Date: 2026-04-05

import array
import time
import rp2
from machine import Pin


@rp2.asm_pio(
    sideset_init=rp2.PIO.OUT_LOW,
    out_shiftdir=rp2.PIO.SHIFT_LEFT,
    autopull=True,
    pull_thresh=24,
)
def _ws2812_pio():
    T1 = 2
    T2 = 5
    T3 = 3
    wrap_target()
    label("bitloop")
    out(x, 1).side(0)[T3 - 1]
    jmp(not_x, "do_zero").side(1)[T1 - 1]
    jmp("bitloop").side(1)[T2 - 1]
    label("do_zero")
    nop().side(0)[T2 - 1]
    wrap()


class WS2812:
    def __init__(self, pin, num_leds, brightness=1.0, sm_id=0):
        self.num_leds = num_leds
        self.brightness = brightness
        self._ar = array.array("I", [0] * num_leds)
        self._sm = rp2.StateMachine(
            sm_id, _ws2812_pio, freq=8_000_000, sideset_base=Pin(pin)
        )
        self._sm.active(1)

    def set(self, i, r, g, b):
        self._ar[i] = (g << 16) | (r << 8) | b

    def fill(self, r, g, b):
        val = (g << 16) | (r << 8) | b
        for i in range(self.num_leds):
            self._ar[i] = val

    def clear(self):
        self.fill(0, 0, 0)
        self.write()

    def write(self):
        buf = array.array("I", [0] * self.num_leds)
        for i, c in enumerate(self._ar):
            r = int(((c >> 8) & 0xFF) * self.brightness)
            g = int(((c >> 16) & 0xFF) * self.brightness)
            b = int((c & 0xFF) * self.brightness)
            buf[i] = (g << 16) | (r << 8) | b
        self._sm.put(buf, 8)
        time.sleep_us(80)
