from skidl import *

# Define Nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
gate = Net("GATE")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# P-MOSFET for Reverse Polarity Protection
# BSC052N08NS5: Pins 1,2,3=S; 4=G; 5,6,7,8,9=D
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3] += vin      # Source to VIN
q1[4] += gate           # Gate to divider
q1[5, 6, 7, 8, 9] += vout  # Drain to VOUT

# Gate Voltage Divider
r_up = R_0805(value="10k")
r_down = R_0805(value="10k")

vin += r_up[1]
r_up[2] += gate
gate += r_down[1]
r_down[2] += gnd

# TVS Protection (Input side)
# Using D component as a TVS diode
dtvs = D_SOD123(value="TVS")
dtvs[1] += vin
dtvs[2] += gnd

# Indicator LED (Output side)
# LED + Current Limiting Resistor
r_led = R_0805(value="1k")
d_led = D_SOD123(value="LED_Green")

vout += r_led[1]
r_led[2] += d_led[1] # Anode
d_led[2] += gnd      # Cathode

# Output Filter Capacitor
c_out = C_0805(value="1uF")
c_out[1] += vout
c_out[2] += gnd

ERC()
