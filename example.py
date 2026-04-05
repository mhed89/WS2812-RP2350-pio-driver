# WS2812 (NeoPixel) example for RP2350
# Creator: mhed89 (GitHub)
# Date: 2026-04-05

from ws2812_rp2350 import WS2812
import time

# Initialize: 10 LEDs on GP0, 20% brightness
strip = WS2812(pin=0, num_leds=10, brightness=0.2)

# Example 1: Set individual colors
strip.set(0, 255, 0, 0)    # Red
strip.set(1, 0, 255, 0)    # Green
strip.set(2, 0, 0, 255)    # Blue
strip.write()
time.sleep(2)

# Example 2: Fill all LEDs with one color
strip.fill(255, 255, 0)    # Yellow
strip.write()
time.sleep(2)

# Example 3: Simple chase animation
while True:
    for i in range(strip.num_leds):
        strip.clear()
        strip.set(i, 0, 150, 255)  # Cyan dot
        strip.write()
        time.sleep_ms(100)
