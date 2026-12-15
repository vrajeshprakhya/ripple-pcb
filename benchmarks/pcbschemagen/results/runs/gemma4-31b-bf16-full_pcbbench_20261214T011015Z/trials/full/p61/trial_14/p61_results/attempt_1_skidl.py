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

# Components
# P-MOSFET for reverse polarity protection
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")

# Gate divider
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")

# TVS / Protection Diode (Input)
d_tvs = D_BAT165()

# Indicator LED circuit (Output)
r_led = R_0805(value="1k")
d_led = D_BAT165()

# Decoupling capacitor
c_dec = C_0805(value="100nF")

# Connections: MOSFET
# Source pins to VIN
q1[1, 2, 3] += vin
# Drain pins to VOUT
q1[5, 6, 7, 8, 9] += vout
# Gate pin to gate net
q1[4] += gate

# Connections: Gate Divider
vin += r1[1]
r1[2] += gate
gate += r2[1]
r2[2] += gnd

# Connections: TVS Protection (Cathode to VIN, Anode to GND)
d_tvs[2] += vin
d_tvs[1] += gnd

# Connections: Indicator LED (VOUT -> R -> LED -> GND)
vout += r_led[1]
r_led[2] += d_led[2]
d_led[1] += gnd

# Connections: Decoupling
vout += c_dec[1]
c_dec[2] += gnd

ERC()
