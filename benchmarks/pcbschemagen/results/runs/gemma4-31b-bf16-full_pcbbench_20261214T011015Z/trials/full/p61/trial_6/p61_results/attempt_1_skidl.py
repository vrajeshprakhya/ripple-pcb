from skidl import *

# Define nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# Components
# P-MOSFET for reverse polarity protection
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")

# TVS Diode for input protection
tvs1 = D_BAT165()

# Gate divider and protection
r_limit = R_0805(value="100k")
r_gate = R_0805(value="10k")

# Indicator LED circuit
r_led = R_0805(value="1k")
led1 = D_BAT165()

# Connections
# TVS Protection across input
tvs1[1] += vin
tvs1[2] += gnd

# MOSFET Connections
# Source pins (1,2,3) to VIN
q1[1, 2, 3] += vin
# Drain pins (5,6,7,8,9) to VOUT
q1[5, 6, 7, 8, 9] += vout

# Gate Control: VIN -> R_limit -> Gate -> R_gate -> GND
vin += r_limit[1]
r_limit[2] += q1[4]
q1[4] += r_gate[1]
r_gate[2] += gnd

# Indicator LED: VOUT -> R_led -> LED -> GND
vout += r_led[1]
r_led[2] += led1[1]
led1[2] += gnd

ERC()
