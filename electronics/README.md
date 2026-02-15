# Cessna 172 (1982) – Custom USB Control Panel (RP2040 Pico)

## 🎛 Included Controls

### ✈️ Engine Controls
- Throttle (slider lineal)
- Mixture (slider lineal)
- Carb Heat (toggle switch)

### ✈️ Flight Controls
- Elevator Trim (potenciòmetre rotatiu)

### ✈️ Flaps
- Selector 4 posicions:
  - 0°
  - 10°
  - 20°
  - 30°

### ✈️ Heading / Gyro Control
- Rotary encoder (increment/decrement)
- Toggle selector:
  - Mode HDG bug
  - Mode Gyro heading

→ Windows sees 4 botons:
  - HDG up
  - HDG down
  - Gyro up
  - Gyro down

### ✈️ Autopilot (basic)
- AP Master (toggle)
- HDG
- NAV
- ALT
- VS
- UP
- DOWN

### ✈️ Other
- Parking Brake (toggle)

---

# 🧾 Bill of Materials (BOM)

## 🎛 Microcontroller
- Raspberry Pi Pico (RP2040)
- USB cable (data capable)

## 🎚 Potentiometers (Analog Inputs)

### 2x Linear Slide Potentiometer
- Value: 10kΩ
- Type: Linear (B10K)
- Travel: 45mm – 100mm
- Mounting: Panel mount preferred

For:
- Throttle
- Mixture

### 1x Rotary Potentiometer
- Value: 10kΩ
- Type: Linear (B10K)
- Shaft: 6mm standard
- With knob

For:
- Trim

## 🔄 Rotary Encoder
- Mechanical incremental encoder
- 2-channel quadrature (A/B)
- With detents
- Voltage: 3.3V compatible (important)
- Optional push switch (not required)

Example type: EC11 or KY-040 (used at 3.3V)

## 🔘 Toggle Switches (ON/OFF, SPST or SPDT)
- 4–7 units
- Rated low voltage (3–12V OK)
- Panel mount

Used for:
- Carb Heat
- AP Master
- Parking Brake
- HDG/Gyro selector
- (Optional future additions)

## 🔘 Momentary Push Buttons (NO)
- 6 units minimum
- Panel mount
- Normally Open

Used for:
- HDG
- NAV
- ALT
- VS
- UP
- DOWN

## 🔘 4-Position Rotary Switch (Flaps)
- 1x 4-position rotary switch
- Single pole, 4 throw (1P4T)
- Common + 4 outputs

---

# 🔌 Connection List – Raspberry Pi Pico

## ⚡ Power

| Function | GPIO | Physical Pin |
|----------|------|-------------|
| 3V3 OUT  | —    | 36 |
| GND      | —    | 38 |

All switches connect one side to GND.
GPIO uses internal pull-up.

---

## 🎚 Analog Inputs

| Control   | GPIO  | Physical Pin |
|-----------|--------|-------------|
| Throttle  | GP26 (A0) | 31 |
| Mixture   | GP27 (A1) | 32 |
| Trim      | GP28 (A2) | 34 |

Pot wiring:
- One end → 3V3 (pin 36)
- Other end → GND (pin 38)
- Middle → ADC pin

---

## 🔄 Rotary Encoder

| Signal | GPIO | Physical Pin |
|--------|------|-------------|
| S1 (A) | GP14 | 19 |
| S2 (B) | GP15 | 20 |

Encoder VCC → 3V3 (pin 36)  
Encoder GND → GND (pin 38)

---

## 🎛 Flaps (4-Position Switch)

Common → GND

| Position | GPIO | Physical Pin |
|----------|------|-------------|
| Flaps 0° | GP2  | 4 |
| Flaps 10°| GP3  | 5 |
| Flaps 20°| GP4  | 6 |
| Flaps 30°| GP5  | 7 |

---

## 🎛 Heading Mode Selector (HDG / Gyro)

Common → GND

| Mode | GPIO | Physical Pin |
|------|------|-------------|
| HDG Mode  | GP6  | 9 |
| Gyro Mode | GP7  | 10 |

---

## 🎛 Autopilot

All momentary switches → GND on one side.

