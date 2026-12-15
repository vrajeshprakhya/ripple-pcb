from skidl import *

# Define nets
xin = Net("XIN")
xout = Net("XOUT")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
r1 = R_0805(value="1k")    # Series damping resistor
c1 = C_0805(value="8pF")   # Load capacitor for XIN
c2 = C_0805(value="8pF")   # Load capacitor for XOUT

# Connections
xin += r1[1]               # XIN to resistor
r1[2] += c1[1]             # Resistor to load cap C1
c1[2] += gnd               # C1 to GND
xout += c2[1]              # XOUT to load cap C2
c2[2] += gnd               # C2 to GND

ERC()
