# Joy Cessna USB Panels

DIY flight-sim panels inspired by a 1982 Cessna 172. Hardware runs on a Raspberry Pi Pico flashed with CircuitPython (`CIRCUITPY`) and uses the `joystick_xl` HID library to present axes and buttons to Windows as a standard game controller.

![3D model](3d_model.png)

## What’s here
- **Electronics**: wiring tables, BOM, and control layouts for the main box (throttle, mixture, trim, flaps, parking brake) plus optional add-on boxes.
- **Firmware**: CircuitPython code that reads pots, toggles, buttons, and rotary encoders without blocking, then feeds them to `joystick_xl`.
- **Models**: printable parts for the main Cessna console (panels/enclosure).

## How it works
- Flash the Pi Pico with [CircuitPython](https://circuitpython.org) (copy the UF2 to the board to mount `CIRCUITPY`).
- Copy the contents of `firmware/` to the `CIRCUITPY` drive.
- [`code.py`](firmware/code.py) configures inputs and updates the joystick report in real time via [`joystick_xl`](https://github.com/fasteddy516/CircuitPython_JoystickXL).
- Print all parts from [`models`](models/) and mount the electronics on it.

## Author
- Narcís Palomeras — [narcispr](https://github.com/narcispr)

## Future work
- Add the two optional boxes (AP K140 autopilot and Gyro/COM) described in [`electronics/README.md`](electronics/README.md).

## License
This project is licensed under the MIT License (see [`LICENSE`](./LICENSE)). Please keep the notice when you reuse or modify the code and designs.
