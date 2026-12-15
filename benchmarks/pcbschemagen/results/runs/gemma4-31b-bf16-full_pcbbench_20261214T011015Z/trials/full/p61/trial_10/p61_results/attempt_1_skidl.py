from skidl import *

# Define nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
gate = Net("GATE")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# Components
# P-MOSFET for reverse polarity protection
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")

# Gate divider
r1 = R_0805(value="10k") # Pull-up to VIN
r2 = R_0805(value="10k") # Pull-down to GND

# Protection and Indication
dtvs = D_BAT165() # TVS diode across VIN/GND
dled = D_BAT165() # Indicator LED
rled = R_0805(value="1k") # LED current limiter

# Filter capacitor
c1 = C_0805(value="10uF")

# Connections: MOSFET
# Source pins (1,2,3) to VIN
q1[1, 2, 3] += vin
# Drain pins (5,6,7,8,9) to VOUT
q1[5, 6, 7, 8, 9] += vout
# Gate pin (4) to gate net
q1[4] += gate

# Connections: Gate Divider
vin  += r1[1]
r1[2] += gate
gate += r2[1]
r2[2] += gnd

# Connections: TVS Protection (Anode to GND, Cathode to VIN)
dtvs[1] += gnd
dtvs[2] += vin

# Connections: Indicator LED (VOUT -> R -> LED -> GND)
vout += rled[1]
rled[2] += dled[2] # Cathode
dled[1] += gnd     # Anode

# Connections: Output Capacitor
vout += c1[1]
c1[2] += gnd

ERC()
