from skidl import *

# Define Nets
xin  = Net("XIN")
xout = Net("XOUT")
gnd  = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Crystal Oscillator Component
# Crystal is treated as a 2-pin passive device for the purpose of this network
XTAL = Part("test", "Crystal", footprint="test:Crystal", value="8MHz")

# Load Capacitors
cl1 = C_0805(value="22pF")
cl2 = C_0805(value="22pF")

# Series Damping Resistor
rs1 = R_0805(value="1k")

# Connections
# Crystal connected between XIN and the damping resistor
XTAL[1] += xin
XTAL[2] += rs1[1]

# Damping resistor connected to XOUT
rs1[2] += xout

# Load capacitor 1: XIN to GND
cl1[1] += xin
cl1[2] += gnd

# Load capacitor 2: XOUT to GND
cl2[1] += xout
cl2[2] += gnd

ERC()