| Function | GPIO | Physical Pin |
|----------|------|-------------|
| AP Master | GP8  | 11 |
| HDG       | GP9  | 12 |
| NAV       | GP10 | 14 |
| ALT       | GP11 | 15 |
| VS        | GP12 | 16 |
| UP        | GP13 | 17 |
| DOWN      | GP16 | 21 |

---

## 🎛 Engine & Other Toggles

| Function      | GPIO | Physical Pin |
|---------------|------|-------------|
| Carb Heat     | GP17 | 22 |
| Parking Brake | GP18 | 24 |

---

# 🧠 Total GPIO Used

- 3 Analog
- 15 Digital
- 2 Encoder

Plenty of margin left on RP2040.

---


## Optional Module: COM/NAV Radio Control System

This optional module adds in-flight radio tuning capability for a Cessna 172-style setup.  
The goal is to provide practical COM/NAV frequency management without building a full radio stack replica.

This system is designed to work with common flight simulators such as:
- Microsoft Flight Simulator (MSFS 2020/2024)
- X-Plane
- Prepar3D

All interactions are exposed as standard HID button events for maximum compatibility.

---

## 🎛 Features

The COM/NAV system supports:

- Frequency increment/decrement (coarse and fine)
- COM1 / COM2 selection
- NAV1 / NAV2 selection
- Standby ↔ Active frequency swap

---

## 🕹 Control Logic

### Rotary Encoder with Push Function
Used for frequency tuning:

- Rotate clockwise → Frequency increment
- Rotate counterclockwise → Frequency decrement
- Rotate while holding push → Fine adjustment mode

### Toggle Switches

1. **COM / NAV Selector**
   - Selects whether tuning applies to COM or NAV radios

2. **1 / 2 Selector**
   - Selects radio bank (1 or 2)

Together these define:
- COM1
- COM2
- NAV1
- NAV2

### Push Button (Momentary)

- Standby ↔ Active frequency swap

---

## 🎮 Simulator Mapping Strategy

The system generates button events mapped to simulator functions:

### Without Push (Coarse)
- COMx Standby Frequency Increment
- COMx Standby Frequency Decrement
- NAVx Standby Frequency Increment
- NAVx Standby Frequency Decrement

### With Push Held (Fine)
- COMx Standby Fractional Increment
- COMx Standby Fractional Decrement
- NAVx Standby Fractional Increment
- NAVx Standby Fractional Decrement

### Swap Button
- COMx Swap Active/Standby
- NAVx Swap Active/Standby

This approach ensures compatibility across simulators without requiring custom drivers.

---

## 🔌 Hardware Requirements

### 1x Rotary Encoder with Push
- Incremental (quadrature A/B)
- Built-in push switch
- 3.3V compatible
- Mechanical detents recommended

### 2x Toggle Switch (SPDT or SPST)
- COM / NAV selector
- Radio 1 / 2 selector

### 1x Momentary Push Button
- Frequency swap

---

## 🔌 Suggested Pico Pin Assignment

| Function | GPIO | Physical Pin |
|----------|------|-------------|
| Encoder A | GP19 | 25 |
| Encoder B | GP20 | 26 |
| Encoder Push | GP21 | 27 |
| COM/NAV Toggle | GP22 | 29 |
| Radio 1/2 Toggle | GP23 | 30 |
| Swap Button | GP24 | 35 |

All switches connect one side to GND and use internal pull-ups.

---

## 🎯 Design Philosophy

This module prioritizes:

- Realistic in-flight workflow
- Minimal hardware complexity
- High simulator compatibility
- Expandability (future DME, ADF, etc.)

It complements the main control panel without overloading the pilot with rarely-used pre-flight systems.

---

## 🔮 Future Extensions (Optional)

- Dedicated NAV encoder
- Dual encoder system (coarse + fine separate)
- DME frequency control
- Transponder panel
- Audio panel selector

---

This module can be enabled or omitted depending on panel size and desired realism level.

---

# 🎯 Design Philosophy

This layout focuses on:
- Controls actively used during flight
- Minimal but realistic GA workflow
- Clean mapping to Windows buttons
- No pre-flight-only systems (lights, magnetos)

Target simulation use:
- MSFS 2020
- X-Plane
- GA focused flying
