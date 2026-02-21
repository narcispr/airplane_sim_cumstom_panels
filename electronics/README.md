# Airplane – Custom USB Control Panels (RP2040 Pico)

## Main Box: Cessna 172 (1982)

### Engine Controls
- Throttle (linear slide potentiometer)
- Mixture (linear slide potentiometer)
- Carb Heat (toggle switch)

### Flight Controls
- Elevator Trim (rotary encoder)
- Elevator takeoff reset (momentary button)

### Flaps
- Four-position selector: 0°, 10°, 20°, 30°

### Other
- Parking Brake (toggle switch)

## Optional Box 1: AP K140 Autopilot (2-axis)
- AP    (momentary button)
- HDG   (momentary button)
- NAV   (momentary button)
- APR   (momentary button)
- REV   (momentary button)
- ALT   (momentary button)
- UP    (momentary button)
- DOWN  (momentary button)

## Optional Box 2: Gyro and COMs

### Heading / Gyro Control
- Rotary encoder (increment/decrement)
- Toggle selector: Gyro heading vs HDG bug

> Windows detects four buttons: HDG up, HDG down, Gyro up, Gyro down.

### NAV-COM Radios
- Two toggle selectors: NAV vs COM, and Channel 1 vs Channel 2
- Rotary encoder (coarse, ±1 kHz or ±1 Hz depending on sim mapping)
- Rotary encoder (fine, ±0.1 kHz or ±0.1 Hz)
- Active ↔ Standby transfer (momentary button)

> Windows detects 20 buttons: NAV1 up fine and coarse, NAV1 down fine and coarse, NAV2 up fine and coarse, NAV2 down fine and coarse, COM1 up fine and coarse, COM1 down fine and coarse, COM2 up fine and coarse, COM2 down fine and coarse, STBY NAV1, STBY NAV2, STBY COM1, STBY COM2.

---

## Connections (Raspberry Pi Pico v1.0 default pinout)

| Box | Function | Device | Pico pins (GPIO → physical) | Notes |
| --- | --- | --- | --- | --- |
| Main | Throttle | 10 kΩ linear potentiometer | wiper → GP26/ADC0 → pin 31; 3V3 → pin 36; GND → pin 3/8/13/18/23/28/33/38 | Analog input |
| Main | Mixture | 10 kΩ linear potentiometer | wiper → GP27/ADC1 → pin 32; 3V3 → pin 36; GND → any GND | Analog input |
| Main | Elevator Trim | Rotary encoder (A/B) | A → GP2 → pin 4; B → GP3 → pin 5; GND → any GND; VIN → pin 36 | Quadrature; enable pull-ups |
| Main | Trim Reset | Momentary button | One leg → GP4 (pin 6), other leg → GND | Active-low |
| Main | Carb Heat | Toggle switch | One leg → GP5 (pin 7), other leg → GND | Active-low |
| Main | Flaps selector | 4-position rotary switch (1P4T) w/ resistor ladder | Common → 3×10 kΩ ladder to GP28/ADC2 → pin 34; other side → 3V3; GND reference | Single ADC reads detent voltage |
| Main | Parking Brake | Toggle switch | One leg → GP6 (pin 9), other leg → GND | Active-low |
| Main | USB | Micro-USB | USB D+/D– | Power + data |
| Main | Power rail | 3V3, GND | 3V3 → pin 36; GND → any GND | Shared power |
| Autopilot | AP | Momentary button | One leg → GP10 (pin 14), other leg → GND | Active-low |
| Autopilot | HDG | Momentary button | One leg → GP11 (pin 15), other leg → GND | Active-low |
| Autopilot | NAV | Momentary button | One leg → GP12 (pin 16), other leg → GND | Active-low |
| Autopilot | APR | Momentary button | One leg → GP13 (pin 18), other leg → GND | Active-low |
| Autopilot | REV | Momentary button | One leg → GP14 (pin 19), other leg → GND | Active-low |
| Autopilot | ALT | Momentary button | One leg → GP15 (pin 20), other leg → GND | Active-low |
| Autopilot | UP | Momentary button | One leg → GP16 (pin 21), other leg → GND | Active-low |
| Autopilot | DOWN | Momentary button | One leg → GP17 (pin 22), other leg → GND | Active-low |
| Gyro/COM | Mode toggle (Gyro/HDG) | SPDT toggle | Common → GP18 (pin 24); one throw → GND, other throw open or to 3V3 | Single-pin sense |
| Gyro/COM | Heading encoder | Rotary encoder | A → GP0 → pin 1; B → GP1 → pin 2; GND → any GND | Leaves ADC pins free |
| Gyro/COM | Radio bank toggle (NAV vs COM) | SPDT toggle | Common → GP19 (pin 25); one throw → GND, other throw open or to 3V3 | Single-pin sense |
| Gyro/COM | Channel toggle (1 vs 2) | SPDT toggle | Common → GP20 (pin 26); one throw → GND, other throw open or to 3V3 | Single-pin sense |
| Gyro/COM | Radio coarse encoder | Rotary encoder | A → GP21 → pin 27; B → GP22 → pin 29; GND → any GND | Use pull-ups |
| Gyro/COM | Radio fine encoder | Rotary encoder | A → GP7 → pin 10; B → GP8 → pin 11; GND → any GND | Use pull-ups |
| Gyro/COM | Active/Standby | Momentary button | One leg → GP9 (pin 12), other leg → GND | Active-low |

*Pins may be reassigned to suit routing; keep analog controls on ADC0–ADC1 to avoid conflicts.*

---

## Bill of Materials (per set)

| Qty | Component | Notes |
| --- | --- | --- |
| 1 | Raspberry Pi Pico (RP2040) | USB micro-B, 3.3 V logic |
| 2 | 10 kΩ linear slide potentiometers | Throttle, Mixture |
| 1 | Rotary encoder w/ detents | Elevator trim |
| 1 | SPST momentary push button | Trim reset |
| 2 | SPST toggle switches | Carb Heat, Parking Brake |
| 1 | 4-position rotary switch (1P4T) | Flaps |
| 3 | 10 kΩ resistors | Flap position ladder to ADC |
| 8 | SPST momentary push buttons | AP, HDG, NAV, APR, REV, ALT, UP, DOWN |
| 3 | SPDT toggle switches | Gyro/HDG, NAV/COM, Channel 1/2 |
| 3 | Rotary encoders w/ detents | Heading, Radio coarse, Radio fine |
| 1 | SPST momentary push button | Active ↔ Standby |
| 1 | 40-pin 0.1" header strip | Solder to Pico |
| 1 | Perfboard or custom PCB | Wiring hub |
| 1 | Assorted hookup wire (24–26 AWG) | Signal and power |
| — | Knobs, caps, mounting hardware | Match panel style |
| — | Enclosures/panels | Main and optional boxes |

---

# Design Philosophy

This layout focuses on:
- Controls actively used during flight
- Minimal but realistic GA workflow
- Clean mapping to Windows buttons
- No pre-flight-only systems (lights, magnetos)

Target simulation use:
- MSFS 2020
- X-Plane
- GA-focused flying
