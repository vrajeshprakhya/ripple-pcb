from skidl import *

# Define nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
gate = Net("GATE")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# P-MOSFET for Reverse Polarity Protection
# Source: 1,2,3 | Gate: 4 | Drain: 5,6,7,8,9
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3] += vin      # Source to VIN
q1[4] += gate           # Gate to Gate Net
q1[5, 6, 7, 8, 9] += vout  # Drain to VOUT

# Gate pull-down resistor to turn on P-MOSFET when VIN is positive
rgate = R_0805(value="10k")
rgate[1] += gate
rgate[2] += gnd

# TVS Protection Diode across VIN and GND
dtvs = D_BAT165()
dtvs[1] += gnd  # Anode
dtvs[2] += vin # Cathode

# Indicator LED on VOUT
rled = R_0805(value="1k")
dled = D_BAT165() # Using D template for LED
vout += rled[1]
rled[2] += dled[2] # Cathode (assuming standard diode orientation for LED)
dled[1] += gnd     # Anode

# Output decoupling capacitor
cout = C_0805(value="100nF")
cout[1] += vout
cout[2] += gnd

ERC()
