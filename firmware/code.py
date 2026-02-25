import time
import board
import analogio
import digitalio
from joystick_xl.joystick import Joystick

# Helpers --------------------------------------------------------------


def make_pot(pin):
    """Create an AnalogIn for a potentiometer on the given analog pin."""
    return analogio.AnalogIn(pin)


def read_pot_8bit(pot):
    """Return a 0–255 value from an AnalogIn (no blocking, no scaling loops)."""
    return pot.value >> 8


def make_input(pin, pull_up=True):
    """Configure a digital input with optional pull-up."""
    dio = digitalio.DigitalInOut(pin)
    dio.direction = digitalio.Direction.INPUT
    dio.pull = digitalio.Pull.UP if pull_up else digitalio.Pull.DOWN
    return dio


def read_active_low(dio):
    """Interpret a pull-up input wired to ground when active."""
    return not dio.value


class DebouncedButton:
    """Edge-detect a digital input and drive a joystick button."""

    def __init__(self, pin, button_index, debounce_s=0.01, active_low=True):
        self.io = make_input(pin, pull_up=active_low)
        self.button_index = button_index
        self.debounce_s = debounce_s
        self.active_low = active_low
        self.last_state = self._raw_state()
        self.last_change = time.monotonic()

    def _raw_state(self):
        return read_active_low(self.io) if self.active_low else self.io.value

    def update(self, js, now):
        state = self._raw_state()
        if state != self.last_state and (now - self.last_change) >= self.debounce_s:
            self.last_state = state
            self.last_change = now
            js.update_button((self.button_index, state))


class ToggleSwitch(DebouncedButton):
    """SPST toggle wired to ground; inherits button behaviour."""


class RotaryEncoderAsButtons:
    """
    Read a quadrature encoder and emit two joystick button pulses (up/down).
    Non-blocking: edges only, fixed pulse width to keep host in sync.
    """

    def __init__(
        self,
        pin_a,
        pin_b,
        btn_up,
        btn_down,
        debounce_s=0.006,
        pulse_s=0.06,
    ):
        self.a = make_input(pin_a)
        self.b = make_input(pin_b)
        self.btn_up = btn_up
        self.btn_down = btn_down
        self.debounce_s = debounce_s
        self.pulse_s = pulse_s
        self.last_a = self.a.value
        self.last_edge = 0.0
        self.active_btn = None
        self.release_at = 0.0

    def _queue_pulse(self, btn, js, now):
        # End any prior pulse first to keep host states clean
        if self.active_btn is not None:
            js.update_button((self.active_btn, False))
        js.update_button((btn, True))
        self.active_btn = btn
        self.release_at = now + self.pulse_s

    def update(self, js, now):
        a_state = self.a.value
        if self.last_a and (not a_state):  # falling edge
            if (now - self.last_edge) >= self.debounce_s:
                if self.b.value:
                    self._queue_pulse(self.btn_up, js, now)
                else:
                    self._queue_pulse(self.btn_down, js, now)
                self.last_edge = now
        self.last_a = a_state

        if self.active_btn is not None and now >= self.release_at:
            js.update_button((self.active_btn, False))
            self.active_btn = None


class RotarySwitchAsButtons:
    """
    1P4T rotary: common to GND, throws to GPIOs.
    Emits fixed-width pulses on two joystick buttons when position moves.
    """

    def __init__(
        self,
        pins,
        btn_up,
        btn_down,
        debounce_s=0.01,
        pulse_s=0.1,
        active_low=True,
    ):
        self.inputs = [make_input(pin, pull_up=active_low) for pin in pins]
        self.btn_up = btn_up
        self.btn_down = btn_down
        self.debounce_s = debounce_s
        self.pulse_s = pulse_s
        self.active_low = active_low
        self.positions = len(self.inputs)

        self.last_pos = self._read_pos()
        self.last_change = time.monotonic()

        self.queue_up = 0
        self.queue_down = 0
        self.active_btn = None
        self.release_at = 0.0

    def _read_pos(self):
        for idx, dio in enumerate(self.inputs):
            if read_active_low(dio) if self.active_low else dio.value:
                return idx
        return None

    def _start_pulse(self, js, btn, now):
        self.active_btn = btn
        self.release_at = now + self.pulse_s
        js.update_button((btn, True))

    def update(self, js, now):
        pos = self._read_pos()

        # Detect movement
        if pos is not None and self.last_pos is not None and pos != self.last_pos:
            if (now - self.last_change) >= self.debounce_s:
                diff = pos - self.last_pos
                steps = abs(diff)
                # If we leapt across three stops (wrap), send four pulses as requested
                if steps == (self.positions - 1):
                    steps = self.positions
                if diff > 0:
                    self.queue_up += steps
                else:
                    self.queue_down += steps
                self.last_pos = pos
                self.last_change = now
        elif pos is not None and self.last_pos is None:
            # Initialise on first valid reading
            self.last_pos = pos

        # Handle pulse timing
        if self.active_btn is not None and now >= self.release_at:
            js.update_button((self.active_btn, False))
            self.active_btn = None

        if self.active_btn is None:
            if self.queue_up:
                self.queue_up -= 1
                self._start_pulse(js, self.btn_up, now)
            elif self.queue_down:
                self.queue_down -= 1
                self._start_pulse(js, self.btn_down, now)


