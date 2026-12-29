from time import sleep_ms
from machine import Pin

led=Pin(2,Pin.OUT) 
try:
    while True:
        led.value(0)        
        sleep_ms(1000)
        led.value(1)     
        sleep_ms(1000)
except:
    pass


"""
========================================================
LEDs (Light-Emitting Diodes)
========================================================

- An LED is a type of diode that emits light when electric
  current flows through it.

- Diodes are polarized components, meaning they have two
  terminals: an anode (+) and a cathode (-).

- Current can flow through a diode when the voltage at the
  anode is higher than the voltage at the cathode
  (forward bias).

- If a diode is connected in the wrong direction
  (reverse bias), it normally blocks current flow.

- LEDs have a characteristic voltage drop called
  Forward Voltage (Vf). For common LEDs, this is typically
  between 1.8V and 3.4V, depending on their color and
  specifications.

- Excessive current can damage or destroy an LED.

LED POLARITY:
    Anode (+): Usually the longer leg.
    Cathode (-): Usually the shorter leg.

IMPORTANT:
    Always use a current-limiting resistor when connecting
    an LED to a power supply or GPIO pin.


========================================================
RESISTORS
========================================================

- A resistor is a passive electronic component that limits
  or regulates the flow of electric current.

- Resistors are non-polarized components, meaning they
  have no positive or negative terminals.

- Resistance is measured in Ohms (Ω).

- Resistors protect components such as LEDs by limiting
  the amount of current flowing through them.

OHM'S LAW:

    I = V / R

    I = Current (Amperes)
    V = Voltage (Volts)
    R = Resistance (Ohms)

IMPORTANT:
    A resistor does not have a fixed voltage drop.
    Its voltage drop depends on the current flowing
    through it and its resistance.
========================================================
"""

