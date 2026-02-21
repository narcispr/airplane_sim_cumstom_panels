# Airplane – Custom USB Control Panels (RP2040 Pico)

## Main Box: Cessna 172 (1982)

### Engine Controls
- Throttle (slider lineal)
- Mixture (slider lineal)
- Carb Heat (toggle switch)

### Flight Controls
- Elevator Trim (rotative switch)
- Elevator takeoff reset (button)

### Flaps
- Selector 4 positions:
  - 0°
  - 10°
  - 20°
  - 30°

### Other
- Parking Brake (toggle switch)

## Optional Box 1: APK 140 Autopilot (2 axis)
- AP  
- HDG
- NAV
- APR
- REV
- ALT
- UP
- DOWN

## Optional Box 2: Giro and COMS

### Heading / Gyro Control
- Rotary encoder (increment/decrement)
- Toggle selector: Gyro heading or HDG bug

> Windows sees 4 botons:
>  - HDG up
>  - HDG down
>  - Gyro up
>  - Gyro down

### NAV-COMs radio
- 2 x Toggle selector:
  - NAV or COMs
  - Channel 1 or CHannel 2
- Rotary encoder (increment/decrement 1   x Hz)
- Rotary encoder (increment/decrement 0.1 x Hz)
- Switch Active <--> Standby (Button)

> Windows sees 12 botons:
>  - NAV1 up
>  - NAV1 down
>  - NAV2 up
>  - NAV2 down
>  - COM1 up
>  - COM1 down
>  - COM2 up
>  - COM2 down
>  - STBY Switch NAV1
>  - STBY Switch NAV2
>  - STBY Switch COM1
>  - STBY Switch COM2


---

## Connection

| BOX       | Function            | Device                        | Connection to Pi Pico                          |
--------------------------------------------------------------------------------------------------------------------
| Main      | Throttle            | Linear pot 10k ohms           | left GND, Central A??, PIN ??, Right VIN       |
| Main      | Mixture             | Linear pot 10k ohms           | left GND, Central A??, PIN ??, Right VIN       |
| Main      | Carb Heat           | Toggle switch                 | D??, PIN ?? and GND                            |
...



## BOM

Describe the components to buy. Group them by type (12mm button, pots, rotatory switchs, toggle switches, ...)

---
#  Design Philosophy

This layout focuses on:
- Controls actively used during flight
- Minimal but realistic GA workflow
- Clean mapping to Windows buttons
- No pre-flight-only systems (lights, magnetos)

Target simulation use:
- MSFS 2020
- X-Plane
- GA focused flying
