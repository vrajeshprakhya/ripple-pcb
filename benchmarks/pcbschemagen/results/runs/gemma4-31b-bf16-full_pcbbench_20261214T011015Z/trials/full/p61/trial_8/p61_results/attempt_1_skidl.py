from skidl import *

# Define nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# P-MOSFET for Reverse Polarity Protection
# Source (1,2,3), Gate (4), Drain (5,6,7,8,9)
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3] += vin      # Source pins to Input
q1[5, 6, 7, 8, 9] += vout # Drain pins to Output
q1[4] += Net("GATE")    # Gate pin

# Gate Voltage Divider / Pull-down
# Pulls gate to GND to turn on PMOS when VIN is positive
rgate = R_0805(value="10k")
rgate[1] += Net("GATE")
rgate[2] += gnd

# TVS Protection on Input
dtvs = D_BAT165()
dtvs[1] += vin # Anode (assuming bidirectional or standard clamp)
dtvs[2] += gnd # Cathode

# Indicator LED on Output
rled = R_0805(value="1k")
dled = D_BAT165()
vout += rled[1]
rled[2] += dled[1]
dled[2] += gnd

# Output Decoupling
c_bulk = C_0805(value="10uF")
c_dec = C_0805(value="100nF")
c_bulk[1] += vout
c_bulk[2] += gnd
c_dec[1] += vout
c_dec[2] += gnd

ERC()
