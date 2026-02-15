import time
import board
import analogio
import digitalio
from joystick_xl.joystick import Joystick

# --- Throttle (pot) ---
pot = analogio.AnalogIn(board.A0)  # GP26, pin físic 31

# --- Encoder ---
enc_a = digitalio.DigitalInOut(board.GP14)  # pin físic 19 (S1/A)
enc_a.direction = digitalio.Direction.INPUT
enc_a.pull = digitalio.Pull.UP

enc_b = digitalio.DigitalInOut(board.GP15)  # pin físic 20 (S2/B)
enc_b.direction = digitalio.Direction.INPUT
enc_b.pull = digitalio.Pull.UP

js = Joystick()

last_v = -1

# Debounce per encoder
last_step_t = 0.0
DEBOUNCE_S = 0.01  # 10 ms (puja a 0.02 si encara fa coses rares)

def pulse_button(btn_index, pulse_s=0.12):
    js.update_button((btn_index, True))
    time.sleep(pulse_s)
    js.update_button((btn_index, False))

while True:
    # --- Eixos (com ho tens) ---
    v = pot.value >> 8  # 0..255
    if abs(v - last_v) > 1:
        js.update_axis((0, v), (1, v))
        last_v = v

    # --- Encoder: només compte quan A fa un flanc cap a LOW ---
    if not enc_a.value:  # A == LOW
        now = time.monotonic()
        if now - last_step_t > DEBOUNCE_S:
            # Direcció: mira B quan A és LOW
            # (si et surt invertit, intercanvia els dos pulse_button)
            if enc_b.value:      # B == HIGH
                pulse_button(0)  # dreta -> Button 1
            else:                # B == LOW
                pulse_button(1)  # esquerra -> Button 2
            last_step_t = now

        # Espera a que A torni a HIGH per no repetir dins el mateix "clic"
        while not enc_a.value:
            time.sleep(0.001)

    time.sleep(0.001)
