from skidl import *

# Define nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
gate = Net("GATE")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SMA = Part("test", "D", TEMPLATE, footprint="test:D_SMA")

# P-MOSFET for reverse polarity protection
# Source: 1,2,3 | Gate: 4 | Drain: 5,6,7,8,9
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3] += vin
q1[4] += gate
q1[5, 6, 7, 8, 9] += vout

# Gate voltage divider to protect Vgs and ensure turn-on
r_up = R_0805(value="100k")
r_down = R_0805(value="10k")

vin += r_up[1]
r_up[2] += gate
gate += r_down[1]
r_down[2] += gnd

# TVS Protection on Input
tvs = D_SMA(value="TVS")
tvs[1] += vin
tvs[2] += gnd

# Indicator LED on VOUT
r_led = R_0805(value="1k")
led = D_SMA(value="LED")

vout += r_led[1]
r_led[2] += led[1]
led[2] += gnd

# Output decoupling/bulk capacitor
c_out = C_0805(value="10uF")
c_out[1] += vout
c_out[2] += gnd

ERC()
