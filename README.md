# Laser-Security-System-using-LDR-and-Raspberry-Pi
LDR-based laser security system using Raspberry Pi to detect beam interruption and trigger alerts for intrusion detection.

## Description

This project implements a laser-based security system using an LDR (Light Dependent Resistor) and Raspberry Pi. A laser beam is continuously focused on the LDR, and any interruption in the beam is detected. The system reads the change in light intensity and displays an alert message.

## Components Used

* Raspberry Pi
* LDR (Light Dependent Resistor)
* Laser Module
* Universal IoT Trainer Kit
* Jumper Wires
* Connecting Wires
* USB Cable

## Software Used

* Thonny Python IDE
* Raspbian OS
* 
## Working

* The laser beam is continuously focused on the LDR
* When light is detected → system prints **"light detected"**
* When the beam is interrupted → system prints **"light not detected"**
* Raspberry Pi reads the LDR input through GPIO pins
  
## Connections

- LDR → GPIO Pin 37 (BOARD mode)
- LDR → GND (through resistor if required)
- Laser Module → 5V
- Laser Module → GND

## Circuit Diagram Explanation

The LDR is connected to the Raspberry Pi GPIO pin to detect light intensity. A laser beam is continuously focused on the LDR. When the beam is interrupted, the light intensity changes, and the Raspberry Pi detects this change and prints the corresponding output.

## Code

[ldr.py](ldr.py)

## Applications

* Security systems
* Intrusion detection
* Laser alarm systems

## Author

HimagnaMovva27
