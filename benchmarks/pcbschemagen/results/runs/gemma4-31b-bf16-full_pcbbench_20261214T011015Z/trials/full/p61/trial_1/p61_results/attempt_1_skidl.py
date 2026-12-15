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
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# Components
# P-MOSFET for Reverse Polarity Protection
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")

# Gate Divider
r_pullup = R_0805(value="100k")
r_pulldown = R_0805(value="10k")

# TVS Protection (Input)
tvs1 = D_SMA(value="TVS")

# Indicator LED and Resistor (Output)
r_led = R_0805(value="1k")
led1 = D_SOD123(value="LED_Green")

# Connections: MOSFET
# Source pins to VIN
q1[1, 2, 3] += vin
# Gate pin to gate net
q1[4] += gate
# Drain pins to VOUT
q1[5, 6, 7, 8, 9] += vout

# Connections: Gate Divider
vin += r_pullup[1]
r_pullup[2] += gate
gate += r_pulldown[1]
r_pulldown[2] += gnd

# Connections: TVS Protection
vin += tvs1[2] # Cathode to VIN
tvs1[1] += gnd # Anode to GND

# Connections: Indicator LED
vout += r_led[1]
r_led[2] += led1[2] # Cathode (using D pin 2 as cathode per prompt D: [1:K(Anode)] [2:A(Cathode)])
# Note: The provided component description for D says [1:K(Anode)] [2:A(Cathode)] 
# which is non-standard naming (K is usually cathode), but I will follow the pin numbers.
led1[1] += gnd

ERC()
