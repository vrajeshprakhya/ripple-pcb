from skidl import *

# Define nets
xin  = Net("XIN")
xout = Net("XOUT")
gnd  = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Crystal Oscillator Component
# Standard crystals have 2 pins
xtal = Part("test", "Crystal", value="8MHz", footprint="test:Crystal")

# Load Capacitors
c1 = C_0805(value="22pF")
c2 = C_0805(value="22pF")

# Series Damping Resistor
rs = R_0805(value="1k")

# Connections
# Crystal connects between XIN and the damping resistor
xtal[1] += xin
xtal[2] += rs[1]

# Damping resistor connects to XOUT
rs[2] += xout

# Load Capacitor 1: XIN to GND
xin  += c1[1]
c1[2] += gnd

# Load Capacitor 2: XOUT to GND
xout += c2[1]
c2[2] += gnd

ERC()
