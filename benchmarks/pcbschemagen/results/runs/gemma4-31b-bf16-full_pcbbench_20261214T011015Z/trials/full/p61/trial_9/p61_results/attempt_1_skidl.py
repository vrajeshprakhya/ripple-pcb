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

# TVS Protection at input
dtvs = D_BAT165()

# Indicator LED circuit at output
r_led = R_0805(value="1k")
d_led = D_BAT165()

# Decoupling capacitor
c_dec = C_0805(value="100nF")

# Connections
# MOSFET: Source to VIN, Drain to VOUT
q1[1, 2, 3] += vin
q1[5, 6, 7, 8, 9] += vout
q1[4] += gate

# Gate Divider: VIN -> R1 -> Gate -> R2 -> GND
vin += r1[1]
r1[2] += gate
gate += r2[1]
r2[2] += gnd

# TVS Protection: VIN to GND (Cathode to VIN, Anode to GND)
dtvs[2] += vin
dtvs[1] += gnd

# Indicator LED: VOUT -> R_led -> LED -> GND
vout += r_led[1]
r_led[2] += d_led[2] # Cathode
d_led[1] += gnd      # Anode

# Decoupling
vout += c_dec[1]
c_dec[2] += gnd

ERC()