class PulseDirectionSwitch:
    """
    Toggle wired to ground: emit one of two fixed pulses depending on edge.
    Up-edge (0->1) fires btn_up; down-edge (1->0) fires btn_down.
    """

    def __init__(
        self,
        pin,
        btn_up,
        btn_down,
        debounce_s=0.01,
        pulse_s=0.2,
        active_low=True,
    ):
        self.io = make_input(pin, pull_up=active_low)
        self.btn_up = btn_up
        self.btn_down = btn_down
        self.debounce_s = debounce_s
        self.pulse_s = pulse_s
        self.active_low = active_low
        self.last_state = self._raw_state()
        self.last_change = time.monotonic()
        self.active_btn = None
        self.release_at = 0.0
        self.pending_btn = None

    def _raw_state(self):
        return read_active_low(self.io) if self.active_low else self.io.value

    def update(self, js, now):
        state = self._raw_state()
        if state != self.last_state and (now - self.last_change) >= self.debounce_s:
            self.last_state = state
            self.last_change = now
            self.pending_btn = self.btn_up if state else self.btn_down

        if self.active_btn is not None and now >= self.release_at:
            js.update_button((self.active_btn, False))
            self.active_btn = None

        if self.active_btn is None and self.pending_btn is not None:
            self.active_btn = self.pending_btn
            self.pending_btn = None
            self.release_at = now + self.pulse_s
            js.update_button((self.active_btn, True))


class PotAxis:
    """Analog pot feeding one or more joystick axes."""

    def __init__(self, pin, axes, deadband=1):
        self.pot = make_pot(pin)
        self.axes = tuple(axes)
        self.deadband = deadband
        self.last = None

    def update(self, js):
        value = read_pot_8bit(self.pot)
        if self.last is None or abs(value - self.last) > self.deadband:
            js.update_axis(*[(axis, value) for axis in self.axes])
            self.last = value


# Main box wiring (see electronics/README.md) --------------------------

# Axes
throttle = PotAxis(board.A0, axes=(0,))  # GP26 / pin 31
mixture = PotAxis(board.A1, axes=(1,))   # GP27 / pin 32

# Trim encoder -> two buttons
trim_encoder = RotaryEncoderAsButtons(
    pin_a=board.GP2,  # pin 4
    pin_b=board.GP3,  # pin 5
    btn_up=0,         # joystick button index for trim up
    btn_down=1,       # joystick button index for trim down
)

# Momentary buttons
trim_reset = DebouncedButton(board.GP4, button_index=2)  # pin 6

# Toggles (active-low to GND) -> directional pulses
carb_heat = PulseDirectionSwitch(board.GP5, btn_up=3, btn_down=4)      # pin 7
parking_brake = PulseDirectionSwitch(board.GP6, btn_up=7, btn_down=8)  # pin 9

# 1P4T rotary (common -> GND, throws -> GP18–GP21) as two step buttons
rotary_switch = RotarySwitchAsButtons(
    pins=(board.GP18, board.GP19, board.GP20, board.GP21),
    btn_up=5,
    btn_down=6,
)


def main():
    js = Joystick()
    while True:
        now = time.monotonic()

        # Analog axes
        throttle.update(js)
        mixture.update(js)

        # Encoder
        trim_encoder.update(js, now)

        # Buttons / toggles
        trim_reset.update(js, now)
        carb_heat.update(js, now)
        parking_brake.update(js, now)
        rotary_switch.update(js, now)

        # Light touch sleep to yield without blocking responsiveness
        time.sleep(0.001)


if __name__ == "__main__":
    main()
