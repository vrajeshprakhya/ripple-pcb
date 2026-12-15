from skidl import *

# Define nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
gate = Net("GATE")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# P-MOSFET for Reverse Polarity Protection
# Pins: 1,2,3=Source; 4=Gate; 5,6,7,8,9=Drain
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3] += vin
q1[4] += gate
q1[5, 6, 7, 8, 9] += vout

# Gate Voltage Divider
r1 = R_0805(value="10k") # Pull-up to VIN
r2 = R_0805(value="10k") # Pull-down to GND
vin += r1[1]
r1[2] += gate
gate += r2[1]
r2[2] += gnd

# TVS Protection Diode (Input to GND)
# D1: Anode to GND, Cathode to VIN
d1 = D_SOD123()
d1[1] += gnd
d1[2] += vin

# Indicator LED on VOUT
r3 = R_0805(value="1k")
d2 = D_SOD123()
vout += r3[1]
r3[2] += d2[2] # Cathode (assuming D part pins: 1=Anode, 2=Cathode)
d2[1] += gnd

ERC()
